#Importing the module
import sys

# The first function to exucute
def initial_phonebook():
    rows, cols = int(input("Enter initial number of contacts: ")), 5

    #User can enter 0 if wanted to
    phone_book = []
    print(phone_book)

    for i in range(rows):
        print("\n Enter contact %d details in the following order(Only): " %(i+1))
        print("Note: * indicates maditory fields")

    print(".........................................................................................")

    temp = []
    for j in range(cols):
        # Conditions for values of j is only personalized fields
        if j == 0:
            temp.append(str(input("Enter name*: ")))
            # Checking if name is empty or not
            #name and number is maditory
            if temp[j] == '' or temp[j] == ' ':
                sys.exit("Name is maditory please fill the field")

        if j == 1:
            temp.append(int(input("Enter number*: ")))
            #We dont need to check if user entered number or not because int will take care of it
            
        if j == 2:
            temp.append(str(input("Enter e-mail address: ")))
            #E-mail is not maditory
            if temp[j] == '' or temp[j] == ' ':
                temp[j] == None

        if j == 3:
            temp.append(str(input("Enter birth date (dd/mm/yyyy): ")))
            # DOB is not maditory

            if temp[j] == '' or temp[j] == ' ':
                temp[j] == None
        
        if j == 4:
            temp.append(str(input("Enter category(Family/ friends): ")))
            # Category is not manditory
            if temp[j] == '' or temp[j] == ' ':
                temp[j] == None

    phone_book.append(temp)

    #We are appending temp into phone_book

    print()