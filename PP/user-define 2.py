class person:
    def __init__(self, name):
        self.name = name
        print("constructor called", self.name)
    def __del__(self):
        print("Destructor called", self.name)
p1 = person("Science")
del p1
