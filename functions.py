
#functions
'''a=10
b=20
print("sum of",a+b)
print("diff od",a-b)
print("pro of",a*b)

a=100
b=200
print("sum of",a+b)
print("diff od",a-b)
print("pro of",a*b)

a=1000
b=2000
print("sum of",a+b)
print("diff od",a-b)
print("pro of",a*b)'''

# functions
'''def calculation (a,b):
    print("sum is",a+b)
    print("diff is",a-b)
    print("pro is",a*b)
calculation(10,20)
calculation(100,200)
calculation(1000,2000)'''


#pow,modulus,int division
'''def calculation (a,b):
    print("mod is",a%b)
    print("power is",a**b)
    print("int division is",a//b)
calculation(12,18)
calculation(2,4)'''


'''def add(a,b):
    print("sum is",a+b)
add(4,5)'''



'''def add():
    a=input("enter a value")
    b=input("enter b value")
    print(a+b)
add()'''



'''def fullname():
    fname=input("enter fname")
    lname=input("enter lname")
    print((fname+" "+lname).title())
fullname()'''


#print v/s return
'''def cal(a,b):
    c=a+b
    d=a-b
    e=a//b
    print(c)
    print(d)
    print(e)
cal(4,5)'''



'''def cal(a,b):
    c=a+b
    d=a-b
    e=a//b
    return(a)
    return(b)
    return(c)
print(cal(3,5))'''




'''def cal(a,b):
    c=a+b
    d=a-b
    e=a//b
    #return(a)
    return(b)
    return(c)
print(cal(3,5))'''



'''def cal(a,b):
    c=a+b
    d=a-b
    e=a//b
    #return(a)
    #return(b)
    return(c)
print(cal(3,5))'''



'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(cal(3,5))'''


#task to print an option
'''while True:
    def option():
        a=int(input("enter a value"))
        b=int(input("enter b value"))
        option=int(input(choose an option
                                  1.sum
                                  2.sub
                                  3.mul))
        if option==1:
            print(a+b)
        elif option==2:
            print(a-b)
        elif option==3:
            print(a*b)
        else:
            print("invalid variable")
    option()'''

      
# method 2 by using multiple def
'''def add():
    print(a+b)
def sub():
    print(a-b)
def mul():
    print(a*b)
while True:
    a=int(input("enter a value"))
    b=int(input("enter b value"))
    option=int(input("chooese an option 1.sum 2,sub 3.mul"))
    if option==1:
        add()
    elif option==2:
        sub()
    elif option==3:
        mul()'''


#task split bill
'''def split():
    a=int(input("enter no of friends"))
    b=int(input("enter amount"))
    c=b//a
    print(c)
split()'''


#method 2 by using .format
'''def split():
    a=int(input("enter no of friends"))
    b=int(input("enter amount"))
    print("the split amount is {}".format(b//a))
split()'''


#method 3 using fstring
'''def split():
    a=int(input("enter no of friends"))
    b=int(input("enter amount"))
    print(f"the split amount is {b//a}")
split()'''



#keyword and positional arguments
'''def details(id,name,mailid):
    id=30
    name="smily"
    mailid="smily@123"
    print(id,name,mailid)
details()'''


'''def details(id,name,mailid):
    id=30
    name="smily"
    mailid="smily@123"
    print(id,name,mailid)
details(id,name,mailid)'''


'''def details(id,name,mailid):
    id=30
    name="smily"
    mailid="smily@123"
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")'''


'''def details(id,name,mailid):
    print(id,name,mailid)
details(id=20,name="smily",mailid="s@gmail.com")'''


'''def details(id,name,mailid):
    print(id,name,mailid)
details(id="id",name="name",mailid="mailid")
details(id=20,name="smily",mailid="s@gmail.com")'''


'''def details(id,name,mailid):
    print(id,name,mailid)
details(id=20,name="smily",mailid="s@gmail.com")
details(id=30,name="indhu",mailid="i@gmail.com")
details(id=40,name="joshika",mailid="j@gmail.com")
details(50,"rajani","r@mail.com")
details("priya",70,"p@mail.com")
details(name="venni",id=90,mailid="v@gmail.com")'''


#default arguments
'''def grocery(item,price):
    print("item is %s" %item)
    print("price is %f" %price)
grocery("sugar",100)'''


'''def grocery(item="rice",price=15000):
    print("item is %s" %item)
    print("price is %.2f" %price)
grocery()'''


'''def grocery(item,price=500):
    print("item is %s" %item)
    print("price is %f" %price)
grocery("ghee")'''



'''def grocery(item="dhal",price):
    print("item is %s" %item)      #non def arg follows def arg
    print("price is %f" %price)
grocery(200)'''


#tasks[cake name,price,qty]
'''def cake(name,price,qnty):
    print("name is %s" %name)
    print("price is %f" %price)
    print("qunty is %f" %qnty)
cake("vennila",500,1.5)'''


'''def cake(name="strawberry",price=700,qnty=2):
    print("name is %s" %name)
    print("price is %f" %price)
    print("qunty is %f" %qnty)
cake()'''


'''def cake(name="chocolate",price,qnty):
    print("name is %s" %name)               #error
    print("price is %f" %price)
    print("qunty is %f" %qnty)
cake(500,1.5)'''


'''def cake(name,price,qnty=2):
    print("name is %s" %name)
    print("price is %f" %price)
    print("qunty is %f" %qnty)
cake("vennila",500)'''



#* argument   * is used to unpack the eliments
'''a=[1,2,3,4,5,6]
print(a)
print(*a)
print(type(a))'''



'''a=[1,2,3,4,5,6]
print(a)
print(*a)               #error
print(type(*a))'''


'''a=(1,2,3,4,5,6)
print(a)
print(*a)
print(type(a))'''


