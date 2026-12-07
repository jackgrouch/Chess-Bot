# Chess-Bot

A chess engine written from scratch in Python. The plan is for a neural network to score positions.

## Setup (Windows, Python 3.14)

Run these once, from the project folder:

```powershell
py -3.14 -m venv .venv
.venv\Scripts\python -m pip install -r requirements.txt
```

## Running things

Run everything from the project folder, using the Python inside `.venv`.

Run the tests:

```powershell
.venv\Scripts\python -m pytest
```

Run a file in `src` with `-m` and a dot, not as `python src/min_max.py`, or its imports will fail:

```powershell
.venv\Scripts\python -m src.min_max
```

## What each file needs

| File | Job | Uses | Packages |
|---|---|---|---|
| `src/Constants.py` | Shared names and values | none | none |
| `src/Board.py` | Board state, making and undoing moves | Constants | none |
| `src/gen_moves.py` | How each piece moves | Board, Constants | none |
| `src/Chess_Engine.py` | Legal moves, win and draw checks | gen_moves, Board, Constants | none |
| `src/min_max.py` | Searches for the best move | Chess_Engine, Board, Constants | none |
| `src/get_chess_data.py` | Turns PGN games into training data | Constants | numpy, chess |
| `tests/` | Tests | the files they test | pytest |

`torch` and `scikit-learn` are for the neural network (`src/eval.py`), which still has to be rewritten.
