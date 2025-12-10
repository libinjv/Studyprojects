import random
import requests
import json

# Spotify API credentials
CLIENT_ID = 'your_client_id'
CLIENT_SECRET = 'your_client_secret'

# Define moods and corresponding keywords
moods = {
    "happy": {"keywords": ["happy", "joy", "cheerful", "excited", "positive", "upbeat"],
              "weight": 2},
    "sad": {"keywords": ["sad", "unhappy", "depressed", "gloomy", "melancholy", "tearful"],
            "weight": 2},
    "calm": {"keywords": ["calm", "relaxed", "peaceful", "serene", "tranquil", "mellow"],
             "weight": 1},
    "energetic": {"keywords": ["energetic", "active", "lively", "excited", "dynamic", "vibrant"],
                  "weight": 2},
    "angry": {"keywords": ["angry", "mad", "furious", "frustrated", "irate", "enraged"],
              "weight": 2}
}


# Authenticate with Spotify API and obtain access token
def authenticate_spotify():
    auth_url = 'https://accounts.spotify.com/api/token'
    auth_data = {
        'grant_type': 'client_credentials',
        'client_id': CLIENT_ID,
        'client_secret': CLIENT_SECRET
    }
    response = requests.post(auth_url, data=auth_data)
    access_token = response.json().get('access_token')
    return access_token

# Search for a song on Spotify
def search_song(mood, access_token):
    keywords = moods.get(mood, [])
    query = ' '.join(keywords)
    search_url = f'https://api.spotify.com/v1/search?q={query}&type=track'
    headers = {'Authorization': f'Bearer {access_token}'}
    response = requests.get(search_url, headers=headers)
    results = response.json().get('tracks').get('items')
    if results:
        return results[0]['uri']
    else:
        return None

# Play a song on Spotify
def play_song(song_uri, access_token):
    play_url = 'https://api.spotify.com/v1/me/player/play'
    headers = {
        'Authorization': f'Bearer {access_token}',
        'Content-Type': 'application/json'
    }
    data = {'uris': [song_uri]}
    response = requests.put(play_url, headers=headers, data=json.dumps(data))
    return response.status_code

# Function to classify user message into mood
def classify_mood(message):
    for mood, keywords in moods.items():
        if any(keyword in message.lower() for keyword in keywords):
            return mood
    return None

# Main chat loop
def chat():
    print("Bot: Hello! How are you feeling today?")
    access_token = authenticate_spotify()
    if not access_token:
        print("Bot: Failed to authenticate with Spotify.")
        return

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() == 'exit':
            print("Bot: Goodbye!")
            break
        mood = classify_mood(user_input)
        if mood:
            song_uri = search_song(mood, access_token)
            if song_uri:
                status_code = play_song(song_uri, access_token)
                if status_code == 204:
                    print("Bot: How about listening to this song?")
                else:
                    print("Bot: Failed to play the song.")
            else:
                print("Bot: Couldn't find a song for your mood.")
        else:
            print("Bot: I'm sorry, I couldn't detect your mood.")

# Start the chat
if __name__ == "__main__":
    chat()
