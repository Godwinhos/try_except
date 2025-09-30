user_input = input("enter numbers separated by commas: ")
number = user_input.split(",")
total = 0
try:
    for num in number:
        total +=int(num)
    print(f"sum of all number: {total}")
except Exception as error :
    print(f"enter an int object {error}")