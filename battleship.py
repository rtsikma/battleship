
from enum import Enum

class Status(Enum):
    NotShotAt = 1
    Missed = 2
    Hit = 3

class Square:
    def __init__(self, name):
        self.hasShip = False
        self.status = Status.NotShotAt
        self.name = name

class Grid:
    def __init__(self):
        self.grid = []
        letters = "ABCDEFGHIJ"
        numbers = range(1,10)
        for letter in letters:
            for number in numbers:
                self.grid.append(Square(f"{letter}{number}"))

class Ship:
    def __init__(self, numberOfSquares, location):
        self.numberOfSquares = numberOfSquares
        self.squares = []
        self.location = location

class Player:
    def __init__(self):
        self.ships = []
        fire_grid = Grid()
        ship_grid = Grid()

class Game:
    def __init__(self):
        self.player1 = Player()
        self.player2 = Player()

    def play():
        pass

    #tristanmoedt@gmail.com