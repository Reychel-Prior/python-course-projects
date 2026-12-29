#TODO 1. Create a dictionary in this format:
# {"A": "Alfa", "B": "Bravo"}

#TODO 2. Create a list of the phonetic code words from a word that the user inputs.

import pandas

nato_dataframe = pandas.read_csv("nato_phonetic_alphabet.csv")
#print(nato_dataframe)

nato_dictionary = {row.letter:row.code for (index, row) in nato_dataframe.iterrows()}
#print(nato_dictionary)

def nato_alphabet():
    user_word = input("Enter a word: ").upper()

    try:
        nato_list = [nato_dictionary[letter] for letter in user_word]
    except KeyError:
        print("Sorry, try again using ONLY letters!")
        nato_alphabet()
    else:
        print(nato_list)

nato_alphabet()
