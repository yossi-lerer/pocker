def deck_summary(player):
    card_dict = {}
    for card in player:
        if card[0] in card_dict:
            card_dict[card[0]] += 1
        else:
            card_dict[card[0]] = 1
    card_dict = {k: v for k, v in sorted(card_dict.items(), key=lambda item: item[0], reverse=True)}
    card_dict = {k: v for k, v in sorted(card_dict.items(), key=lambda item: item[1], reverse=True)}
    # print(card_dict)
    return card_dict

def flash_check(player):
    card_dict = {}
    for card in player:
        if card[1] in card_dict:
            card_dict[card[1]] += 1
        else:
            card_dict[card[1]] = 1
    
    if len(card_dict) == 1:
        return True
    else:
        return False

def winner_check(player, computer, player_flash, computer_flash, result):
    if len(player) > 2 and len(computer) > 2:
        if flash_check(player_flash) and flash_check(computer_flash):
             print("Flash draw proceeds to review")
        elif flash_check(player_flash):
            result[0] += 1
            return "player won"
        elif flash_check(computer_flash):
            result[1] += 1
            return "computer won"    

    if len(player) < len(computer):
        result[0] += 1
        return "player won"
    elif len(player) > len(computer):
        result[1] += 1
        return "computer won"
    
    if len(player) == len(computer) and (len(player) == 4 or len(player) == 5):
        for i in range(len(player)):
            if list(player)[i] > list(computer)[i]:
                result[0] += 1
                return "player won"
            if list(player)[i] < list(computer)[i]:
                result[1] += 1
                return "computer won"

    if len(player) == len(computer) and len(player) == 3:
        for i in range(len(player)):
            if player[list(player)[i]] == computer[list(computer)[i]]:
                if list(player)[i] > list(computer)[i]:
                    result[0] += 1
                    return "player won"
                if list(player)[i] < list(computer)[i]:
                    result[1] += 1
                    return "computer won"
            elif player[list(player)[i]] > computer[list(computer)[i]]:
                result[0] += 1
                return "player won"
            elif player[list(player)[i]] < computer[list(computer)[i]]:
                result[1] += 1
                return "computer won"

    if len(player) == len(computer) and len(player) == 2:
        for i in range(len(player)):
            if player[list(player)[i]] == computer[list(computer)[i]]:
                if list(player)[i] > list(computer)[i]:
                    result[0] += 1
                    return "player won"
                if list(player)[i] < list(computer)[i]:
                    result[1] += 1
                    return "computer won"
            elif player[list(player)[i]] > computer[list(computer)[i]]:
                result[0] += 1
                return "player won"
            elif player[list(player)[i]] < computer[list(computer)[i]]:
                result[1] += 1
                return "computer won"
    print("draw")
