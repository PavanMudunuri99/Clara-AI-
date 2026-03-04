
import json, os

accounts_dir = "../outputs/accounts"

def create_prompt(company):
    return f"""
You are an AI assistant for {company}.

BUSINESS HOURS FLOW
- greet caller
- ask purpose
- collect name and phone
- route call
- fallback if transfer fails
- confirm next steps

AFTER HOURS FLOW
- greet caller
- confirm emergency
- collect name phone address
- attempt transfer
- fallback if transfer fails
"""

for account in os.listdir(accounts_dir):
    memo_path = f"{accounts_dir}/{account}/v1/memo.json"
    with open(memo_path) as f:
        memo=json.load(f)

    agent={
        "agent_name":f"{account}_agent",
        "voice_style":"professional",
        "system_prompt":create_prompt(memo.get("company_name","service company")),
        "version":"v1"
    }

    with open(f"{accounts_dir}/{account}/v1/agent_spec.json","w") as f:
        json.dump(agent,f,indent=4)

print("Agent v1 generated")
