# Importing the 'Ramdom' module
import random

# Lists for  Fake News HeadLines
subjects = ["Harsh", "Soham", "Sune", "Shubam", "Eshan", "Sartak", "Chandan", "Janmay", "Rethish"]

actions = ["is eating", "dances", "is in love", "fu*ks", "studing", "is having s*x", "cuddling", "filming", "sleeping"]

places_or_things = ["with a buffalo", "with a prostitute", "a Ai agent", "in doggy style", "at a Red light area"]

# Start the Head line generation Loop

while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f"Breaking News! {subject} {action} {place_or_thing}."
    print(headline)

    user_input = input("Do you want to generate another headline? (yes/no): ").strip().lower()
    if user_input == 'no':
        break

# printing a goodbye message
print("/n" + "Thankyou for using the Fake News Generator. Stay informed!")

     
