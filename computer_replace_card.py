from checking_results import flash_check, deck_summary

def replace_card_check(cards):
    list_replace_card = []
    
    if flash_check(cards):
        return list_replace_card
    
    dict_cards = deck_summary(cards)
    if len(dict_cards) == 2:
        if dict_cards[list(dict_cards)[0]] == 4:
            for i, card in enumerate(cards):
                if card[0] == list(dict_cards)[1]:
                    list_replace_card.append(i)

    if len(dict_cards) == 3:
        if dict_cards[list(dict_cards)[0]] == 3:
            for i, card in enumerate(cards):
                if card[0] == list(dict_cards)[1]:
                    list_replace_card.append(i)
                elif card[0] == list(dict_cards)[2]:
                    list_replace_card.append(i)
        
        if dict_cards[list(dict_cards)[0]] == 2:
            for i, card in enumerate(cards):
                if card[0] == list(dict_cards)[2]:
                    list_replace_card.append(i)
    

    if len(dict_cards) == 4:
        for i, card in enumerate(cards):
            if card[0] == list(dict_cards)[1]:
                list_replace_card.append(i)
            elif card[0] == list(dict_cards)[2]:
                list_replace_card.append(i)
            elif card[0] == list(dict_cards)[3]:
                list_replace_card.append(i)
    
    if len(dict_cards) == 5:
        for i, card in enumerate(cards):
            if card[0] == list(dict_cards)[2]:
                list_replace_card.append(i)
            elif card[0] == list(dict_cards)[3]:
                list_replace_card.append(i)
            elif card[0] == list(dict_cards)[4]:
                list_replace_card.append(i)
    return list_replace_card