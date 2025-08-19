class Parrot:
    species="Bird"
    def __init__(self,name,age):
        self.name=name
        self.age=age
blu=Parrot("Blue",10)
woo=Parrot("Wooo",20)
print("Blu is a {}".format(blu.species))
print("woo is also a {}".format(woo.species))
print("{}is{}years old".format(blu.name,blu.age))
print("{} is{}years old".format(woo.name,woo.age))
       