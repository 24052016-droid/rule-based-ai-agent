import sqlite3
import random
import datetime
conn = sqlite3.connect("smart_buddy.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS chat_history (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_message TEXT,
    bot_response TEXT,
    timestamp TEXT
)
""")

conn.commit()
def save_history(user_message, bot_response):
    timestamp = datetime.datetime.now().strftime("%d-%m-%Y %I:%M %p")
    cursor.execute("""
    INSERT INTO chat_history (user_message, bot_response, timestamp)
    VALUES (?, ?, ?)
    """, (user_message, bot_response, timestamp))
    conn.commit()
def show_history():
    cursor.execute("""
    SELECT user_message, bot_response, timestamp
    FROM chat_history
    ORDER BY id DESC
    LIMIT 10
    """)
    records = cursor.fetchall()
    if len(records) == 0:
        print("Dodo: No previous chats found!")
    else:
        for record in records:
            print("\nYou:", record[0])
            print("Dodo:", record[1])
            print("Time:", record[2])
print("=" * 45)
print("       WELCOME TO SMART BUDDY!!!")
print("=" * 45)
print("My name is Dodo. You can chat with me!")
print("Type 'bye' to exit or 'history' to see old chats.")
name = input("\nDodo: What is your name? ")
print("Dodo: Nice to meet you,", name, "!")
responses = {
    "hello": [
        "Hello! How can I help you?",
        "Hey! Nice to see you.",
        "Hi there! What's up?"
    ],
    "how are you": [
        "I'm doing great! Thanks for asking.",
        "I'm awesome. How about you?",
        "Doing fantastic!"
    ],
    "who are you": [
        "I am Dodo, your personal assistant.",
        "I'm Smart Buddy, here to help you."
    ],
    "motivate me": [
        "Keep going! Every small step counts.",
        "Believe in yourself. You can do it!",
        "Never give up on your dreams!"
    ],
    "happy": [
        "That's wonderful! Keep smiling.",
        "Your happiness is contagious!"
    ],
    "sad": [
        "Don't worry. Better days are coming.",
        "It's okay to have difficult days."
    ],
    "thank you": [
        "You're welcome!",
        "Happy to help!",
        "Anytime!"
    ],
    "joke": [
        "Why did the computer go to the doctor? It had a virus!",
        "Why was the math book sad? It had too many problems!",
        "Why do programmers prefer dark mode? Because light attracts bugs!"
    ]
}
def get_response(user_question):
    user_question = user_question.lower()
    for key in responses:
        if key in user_question:
            return random.choice(responses[key])
    return "Sorry, I don't understand that yet."
def get_datetime():
    current_time = datetime.datetime.now()
    return current_time.strftime("%d-%m-%Y %I:%M %p")
def calculator():
    try:
        num1 = float(input("Enter first number: "))
        operator = input("Enter operator (+, -, *, /): ")
        num2 = float(input("Enter second number: "))
        if operator == "+":
            result = num1 + num2
        elif operator == "-":
            result = num1 - num2
        elif operator == "*":
            result = num1 * num2
        elif operator == "/":
            if num2 == 0:
                return "Cannot divide by zero!"
            result = num1 / num2
        else:
            return "Invalid operator!"
        return f"Result: {result}"
    except ValueError:
        return "Please enter valid numbers."
while True:
    user_input = input("\nYou: ").strip()
    if user_input.lower() == "bye":
        print("Dodo: Goodbye", name, "! Have a great day!")
        break
    elif user_input == "":
        print("Dodo: Please type something!")
    elif user_input.lower() == "history":
        show_history()
    elif "time" in user_input.lower() or "date" in user_input.lower():
        reply = get_datetime()
        print("Dodo:", reply)
        save_history(user_input, reply)
    elif "calculate" in user_input.lower():
        reply = calculator()
        print("Dodo:", reply)
        save_history(user_input, reply)
    else:
        reply = get_response(user_input)
        print("Dodo:", reply)
        save_history(user_input, reply)
conn.close()
