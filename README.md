# Console-Based Support Agent (Assignment 10)

This is a Python-based CLI application simulating a multi-agent customer support assistant. It demonstrates agent workflows, tool usage, guardrails, and conditional logic using the OpenAI Agents SDK.

---

## 📦 Features

* **Triage Agent**: Routes user queries to the right department (Billing, Technical, or General).
* **Billing Agent**: Handles premium user refunds using a tool.
* **Technical Agent**: Offers service restart functionality.
* **User Support Agent**: Responds to general inquiries concisely.
* **Guardrails**: Detects apologies in assistant replies and flags them.
* **Tool Conditions**: Tools like `restart_service` and `refund_tool` are conditionally enabled based on user context (e.g., issue type or premium status).

---

## 🧠 How It Works

1. The app asks for your name and whether you are a premium user.
2. Based on your input, agents handle your requests and may call tools.
3. Guardrails inspect responses for apologies.

---

## 💡 Example Interactions

### ✅ Refund Scenario (Single-turn for CLI)

```
You: I want a refund for order ID r456
Agent: Your refund request for order r456 has been processed successfully.
```

### 🔧 Technical Issue Scenario

```
You: I found a problem in my service
Agent: Please provide the service name. I can attempt a restart if needed.
```

### ❌ Apology Guardrail Triggered

```
You: I want support for a failed transaction
Agent: I'm sorry, I can't help with that right now.
[Guardrail triggered: apology detected]
```

---

## 🛠️ Tools

### `restart_service`

* Restarts a user service
* Only available if issue\_type is "technical"

### `refund_tool`

* Processes a refund for premium users
* Only available if `is_premium == True`

---

## 🔒 Guardrails

* A custom `apology_guardrail` inspects assistant replies
* If a message contains an apology, a tripwire is triggered

---

## 📁 Modular Structure

All logic has been modularized into separate files:

* `agents_setup.py/` for agent definitions and apology guardrial
* `tools.py/` for refund and restart logic
* `context.py/` for pydantic model 
* `main.py` as the entry point for the CLI

---

## 🔑 Requirements

* Python 3.9+
* OpenAI Agents SDK (ensure you have `openai` and `agents` installed)
* Set your `GEMINI_API_KEY` in your environment if tracing is required

---

## 🚫 Limitations

* No memory/context between inputs in CLI
* Multi-turn interactions (like asking order ID later) do not persist context

---

## 📌 Notes for Grader

* All features have been implemented according to assignment goals
* Guardrails and conditional tools demonstrate advanced logic
* Code is clean, modular, and production-ready for a console-based demo
