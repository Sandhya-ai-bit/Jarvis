import os
from pathlib import Path

dll_dir = Path.home() / "vcpkg" / "installed" / "x64-windows" / "bin"
if dll_dir.exists():
    os.add_dll_directory(str(dll_dir))

import speech_recognition as sr
import webbrowser
import pyttsx3


def speak(text):
    print("Jarvis says:", text)
    engine = pyttsx3.init()      # fresh engine every time
    engine.say(text)
    engine.runAndWait()
    engine.stop()


def processCommand(c):
    c = c.lower()
    if "stop" in c or "exit" in c:
        speak("Goodbye")
        raise SystemExit
    elif "open google" in c:
        webbrowser.open("https://google.com")
    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")
    elif "open facebook" in c:
        webbrowser.open("https://facebook.com")


if __name__ == "__main__":
    speak("Initializing Jarvis")
    r = sr.Recognizer()

    while True:
        print("Recognizing...")
        try:
            # Listen for the wake word
            with sr.Microphone() as source:
                r.adjust_for_ambient_noise(source, duration=0.5)
                print("Listening....")
                audio = r.listen(source, timeout=3, phrase_time_limit=3)
            word = r.recognize_google(audio)
            print("Heard:", word)

            if "jarvis" in word.lower():
                speak("Yeah")

                # Listen for the command
                with sr.Microphone() as source:
                    print("Jarvis Active....")
                    audio = r.listen(source, timeout=5, phrase_time_limit=5)
                command = r.recognize_google(audio)
                print("Command:", command)
                processCommand(command)

        except sr.WaitTimeoutError:
            pass  # nobody spoke, just loop again
        except sr.UnknownValueError:
            pass  # speech not understood, loop again
        except Exception as e:
            print("Error:", e)