# PLP Week 5 Python Assignment

## Assignment 1: Design Your Own Class

This assignment involves designing a custom Python class to represent a real-world object. In this case, a `Book` class is implemented with attributes such as title, genre, author, pages, and year. The class includes methods for getting descriptions, managing borrowers, ratings, and reviews. Inheritance is demonstrated with `Fiction` and `NonFiction` subclasses, each with their own genre and theme management.

### Features
- **Book class**: Attributes for title, genre, author, pages, year, borrowers, reviews, and ratings.
- **Methods**: Get descriptions, genre, book size, year published, add/remove borrowers, add/get ratings, add/get reviews.
- **Inheritance**: `Fiction` and `NonFiction` classes inherit from `Book` and add theme management.
- **Encapsulation**: Protected attributes for borrowers, reviews, and ratings.
- **Polymorphism**: Overridden methods in subclasses.

### Example Usage
```python
fiction_book = Fiction("Post Office", "Charles Bukowski", 208, 1971)
fiction_book.add_theme('Alienation, struggle, and the absurdity of working-class life')
fiction_book.add_borrower(1, 'John Kimani', 'Nairobi')
fiction_book.add_rating(4)
```

## Activity 2: Polymorphism Challenge

This activity demonstrates polymorphism by creating an `Animal` base class and subclasses (`Cat`, `Snake`, `Bird`) that each implement a `move()` method differently. Each animal's movement is described by its own implementation of `move()`.

### Features
- **Animal class**: Base class with attributes for type, scientific name, and movement.
- **Subclasses**: `Cat`, `Snake`, and `Bird` each override the `move()` method to return their specific movement type.
- **Polymorphism**: The same method name (`move`) behaves differently depending on the subclass.

### Example Usage
```python
domestic_cat = Cat("domestic cat", "Felis catus", "walking")
indian_cobra = Snake("Indian cobra", "Naja naja", "crawling")
sparrow = Bird("sparrow", "Passer domesticus", "flying")

animals = [domestic_cat, indian_cobra, sparrow]
for animal in animals:
	print(f"animal: {animal.type}\nscientific name: {animal.scientific_name}\nMovement: {animal.move()}")
```

---

Run `assignment.py` to see the output for both activities.

