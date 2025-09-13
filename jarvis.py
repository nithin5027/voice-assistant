import speech_recognition as sr
import pyttsx3
import datetime
import wikipedia
import pywhatkit
import requests
import pyjokes
import json

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[4].id)  

def speak(text):
    engine.say(text)
    engine.runAndWait()

def take_command():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
    except Exception as e:
        print("Sorry, I didn't catch that. Please repeat.")
        return "None"
    return query.lower()

def greet_user():
    hour = int(datetime.datetime.now().hour)
    if 0 <= hour < 12:
        speak("Good morning!")
    elif 12 <= hour < 18:
        speak("Good afternoon!")
    else:
        speak("Good evening!")
    speak("I am your personal assistant. How can I help you today?")

def get_time():
    time = datetime.datetime.now().strftime('%H:%M:%S')
    speak(f"The current time is {time}")

def get_date():
    date = datetime.datetime.now().strftime('%A, %B %d, %Y')
    speak(f"Today's date is {date}")

def search_wikipedia(query):
    speak('Searching Wikipedia...')
    query = query.replace("wikipedia", "")
    try:
        results = wikipedia.summary(query, sentences=2)
        speak(f"According to Wikipedia: {results}")
    except Exception:
        speak("Sorry, I couldn't find anything on Wikipedia.")

def play_music(song):
    speak(f"Playing {song}")
    pywhatkit.playonyt(song)

def tell_joke():
    joke = pyjokes.get_joke()
    speak(joke)

def get_news():
    api_key = 'your_news_api_key_here'
    news_url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={api_key}"
    try:
        response = requests.get(news_url)
        news_data = response.json()
        articles = news_data["articles"]
        speak("Here are the top news headlines:")
        for i, article in enumerate(articles[:5]):
            speak(f"News {i+1}: {article['title']}")
    except Exception as e:
        speak("Sorry, I couldn't fetch the news at the moment.")

def control_smart_device(device_name, action):
    if device_name == 'light':
        if action == 'on':
            speak("Turning the light on.")
        elif action == 'off':
            speak("Turning the light off.")
    else:
        speak("Sorry, I don't support that device yet.")

def main():
    greet_user()

    while True:
        query = take_command()

        if 'time' in query:
            get_time()
        elif 'date' in query:
            get_date()
        elif 'wikipedia' in query:
            search_wikipedia(query)
        elif 'play' in query:
            song = query.replace('play', '').strip()
            play_music(song)
        elif 'joke' in query:
            tell_joke()
        elif 'news' in query:
            get_news()
        elif 'turn on the light' in query:
            control_smart_device('light', 'on')
        elif 'turn off the light' in query:
            control_smart_device('light', 'off')
        elif 'stop' in query or 'exit' in query:
            speak("Goodbye!")
            break
        else:
            speak("Sorry, I didn't understand. Could you please repeat?")

if __name__ == "__main__":
    main()