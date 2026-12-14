import os
import time

os.system("")   # lets colours work in the Windows terminal

# Colours for the terminal
GREEN = "\033[92m"
GOLD = "\033[93m"
BLUE = "\033[96m"
GREY = "\033[90m"
BOLD = "\033[1m"
RESET = "\033[0m"

# The facts: the bot can ONLY say what is written here
facts = {
    "location": "We are on Buchi Road, Northmead, Lusaka, Zambia.",
    "standard": "The Standard Deluxe room is K950 per night.",
    "executive": "The Executive Deluxe room is K1,500 per night.",
    "prices": "Standard Deluxe is K950 per night and Executive Deluxe is K1,500 per night.",
    "checkin": "Check-in time is 12:00 PM.",
    "checkout": "Check-out time is 10:00 AM.",
    "security": "We have 24-hour security.",
    "wifi": "Wi-Fi is available.",
    "laundry": "Laundry services are available.",
}

# Words that tell us which fact the guest is asking about
# (specific rooms come BEFORE "prices" so they are checked first)
keywords = {
    "location": ["where", "address", "located", "location", "road", "directions"],
    "standard": ["standard"],
    "executive": ["executive"],
    "prices": ["price", "cost", "how much", "per night", "rate"],
    "checkin": ["check-in", "check in", "checkin"],
    "checkout": ["check-out", "check out", "checkout"],
    "security": ["security", "safe", "guard"],
    "wifi": ["wifi", "wi-fi", "internet"],
    "laundry": ["laundry", "washing"],
}

fallback = "I am not sure, let me connect you to a staff member."

# Small talk the bot understands (not hotel facts)
greetings = ["hi", "hello", "hey"]
thanks = ["thanks", "thank you"]

test_questions = [
    "How much is the Executive Deluxe room?",   # should answer
    "What time is check-out?",                  # should answer
    "Do you have Wi-Fi?",                       # should answer
    "Do you have a swimming pool?",             # should NOT answer
    "Can I book a flight to Ndola?",            # should NOT answer
]


def get_answer(question):
    question = question.lower()               # make the question lowercase
    for topic in keywords:                    # check each topic in order
        for word in keywords[topic]:          # check each keyword of that topic
            if word in question:              # found a keyword in the question?
                return facts[topic]           # give the matching fact
    return fallback                           # nothing matched, so do not guess


def bot_say(text):
    # Show "typing..." for a moment so it feels like a real chat
    print(GREY + "  Lodge Assistant is typing..." + RESET, end="\r")
    time.sleep(0.8)
    print(" " * 40, end="\r")                 # wipe the typing line
    colour = GOLD if text == fallback else BLUE
    print(f"{GREEN}{BOLD}Lodge Assistant:{RESET} {colour}{text}{RESET}\n")


def show_banner():
    print(GREEN + "╔" + "═" * 52 + "╗")
    print("║" + BOLD + "        COUNTRY LODGE LUSAKA".ljust(52) + RESET + GREEN + "║")
    print("║" + "        Virtual Assistant".ljust(52) + "║")
    print("╚" + "═" * 52 + "╝" + RESET)


def show_help():
    print(GREY + "You can ask me about:")
    print("  - Rooms and prices        - Check-in and check-out")
    print("  - Location                - Security, Wi-Fi, laundry")
    print("Type 'test' to run the 5 test questions, or 'quit' to leave." + RESET + "\n")


def run_tests():
    print(GOLD + "--- RUNNING 5 TEST QUESTIONS ---" + RESET + "\n")
    for q in test_questions:
        print(f"{GREEN}{BOLD}You:{RESET} {q}")
        bot_say(get_answer(q))


# ---------------- START OF THE CHAT ----------------
show_banner()
print()
bot_say("Hello and welcome to Country Lodge Lusaka! How can I help you today?")
show_help()

while True:
    question = input(f"{GREEN}{BOLD}You:{RESET} ").strip()
    print()
    word = question.lower().strip("!.?")      # for exact small-talk checks

    if word == "":
        continue                              # ignore empty messages
    elif word in ("quit", "exit", "bye"):
        bot_say("Thank you for chatting with us. Goodbye!")
        break
    elif word == "help":
        show_help()
    elif word == "test":
        run_tests()
    elif word in greetings:
        bot_say("Hello! Ask me about our rooms, prices, check-in or facilities.")
    elif word in thanks:
        bot_say("You are welcome!")
    else:
        bot_say(get_answer(question))