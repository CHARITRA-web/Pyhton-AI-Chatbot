
import random
import json
import os

# Get the current file directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MEMORY_FILE = os.path.join(BASE_DIR, "memory.json")

CHAT_HISTORY_FILE = os.path.join(BASE_DIR,"chat_history.json")

# Chatbot responses
response = {
    "hello": ["Hi!", "Hello!", "Hey!"],
    "how are you": "I am fine",
    "who created you": "I was created by Charitra Yogi",
    "what is your name": "My name is Magic Chatbot",
    "what can you do": "I can do something special for you",
    "thank you": "It's my pleasure",
    "good morning": "A very good morning! Have a nice day",
    "bye": "Goodbye!"
}

# Load existing memory
try:
    with open(MEMORY_FILE, "r") as file:
        memory = json.load(file)

except FileNotFoundError:
    memory = {
        "name": "charitra",
        "city": "Bhopal",
        "course": "CSBS"
    }

    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)
# load existing chat history 
# Load existing chat history
try:
    with open(CHAT_HISTORY_FILE, "r") as file:
        chat_history = json.load(file)

except (FileNotFoundError, json.JSONDecodeError):
    chat_history = []

    with open(CHAT_HISTORY_FILE, "w") as file:
        json.dump(chat_history, file, indent=4)


# Save memory function
def save_memory():
    with open(MEMORY_FILE, "w") as file:
        json.dump(memory, file, indent=4)

# save chat history function
def save_chat_history():
    with open(CHAT_HISTORY_FILE,"w") as file:
        json.dump(chat_history,file,indent = 4)


# Chatbot response function
def get_response(message):

    # Store name
    if "my name is" in message:
        name = message.replace("my name is", "").strip()

        if not name:
            return "Please tell me your name."

        memory["name"] = name
        save_memory()

        return f"Nice to meet you, {name}!"

    # Store city
    elif "i live in" in message:
        city = message.replace("i live in", "").strip()

        if not city:
            return "Please tell me your city."

        memory["city"] = city
        save_memory()

        return f"Nice! You live in {city}."

    # Store course
    elif "i study in" in message or "i study" in message:
        course = message.replace("i study in", "").replace("i study", "").strip()

        if not course:
            return "Please tell me your course."

        memory["course"] = course
        save_memory()

        return f"Great! You study {course}."

    # Greeting
    elif any(word in message.split() for word in ["hello", "hi", "hey"]):
        return random.choice(["Hello!", "Hi!", "Hey!"])

    # Retrieve memory
    elif "what is my name" in message:
        return f"Your name is {memory.get('name', 'unknown')}."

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


# Main chatbot loop
while True:

    message = input("You: ").lower().strip()

    if message == "bye":
        print("Chatbot: Goodbye!")
        break

    answer = get_response(message)

    chat_history.append({
        "user": message,
        "chatbot": answer
    })

    save_chat_history()

    print("Chatbot:", answer)