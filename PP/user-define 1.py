class namedisplay:
    college = "Aditya"
    def display(self):
        print("Name is", self.college)
n1 = namedisplay()
n1.display()        
namedisplay.college = "Aditya University"
n1.display()
