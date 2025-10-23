class Animal:
    def __init__(self,name):
     self.name= name

    def speak(self):
        return "Generic animal sound"
class Dog(Animal):
    def __init__(self,name,breed):
     super().__init__(name)
     self.breed=breed

    def speak(self):
            return "BOW"
    def fetch(self):
            return f"{self.name}is fetching"
#creat an instance of the child
my_dog = Dog("preethi","lub")

#acess attribuit and methodfrom both parent and child
print(f"Name:{my_dog.name}")
print(f"Breed:{my_dog.breed}")
print(my_dog.speak())
print(my_dog.fetch())
        
        
