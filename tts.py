import time
import pyttsx3


engine = pyttsx3.init()
while True:
    engine.say("Look at Radar")
    engine.runAndWait()
    time.sleep(10)