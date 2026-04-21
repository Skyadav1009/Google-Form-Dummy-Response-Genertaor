import time
import random
import requests

# The URL must end with /formResponse instead of /viewform to accept POST requests
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLScK9XGOWGvhaYUiCPfNkzCbTUIUMtFBy1ZBKWI6_WRUCsUuVg/formResponse"
NUM_RESPONSES = 100

def get_random_response():
    first_names = ["Rahul", "Priya", "Amit", "Sneha", "Rohan", "Anjali", "Vikram", "Neha", "Aditya", "Pooja", "Arjun", "Kavya"]
    last_names = ["Sharma", "Verma", "Singh", "Patel", "Gupta", "Kumar", "Mishra", "Das", "Yadav", "Reddy"]
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    
    return {
        "entry.866479281": name,
        "entry.2005620554": random.choice(["Below 18", "18-25", "26-35", "36-45", "46+"]),
        "entry.1045781291": random.choice(["Male", "Female", "Prefer not to say", "Other"]),
        "entry.1065046570": random.choice(["Delhi", "Noida", "Gurgram", "Ghaziabad", "Faridabad"]),
        "entry.1166974658": random.choice(["Student", "Employed", "Self employed", "Unemplyed"]),
        "entry.839337160": random.choice(["No income", "Below 20,000", "20K - 50K", "50k - 1L", "Above 1L"]),
        "entry.1288256836": random.choice(["Yes", "No"]),
        "entry.1236361282": random.choice(["UPI", "Wallet", "Debit Card", "Credit Card", "Net Banking"]),
        "entry.2000810810": random.choice(["Daily", "Weekly", "Occasionally", "Rearely"]),
        "entry.1179146307": random.choice(["shopping", "bills", "transport", "food delivery", "money transfer"]),
        "entry.315051776": random.choice(["disagree", "neutral", "agree", "strongly agree"]),
        "entry.2020891075": random.choice(["strongly disagree", "disagree", "neutral", "agree", "strongly agree"]),
        "entry.1955282220": random.choice(["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]),
        "entry.417252155": random.choice(["Strongly disagree", "disagree", "agree", "strongly agree", "neutral"]),
        "entry.40086415": random.choice(["strongly disagree", "disagree", "agree", "strongly agree", "neutral"]),
        "entry.439255969": random.choice(["strongly disagree", "disagree", "strongly agree", "agree", "neutral"]),
        "entry.193016409": random.choice(["strongly disagree", "disagree", "agree", "strongly agree", "neutral"]),
        "entry.496739653": random.choice(["strongly disagree", "disagree", "strongly agree", "agree", "neutral"]),
        "entry.793325600": random.choice(["strongly disagree", "disagree", "agree", "strongly agree", "neutral"]),
        "entry.1030612248": random.choice(["Network issues", "payment failed", "fraud risk", "lack of trust", "app complexity"])
    }

print(f"Starting to submit {NUM_RESPONSES} responses using HTTP POST...")

success_count = 0
for i in range(NUM_RESPONSES):
    form_data = get_random_response()
    
    try:
        response = requests.post(FORM_URL, data=form_data)
        if response.status_code == 200:
            success_count += 1
            print(f"[{i+1}/{NUM_RESPONSES}] Response submitted successfully for {form_data['entry.866479281']}")
        else:
            print(f"[{i+1}/{NUM_RESPONSES}] Failed. Status code: {response.status_code}")
    except Exception as e:
        print(f"[{i+1}/{NUM_RESPONSES}] An error occurred: {e}")
        
    time.sleep(0.5)

print(f"\nScript finished. Successfully submitted {success_count}/{NUM_RESPONSES} responses.")