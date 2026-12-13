import sys


class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old"

def main():
    name: str = input("Name: ")
    age: int = input("Age: ")
    person1 = Person(name, age)
    print(person1)



def print_hello():
    print("hello, world!")



if __name__ == "__main__":
    main()
