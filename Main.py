import random
import time
import sys
import webbrowser
import pyttsx3
from datetime import datetime

# Fun colors for terminal text
colors = [
    "\033[95m",  # purple
    "\033[94m",  # blue
    "\033[92m",  # green
    "\033[93m",  # yellow
    "\033[91m",  # red
    "\033[0m"    # reset
]

# Initialize Text-to-Speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)  # Speed of speech
engine.setProperty('volume', 1)  # Volume 0-1

# Mood dictionary
mood_playlists = {
    "happy": {
        "playlist": ["🌞 Sunshine Beats", "🎉 Party Starter", "🏖️ Chill Beach Vibes"],
        "youtube": ["https://www.youtube.com/watch?v=fdubeMFwuGs","https://www.youtube.com/watch?v=AiD6SOOBKZI","https://www.youtube.com/watch?v=gh3FyLT7WVg"],
    },
    "sad": {
        "playlist": ["😭 Cry it Out Ballads", "☔ Rainy Window Songs", "💔 Heartbreak Hits"],
        "youtube": ["https://www.youtube.com/watch?v=uMnGO1CAa2E","https://www.youtube.com/watch?v=YR12Z8f1Dh8","https://www.youtube.com/watch?v=_iktURk0X-A"],
    },
    "angry": {
        "playlist": ["🔥 Rage Mode Activated", "⚡ Thunder Beats", "💣 Blow Off Steam Tracks"],
        "youtube": ["https://www.youtube.com/watch?v=jGetqo_SC9U","https://www.youtube.com/watch?v=AKz8TUrUZN8","https://www.youtube.com/watch?v=V3-Fd8wPuRA"],
    },
    "love": {
        "playlist": ["❤️ Heart Flutter Tunes", "🎶 Lovebirds Symphony", "💌 Crush Anthems"],
        "youtube": ["https://www.youtube.com/watch?v=0G2VxhV_gXM","https://www.youtube.com/watch?v=8xg3vE8Ie_E","https://www.youtube.com/watch?v=-xmRjO2G05c"],
    },
    "chill": {
        "playlist": ["🌌 Stargazing Lo-fi", "🍃 Calm River Flows", "🌿 Zen Garden Beats"],
        "youtube": ["https://www.youtube.com/watch?v=txHO7PLGE3o","https://www.youtube.com/watch?v=P-jKtzUuVcM","https://www.youtube.com/watch?v=vgm1u2gPxzw"],
    },
    "motivated": {
        "playlist": ["🏆 Victory Lap Bangers", "🚀 Sky High Hits", "🎯 Focused and Fearless"],
        "youtube": ["https://www.youtube.com/watch?v=h2FhQnouzR0","https://www.youtube.com/watch?v=4n-aeaEpRlE",""],
    }
}

# Random lyric generator
def generate_lyrics(mood):
    samples = {
        "happy": [
            "Dancing like nobody's eyes can see,",
            "Laughing louder than a summer breeze."
        ],
        "sad": [
            "Tears fall down like little stars,",
            "Lost in memories that leave scars."
        ],
        "angry": [
            "Breaking chains and raising fists,",
            "Thunder roars, I can't resist."
        ],
        "love": [
            "You're the spark in my darkest sky,",
            "With you, even silence feels high."
        ],
        "chill": [
            "Floating on clouds, time slows down,",
            "Dreaming deep in a sleepy town."
        ],
        "motivated": [
            "Climbing higher, never back down,",
            "I wear ambition like a crown."
        ]
    }
    return random.choice(samples.get(mood, ["Feeling all the feels today!"]))

# Fancy typing effect
def slow_print(text, delay=0.05):
    for c in text:
        sys.stdout.write(c)
        sys.stdout.flush()
        time.sleep(delay)
    print()

# Mood Diary Saver
def save_to_diary(mood):
    with open("mood_diary.txt", "a") as file:
        now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{now}] Mood: {mood}\n")

# Start the DJ Bot
def mood_dj_bot():
    slow_print(random.choice(colors) + "🎵 Welcome to VibeMachine Pro: Your Ultimate Mood DJ! 🎵" + colors[-1])
    time.sleep(0.5)

    while True:
        mood = input("\nHow are you feeling today? (happy, sad, angry, love, chill, motivated): ").strip().lower()

        if mood not in mood_playlists:
            slow_print("\n🤔 Huh? I don't recognize that mood. Let's go with 'chill' vibes for now!")
            mood = "chill"

        playlist = random.choice(mood_playlists[mood]["playlist"])
        lyrics = generate_lyrics(mood)
        youtube_link = random.choice(mood_playlists[mood]["youtube"])

        # Show and speak
        slow_print("\n🎶 Based on your vibe, your playlist is: " + random.choice(colors) + playlist + colors[-1])
        time.sleep(1)
        slow_print("\n🎤 Here's a vibe lyric just for you:")
        slow_print(random.choice(colors) + f"\"{lyrics}\"" + colors[-1])
        engine.say(lyrics)
        engine.runAndWait()
        time.sleep(1)
        
        # Open YouTube
        slow_print("\n🚀 Launching a song to match your mood in your browser...\n")
        time.sleep(2)
        webbrowser.open(youtube_link)

        # Save to diary
        save_to_diary(mood)

        # Ask if user wants another vibe
        again = input("\n🎶 Wanna vibe again? (yes/no): ").strip().lower()
        if again != "yes":
            slow_print("\n🎧 Thanks for vibin' with VibeMachine Pro! Stay awesome! 🎧\n")
            break

# Run the bot
if __name__ == "__main__":
    mood_dj_bot()
