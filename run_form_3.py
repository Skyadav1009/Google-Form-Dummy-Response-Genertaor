import time
import random
import requests

# The URL must end with /formResponse instead of /viewform to accept POST requests
FORM_URL = "https://docs.google.com/forms/d/e/1FAIpQLSfrRG0XYy8y35W-RzNk6NEzS8hKB3EO8zh4pzJNiZxOzSKnrA/formResponse"
NUM_RESPONSES = 100

def get_random_response():
    return {
        "entry.1352847552": random.choice(["Instagram", "YouTube", "Facebook"]),
        "entry.1519129652": random.choice(["Never", "Rarely", "Sometimes", "Often", "Very Often"]),
        "entry.618005192": random.choice(["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]),
        "entry.185936026": random.choice(["Yes", "No"]),
        "entry.1906948018": random.choice(["Not Important", "Slightly Important", "Moderately Important", "Very Important", "Extremely Important"]),
        "entry.1162746690": random.choice(["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]),
        "entry.392706204": random.choice(["Not at all", "Slightly", "Moderately", "Very Much", "Extremely"]),
        "entry.295769827": random.choice(["Yes", "No"]),
        "entry.341593780": random.choice(["Strongly Disagree", "Disagree", "Neutral", "Agree", "Strongly Agree"]),
        "entry.778984461": random.choice(["Less than ₹10,000", "₹10,000 – ₹25,000", "₹25,000 – ₹50,000", "Above ₹50,000"]),
        "entry.754155568": random.choice(["High School", "Undergraduate", "Postgraduate"]),
        "entry.1274699493": random.choice(["Never", "Rarely", "Sometimes", "Often", "Very Frequently"]),
        "entry.1485448522": random.choice(["18-20", "21-23", "24-26"]),
        "entry.1287004521": random.choice(["Male", "Female"]),
        "entry.1931804939": "I agree that my responses will be used for academic research urposes."
    }

print(f"Starting to submit {NUM_RESPONSES} responses using HTTP POST...")

success_count = 0
for i in range(NUM_RESPONSES):
    form_data = get_random_response()
    
    try:
        response = requests.post(FORM_URL, data=form_data)
        if response.status_code == 200:
            success_count += 1
            print(f"[{i+1}/{NUM_RESPONSES}] Response submitted successfully (Age: {form_data['entry.1485448522']}, Gender: {form_data['entry.1287004521']})")
        else:
            print(f"[{i+1}/{NUM_RESPONSES}] Failed. Status code: {response.status_code}")
    except Exception as e:
        print(f"[{i+1}/{NUM_RESPONSES}] An error occurred: {e}")
        
    time.sleep(0.5)

print(f"\nScript finished. Successfully submitted {success_count}/{NUM_RESPONSES} responses.")