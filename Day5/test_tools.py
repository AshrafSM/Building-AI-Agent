from tools import get_current_time, roll_dice, generate_password, read_text_file

print("The current date and time is:\t\t", get_current_time())

print("The random dice roll number is:\t\t", roll_dice())

print("The random secret password is:\t\t", generate_password())

text=read_text_file("data/notess.txt")

print(text)