#variable lenght argument
'''def check(*a):
    print(a)
    print(type(a))
check()
b=[2,4,5,6,7,8,9]
check(*b)
c=(6,7,8,9)
check(*c)
d={8,9,2,4}
check(*d)
e={"name":"pooja","city":"vja"}
check(*e)'''


'''def check1(*a):
    d=2#creating a variable
    print(a)
    print(type(a))
    for i in a:
        if type(i) in (int,float):
            d=d+i
            print(d)
check1()
check1(2,3,4,5,6)
check1(4,5,6,7,5.4,3.4,)
check1(3,4,5,6.7,8.9,"pooja",5+9j,True,False)'''

#kwargs() or double star arguments

'''def check(**a):
    print(a)
    print(type(a))
check()
details={"names":["nivedh","yaswanth","jaswanth"],
         "marks":[60,70,80]}
check(**details)'''

'''def check(**a):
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
check()
details={"names":["nivedh","yaswanth","jaswanth"],
         "marks":[60,70,80]}
check(**details)'''

#using both * and **

'''def final(*a,**b):
    d=2
    print(a)
    print(b)
    print(type(a))
    print(type(b))
    for i in a:
        d=d+i
        print(d)
    for i,j in b.items():
        print("key is",i)
        print("value is",j)
final()
data=(2,3,4,5,7.8)
final(*data)
details={"names":["anusha","ambica","pooja"],
         "places":["vij","hyb","vzg"]}
final(**details)
final(*data,**details)'''

#global and local variables.
#the variable is defined inside and outside the function is called global and local variables.
#a variable is defined outside the function and is assesable to entire global face is called a global variables.
#global means outside and local means inside.

#first case of global variables
'''a=5
def check1():
    print("inside value is",a)
check1()
print("outside value is",a)

#second case of global variables
a=4
def check2():
    a=5
    a=a**2
    print("inside value is",a)
check2()
print("outside value is ",a)'''

#third case of global and local variables
'''a=2
b=6
def check3():
    a=10
    print("inside value is",a)
    a=15
    proint("updated value of a is",a+5)
    b=12#local variable
    b=b+a
    print("value of b is",b)
check3()
print("a value is",a)
print("b value is",b)'''

#usage of global keywords
a=4
def final():
    global a
    print("Inside value is ",a)
    a=10
    print("updated value is",a)
    global b
    b=15
    b=b+a
    print("b value is ",b)
final()
print("value of a is",a)
print("value of b is",b)


