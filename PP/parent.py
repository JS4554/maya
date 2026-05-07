class mother:
    def parent(self):
        print("This is the mother class")
class father:
    def parent(self):
        print("This is the father class")        
class child(mother,father):
    def child(self):
        print("This is from mother and father")        
obj = child()
obj.child()
