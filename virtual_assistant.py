import speech_recognition as sr
import pyttsx3
import webbrowser
import datetime

engine = pyttsx3.init()


def speak(text):

    print("Assistant:", text)

    engine.say(text)

    engine.runAndWait()


def listen():

    recognizer = sr.Recognizer()

    with sr.Microphone() as source:

        print("Listening...")

        recognizer.adjust_for_ambient_noise(source)

        audio = recognizer.listen(source)

    try:

        command = recognizer.recognize_google(audio)

        print("You said:", command)

        return command.lower()

    except:

        speak("Sorry, I did not understand.")

        return ""


speak("Hello! I am your virtual assistant.")


while True:

    command = listen()

    if "open google" in command:

        speak("Opening Google")

        webbrowser.open("https://www.google.com")

    
    elif "time" in command:

        current_time = datetime.datetime.now().strftime("%H:%M:%S")

        speak(f"The time is {current_time}")

   
    elif "hello" in command:

        speak("Hello! How can I help you?")

  
    elif "bye" in command or "stop" in command:

        speak("Goodbye!")

        break

    else:

        speak("Command not recognized.")