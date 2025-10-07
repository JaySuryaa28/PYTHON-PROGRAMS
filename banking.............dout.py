import random
def create_acc():
    acc_holder_name=input("enter the name:")
    amount=int(input("enter your amount:"))
    ac=["0","1","2","3","4","5","6","7","8","9"]
    acc_no=[]
    for i in range (0,11):
        char=random.choice(ac)
        acc_no+=char
    return  acc_holder_name, "".join(acc_no),amount
    
    

def bank_account(amount):
    d=0
    balance=amount

    
    while True:
        
        print("============================================================")
        ch=input("""enter thechoice
                         a=check balance
                         b=deposit
                         c=withdraw
                         d=exit
                     :""")
        if ch=="a":
            
            balance=(d )or amount
            print("balance is",balance)
            
        else:
            if ch=="b":
                c=int(input("enter amount to deposit"))
                
                balance+=c
                d=balance
                
                print ("your deposit is sucessfull...","balance is",balance)
            else:
                if ch=="c":
                    c=int(input("enter amount to withdrraw"))
                
                    if c>0 and c<=balance:
                        balance=balance-c
                        d=balance
                        
                        print("current balance is:",balance , "your withdrawal is succesfull ....",c)
                    else:
                        
                        print( "insufficient account balance")
                        print (balance)
    
                else:
                    if ch=="d":
                    
                        print("thank you for your transaction,visit again")
                        break
                    else :
                        print ("incorrect choice")

print("*************************welcome to banking *******************************")
a=input("do you have a bank account ")
if a=="yes" or a=="YES":
    acc_holder_name=input("enter the name")
    acc_no=int(input("enter your account number"))
    amount=int(input("enter the amount"))
    
else:
    print("please open a account in our bank")
    acc_holder_name,acc_no,amount=create_acc()
    

print(acc_holder_name)
print(acc_no)
print(amount)
print(bank_account(amount))
    
    
    






            
            
            
                
            
