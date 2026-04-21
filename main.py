class Students:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def introduce(self):
        print(f"mening ismim {self.name}, yoshim {self.age} da")


k1 = Students("Sayfiddin", 16)
k1.introduce()

class Car:
    def __init__(self, model, color):
        self.model = model
        self.color = color

    def info(self):
        print(f"Model: {self.model}")
        print(f"Color: {self.color}")

k2 = Car("Ford", "red")
k2.info()

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

    def about(self):
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")

k3 = Book("Python", "Nomalum")
k3.about()

class User:
    def __init__(self, username, email):
        self.username = username
        self.email = email

    def display(self):
        print(f"User: {self.username}")
        print(f"Email: {self.email}")


k4 = User("karsh", "admin@gmail.com")
k4.display()


class City:
    def __init__(self, name, population):
        self.name = name
        self.population = population

    def show_population(self):
        print(f"{self.name} aholisi {self.population} mln")

k5 = City("Toshkent", 3)
k5.show_population()
