#Ask the user for a number.
#Convert to int.
#Then reassign the variable to None.
#Print both states and explain (in comments) why a variable can change type.

import sys

def main():

    number = input("Enter a number: ")#input from the user

    try:

        number = int(number) #convert the user input into an integer

        print(number) #an integer is printed

    except ValueError:

        print("input is not a number") #if the user does not enter a number, this statement is printed

        return 1 #program stops running if user does not enter a number

    number = None #assign new value None to the number variable

    print(f"New assigned value: {number}")

    return 0

#a variable can change type because variables do not have fixed data types and only values have types.

if __name__ == '__main__':

    sys.exit(main())

