import random
import time
import math
import webbrowser
import calendar

def handle_math(user_input):
    if "square root of" in user_input:
        try:
            number = float(user_input.split("square root of")[-1])
            return f"The square root of {number} is {math.sqrt(number)}"
        except ValueError:
            return "Please enter a valid number after 'square root of'."
    if "value of pi" in user_input:
        return f"The value of pi is {math.pi}"

    return None

def handle_browser_action(user_input):
    if "play meditation video" in user_input:
        webbrowser.open("https://www.youtube.com/watch?v=ZToicYcHIOU")

        return "Chatbot: Opening meditation video..."
    if "search on google about" in user_input:
        product = str(user_input.split("search on google about")[-1])
        myurl = "https://www.google.com/search?q="
        webbrowser.open(myurl + product)

        return "Chatbot : searching..."
    return None
def handle_dynamic_calendar(user_input):
    months = {
        "january": 1, "february": 2, "march": 3, "april": 4,
        "may": 5, "june": 6, "july": 7, "august": 8,
        "september": 9, "october": 10, "november": 11, "december": 12
    }
    if "calendar of" in user_input:
        try:
            parts = user_input.split("calendar of")[-1].strip().split()
            month_name = parts[0]
            year = int(parts[1])

            if month_name in months:
                return calendar.month(year, months[month_name])
            else:
                return "Please enter a valid month name."
        except:
            return "Format should be: show calendar of <month> <year>"

    return None

def handle_calculator(user_input):
    if user_input.startswith("calculate"):
        try:
            expression = user_input.replace("calculate", "").strip()
            result = eval(expression)
            return f"The result is {result}"
        except:
            return "Invalid mathematical expression."

    return None
def handle_general_response(user_input):

    responses = {"hi"  : "Hello",
                 "how are you":"I'm fine Thank you!",
                 "what is your name":"I am a phyton chatbot",
                 "what is the time": f"Current time is {time.ctime()}",
                 "choose a random number between 1 to 10" : random.randint(1,10),
                 "bye":"Goodbye"}
    for key in responses:
        if key in user_input:
            return responses[key]

    return None
def handle_help(user_input):
    if user_input == "help":
        return (
            "Here’s what I can help you with\n\n"
            " Available Commands:\n"
            "- calculate <expression>\n"
            "  Example: calculate 12 * (5 + 3)\n\n"
            "- square root of <number>\n"
            "  Example: square root of 49\n\n"
            "- show calendar of <month> <year>\n"
            "  Example: show calendar of march 2026\n\n"
            "- random number\n"
            "- what is the time\n"
            "- value of pi\n\n"
            "- search on google about <topic>\n"
            "- play meditation video\n\n"
            "- bye (to exit)"
        )
    return None

def get_bot_response(user_input):
    for handler in (
        handle_calculator,
        handle_dynamic_calendar,
        handle_math,
        handle_browser_action,
        handle_general_response,
        handle_help
    ):
        response = handler(user_input)
        if response:
            return response

    return "I’m still learning Type 'help' to see what I can do."

def save_history(user_input,bot_response):
    with open("Chatbot.txt","a") as file:
        file.write(f"User : {user_input}\n")
        file.write(f"Bot  : {bot_response}\n")
def chatbot():
    print("Chatbot : Hello ! How can I help you today")

    while True:
        user_input = input("You : ").strip().lower()
        bot_response = get_bot_response(user_input)
        print("ChatBot : ",bot_response)

        save_history(user_input,bot_response)
        if user_input == "bye" :
            break

chatbot()