'''a={1,2,3,4,5,6}
print(a)
print(*a)
print(type(a))'''


'''a={"year":2026,"date":5}
print(a)
print(*a)        #defaultly takes keys
print(type(a))'''


'''a,b,c=1,2,3
print(a)
print(b)
print(c)'''


'''a,b,c=1,2,3,4,5,6,7,8,9
print(a)
print(b)                     #error
print(c)'''


'''a,b,*c=1,2,3,4,5,6,7,8,9
print(a)
print(b)
print(*c)'''


'''a,*b,c=1,2,3,4,5,6,7,8,9
print(a)
print(*b)
print(c)'''


'''*a,b,c=1,2,3,4,5,6,7,8,9
print(*a)
print(b)
print(c)'''


'''*a,b,*c=1,2,3,4,5,6,7,8,9
print(*a)
print(b)
print(*c)'''              #error



'''a,b,c="codegnan"
print(a)                #error
print(b)
print(c)'''                 


'''a,b,c="cod"
print(a)
print(b)
print(c)'''


'''*a,b,c="codegnana"
print(*a)
print(b)
print(c)'''


#variable length arguments
'''def check(*a):
    print(a)
    print(type(a))
check()
check(1,2,3,4,5,6)
b=[5,6,7,8,9,3]
check(*b)
c={1,2,3,4,5,6,7}
check(*c)
d={"name":"smily","city":"vjy"}
check(*d)'''



'''def check(*a):
    b=2        #creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            b=b+i
            print(b)
check()
check(1,2,3,4,5,6)
check(1,2,3,4,5.2,2.8)
check(2,3,4,5,6,1,"pooja")'''


# ** arguments or kwargs
'''def details(**a):
    print(a)
    print(type(a))
details()
b={"ids":[10,20,30],"names":["indhi","smily","joshika"],"status":["a","p","a"]}
details(**b)'''



'''def details(**a):
    print(a)
    print(type(a))
    for i in a:
        print(i)
    for i in a.keys():
        print(i)
    for i in a:
        print(a[i])
    for i in a.values():
        print(i)
    for i in a:
        print(i,a[i])
    for i in a.items():
        print(i)
details()
d={"names":["smily","indhu","joshika"],"ids":[20,30,40],"city":["kdp","vjy","gvm"]}
details(**d)'''



#both * and ** usage
'''def final(*a,**b):
    d=1    #creating a variable
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        if type(a) in (int,float):
            d=d+i
            print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,6,7,"smily",3+8j,True)
final(*data)

details={"names":["smily","indhu","joshika"],"ids":[20,30,40],"city":["kdp","vjy","gvm"]}
final(**details)
final(*data,**details)'''



'''def final(**a,*b)'''            #error



#global & local variables
#first case of global variable
'''a=2
def check1():
    print("inside is",a)
check1()
print("outside is",a)'''



# second case of global variable
'''a=2
def check2():
    a=5
    a=a**2
    print("inside value is",a)
check2()
print("out side value is",a)'''



#third case of both global and local variables
'''a=4
def check3():
    a=5
    print("inside value is:",a)
    a=10
    print("inside value is:",a+5)
    b=12#local variable
    b=b+a
    print("value of b is:",b)
check3()
print("a value is",a)
print("b value is",b)'''





'''a=4
b=5
def check3():
    a=5
    print("inside value is:",a)
    a=10
    print("inside value is:",a+5)
    b=12#local variable
    b=b+a
    print("value of b is:",b)
check3()
print("a value is",a)'''


#usage of global keyword
'''a=5
def final():
    global a
    print("value of a",a)
    a=10
    print("updated value",a)
    b=15
    b=b+a
    print("b value",b)
final()
print("a value is",a)
print("b value is",b)
print("b value is",b)'''


'''a=5
def final():
    global a                          #or globql a,b
    print("value of a",a)
    a=10
    print("updated value",a)
    global b
    b=15                    
    b=b+a
    print("b value",b)
final()
print("a value is",a)
print("b value is",b)'''


'''a=5
def value():
    print(a)
value()
print(a)
print("b value is",b)'''


#generator
#a=(expr for variable in collections or range)
'''a=[i for i in range(21)]
print(a)
print(type(a))'''


'''a=(i for i in range(20))
print(*a)                        #we must use * for generator
print(type(a))'''

'''a=( i for i in range(21))
print(list(a))
print(type(a))'''


'''a=(i for i in range(21))
print(set(a))
print(type(a))'''


'''a=(i for i in range(21))
print(tuple(a))
print(type(a))'''

#generator by using yield
'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        return a
        a=a+1
        return a
print(check(a,b))'''



'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        yield a
print(*check(a,b))'''



'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        #yield a
        a=a+1
        yield a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        yield a
        a=a+1
        #yield a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        a=a+1                           #error
        return a
print(*check(a,b))'''


'''a,b=[int(x) for x in input("enter values").split(",")]
def check(a,b):
    while a<b:
        a=a+1
        return a
print(check(a,b))'''


#return/yield
'''def mygen():
    return "python"
    return "java"
    return "dsa"
print(mygen())'''


'''def mygen():
    #return "python"
    return "java"
    return "dsa"
print(mygen())'''


'''def mygen():
    return "python","java","dsa"
print(mygen())'''


'''def mygen():
    return "pytthon","java","dsa"
print(*mygen())'''


'''def mygen():
    yield "python"
    yield "java"
    yield "dsa"
print(mygen())'''


'''def mygen():
    yield "python"
    yield "java"
    yield "dsa"
print(*mygen())'''



#next()
'''d=mygen()
print(next(d))
print(next(d))
print(next(d))


def mygen():
    yield "python"
    yield "java"
    yield "dsa"            #only one will print so we use above
print(next(mygen()))
print(next(mygen()))'''



