def read_int(prompt,min, max):
    number = int(input("enter your number from -10 to 10: "))
    try:
        if not -10 <= number <=10:
            print(f"the number is {number}")
    except Exception as error:
        print(f"opps {error}")
read_int("number", 5,6)