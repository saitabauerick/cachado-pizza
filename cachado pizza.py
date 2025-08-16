import time,os
pizza = []

try:
    f=open("pizza.type", "r")
    pizza=eval(f.read())
    f.close()
except:
    print("ERROR:no existing pizza list, using blank list")

def addpizza():
    time.sleep(1)
    os.system("clear")
    name=input("name: ")
    toppings=input("toppings: ")
    size=input("size(s/m/l): ").lower()
    while True:
        try:
            qty=int(input("quantity: "))
            break
        except:
            print("try again and use a whole number this time for the quantity")
    cost=0
    if size=="s":
        cost==5.99
    elif size=="m":
        cost==9.99
    else:
        cost==14.99
    total=cost*qty
    cost=round(cost,2)
    row=[name,toppings,size,qty,total]
    pizza.append(row)


while True:
    time.sleep(1)
    os.system("clear")
    print("cachado pizza")
    print()
    menu=input("1: add pizza\n2: view pizzas\n>")
    if menu=="1":
        addpizza()
    else:
        viewpizza()
    f=open("pizza.type","w")
    f.write(str(pizza))
    f.close()