import random
from transformers import pipeline

# Define moods and corresponding song suggestions

mood_songs = {
    "happy": ["Happy Song 1",
              "Happy Song 2", 
              "Happy Song 3", 
              "Happy Song 4", 
              "Happy Song 5"],
    
    "sad": ["Sad Song 1", 
            "Sad Song 2", 
            "Sad Song 3", 
            "Sad Song 4", 
            "Sad Song 5"],
    
    "calm": ["Calm Song 1", 
             "Calm Song 2", 
             "Calm Song 3", 
             "Calm Song 4", 
             "Calm Song 5"],
    
    "energetic": ["Energetic Song 1",
                  "Energetic Song 2", 
                  "Energetic Song 3", 
                  "Energetic Song 4", 
                  "Energetic Song 5"],
    
    "angry": ["Angry Song 1",
              "Angry Song 2", 
              "Angry Song 3", 
              "Angry Song 4", 
              "Angry Song 5"],
    
    "romantic": ["Romantic Song 1", 
                 "Romantic Song 2", 
                 "Romantic Song 3", 
                 "Romantic Song 4", 
                 "Romantic Song 5"],
    
    "nostalgic": ["Nostalgic Song 1", 
                  "Nostalgic Song 2", 
                  "Nostalgic Song 3", 
                  "Nostalgic Song 4", 
                  "Nostalgic Song 5"],
    
    "excited": ["Excited Song 1", 
                "Excited Song 2", 
                "Excited Song 3", 
                "Excited Song 4", 
                "Excited Song 5"],
    
    "relaxed": ["Relaxed Song 1", 
                "Relaxed Song 2", 
                "Relaxed Song 3", 
                "Relaxed Song 4", 
                "Relaxed Song 5"],
    
    "motivated": ["Motivated Song 1", 
                  "Motivated Song 2", 
                  "Motivated Song 3", 
                  "Motivated Song 4", 
                  "Motivated Song 5"],
    
    "inspired": ["Inspired Song 1",
                 "Inspired Song 2", 
                 "Inspired Song 3", 
                 "Inspired Song 4", 
                 "Inspired Song 5"],
    
    "dreamy": ["Dreamy Song 1", 
               "Dreamy Song 2", 
               "Dreamy Song 3", 
               "Dreamy Song 4", 
               "Dreamy Song 5"],
    
    "confident": ["Confident Song 1", 
                  "Confident Song 2", 
                  "Confident Song 3", 
                  "Confident Song 4", 
                  "Confident Song 5"],
    
    "melancholic": ["Melancholic Song 1", 
                    "Melancholic Song 2", 
                    "Melancholic Song 3", 
                    "Melancholic Song 4", 
                    "Melancholic Song 5"],
    
    "playful": ["Playful Song 1", 
                "Playful Song 2", 
                "Playful Song 3", 
                "Playful Song 4", 
                "Playful Song 5"]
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
