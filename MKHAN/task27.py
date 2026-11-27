temp=int(input("Enter a temp in celsius"))
if temp<=0:
    print("Freezing")
elif temp<=20:
    print("cold")
elif temp<=30:
    print("warm")
elif temp<=40:
    print("hot")