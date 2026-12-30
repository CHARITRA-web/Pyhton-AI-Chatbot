import random
import json # data ko file me store karega!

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
memory = {
    "name":"charitra",
    "city":"Bhopal",
    "course":"CSBS"
}
with open("memory.json","w") as file:
     json.dump(memory, file)
with open("memory.json","r") as file:
    memory = json.load(file)
# function define karna hai

def get_response(message):

    # Store name
    if "my name is" in message:
        name = message.replace("my name is", "").strip()
        if not name:
            return " please tell me your name."
        memory["name"] = name
        return f"Nice to meet you, {name}!"

    # Store city
    elif "i live in" in message:
        city = message.replace("i live in", "").strip()
        if not city:
            return "please tell me your city."
        memory["city"] = city
        return f"Nice! You live in {city}."

    # Store course
    elif "i study" in message:
        course = message.replace("i study in", "").strip()
        if not course:
            return"please tell me your course."
        memory["course"] = course
        return f"Great! You study {course}."

    # Greeting
    elif any(word in message.split() for word in ["hello", "hi", "hey"]):
        return random.choice(["Hello!", "Hi!", "Hey!"])

    # Retrieve memory
    elif "what is my name" in message:
        if "name" in memory:
           return f"Your name is {memory.get('name', 'unknown')}."
        return"you haven't told me your name yet."

    elif "which city do i live in" in message:
        return f"You live in {memory.get('city', 'unknown')}."

    elif "what do i study" in message:
        return f"You study {memory.get('course', 'unknown')}."

    # Dictionary lookup
    answer = response.get(message)

    if isinstance(answer, list):
        return random.choice(answer)

    if answer:
        return answer

    return "Sorry, I don't understand."

# while loop       
while True:
    message = input("you: ").lower().strip()

    if message == "bye":
        print("chatbot: Goodbye!")
        break

    else:
        answer = get_response(message)
        print("chatbot:", answer)           