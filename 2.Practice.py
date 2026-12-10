# /*===============================*\
#   Topic: Daily Expense Tracker
# \*===============================*/

#Concept:input(),float(),list,for loop,append(),sum(),if / else


print("="*10,"Daily Expense Tracker","="*10)


#1.ទទួល Initial Balance ពី User។
initialBalance = float(input("Enter your balance: "))
# បដិសេធការបញ្ចូលចំណាយអវិជ្ជមាន ឬស្មើសូន្យ។
if initialBalance <= 0:
    print(f"Invalid Balance: ${initialBalance}")
    exit()


#2.សួរចំនួន Expense ដែលចង់បញ្ចូល។
expense = int(input("How many expenses?: "))
# បដិសេធការបញ្ចូលចំណាយអវិជ្ជមាន ឬស្មើសូន្យ។
if expense <= 0:
    print(f"Invalid Expense: {expense}")
    exit()


#3.ប្រើ list ដើម្បីរក្សាទុកចំណាយទាំងអស់។
listExpenses = []


#4.ប្រើ for loop ដើម្បីទទួលចំណាយនីមួយៗ។
for i in range(0,expense): #(range(0, expense) និង range(expense) ដូចគ្នា។)
    amount = float(input(f"Expense {i+1}: "))
    # បដិសេធការបញ្ចូលចំណាយអវិជ្ជមាន ឬស្មើសូន្យ។
    if amount <= 0:
        print(f"Invalid Expense Amount: ${amount}")
        exit()
    listExpenses.append(amount)
print("="*44,"\n")


#5 Total Expense,Remaining Balance
totalExpense = sum(listExpenses)
remainBalance = initialBalance - totalExpense


#6 បើចំណាយលើស Balance បង្ហាញ Insufficient Balance។
if initialBalance < totalExpense:
    print(f"Insufficient Balance: ${totalExpense:.2f}")
    exit()


# Display Result
print("="*14,"EXPENSE REPORT","="*14)
print(f"Initial Balance: ${initialBalance:.2f}")
print("Expense List:")
for i in range(0, expense):
    print(f"{i+1}. ${listExpenses[i]:.2f}")


#7 បង្ហាញចំណាយដែលមានតម្លៃខ្ពស់បំផុតដោយប្រើ max()។
print(f"Max Expense: ${max(listExpenses):.2f}")
print(f"Total Expense: ${totalExpense:.2f}")
print(f"Average Expense: ${(totalExpense / expense):.2f}")
print(f"Remaining Balance: ${remainBalance:.2f}")


#8. Show good budget and bad budget
if initialBalance*0.5 >= totalExpense:
    status = "Good Budget!"
else:
    status = "Bad Budget!"
print(f"Status: {status}")
print("="*44)