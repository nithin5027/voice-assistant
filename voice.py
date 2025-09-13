import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import pyjokes
import wikipedia
import pywhatkit

# Initialize the speech recognizer
recognizer = sr.Recognizer()

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Function to speak the text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Function to listen to audio and recognize speech
def listen():
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)  # listen for the first phrase
        try:
            command = recognizer.recognize_google(audio)
            print(f"You said: {command}")
            return command.lower()  # Convert to lower case for easier comparison
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
            return None
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")
            return None

# Function to execute commands
def execute_command(command):
    if "time" in command:
        current_time = datetime.datetime.now().strftime("%H:%M")
        response = f"The current time is {current_time}."
        speak(response)
    
    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google.")
    
    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube.")
    
    
    elif "tell me a joke" in command:
        joke = pyjokes.get_joke()  # Get a random joke
        speak(joke)
    
    elif "search wikipedia for" in command:
        search_query = command.replace("search wikipedia for", "").strip()
        speak(f"Searching Wikipedia for {search_query}.")
        try:
            summary = wikipedia.summary(search_query, sentences=2)  # Get a short summary
            speak(f"According to Wikipedia: {summary}")
        except wikipedia.exceptions.DisambiguationError:
            speak("There are multiple results. Please be more specific.")
        except wikipedia.exceptions.PageError:
            speak("Sorry, I couldn't find anything on Wikipedia.")
    
    elif "play" in command:
        song = command.replace("play", "").strip()  # Extract song name from the command
        speak(f"Playing {song} on YouTube.")
        pywhatkit.playonyt(song)  # Play the song on YouTube
    
    
    else:
        speak("Sorry, I don't know how to do that.") 
    
# Main function to run the voice assistant
def run_assistant():
    speak("Hello! I am jarvis. How can I help you?")
    while True:
        command = listen()
        if command:
            execute_command(command)
        if command == "stop":
            speak("Have a good day!")
            break

if __name__ == "__main__":
    run_assistant()