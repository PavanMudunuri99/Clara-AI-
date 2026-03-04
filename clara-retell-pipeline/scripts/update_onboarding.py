
import os, json

onboard_path="../dataset/onboarding_calls"
accounts_dir="../outputs/accounts"

for i,file in enumerate(os.listdir(onboard_path)):
    account_id=f"account_{i+1:03d}"

    with open(f"{onboard_path}/{file}") as f:
        text=f.read()

    v1_path=f"{accounts_dir}/{account_id}/v1/memo.json"
    with open(v1_path) as f:
        memo=json.load(f)

    if "24/7" in text:
        memo["business_hours"]={
            "days":"Mon-Sun",
            "start":"00:00",
            "end":"23:59",
            "timezone":"EST"
        }

    if "alarm" in text.lower():
        memo.setdefault("services_supported", []).append("alarm service")

    v2_dir=f"{accounts_dir}/{account_id}/v2"
    os.makedirs(v2_dir,exist_ok=True)

    with open(f"{v2_dir}/memo.json","w") as f:
        json.dump(memo,f,indent=4)

print("Onboarding updates applied")
