try:
    age = input("Please enter your age: ")
    if int(age) >= 18:
        print("You are old .")
    else:
        print("You are not old enough to vote.")
except ValueError:
    print("Invalid input. Please enter a valid age.")

