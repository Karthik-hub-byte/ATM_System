balance =10000

def check_balance():
    print("current balance", balance)
def deposit(amount):
    global balance
    if amount!=0:
        balance+=amount
    print("Amount deposit successfully ")
def withdraw(amount):
    global balance
    if amount<=balance:
        balance -=amount
        print("collect your cash")
    else:
        print("insufficent balance")
while True:
    print("\n==== ATM MENU===")

    print("1. check balance")
    print("2. deposit amount")
    print("3. withdraw amount")
    print("4. exit")

    choice =input("enter the choice")
    if choice=="1":
        check_balance()
    elif choice=="2":
        amount=float(input("enter the deposit amount:"))
        deposit(amount)
    elif choice=="3":
        amount=float(input("enter the withdraw amount:"))
        withdraw(amount)
    elif choice=="4":
        print("thank you for using ATM")
        break
    else:
       print("invalid choice")
    