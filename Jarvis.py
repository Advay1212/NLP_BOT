from Brain.AIBrain import ReplyBrain
from Brain.Qna import QuestionsAnswer
from Body.Listen import MicExecution
import speech_recognition as sr 
from googletrans import Translator
import requests
from functions.online_ops import find_my_ip, get_latest_news, get_random_advice, get_random_joke, get_trending_movies, get_weather_report, play_on_youtube, search_on_google, search_on_wikipedia, send_email, send_whatsapp_message
from decouple import config
from datetime import datetime
from functions.os_ops import open_calculator, open_camera, open_cmd, open_notepad, open_discord
from random import choice
from utils import opening_text
from pprint import pprint

print(">> Starting The Jarvis : Wait For Some Seconds.")
from Body.Speak import Speak
from Features.Clap import Tester
print(">> Starting The Jarvis : Wait For Few Seconds More.")

def MainExecution():
    Speak("Hello Sir")
    Speak("I'm Jarvis, I'm Ready to Assist You Sir.")

    while True:
        Data = MicExecution()
        Data = str(Data)

        if len(Data) < 3:
            pass

        elif "turn on the tv" in Data:  # specific command
            Speak("ok sir....turning on the android tv")

        elif "please show me my today assignment" in Data:  # specific command
            Speak("ok sir....displaying the assignments on screen twoo")

        elif "thanks jarvis" in Data:  # specific command
            Speak("always at your service sir....")

        elif "what is" in Data or "where is" in Data or "question" in Data or "answer" in Data:
            Reply = QuestionsAnswer(Data)

        else:
            Reply = ReplyBrain(Data)
            Speak(Reply)

# defining stuff
USERNAME = config('USER')
BOTNAME = config('BOTNAME')

# GREET USER 
def greet_user():
    """Greets the user according to the time"""
    hour = datetime.now().hour
    if (hour >= 6) and (hour < 12):
        Speak(f"Good Morning {USERNAME}")
    elif (hour >= 12) and (hour < 16):
        Speak(f"Good afternoon {USERNAME}")
    elif (hour >= 16) and (hour < 19):
        Speak(f"Good Evening {USERNAME}")
    Speak(f"I am {BOTNAME}. How may I assist you?")

# functions 
if __name__ == '__main__':
    greet_user()
    MainExecution()

def ClapDetect():
    query = Tester()
    if "True-Mic" in query:
        print("")
        print(">> Clap Detected!! >>")
        print("")
        MainExecution()
    else:
        pass

ClapDetect()
