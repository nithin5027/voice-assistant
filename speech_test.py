# Import the required libraries
import speech_recognition as sr
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()

# Function to recognize speech
def recognize_speech_from_mic():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Please speak something:")
        audio = recognizer.listen(source)

        try:
            # Use Google Web Speech API to recognize the audio
            text = recognizer.recognize_google(audio)
            print("You said: ", text)
            return text
        except sr.UnknownValueError:
            print("Sorry, I could not understand the audio.")
        except sr.RequestError as e:
            print(f"Could not request results from Google Speech Recognition service; {e}")

# Function to speak text
def speak(text):
    engine.say(text)
    engine.runAndWait()

# Main flow
if __name__ == "__main__":
    recognized_text = recognize_speech_from_mic()
    if recognized_text:
        speak(f"You said: {recognized_text}")