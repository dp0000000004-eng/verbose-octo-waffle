class Wizerd:
    def __init__(self, name, house):
        if not name:
            raise ValueError("Missing Name")
        elif house not in ["Newyork"]:
            raise ValueError("Invalid house")
        self.name = name
        self.house = house


class Tony(Wizerd):
    def __init__(self, name, house, age):
        super().__init__(name, house)
        self.age = age
    
    def __str__(self):
        return f"{self.name} is from {self.house}, and {self.age} years."

class Burus(Wizerd):
    def __init__(self, name, power, house):
        super().__init__(name, house)
        self.power = power
    
    def __str__(self):
        return f"{self.name} is from {self.house}, and have {self.power}."

class Captain(Wizerd):
    def __init__(self, name, house, age):
        super().__init__(name, house)
        self.age = age
    
    def __str__(self):
        return f"{self.name} is from {self.house}, and {self.age} years."

class Thor(Wizerd):
    def __init__(self, name, house, power):
        super().__init__(name, house)
        self.power = power

    def __str__(self):
        return f"{self.name} is from {self.house}, and have {self.power}"


def main():
    tony = Tony("Strck", "Newyork", 34)
    burus = Burus("Hulk", "Powerfull", "Newyork")
    captain = Captain("C.america", "Newyork", 36)
    thor = Thor("Thor", "Newyork", "thunderstrom")
    while True:
        print("\nYour Favorite Superhero")
        print("1. Tony")
        print("2. Burus")
        print("3. Captain")
        print("4. Thor")
        print("5. Exit")
        chose = input("Chose: ")
        if chose == "1":
            print(tony)
        elif chose == "2":
            print(burus)
        elif chose == "3":
            print(captain)
        elif chose == "4":
            print(thor)
        elif chose == "5":
            print("Thanks. Goodbye")
            break


if __name__ == "__main__":
    main()
