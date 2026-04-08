import os
import webbrowser
import speech_recognition as sr
import pyttsx3

# Apps
apps = {
    "chrome": "start chrome",
    "notepad": "notepad",
    "spotify": r"C:\Users\adiks\AppData\Roaming\Spotify\Spotify.exe"
}

# Websites
websites = {
    "youtube": "https://youtube.com",
    "google": "https://google.com",
    "github": "https://github.com"
}

# Voice setup
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

#MAIN LOOP
while True:
    with sr.Microphone() as source:
        print("Listening...")
        audio = recognizer.listen(source)

    try:
        command = recognizer.recognize_google(audio).lower()
        print("You said:", command)

    except:
        print("Could not understand")
        continue

    # EXIT
    if "exit" in command:
        speak("Goodbye")
        break

    # OPEN COMMAND
    if command.startswith("open"):
        item = command.replace("open ", "").strip()

        if item in apps:
            speak(f"Opening {item}")

            if item == "spotify":
                os.startfile(apps[item])
            else:
                os.system(apps[item])

        elif item in websites:
            speak(f"Opening {item}")
            webbrowser.open(websites[item])

        else:
            speak("I don't know that")

    else:
        speak("Command not recognized")