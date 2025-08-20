from textblob import TextBlob
from youtubesearchpython import VideosSearch
import webbrowser

def get_mood(text):
    analysis = TextBlob(text)
    polarity = analysis.sentiment.polarity
    
    if polarity > 0.5:
        return "happy"
    elif polarity > 0:
        return "calm"
    elif polarity < -0.5:
        return "sad"
    else:
        return "neutral"

def suggest_song(mood):
    mood_songs = {
        "happy": "happy upbeat songs",
        "calm": "relaxing lo-fi beats",
        "sad": "sad emotional songs",
        "neutral": "trending songs"
    }
    
    search_query = mood_songs[mood]
    videosSearch = VideosSearch(search_query, limit = 1)
    result = videosSearch.result()
    link = result['result'][0]['link']
    return link

if __name__ == "__main__":
    user_input = input("How are you feeling today? ")
    mood = get_mood(user_input)
    print(f"Detected mood: {mood}")
    song_link = suggest_song(mood)
    print(f"Opening a song for your mood 🎶: {song_link}")
    webbrowser.open(song_link)

from youtubesearchpython import VideosSearch
import webbrowser

def suggest_song(mood):
    mood_songs = {
        "happy": "happy upbeat songs",
        "calm": "relaxing lo-fi beats",
        "sad": "sad emotional songs",
        "neutral": "trending songs"
    }
    
    search_query = mood_songs[mood]
    videosSearch = VideosSearch(search_query, limit = 1)
    result = videosSearch.result()
    link = result['result'][0]['link']
    return link