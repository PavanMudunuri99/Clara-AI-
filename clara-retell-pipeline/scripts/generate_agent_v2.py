
import os, json

accounts_dir="../outputs/accounts"

for account in os.listdir(accounts_dir):
    memo_path=f"{accounts_dir}/{account}/v2/memo.json"

    if os.path.exists(memo_path):
        with open(memo_path) as f:
            memo=json.load(f)

        agent={
            "agent_name":f"{account}_agent",
            "voice_style":"professional",
            "system_prompt":"Updated configuration after onboarding",
            "version":"v2"
        }

        with open(f"{accounts_dir}/{account}/v2/agent_spec.json","w") as f:
            json.dump(agent,f,indent=4)

print("Agent v2 generated")
