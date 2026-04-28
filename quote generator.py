import random

quotes = [
    "Believe in yourself.",
    "Never give up.",
    "Success needs hard work.",
    "Stay positive.",
    "Dream big, work hard."
]

def generate_quote():
    print(random.choice(quotes))

# run
generate_quote()