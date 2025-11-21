first_name = input("Hey, what's your first name ? ")
last_name = input("And your last name ? ")
if first_name and last_name:
    first_name = first_name[0].upper() + first_name[1:].lower()
    last_name = last_name[0].upper() + last_name[1:].lower()
print("Well, pleased to meet you,", first_name, last_name,"!!!\n")

