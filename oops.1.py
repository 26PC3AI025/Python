##OOPS
#syntax

'''class classname():
    #attributes
    name="pooja"
    age=28
    city="Rjy"
    def fname(method_name):
        print("statements.....")
a=classname()
a.fname()'''


#class declaration
class Details():
    name="pooja"
    age=28
    city="Rjy"
    def display(self):
        print(self.name,self.age,self.city)
a=Details()
print(dir(a))
a.display()

#object instantiation

class Details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self.name,self.age,self.place)
a=Details()
print(dir(a))
a.data("priya",20,"vja")
a.display()
b=Details()
b.data
