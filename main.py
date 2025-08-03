from agents import Runner, RunConfig, OutputGuardrailTripwireTriggered
from context import UserInfo
from agents_setup import (
    triage_agent, provider, model
)

#config: Define at run level
run_config = RunConfig(
    model=model,
    model_provider=provider,
    tracing_disabled=False,
    )

def main():
    user_name = input("Enter your name: ").strip() or "User"
    premium_input = input("Are you a premium user? (y/n): ").strip().lower()
    is_premium = premium_input in ['y', 'yes']  # Convert to boolean
    context = UserInfo(name=user_name, is_premium=is_premium)

    current = triage_agent
    print(f"🚀 Welcome {context.name}! Premium status: {context.is_premium}. (type 'exit' to quit)")
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "exit":
            print("👋 Goodbye!")
            break
        try:
            result = Runner.run_sync(
                starting_agent=current,
                input=user_input,
                context=context,
                run_config=run_config,
                )

            print("Agent:", getattr(result.final_output, "response", result.final_output))
        except Exception as e:
            print(f"❗ Error: {e}")
if __name__ == "__main__":
    main()


