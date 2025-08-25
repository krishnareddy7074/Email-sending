import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser
import os
import requests
# import wikipedia

# Initialize TTS
engine = pyttsx3.init()
engine.setProperty('rate', 175)

def speak(text):
    print("🤖 Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# Listen for commands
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

# Weather function
def get_weather(city="Hyderabad"):
    api_key = "932e2d946323ebc5adb33f6590e22185"  # Replace with OpenWeather API key
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}&units=metric"
    response = requests.get(url).json()
    if response.get("main"):
        temp = response["main"]["temp"]
        desc = response["weather"][0]["description"]
        return f"The temperature in {city} is {temp}°C with {desc}."
    else:
        speak("Sorry, I couldn't fetch weather right now.")

# # News function
# def get_news():
#     api_key = "your_newsapi_key"  # Replace with NewsAPI key
#     url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={api_key}"
#     response = requests.get(url).json()
#     if "articles" in response:
#         headlines = [a["title"] for a in response["articles"][:5]]
#         return "Here are the top news headlines: " + ", ".join(headlines)
#     else:
#         return "Sorry, I couldn't fetch news right now."

# Assistant main logic
def run_assistant():
    command = take_command()

    if "time" in command:
        time = datetime.datetime.now().strftime("%I:%M %p")
        speak("The time is " + time)

    elif "open notepad" in command:
        speak("Opening Notepad")
        os.system("notepad")

    elif "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")

    elif "search" in command:
        query = command.replace("search", "").strip()
        if query:
            url = f"https://www.google.com/search?q={query}"
            speak(f"Searching Google for {query}")
            webbrowser.open(url)
        else:
            speak("Please say what you want me to search for.")

    # elif "wikipedia" in command:
    #     query = command.replace("wikipedia", "").strip()
    #     try:
    #         result = wikipedia.summary(query, sentences=2)
    #         speak("According to Wikipedia: " + result)
    #     except:
    #         speak("Sorry, I couldn't find that on Wikipedia.")

    elif "weather" in command:
        speak(get_weather("Hyderabad"))

    # elif "news" in command:
    #     speak(get_news())

    elif "exit" in command or "stop" in command:
        speak("Goodbye!")
        exit()

    else:
        speak("I can answer questions, open apps, search the web, or give you news and weather.")

# Run
speak("Hello, I am your Assistant. How can I help you?")
while True:
    run_assistant()
