import random

def create_deck():
    deck = []
    for symbol in ["S", "H", "D", "C"]:
        for number in range(2, 15):
            deck.append((number, symbol))
    random.shuffle(deck)
    return deck

def draw_card(deck, player):
    card = deck.pop()
    player.append(card)
    return card

def replace_card(player, indexes, deck):
    if indexes != []:
        for i in indexes:
            player[i] = deck.pop()
    return player