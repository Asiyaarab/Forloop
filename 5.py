# CREATE SIMPLE CAL USING ELIF

num1 = float(input("Enter the first num :"))
num2 = float(input("Enter the second num :"))

op = input("Enter the operation :")

if op == "+":
    print("Addition is :",num1 + num2)

elif op == "-":
    print("Sub is :", num1 - num2)

elif op == "/":
    print("division is :", num1 / num2)

elif op == "*":
    if num2 != 0:
        print("Multi is :", num1 * num2)

else:
    print("invalid operation")


#Bank Account
#initial bal : 10000
#choice
# a. Deposit
# b.Withdraw
# c.check Balance

#deposit = 1000
#Balance=balance + 1000
#print(balance)

#main balance = 11000

#Withdraw = 5000
#balance = balance-5000
#print(balance)
#main balance = 6000

balance = 10000
print("Bank Balance")
print("a. Deposit")
print("b.Withdraw")
print("c.check Balance")

choice = input("Enter your choice: ")

if choice == "a":
    deposit = int(input("Enter amount to deposit: "))
    balance = balance + deposit
    print("Amount deposited: ")
    print("Main balance: ",balance)

elif choice == "b":
    withdraw = int(input("Enter amount to withdraw: "))
    if  balance = balance - withdraw
        print("Amount deposited: ")
        print("Main balance: ", balance)

else:
    print("The balance is : ",balance)