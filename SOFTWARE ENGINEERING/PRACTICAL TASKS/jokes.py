import random

# A list of jokes
jokes = [
    "Why don't scientists trust atoms? Because they make up everything!",
    "Why did the scarecrow win an award? Because he was outstanding in his field!",
    "What do you call a fake noodle? An impasta!",
    "Why did the bicycle fall over? Because it was two-tired!",
    "What do you call a bear with no teeth? A gummy bear!",
    "Why don't eggs tell jokes? They'd crack each other up!",
    "What did the ocean say to the beach? Nothing, it just waved!",
    "Why did the math book look so sad? Because it had too many problems!",
    "What do you call a dog that does magic? A Labracadabrador!",
    "Why did the coffee file a police report? It got mugged!"
]

# Select a random joke
random_joke = random.choice(jokes)

# Display the joke
print("Here's a random joke for you:")
print(random_joke)
