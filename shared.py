from dataclasses import dataclass
from enum import Enum

class Suit(Enum):
    SPADES = 0
    CLUBS = 1
    HEARTS = 2
    DIAMONDS = 3

    def getComplement(self) -> "Suit":
        if self == Suit.SPADES: return Suit.CLUBS
        if self == Suit.CLUBS: return Suit.SPADES
        if self == Suit.HEARTS: return Suit.DIAMONDS
        if self == Suit.DIAMONDS: return Suit.HEARTS
        raise ValueError('Invalid suit')

    def getChar(self):
        if self == Suit.SPADES: return '♠️'
        if self == Suit.CLUBS: return '♣️'
        if self == Suit.HEARTS: return '♥️'
        if self == Suit.DIAMONDS: return '♦️'
        raise ValueError('Invalid suit')

    def __str__(self) -> str:
        return self.getChar()

    def __repr__(self) -> str:
        return self.getChar()

class OrderType(Enum):
    BID = 0
    OFFER = 1

@dataclass
class Transaction:
    seller: int
    buyer: int
    card: Suit
    price: int

@dataclass
class Order:
    card: Suit
    price: int
    type: OrderType

class Player:
    def begin(self, starthand: dict[Suit, int], myId: int) -> None:
        pass

    def turn(self, lastOrders: list[list[Order]], transaction: Transaction | None) -> list[Order]:
        return NotImplemented
