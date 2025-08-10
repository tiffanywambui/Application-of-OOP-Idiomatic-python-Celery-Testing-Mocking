# Base class
class Animal:
    def __init__(self, name, sound):
        self.name = name            
        self.sound = sound

    def speak(self):               
        print(f"{self.name} says {self.sound}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Bosco")  
        self.breed = breed              

    def info(self):
        print(f"{self.name} is a {self.breed}")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Coco")

def main():
    dog = Dog("Buddy", "Golden Retriever")
    cat = Cat("Pinky")

    animals = [dog, cat]

    for animal in animals:
        animal.speak()

    dog.info()

if __name__ == "__main__":
    main()

    class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        print(f"{self.name} says {self.sound}")

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Bosco")
        self.breed = breed

    def info(self):
        print(f"{self.name} is a {self.breed}")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Coco")

def main():
    animals = [Dog("Buddy", "Golden Retriever"), Cat("Pinky")]

    # Idiomatic use 
    [animal.speak() for animal in animals]

    for animal in animals:
        if isinstance(animal, Dog):
            animal.info()

if __name__ == "__main__":
    main()

import unittest

class TestAnimalClasses(unittest.TestCase):
    def test_dog_speak(self):
        dog = Dog("Hunter", "Snowie")
        self.assertEqual(dog.sound, "Bosco")
        self.assertEqual(dog.name, "Hunter")
        self.assertEqual(dog.breed, "Snowie")

    def test_cat_speak(self):
        cat = Cat("Luna")
        self.assertEqual(cat.sound, "Coco")
        self.assertEqual(cat.name, "Luna")

if __name__ == "__main__":
    unittest.main()

from celery import Celery

app = Celery("animal_tasks", broker="redis://localhost:6379/0")

@app.task
def speak_task(name, sound):
    print(f"{name} says {sound}")


class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        speak_task.delay(self.name, self.sound)  # Async task call


class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Bosco")
        self.breed = breed

    def info(self):
        print(f"{self.name} is a {self.breed}")


class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Coco")


def main():
    animals = [Dog("Buddy", "Golden Retriever"), Cat("Pinky")]
    [animal.speak() for animal in animals]

    for animal in animals:
        if isinstance(animal, Dog):
            animal.info()


if __name__ == "__main__":
    main()

from celery import Celery

app = Celery("animal_tasks", broker="redis://localhost:6379/0")

@app.task
def speak_task(name, sound):
    print(f"{name} says {sound}")


class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        speak_task.delay(self.name, self.sound)

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Bosco")
        self.breed = breed

    def info(self):
        print(f"{self.name} is a {self.breed}")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Coco")


def main():
    animals = [Dog("Buddy", "Golden Retriever"), Cat("Pinky")]
    [animal.speak() for animal in animals]

    for animal in animals:
        if isinstance(animal, Dog):
            animal.info()


def test_dog_attributes():
    dog = Dog("Hunter", "Snowie")
    assert dog.name == "Hunter"
    assert dog.sound == "Bosco"
    assert dog.breed == "Snowie"

def test_cat_attributes():
    cat = Cat("Luna")
    assert cat.name == "Luna"
    assert cat.sound == "Coco"


if __name__ == "__main__":
    main()

from celery import Celery

# Celery setup
app = Celery("animal_tasks", broker="redis://localhost:6379/0")

@app.task
def speak_task(name, sound):
    print(f"{name} says {sound}")

class Animal:
    def __init__(self, name, sound):
        self.name = name
        self.sound = sound

    def speak(self):
        speak_task.delay(self.name, self.sound) 

class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, "Bosco")
        self.breed = breed

    def info(self):
        print(f"{self.name} is a {self.breed}")

class Cat(Animal):
    def __init__(self, name):
        super().__init__(name, "Coco")

def main():
    animals = [Dog("Buddy", "Golden Retriever"), Cat("Pinky")]
    [animal.speak() for animal in animals]

    for animal in animals:
        if isinstance(animal, Dog):
            animal.info()


def test_dog_attributes():
    dog = Dog("Hunter", "Snowie")
    assert dog.name == "Hunter"
    assert dog.sound == "Bosco"
    assert dog.breed == "Snowie"

def test_cat_attributes():
    cat = Cat("Luna")
    assert cat.name == "Luna"
    assert cat.sound == "Coco"

# TDD mocking 
def test_dog_speak_triggers_celery(monkeypatch):
    calls = []

    def fake_delay(name, sound):
        calls.append((name, sound))

    monkeypatch.setattr("animal_app.speak_task.delay", fake_delay)

    dog = Dog("Bolt", "Husky")
    dog.speak()

    assert calls == [("Bolt", "Bosco")]

def test_cat_speak_triggers_celery(monkeypatch):
    calls = []

    def fake_delay(name, sound):
        calls.append((name, sound))

    monkeypatch.setattr("animal_app.speak_task.delay", fake_delay)

    cat = Cat("Zawadi")
    cat.speak()

    assert calls == [("Zawadi", "Coco")]

if __name__ == "__main__":
    main()


