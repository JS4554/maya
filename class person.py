class person:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def display(self):
        print("name is:",self.name)
        print("age is:",self.age)
p1=person("jithendra",18)
p1.display()
