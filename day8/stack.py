stack=[]
while True:
    print("/n 1.push 2.pop 3.display 4.exit")
    c=int(input("enter the choice"))
    if c==1:
        v=int(input("enter the value"))
        stack.append()
        print("pushed",v)
    elif c==2:
        if not stack:
            print("stack is empty")
        else:
            print("popped",stack.pop())
    elif c==3:
        if not stack:
            print("stack is empty")
        else:
            print("top")
    elif c==4:
        print("stack",stack)
    else:
        print("invalid choice")            

