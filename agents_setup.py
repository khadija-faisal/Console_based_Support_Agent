from agents import (
    Agent, OpenAIChatCompletionsModel, AsyncOpenAI, RunContextWrapper, output_guardrail, Runner, GuardrailFunctionOutput, enable_verbose_stdout_logging,
     
)
from pydantic import BaseModel
from tools import refund_tool, restart_service
from context import UserInfo
import os
from dotenv import load_dotenv 


load_dotenv()
gemini_api_key = os.getenv("GEMINI_API_KEY")


enable_verbose_stdout_logging()


#step 1: provider 
provider = AsyncOpenAI(
    api_key = gemini_api_key,
    base_url = "https://generativelanguage.googleapis.com/v1beta/openai/"
)
#step 2: Model
model = OpenAIChatCompletionsModel(
    model="gemini-2.0-flash",
    openai_client=provider,
   )


class ApologyOutput(BaseModel):
    apology_detected: bool
    response: str

apology_guardrails_agents = Agent(
    name="GuardrailCheck",
    instructions="""
    Read the assistant's response and return JSON with:
    - apology_detected: true if the response expresses an apology or regret,
    false otherwise.
    """,
    output_type=ApologyOutput,
    model=model
)

@output_guardrail
async def apology_guardrail(
    ctx:RunContextWrapper, agent: Agent, output: ApologyOutput
) -> GuardrailFunctionOutput:
    """
        Inspect assistant output for apologies and trigger tripwire if found.
    """
    response_text = getattr(output, "response", None) or str(output)
    guard_response = await Runner.run(apology_guardrails_agents, response_text, context=ctx.context)

    if guard_response.final_output.apology_detected:
        return GuardrailFunctionOutput(
            output_info=output,
            tripwire_triggered=True
        )
    return GuardrailFunctionOutput(
           output_info=output,
           tripwire_triggered=False
    )



billing_agent = Agent(
    name="Billing Agent",
    instructions="""
    You handle all billing issues. 
    If a user asks for a refund, ALWAYS prompt for their order ID if not provided,
    then call refund_tool with that order ID.
    If user provides order ID, call refund_tool immediately.
    """,
    tools=[refund_tool],
    model=model,
    output_guardrails=[apology_guardrail]
)


tech_agent = Agent(
    name = "Technical Agent",
    instructions="""
    You are a technical support agent. Your responsibility is to resolve any technical issues the user is facing.
    - Always diagnose the user's technical problem politely.
    - If the issue can be solved by restarting the service, always use the restart_service tool to do so.
    - If you need more details, briefly ask for them.
    - Keep your replies clear and action-oriented.
    """,
    tools=[restart_service],
    model=model,
    output_guardrails=[apology_guardrail]  
)


user_support_agent = Agent(
    name= "User Support Agent",
    instructions="""
    You handle general, non-technical inquiries. 
    - Always answer user queries in a very concise and friendly manner.
    - Do not provide unnecessary details or lengthy explanations.
    - Reply should be short, clear, and easy to understand.
    """,
    model=model,
    output_guardrails=[apology_guardrail]
)



triage_agent = Agent(  
        name=" Triage Assistant",
        instructions="""
        You are the Triage agent. Read the user input and:
        - If user asks for a refund, set context.issue_type = 'billing' and return handoff_to('Billing Agent').
        - If user asks to restart service, set context.issue_type = 'technical' and return handoff_to('Technical Agent').
        - Otherwise, set context.issue_type = 'general' and return handoff_to('User Support Agent').
        """,
        handoffs=[billing_agent,tech_agent,user_support_agent],
        model=model
    )   