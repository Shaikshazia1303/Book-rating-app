print("Hello!")
name = input("What is your name?")
print("Nice to meet you,", name)
book = input("What book have you read recently?")
rating = int(input("Oh! How much would you rate the book from 1 to 5?: "))
print(type(rating))
if rating == 5:
    print("Wow! You must've liked the book a lot!")
elif rating == 4:
    print("Seems like you've enjoyed it!")
elif rating == 3:
    print("Looks like you've different experience with this book.")
elif rating <= 2:
    print("Maybe this wasn't your usual taste. Maybe i can help you find your next read!")
genre = input("What's your favourite genre?").lower()
if genre == "romance":
        print("I recommend 'The love hypothesis'!")
elif genre == "fantasy":
        print("I recommend 'Six of crows'")
elif genre == "thriller":
        print("I would recommend 'Verity'!")
else:
       print("Sorry! I don't have a recommendation for that genre yet.")