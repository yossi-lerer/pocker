from deck import create_deck, draw_card
from checking_results import deck_summary, flash_check, winner_check
from comuter_replace_card import replace_card_check
from display import display_hand, display_final_hand

def game():
    result = [0, 0]
    for i in range(1, 11):
        if 6 in result:
            break
        print(f"Hand {i} of 10 Score: You {result[0]} - Computer {result[1]}\n")
        deck, player, computer = config()
        display_hand("Your hand:",player)
        indexes_player = ask_replace_card()
        indexes_computer = replace_card_check(computer)
        replace_card(player, indexes_player, deck)
        replace_card(computer, indexes_computer, deck)
        print(f"\nCards replaced: you {len(indexes_player)}, computer {len(indexes_computer)}.")
        display_final_hand("Your final hand:",player)
        display_final_hand("Computer hand:",computer)
        print(winner_check(deck_summary(player), deck_summary(computer), player, computer, result))
        print(f"Score: You {result[0]} - Computer {result[1]}")
        print("\n")
    if result[0] > result[1]:
        print(f"player win with {result[0]} wins!")
    if result[1] > result[0]:
        print(f"computer win with {result[1]} wins!")

def config():
    deck = create_deck()
    player = []
    computer = []
    for _ in range(5):
        draw_card(deck, player)
        draw_card(deck, computer)
    return deck, player, computer

def replace_card(player, indexes, deck):
    if indexes != []:
        for i in indexes:
            player[i] = deck.pop()
    return player

def ask_replace_card():
    try:
        user_input = [i - 1 for i in list(map(int, (input("Replace up to 3 cards (Enter to keep all) > ").split())))]
        while not validate_input(user_input):
            user_input = [i - 1 for i in list(map(int, (input("Invalid choice. Replace up to 3 cards (Enter to keep all) > ").split())))]
        return user_input
    except:
        print("Invalid choice.", end=" ")
        return ask_replace_card()

def validate_input(numbers):
    if len(numbers) > 3:
        return False
    
    for num in numbers:
        if num < 0:
            return False
        if num > 4:
            return False
        
    return True
