from random import choice    

def generate_id():

    NUMBERS = ['1','2','3','4','5','6','7','8','9','0']
    LOWERCASE_LETTERS = ['a','b','c','d','e','f','g','h','i','j','k','l','m','n','o','p','q','r','s','t','u','v','w','x','y','z']
    CAPITAL_LETTERS = ['A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z']

    proposed_id = None
    list_id = list()
    final_id = None

    for cursor in range(0,9):
        proposed_id = choice(NUMBERS)
        proposed_id += choice(LOWERCASE_LETTERS)
        proposed_id += choice(CAPITAL_LETTERS)
        list_id.append(proposed_id)


    final_id = ''.join(list_id)

    return final_id

