from deck import create_deck, draw_card
from checking_results import deck_summary, flash_check, winner_check
from comuter_replace_card import replace_card_check

def game():
    result = [0, 0]
    for i in range(1, 11):
        print(f"Hand {i} of 10")
        deck, player, computer = config()
        print(f"player: \t{player}")
        print(f"computer: \t{computer}")
        indexes_player = ask_replace_card()
        indexes_computer = replace_card_check(computer)
        replace_card(player, indexes_player, deck)
        replace_card(computer, indexes_computer, deck)
        print(f"player: \t{player}")
        print(f"computer: \t{computer}")
        print(winner_check(deck_summary(player), deck_summary(computer), player, computer, result))
        print(f"Score: You {result[0]} - Computer {result[1]}")
        print("\n")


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
        user_input = [i - 1 for i in list(map(int, (input("Replace up to 3 cards (Enter to keep all) ").split())))]
        return user_input
    except:
        print("invalid input, try again")
        return ask_replace_card()