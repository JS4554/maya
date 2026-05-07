class Animal:
    def make_sound(self):
        print("Animals do the sounds")
class mammal (Animal):
    def do_sound(self):
        print("do the bark sound")
class bird (Animal):
    def display(self):
        print("This is the bird")
class bat(mammal,bird):
    pass 
bac = bat()
bac.make_sound()
