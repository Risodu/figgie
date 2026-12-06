# Figgie

An attempt to implement bots for trading game [Figgie](https://www.figgie.com/) by Jane Street.

## Running

Configure bots at the beginning of `server.py` and then run `server.py`.

## Files

- `shared.py`
    - Shared type definitions
- `server.py`
    - Game business and execution logic
- `basebots.py`
    - A few trivial bots to serve as a "filler"
    - `ConstPlayer` always bids all cards for $x$ and offers all cards for $y$
    - `InteractivePlayer` begins with all prices equal but adjusts estimated prices after successful transactions
    - `RandomPlayer` for each suite places random bid and offer
- `risko.py`
    - Implementation of my actual trading algorithm for this game
