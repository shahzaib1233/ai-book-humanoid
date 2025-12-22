import cohere
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Get API key from environment
api_key = os.getenv("COHERE_API_KEY")

if not api_key:
    print("Error: COHERE_API_KEY not found in environment")
    exit(1)

# Initialize Cohere client
client = cohere.Client(api_key)

try:
    # List available models
    models = client.models.list()
    print("Available models:")
    for model in models.models:
        print(f"- {model.name}")

    # Check specifically for command models
    print("\nCommand models:")
    command_models = [model for model in models.models if 'command' in model.name.lower()]
    for model in command_models:
        print(f"- {model.name}")

except Exception as e:
    print(f"Error listing models: {e}")
    print("This may be because the models.list() endpoint is not available in this version of the Cohere SDK.")
    print("Available Cohere models typically include: command-r, command-r-plus, command-light, etc.")