import random

# Define moods and corresponding song suggestions
mood_songs = {
    "happy": ["Happy Song 1", "Happy Song 2", "Happy Song 3"],
    "sad": ["Sad Song 1", "Sad Song 2", "Sad Song 3"],
    "calm": ["Calm Song 1", "Calm Song 2", "Calm Song 3"],
    "energetic": ["Energetic Song 1", "Energetic Song 2", "Energetic Song 3"],
    "angry": ["Angry Song 1", "Angry Song 2", "Angry Song 3"]
}

# Function to classify user message into mood
def classify_mood(message):
    # Implement logic to classify mood based on message content
    # For simplicity, we'll use a rule-based approach here
    if any(keyword in message.lower() for keyword in ["happy", "joy", "cheerful", "excited"]):
        return "happy"
    elif any(keyword in message.lower() for keyword in ["sad", "unhappy", "depressed", "gloomy"]):
        return "sad"
    elif any(keyword in message.lower() for keyword in ["calm", "relaxed", "peaceful", "serene"]):
        return "calm"
    elif any(keyword in message.lower() for keyword in ["energetic", "active", "lively", "excited"]):
        return "energetic"
    elif any(keyword in message.lower() for keyword in ["angry", "mad", "furious", "frustrated"]):
        return "angry"
    else:
        return None

# Function to suggest a song based on mood
def suggest_song(mood):
    # Select a random song from the list of songs for the given mood
    songs = mood_songs.get(mood, ["No song suggestions available for this mood."])
    return random.choice(songs)

# Main chat loop
def chat():
    print("Bot: Hello! How are you feeling today?")
    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            print("Bot: Goodbye!")
            break
        mood = classify_mood(user_input)
        if mood:
            song = suggest_song(mood)
            print("Bot: How about listening to '{}'?".format(song))
        else:
            print("Bot: I'm sorry, I couldn't detect your mood.")

# Start the chat
if __name__ == "__main__":
    chat()
