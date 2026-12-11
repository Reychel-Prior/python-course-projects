#TODO: Create a letter using starting_letter.txt 
#for each name in invited_names.txt
#Replace the [name] placeholder with the actual name.
#Save the letters in the folder "ReadyToSend".

STARTING_LETTER = "./Input/Letters/starting_letter.txt"
INVITED_NAMES = "./Input/Names/invited_names.txt"

with open(STARTING_LETTER, "r") as file:
    content = file.read() # String

with open(INVITED_NAMES, "r") as file:
    names = file.readlines() # List of names

for name in names:
    formatted_name = name.strip("\n")
    with open(f"./Output/ReadyToSend/letter_for_{formatted_name}.txt", "w") as file:
        new_letter = content
        new_letter = new_letter.replace("[name]", formatted_name)
        file.write(new_letter)