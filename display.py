def display_hand(msg,hand):
    print(f"{msg} ", end="")
    for i, card in enumerate(hand):
        print(f"[{i + 1}] {card[0]}{card[1]}", end=" ")
    print()

def display_final_hand(msg,hand):
    print(f"{msg} ", end="")
    for i, card in enumerate(hand):
        print(f"{card[0]}{card[1]}", end=" ")
    print()