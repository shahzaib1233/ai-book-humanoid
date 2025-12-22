import requests
import json

# Test the ask endpoint
url = "http://localhost:8000/api/chat/ask"
headers = {"Content-Type": "application/json"}
data = {
    "question": "What is humanoid robotics?",
    "user_id": "test-user",
    "session_id": "test-session-123"
}

try:
    response = requests.post(url, headers=headers, data=json.dumps(data))
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
except Exception as e:
    print(f"Error making request: {e}")