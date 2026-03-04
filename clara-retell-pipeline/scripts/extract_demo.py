
import os, json

demo_path = "../dataset/demo_calls"
output_path = "../outputs/accounts"

def extract_info(text):
    memo = {
        "account_id":"",
        "company_name":"",
        "services_supported":[],
        "emergency_definition":[],
        "questions_or_unknowns":[]
    }

    text_lower = text.lower()

    if "hvac" in text_lower:
        memo["services_supported"].append("hvac services")

    if "emergency" in text_lower:
        memo["emergency_definition"].append("emergency call")

    if memo["company_name"] == "":
        memo["questions_or_unknowns"].append("company_name")

    return memo

for i,file in enumerate(os.listdir(demo_path)):
    with open(f"{demo_path}/{file}") as f:
        transcript = f.read()

    memo = extract_info(transcript)
    account_id = f"account_{i+1:03d}"
    memo["account_id"] = account_id

    acc_dir = f"{output_path}/{account_id}/v1"
    os.makedirs(acc_dir,exist_ok=True)

    with open(f"{acc_dir}/memo.json","w") as f:
        json.dump(memo,f,indent=4)

print("Demo extraction completed")
