class Person:
    def __init__(self, name: str, age: int):
        self.name = name
        self.age = age

    def __str__(self):
        return f"{self.name}, {self.age} years old"

    def wave(self):
        print(f"{self.name} is waving!")


def main():
    name: str = input("Name: ")
    age: int = input("Age: ")
    person1 = Person(name, age)
    person1.wave()


if __name__ == "__main__":
    main()
