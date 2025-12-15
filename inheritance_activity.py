class Person:
    def greet(self):
        return "Hello, I am a Student."

class Student(Person):
    def study(self):
        return "I am studying."
    
class Employee:
    def work(self):
        return "I am working."

class Athlete:
    def train(self):
        return "I am training."

class WorkingAthlete(Employee, Athlete):
    def rest(self):
        return "I am resting."

class Animal:
    def eat(self):
        return "Eating..."

class Mammal(Animal):
    def walk(self):
        return "Walking..."

class Dog(Mammal):
    def bark(self):
        return "Barking..."

class Vehicle:
    def move(self):
        return "Moving..."

class Car(Vehicle):
    def drive(self):
        return "Driving a car."

class Bicycle(Vehicle):
    def pedal(self):
        return "Pedaling bicycle."

class Flyer:
    def fly(self):
        return "Flying..."

class Swimmer:
    def swim(self):
        return "Swimming..."

class FlyingFish(Flyer, Swimmer):
    def glide(self):
        return "Gliding above water."

print("Single Inheritance:")
student = Student()
print(student.greet())  
print(student.study())  

print("\nMultiple Inheritance:")
athlete = WorkingAthlete()
print(athlete.work())   
print(athlete.train())  
print(athlete.rest())   

print("\nMultilevel Inheritance:")
dog = Dog()
print(dog.eat())        
print(dog.walk())       
print(dog.bark())      

print("\nHierarchical Inheritance:")
car = Car()
bicycle = Bicycle()
print(car.move())      
print(car.drive())      
print(bicycle.move())   
print(bicycle.pedal())  

print("\nHybrid Inheritance:")
flying_fish = FlyingFish()
print(flying_fish.fly())    
print(flying_fish.swim())   
print(flying_fish.glide())  
