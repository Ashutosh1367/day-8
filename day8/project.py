def baseprice():
    print("pizza category(1.normal,2.delux)")
    pc=int(input("enter the choices(1 or 2)"))
    print("pizza type(1.veg,2.non-veg)")
    pt=int(input("enter the choices(1 or 2)"))
    return 400
def cheese():
    print("do you want cheese(1.yes,2.no)")
    ch=int(input("enter the choices(1 or 2)"))
    return 100 if ch==1 else 0

def toppings():
    print("do you want toppings(1.yes,2.no)")
    t=int(input("enter the choices(1 or 2)"))
    return 100 if t==1 else 0

def waterbottle():
    print("do you want water bottle(1.yes,2.no)")
    w=int(input("enter the choices(1 or 2)"))
    if w==1:
        qty=int(input("enter the quantity"))
        return 20*qty
    else:
        return 0
    
def ketchup():
    print("do you want ketchup(1.yes,2.no)")
    k=int(input("enter the choices(1 or 2)"))
    if k==1:
        qty=int(input("enter the packets"))
        return 5*qty 
    else:
        return 0

def softdrink():
    print("do you want soft drink(1.yes,2.no)")
    s=int(input("enter the choices(1 or 2)"))
    if s==1:
        qty=int(input("enter the quantity"))
        return 75*qty
    else:
        return 0    

def takeaway():
    print("do you want takeaway(1.yes,2.no)")
    t=int(input("enter the choices(1 or 2)"))
    return 20 if t==1 else 0

def calculatingbill():
    bp=baseprice()
    ch=cheese()
    t=toppings()
    w=waterbottle()
    k=ketchup()
    s=softdrink()
    t=takeaway()
    total=bp+ch+t+w+k+s+t
    
    gst=total*0.18
    net=total+gst

    print("/n")
    print("base price",bp)
    print("cheese",ch)  
    print("toppings",t)
    print("water bottle",w)
    print("ketchup",k)
    print("soft drink",s)
    print("takeaway",t)
    print("total",total)
    print("gst",gst)
    print("net amount",net)

calculatingbill()


    