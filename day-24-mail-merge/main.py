#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".
    
#Hint1: This method will help you: https://www.w3schools.com/python/ref_file_readlines.asp
    #Hint2: This method will also help you: https://www.w3schools.com/python/ref_string_replace.asp
        #Hint3: THis method will help you: https://www.w3schools.com/python/ref_string_strip.asp

STARTING_LETTER = "./Input/Letters/starting_letter.txt"
INVITED_NAMES = "./Input/Names/invited_names.txt"

with open(STARTING_LETTER, "r") as file:
    content = file.read()
    print(content)

with open(INVITED_NAMES, "r") as file:
    names = file.readlines()
    print(names)