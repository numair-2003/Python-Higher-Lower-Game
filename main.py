import art
from random import choice
from game_data import data

current_score = 0

def format_details(insta_account):
    """Formats and returns the details (name, description, and country) of a popular
    brand or celebrity on instagram."""
    account_name = insta_account['name']
    account_description = insta_account['description']
    account_origin = insta_account['country']
    return f"{account_name}, a {account_description}, from {account_origin}."

def increment_score(user_score):
    """Increments the user's current score by 1 if guessed correctly and returns it as the
    new score."""
    user_score += 1
    return user_score

def higher_or_lower(user_guess, popular_a_followers, popular_b_followers):
    """Compares the number of instagram followers of 2 random popular brands or
    celebrities each time the user guesses correctly and then returns the user's
    current score (or final score if they fail to guess correctly)."""
    global current_score

    if popular_a_followers > popular_b_followers:
        if user_guess == "A":
            current_score = increment_score(current_score)
            print(f"You're right! Current score: {current_score}.")
        else:
            print(f"Sorry that's wrong! Final score: {current_score}.")

    elif popular_b_followers > popular_a_followers:
        if user_guess == "B":
            current_score = increment_score(current_score)
            print(f"You're right! Current score: {current_score}.")
        else:
            print(f"Sorry that's wrong! Final score: {current_score}.")

print(art.logo)

item_a = choice(data)
item_b = choice(data)

continue_game = False
while not continue_game:
    while item_a == item_b:
        item_b = choice(data)

    print(f"\nCompare A: {format_details(item_a)}\n")
    print(art.vs)
    print(f"\nAgainst B: {format_details(item_b)}")

    user_choice = input("Who has more followers? Type 'A' or 'B': ").upper()
    print("\n" * 200)
    print(art.logo)

    higher_or_lower(user_guess=user_choice, popular_a_followers=item_a['follower_count'], popular_b_followers=item_b['follower_count'])
    if item_a['follower_count'] > item_b['follower_count']:
        if user_choice == "A":
            item_a = item_b
            item_b = choice(data)
        else:
            continue_game = True

    elif item_b['follower_count'] > item_a['follower_count']:
        if user_choice == "B":
            item_a = item_b
            item_b = choice(data)
        else:
            continue_game = True