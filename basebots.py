import random
from shared import Suit, Order, Player, Transaction, OrderType

class ConstPlayer(Player):
    def __init__(self, buycost: int, sellcost: int) -> None:
        self.buycost = buycost
        self.sellcost = sellcost

    def turn(self, lastOrders: list[list[Order]], transaction: Transaction | None) -> list[Order]:
        result = []
        for suit in Suit:
            result.append(Order(suit, self.buycost, OrderType.BID))
            result.append(Order(suit, self.sellcost, OrderType.OFFER))

        return result

class InteractivePlayer(Player):
    def __init__(self, initbuy, initsell, successshift) -> None:
        self.shift = successshift
        self.buy = {s: initbuy for s in Suit}
        self.sell = {s: initsell for s in Suit}

    def begin(self, starthand: dict[Suit, int], myId: int):
        self.hand = starthand
        self.id = myId

    def turn(self, lastOrders: list[list[Order]], transaction: Transaction | None) -> list[Order]:
        if transaction is not None:
            if transaction.buyer == self.id:
                self.buy[transaction.card] -= self.shift
                self.hand[transaction.card] += 1
            if transaction.seller == self.id:
                self.sell[transaction.card] += self.shift
                self.hand[transaction.card] -= 1

        result = []
        for suit in Suit:
            if self.hand[suit] > 0:
                result.append(Order(suit, self.sell[suit], OrderType.OFFER))
                if self.sell[suit] - self.buy[suit] > 1:
                    self.sell[suit] -= 1

            result.append(Order(suit, self.buy[suit], OrderType.BID))
            if self.sell[suit] - self.buy[suit] > 1:
                self.buy[suit] += 1

        return result

class RandomPlayer(Player):
    def __init__(self, mincost: int, maxcost: int) -> None:
        self.min = mincost
        self.max = maxcost

    def turn(self, lastOrders: list[list[Order]], transaction: Transaction | None) -> list[Order]:
        result = []
        for suit in Suit:
            result.append(Order(suit, random.randint(self.min, self.max), OrderType.BID))
            result.append(Order(suit, random.randint(self.min, self.max), OrderType.OFFER))

        return result
