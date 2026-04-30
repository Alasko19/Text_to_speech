import speech_recognition as sr
import pyttsx3

#Initialize
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    with sr.Microphone() as source:
        print("listening...")
        recognizer.adjust_for_ambient_noise(source)
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio)
        print(f"You said: {command}")
        return command.lower()
    except:
        speak("sorry, i didn't catch that")


# main loop
while True:
    command = listen()

    if "hello" in command:
        speak("Hey there! Welcome to skillRover Technology")
    elif "Your name" in command:
        speak("I am Rova AI, your assistance")
    elif "time" in command:
        from datetime import datetime
        now = datetime.now().strftime("%H:%M")
        speak(f"The time is {now}")
    elif "exit" in command or "stop" in command:
        speak("Goodbye! Thank you for using Rova AI")
        break
    else:
        speak("I don't understand anything yet.")