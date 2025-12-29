import colorama
from colorama import Fore, Style
from textblob import TextBlob

colorama.init()

while True:
    sentence = input("Enter a Sentence or type 'exit' to quit:")

    if sentence.lower() == "exit":
        print(Fore.CYAN + "Thankyou")
        break

    sentiment = TextBlob(sentence).sentiment.polarity

    if sentiment > 0:
        print(Fore.GREEN + "sentence: positive")
    elif sentiment < 0:
        print(Fore.RED + "sentence: Negative")
    else:
        print(Fore.YELLOW + "sentence: Neutral")

