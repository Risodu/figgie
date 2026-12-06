import random
import math
from shared import Suit, Player, Transaction, OrderType
from basebots import ConstPlayer, InteractivePlayer, RandomPlayer
from risko import RiskoPlayer

INF = 999999

GAME_FACTORY = lambda: Game((
    ConstPlayer(5, 10),
    InteractivePlayer(1, 15, 5),
    RandomPlayer(1, 20),
    RandomPlayer(5, 10),
    RiskoPlayer()
))

def bernoulli(x: float) -> int:
    w = math.floor(x)
    r = x % 1
    return w + (random.random() < r)

class Game:
    def __init__(self, players: tuple[Player, ...]) -> None:
        self.players = players

        suits = [*Suit]
        random.shuffle(suits)
        self.goal = suits[3].getComplement()
        cards = 8 * [suits[0]] + 10 * [suits[1]] + 10 * [suits[2]] + 12 * [suits[3]]
        random.shuffle(cards)

        assert len(cards) % len(players) == 0, "Impossible to evenly divide the cards"
        handSize = len(cards) // len(players)
        self.hands = [{s: cards[i:i + handSize].count(s) for s in Suit} for i in range(0, len(cards), handSize)]

        for i in range(len(players)):
            self.players[i].begin({**self.hands[i]}, i)

        self.lastOrders = [[] for i in range(len(self.players))]
        self.lastTransaction = None
        self.money = [160] * len(self.players)

    def doTurn(self):
        newOrders = []
        bestBids = {s: (0, []) for s in Suit}
        bestOffers = {s: (INF, []) for s in Suit}
        for i, player in enumerate(self.players):
            # print('Player', i)
            validOrders = []
            orders = player.turn([*self.lastOrders], self.lastTransaction)
            # print('Received orders:', orders)
            for o in orders:
                if o.type == OrderType.BID:
                    if o.price > self.money[i]: continue

                    if o.price > bestBids[o.card][0]:
                        bestBids[o.card] = (o.price, [])
                    if o.price >= bestBids[o.card][0]:
                        bestBids[o.card][1].append(i)
                if o.type == OrderType.OFFER:
                    if self.hands[i][o.card] <= 0: continue
                    if o.price < bestOffers[o.card][0]:
                        bestOffers[o.card] = (o.price, [])
                    if o.price <= bestOffers[o.card][0]:
                        bestOffers[o.card][1].append(i)

                validOrders.append(o)

            # print('Valid orders:', validOrders)
            # print()
            newOrders.append(validOrders)

        self.lastOrders = newOrders

        transaction = None
        bestSuit = min(Suit, key=lambda s: bestOffers[s][0] - bestBids[s][0])
        if bestOffers[bestSuit][0] <= bestBids[bestSuit][0]:
            buyer = random.choice(bestBids[bestSuit][1])
            seller = random.choice(bestOffers[bestSuit][1])
            price = bernoulli((bestBids[bestSuit][0] + bestOffers[bestSuit][0]) / 2)

            transaction = Transaction(seller, buyer, bestSuit, price)

            self.hands[buyer][bestSuit] += 1
            self.hands[seller][bestSuit] -= 1
            self.money[buyer] -= price
            self.money[seller] += price
            # print('Transaction executed:', transaction.seller, ' -> ', transaction.buyer, transaction.card, transaction.price)

        self.lastTransaction = transaction

    def finish(self):
        for i in range(len(self.players)):
            self.money[i] += self.hands[i][self.goal] * 10

        winner = max(range(len(self.players)), key=lambda x: self.hands[x][self.goal])
        self.money[winner] += 120
        return winner

results = [[] for i in range(5)]
totals = [0] * 5
wins = [0] * 5

for i in range(100):
    game = GAME_FACTORY()

    for i in range(100):
        game.doTurn()

    print(game.money)
    print(game.hands)

    print('Goal:', game.goal)
    wins[game.finish()] += 1
    print(game.money)
    for i in range(5):
        totals[i] += game.money[i]
    print()

print('Total money:', totals)
print('Total wins:', wins)
