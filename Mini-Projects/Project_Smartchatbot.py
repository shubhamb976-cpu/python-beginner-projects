#AI studdy buddy(Rule based chat assistant in python)
#To create a conversational AI assistant using python's core logic - string matching, function, 
#dictionaries and loops.

import datetime
import time

name=input("Welcome!! Enter your name: ")

presenthour=datetime.datetime.now().hour

if 5 <= presenthour < 12:
    print("Good Morning!", name)
elif 12 <= presenthour < 17:
      print("Good Afternoon!", name)  
elif 17 <= presenthour < 21:
    print("Good Evening!", name)
else:
    print("Good Night!", name)


print("Hey! Welcome to Smart Chatbot!!")
print("You can ask me basic question, Type 'bye' to exit from chatbot.")

responsesdict={
    "hello": "Hi, welcome how can I help you?",
    "how are you?": "I am good thank you.",
    "who are you?": "I am AI smart chatbot.",
    "motivate me": "Set small goals to build momentum, Track your progress.",
    "happy": "Great to hear that.",
    "file handling": "I haven't studied this topic yet, still I am in learning phase."
}

def getresponseBot(userquestion):
    userquestion=userquestion.lower()
    for eachkey in responsesdict:
        if eachkey in userquestion:
            return responsesdict[eachkey]

    return "I will learn that soon..."

while True:
    userInput=input("Please ask your questions:")
    if "bye" in userInput.lower():
        print("Bot response: Goodbye! Have a great day!")
        break
    reply=getresponseBot(userInput)
    print("Bot repsonse:", reply)
    time.sleep(1)


