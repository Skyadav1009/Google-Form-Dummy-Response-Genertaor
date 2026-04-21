import time
import random
import requests

# --- CONFIGURATION ---
# The URL must end with /formResponse instead of /viewform to accept POST requests
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSdCpt-yH3VoLdh6w1VYJB-6riPCJGhutVGxQXjMje-eYpc9Bw/formResponse"
NUM_RESPONSES = 100 # Generating 100 fake responses

# --- FAKE DATA GENERATORS ---
def get_random_response():
    first_names = ["Rahul", "Priya", "Amit", "Sneha", "Rohan", "Anjali", "Vikram", "Neha", "Aditya", "Pooja", "Arjun", "Kavya"]
    last_names = ["Sharma", "Verma", "Singh", "Patel", "Gupta", "Kumar", "Mishra", "Das", "Yadav", "Reddy"]
    name = f"{random.choice(first_names)} {random.choice(last_names)}"
    
    # We map out the options exactly as they appear in the form
    age = random.choice(["15-18", "19-22", "23-26", "27-29"])
    gender = random.choice(["Male", "Female", "Other"])
    residence = random.choice(["Urban", "Semi urban", "Rural"])
    monthly_income = random.choice(["10,000-20,000", "20,000-40,000", "Above 40,000"])
    
    # Scale from 1 to 5
    def scale_1_5():
        return str(random.randint(1, 5))
        
    app = random.choice(["Google pay", "Phone pay", "Paytm", "Other"])
    
    return {
        "entry.958459751": name,
        "entry.1488634354": age,
        "entry.275263755": gender,
        "entry.1286451771": residence,
        "entry.86218194": monthly_income,
        "entry.923652082": scale_1_5(),
        "entry.235422637": scale_1_5(),
        "entry.398005639": scale_1_5(),
        "entry.1740206918": scale_1_5(),
        "entry.51029634": scale_1_5(),
        "entry.192969736": scale_1_5(),
        "entry.771038315": scale_1_5(),
        "entry.636462163": scale_1_5(),
        "entry.184726232": app,
    }

print(f"Starting to submit {NUM_RESPONSES} responses using HTTP POST (which is much faster than Selenium)...")

success_count = 0
for i in range(NUM_RESPONSES):
    form_data = get_random_response()
    
    try:
        response = requests.post(FORM_URL, data=form_data)
        if response.status_code == 200:
            success_count += 1
            print(f"[{i+1}/{NUM_RESPONSES}] Response submitted successfully for {form_data['entry.958459751']}")
        else:
            print(f"[{i+1}/{NUM_RESPONSES}] Failed. Status code: {response.status_code}")
    except Exception as e:
        print(f"[{i+1}/{NUM_RESPONSES}] An error occurred: {e}")
        
    # Small delay so we don't overwhelm Google Forms
    time.sleep(1)

print(f"\nScript finished. Successfully submitted {success_count}/{NUM_RESPONSES} responses.")