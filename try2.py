fruits = ["apple", "banana","cherry","date"]
print(f"available fruits")

position = int(input("enter position number of your fruit"))
try:
    print(f"you got {fruits[position]}")
except IndexError as error:
    print(f"unexpected error {error}")
    