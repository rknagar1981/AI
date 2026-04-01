#Greet the user
print("Hello and welcome to the AI program! Wat's your name?")
#Get the user's name
name = input()
#Greet the user by name
print(f"Nice to meet you  {name}!")
#Ask the user what they want to do
print("How are you feeling today? (good/bad) :")
mood = input().lower()
#Respond to the user's mood
if mood == "good":
    print("That's great to hear! Keep up the positive vibes!")
elif mood == "bad":
    print("I'm sorry to hear that. Is there anything I can do to help?")
else:
    print("I see. sometimes it's hard to put our feelings into words. Just remember that it's okay to have ups and downs, and I'm here to listen if you want to talk about it.")
#Ask the user if they want to play a game
print(f"It was nice chatting with you, {name}. Goodbye!")