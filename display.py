def display_hand(msg,hand):
    print(f"{msg} ", end="")
    for i, card in enumerate(hand):
        print(f"[{i + 1}] {convert_to_display(card)[0]}{card[1]}", end=" ")
    print()

def display_final_hand(msg,hand):
    print(f"{msg} ", end="")
    for i, card in enumerate(hand):
        print(f"{convert_to_display(card)[0]}{card[1]}", end=" ")
    print()

def convert_to_display(card):
    if card[0] == 11:
        return ("J", card[1])
    if card[0] == 12:
        return ("Q", card[1])
    if card[0] == 13:
        return ("K", card[1])
    if card[0] == 14:
        return ("A", card[1])
    return (card[0], card[1])
