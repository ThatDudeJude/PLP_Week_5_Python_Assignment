# Assignment 1: Design Your Own Class! 🏗️
# Create a class representing anything you like (a Smartphone, Book, or even a Superhero!).
# Add attributes and methods to bring the class to life!
# Use constructors to initialize each object with unique values.
# Add an inheritance layer to explore polymorphism or encapsulation.

# A book object that takes title, genre, author, pages and year when initializing
class Book:
    def __init__(self, title, genre, author, pages, year): # title, genre, author, pages and year passed to constructor/dunder when initializing
        self.title = title    
        self.genre = genre    
        self.author = author  
        self.pages = pages    
        self.year = year     
        self._borrowers = []   # protected list of borrowers
        self._reviews = None  # protected list of reviews
        self._ratings = []  # protected list of ratings
        
    def get_description(self):        
        return f"The book {self.title} is a {self.genre} book authored by {self.author}"
    
    def get_genre(self):
        return f"This book is of the {self.genre} genre"
    
    def get_book_size(self):
        return f"{self.pages} pages"
    
    def add_rating(self, rating):
        self._ratings.append(rating)
        return f"New average rating is: {sum(self._ratings)/len(self._ratings)}"
    
    def get_year_published(self):
        return f"Book was published in the year {self.year}"
    
    def get_ratings(self):
        return self._ratings
    
    def add_borrower(self, borrower_id, name, address):        
        self._borrowers.append({"id": borrower_id, "name": name, "address": address})    
        return f"Book {self.title} borrowed by {name}"
    
    def remove_borrower(self, borrower_id, name, address):
        self._borrowers.remove({"id": borrower_id, "name": name, "address": address})
        return f"Book {self.title} returned by {name}"
    
    def get_reviews(self):
        return self._reviews 
    
    def get_review(self, reader_id):
        return self._reviews[reader_id]
    
    def add_review(self, reader_id, review):
        self._reviews[reader_id] = review
        

class Fiction(Book):
    def __init__(self, title, author, pages, year):
        super().__init__(title, "fiction", author, pages, year)
        self.theme = None
        
    def get_genre(self):        
        if self.theme:
            return f"{self.title} is of the {self.genre} genre with the theme: {self.theme}"
        else:
            return f"{self.title} is of the {self.genre} genre"
    
    def add_theme(self, theme):
        self.theme = theme
        return f"Added theme to {self.title}"
        
class NonFiction(Book):        
    def __init__(self, title, author, pages, year):
        super().__init__(title, "non-fiction", author, pages, year)
        self.theme = None
        
    def get_genre(self):
        if self.theme:
            return f"{self.title} of the {self.genre} genre with the theme: {self.theme}"
        else:
            return f"{self.title} is of the {self.genre} genre"
    
    def add_theme(self, theme):
        self.theme = theme    
        return f"Added theme to {self.title}"


# Add fiction book
print("First book", end="\n\n")
fiction_book = Fiction("Post Office", "Charles Bukowski", 208, 1971)
print(f"Get book genre: {fiction_book.get_genre()}")
print(f"Adding theme: {fiction_book.add_theme('Alienation, struggle, and the absurdity of working-class life')}")
print(f"Book description: {fiction_book.get_description()}")
print(f"Book size: {fiction_book.get_book_size()}")
print(f"Year published: {fiction_book.get_year_published()}")
print(f"Add book borrower: {fiction_book.add_borrower(1, 'John Kimani', 'Nairobi')}")
print(f"Add book borrower: {fiction_book.add_borrower(2, 'Jane Tande', 'Mombasa')}")
print(f"Remove book borrower: {fiction_book.remove_borrower(1, 'John Kimani', 'Nairobi')}")
print(f"Add book rating: {fiction_book.add_rating(4)}")
print(f"Add book rating: {fiction_book.add_rating(5)}")
print(f"Add book rating: {fiction_book.add_rating(3)}")
print(f"Get book ratings: {fiction_book.get_ratings()}", end="\n\n")

# Add non-fiction book
print("Second book", end="\n\n")
non_fiction_book = NonFiction("Cosmos", "Ann Druyan", 384, 1980)
print(f"Get book genre: {non_fiction_book.get_genre()}")
print(f"""Adding theme: {fiction_book.add_theme("The wonder of the universe, scientific discovery, and humanity's place in the cosmos")}""")
print(f"Book description: {non_fiction_book.get_description()}")
print(f"Book size: {non_fiction_book.get_book_size()}")
print(f"Year published: {non_fiction_book.get_year_published()}")
print(f"Add book borrower: {non_fiction_book.add_borrower(3, 'Alice Wanjiku', 'Nakuru')}")
print(f"Add book borrower: {non_fiction_book.add_borrower(4, 'Bob Otieno', 'Kisumu')}")
print(f"Remove book borrower: {non_fiction_book.remove_borrower(3, 'Alice Wanjiku', 'Nakuru')}")
print(f"Add book rating: {non_fiction_book.add_rating(5)}")
print(f"Add book rating: {non_fiction_book.add_rating(4)}")
print(f"Add book rating: {non_fiction_book.add_rating(4)}")
print(f"Get book ratings: {non_fiction_book.get_ratings()}")    



# Activity 2: Polymorphism Challenge! 🎭

# Create a program that includes animals or vehicles with the same action (like move()). However, make each 
# class define move() differently (for example, Car.move() prints "Driving" 🚗, while Plane.move() prints 
# "Flying" ✈️).

class Animal:
    def __init__(self, animal, scientific_name, movement):        
        self.scientific_name = scientific_name  
        self.movement = movement      
        self.type = animal
    
class Cat(Animal):
    def __init__(self, animal, scientific_name, movement):
        super().__init__(animal, scientific_name, movement)        
        
    def move(self):
        return self.movement
    
class Snake(Animal):
    def __init__(self, animal, scientific_name, movement):
        super().__init__(animal, scientific_name, movement)        
        
    def move(self):
        return self.movement
    
class Bird(Animal):
    def __init__(self, animal, scientific_name, movement):
        super().__init__(animal, scientific_name, movement)
        
    def move(self):
        return self.movement
    
domestic_cat = Cat("domestic cat", "Felis catus", "walking")        
indian_cobra = Snake("Indian cobra", "Naja naja", "crawling")
sparrow = Bird("sparrow", "Passer domesticus", "flying")

animals = [domestic_cat, indian_cobra, sparrow]


for animal in animals:
    print(f"animal: {animal.type}\nscientific name:{domestic_cat.scientific_name}\nMovement: {animal.move()}", end="\n\n")
        