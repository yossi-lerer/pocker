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
        
    if len(numbers) != len(set(numbers)):
        return False

    return True

