import speech_recognition as sr
import pyttsx3
import datetime
import os
import webbrowser


# initialize TTS
engine = pyttsx3.init()
engine.setProperty('rate', 175)


# speak function engine can speak the text
def speak(text):
    print("🤖 Assistant:", text)
    engine.say(text)
    engine.runAndWait()



# audio to text converter
def take_command():
    listener = sr.Recognizer()
    with sr.Microphone() as source:
        print("🎤 Listening...")
        audio = listener.listen(source)
        try:
            command = listener.recognize_google(audio)
            command = command.lower()
            print("👉 You said:", command)
            return command  
        except:
            return ""








# opening assistant main logic
def run_assistant():
    command = take_command()

    # get current time 
    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is" + time)

    if "Open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")
    elif "open youtube" in command:
        speak("opening youtube")
        webbrowser.open("https://youtube.com")
    elif "hello siri" in command:
        query = command.replace("hello siri", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"seaching google for {query}")
            webbrowser.open(url)
        else:
            speak("Hello, how can I assist today?")
    elif "bye" in command or "stop" in command:
        speak("Bye bye, have a nice day!")
        exit()
    else:
        speak("I can answer questions, open apps, or search the web.")

if __name__ == "__main__":
    speak("Hello, I am your Assistant. How can I help you?")
    while True:
        run_assistant()