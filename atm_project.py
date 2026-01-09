AcName = "Senthilkumar"
AcNo = 1234567890
pin = 2526
bal = 100000



def pin_check():
    max_attempts=3
    for attempt in range(max_attempts):
        p = int(input("Enter your Pin Number: "))
        if p == pin:
            return True
        remaining = max_attempts - attempt - 1
        if remaining > 0:
           print("Invalid Pin Number")
           print(f"you have only {remaining} attempt(s) left")
    print("Too many wrong attempts. Card blocked!")
    return False

def withdraw():
    global bal
    print("100\t\t200")
    print("500\t\t1000")
    print("2000\t\tOthers-->1")
    n = int(input())

    amount = n if n != 1 else int(input("Enter the Amount: "))

    if amount > bal:
        print("Insufficient Balance")
        return
    if pin_check():
        bal -= amount
        print("\t\tYour Transaction is Completed")
        ch = int(input("Display balance? Yes-->1 No-->2: "))
        if ch == 1:
            print("Your Balance is:", bal)
            
def balchk():
    if pin_check():
        print("AcNo:", AcNo)
        print("Balance:", bal)
def ministat():
    if pin_check():
        print("AcName:", AcName)
        print("AcNo:", AcNo)
        print("Balance:", bal)
def others():
    global pin
    print("Pin change-->1\t\tExit-->2")
    n = int(input())
    if n == 1:
        pin = int(input("Enter your New Pin Number: "))
        print("PIN changed successfully")
def menu():
    while True:
        print("\nWithdraw-->1  Mini Statement-->2")
        print("Balance Check-->3  Others-->4")
        print("Exit-->0")
        n = int(input())
        if n == 0:
            print("\t\tThank you!!!")
            break
        elif n == 1:
            withdraw()
        elif n == 2:
            ministat()
        elif n == 3:
            balchk()
        elif n == 4:
            others()

print("              Welcome to INDIAN BANK ATM")
a = int(input("Enter Your Ac.No: "))

if a == AcNo:
    print("Saving--->1\t\tCurrent--->2")
    input()
    menu()
else:
    print("Invalid Ac.No")
