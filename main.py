class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self) -> str:
        return f"{self.name}, {self.age} years old"

    def talk(self) -> None:
        print(f"Hello! My name is {self.name} and I'm {self.age} years old.")
    
    def wave(self):
        print(f"{self.name} is waving!")


def main():
    name: str = input("Name: ")
    age: int = input("Age: ")
    person1 = Person(name, age)
    person1.talk()
    person1.wave()


if __name__ == "__main__":
    main()
