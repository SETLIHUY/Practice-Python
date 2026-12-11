# /*=================================*\
#   Topic: Username Validation System
# \*=================================*/

#Concept: 
# input() : ទទួល Username
# len() : រាប់ចំនួន Characters
# isalpha() : ពិនិត្យថាជាអក្សរឬអត់
# isalnum() : ពិនិត្យថាជាអក្សរ ឬលេខ
# for loop : ពិនិត្យ Characters
# if / else : ត្រួតពិនិត្យលក្ខខណ្ឌ
# append() : រក្សាទុក Error ក្នុង List

# password (true): setlihuy12345 or setli_huy12345

status = "Invalid"  # Initialize status as Invalid

# 1.អនុញ្ញាតឱ្យ User ព្យាយាមបញ្ចូល Username ម្ដងទៀត ដោយប្រើ while loop រហូតដល់ត្រឹមត្រូវ។
while (status == "Invalid"):
    print("\n" + "="*10, "Username Validation System", "="*10)

    # 2.ទទួល Username ពី User។
    userName = input("Enter your name: ")


    # 3.Create an empty list for errors
    listError = []


    # 4.ពិនិត្យប្រវែងដោយប្រើ len()។
    countNames = len(userName)
    # រាប់ចំនួន Letters។
    countLetters = sum(1 for char in userName if char.isalpha())
    # រាប់ចំនួន Numbers។ 
    countNumbers = sum(1 for char in userName if char.isdigit())
    # រាប់ចំនួន Underscores (_)។
    countUnderscores = sum(1 for char in userName if char == "_" )
    #5.Check first character
    if countNames == 0:
        listError.append("Enter a username")
    elif not userName[0].isalpha(): # check if first character is not a letter
        listError.append("First character must be a letter")


    #6.Use for loop to check each character
    for char in userName:  
        #7.Check other characters is isalnum() or not
        if not char.isalnum() and char != "_" and char != " ": # check if character is not alphanumeric
            listError.append(f"Invalid character: {char}")
        #Check if character is space
        if char.isspace(): # check if character is space
                listError.append("Username cannot contain spaces")


    #7. Check if errors exist
    if listError:
        status = "Invalid"
        print(f"Status: {status}")
        print("Errors: ")
        for error in listError:
            print(f" - {error}")    
        print("Please try again.")   
    else:
        status = "Valid"    
        break # Exit the while loop if username is valid
    print("="*48 + "\n")
print("="*48 + "\n")


# 8.Display validation result
print("="*14, "VALIDATION RESULT", "="*15)
print(f"Username: {userName}")
print(f"Length: {countNames}")
print(f"Letters: {countLetters}")
print(f"Numbers: {countNumbers}")
print(f"Underscores: {countUnderscores}")
print(f"Status: {status}")
print("Your username is accepted!")
print("="*48)