class laptop:
    def __init__(self, name, cost):
        self.name = name
        self.cost = cost  
    def display(self):
        print("Name is :", self.name)
        print("Cost:", self.cost)
s = laptop("lenovo", 80000)
s.display()
