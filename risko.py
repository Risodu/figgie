from shared import Suit, Order, Player, Transaction, OrderType
import math

class RiskoPlayer(Player):
    def __init__(self, margin = 2, goalValue = 20) -> None:
        self.margin = margin
        self.goalValue = goalValue

    def begin(self, starthand: dict[Suit, int], myId: int):
        self.hand = starthand
        self.id = myId
        self.deltas = [{s: 0 for s in Suit} for i in range(10)]
        self.minDeltas = [{s: 0 for s in Suit} for i in range(10)]

    def permScore(self, totals: dict[Suit, int], founds: dict[Suit, int]):
        prob = 1
        for s in Suit:
            for i in range(founds[s]):
                prob *= totals[s] - i
        return prob

    def suitScore(self, suit: Suit, founds: dict[Suit, int]):
        prob = 0
        for other in Suit:
            if other == Suit: continue
            totals = {s: 10 for s in Suit}
            totals[other] = 8
            totals[suit] = 12
            prob += self.permScore(totals, founds)

        return prob

    def findFounds(self):
        counts = {s: 0 for s in Suit}
        for i in range(len(self.deltas)):
            for s in Suit:
                if i == self.id: counts[s] += self.hand[s]
                else: counts[s] += self.deltas[i][s] - self.minDeltas[i][s]
        return counts

    def getProbs(self):
        founds = self.findFounds()
        scores = {s: self.suitScore(s, founds) for s in Suit}
        # print('Known counts:', founds)
        total = sum(scores.values())
        normalized = {s: scores[s] / total for s in Suit}
        # print('Peak probabilities:', normalized)
        # best = max(Suit, key=normalized.__getitem__)
        return normalized

    def getValues(self):
        probs = self.getProbs()
        values = {s: round(self.goalValue * probs[s.getComplement()]) for s in Suit}
        # print('Estimated values:', values)
        return values

    def turn(self, lastOrders: list[list[Order]], transaction: Transaction | None) -> list[Order]:
        if transaction is not None:
            if transaction.seller == self.id:
                self.hand[transaction.card] -= 1

            self.deltas[transaction.buyer][transaction.card] += 1
            self.deltas[transaction.seller][transaction.card] -= 1
            self.minDeltas[transaction.seller][transaction.card] = min(self.deltas[transaction.seller][transaction.card], self.minDeltas[transaction.seller][transaction.card])

            if transaction.buyer == self.id:
                self.hand[transaction.card] += 1

        for i, os in enumerate(lastOrders):
            for o in os:
                if o.type == OrderType.BID: continue
                if transaction is not None and i == transaction.seller and o.card == transaction.card: continue
                self.minDeltas[i][o.card] = min(self.deltas[i][o.card] - 1, self.minDeltas[i][o.card])

        values = self.getValues()
        result = []
        for suit in Suit:
            result.append(Order(suit, values[suit] - self.margin, OrderType.BID))
            result.append(Order(suit, values[suit] + self.margin, OrderType.OFFER))

        # print()
        return result

if __name__ == '__main__':
    p = RiskoPlayer()
    print(p.permScore(
        {Suit.CLUBS: 8, Suit.DIAMONDS: 10, Suit.HEARTS: 10, Suit.SPADES: 12},
        {Suit.CLUBS: 0, Suit.DIAMONDS: 1, Suit.HEARTS: 1, Suit.SPADES: 3}
    ))
    print(p.permScore(
        {Suit.CLUBS: 12, Suit.DIAMONDS: 10, Suit.HEARTS: 10, Suit.SPADES: 8},
        {Suit.CLUBS: 0, Suit.DIAMONDS: 1, Suit.HEARTS: 1, Suit.SPADES: 3}
    ))
