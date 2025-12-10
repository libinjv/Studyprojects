
import random

# Define intents and responses
intents = {
    "greet": ["Hello!", "Hi there!", "Hey!"],
    "start_story": ["Once upon a time..."],
    "ask_for_details": ["Can you provide some details?"],
    "provide_details": ["Sure, here are some details..."],
    "continue_story": ["And then..."],
    "end_story": ["The end."]
}

# Function to classify user message into intent
def classify_intent(message):
    # Implement logic to classify intent based on message content
    # For simplicity, we'll use a rule-based approach here
    if any(greeting in message.lower() for greeting in ["hello", "hi", "hey", "good morning", "good afternoon", "good evening"]):
        return "greet"
    if "hello" in message.lower():
        return "greet"
    elif "start" in message.lower():
        return "start_story"
    elif "details" in message.lower():
        return "provide_details"
    elif "continue" in message.lower():
        return "continue_story"
    elif "end" in message.lower():
        return "end_story"
    else:
        return None

# Function to generate bot response based on intent
def generate_response(intent):
    # Select a random response from the list of responses for the given intent
    return random.choice(intents.get(intent, ["I'm sorry, I don't understand."]))

# Main chat loop
def chat():
    print("Bot: Hello! How can I assist you today?")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            print("Bot: Goodbye!")
            break
        intent = classify_intent(user_input)
        response = generate_response(intent)
        print("Bot:", response)

# Start the chat
if __name__ == "__main__":
    chat()
