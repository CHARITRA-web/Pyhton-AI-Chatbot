import random

response={ 
    "hello":["Hi!","Hello!","Hey!"],
    "how are you":"I am fine",
    "who created you":"I was created by charitra yogi",
    "what is your name":" my name is magic chatbot",
    "what can you do":"I can do something special for you",
    "thank you":"it's my pleasure",
    "good morning":"A Very good morning: Have a nice day",
    "bye":"Good bye!"

}        
while True:
    # variable liya :
    message = input("you: ").lower().strip()

    if message == "bye":
        print("chatbot: Goodbye!")
        break
    else:
        answer = response.get(message)
        if isinstance(answer, list):
           answer = random.choice(answer)
        if answer:
           print("chatbot:",answer)    
        else:

         print("chatbot: sorry, i don't understand.")           