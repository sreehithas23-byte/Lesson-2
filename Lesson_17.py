def print_square_values(beginning, end):
    square_values = [number ** 2 for number in range(beginning, end + 1)]
    odd_squares = [square for square in square_values if square % 2 != 0]
    even_squares = [square for square in square_values if square % 2 == 0]

    print("Odd square values:", odd_squares)
    print("Even square values:", even_squares)


try:
    beginning = int(input("Enter the beginning number: "))
    end = int(input("Enter the ending number: "))
except ValueError:
    print("Invalid input. Please enter whole numbers.")
else:
    print_square_values(beginning, end)