#Functions

'''a=10
b=20
print("sum is",a+b)
print("diff is",a-b)
print("product is",a*b)
a=100
b=200
print("sum is",a+b)
print("diff is",a-b)
print("product is",a*b)
a=1000
b=2000
print("sum is",a+b)
print("diff is",a-b)
print("product is",a*b)'''

'''def calculate(a,b):
    print("sum is",a+b)
    print("diff is",a-b)
    print("product is",a*b)
    print("square of a and b",a**a,b**b)
    print("remainder division is",a%b)
    print("quotioent division is",a//b)
    print("division is",a/b)
calculate(1,2)
calculate(7,3)
calculate(10,9)'''

'''def add(a,b):
    c=a+b
    print(c)
add(12,23)'''


'''while True:
    def add():
        a=int(input("a value"))
        b=int(input("b value"))
        print(a+b)
    add()'''

'''def fullname():
    fname=input("first name")
    lname=input("last name")
    print((fname+" "+lname).title())
fullname()'''

#diff b/w print & return

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    print(c)
    print(d)
    print(e)
cal(2,4)'''

'''def add(a,b):
    c=a+b
    return c
print(add(2,3))'''

'''def cal(a,b):
    c=a+b
    d=a-b
    e=a*b
    return c,d,e
print(cal(2,4))'''

#keyword and positional argumements

#1.
'''def Details(id,name,mailid):
    id=10
    name="komala"
    mailid="komala@gmail.com"
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")'''

#2.
'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id=20,name="jaswanth",mailid="j@gmail")
Details(id="30",name="sidharth",mailid="s@gmail")'''

#3.
'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(20,"jaswanth","j@gmail")
Details(30,"sidharth","s@gmail")'''

#4.
'''def Details(id,name,mailid):
    print(id,name,mailid)
Details(id="id",name="name",mailid="mailid")
Details("jaswanth",40,"j@gmail")
Details("sidharth",20,"s@gmail")'''




