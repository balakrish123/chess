# Chess Puzzle Trainer

A terminal-based chess puzzle trainer powered by the Lichess puzzle database (5.75 million puzzles).

## Features

- **13 Puzzle Categories:** Fork, Skewer, Checkmate in 1/2/3, En Passant, Winning Material, Pin, Sacrifice, Discovered Attack, Back Rank Mate, Deflection, Promotion
- **Difficulty Levels:** Filter puzzles by rating (400–3300)
- **Lichess Integration:** Open any puzzle directly on Lichess in your browser
- **Switch Categories:** Change puzzle type mid-session without restarting

## Setup

### 1. Install Python dependencies

```bash
pip install pandas zstandard
```

### 2. Download the puzzle database

Download `lichess_db_puzzle.csv.zst` from the Lichess puzzle database:

https://database.lichess.org/#puzzles

Place it in the same folder as the script (~286MB).

### 3. Folder structure

```
chess/
  ├── Chess_puzzle_trainer.py
  ├── lichess_db_puzzle.csv.zst
  └── README.md
```

## Usage

```bash
python Chess_puzzle_trainer.py
```

### Rating Guide

| Rating Range | Difficulty   |
|--------------|--------------|
| 400 - 1000   | Beginner     |
| 1000 - 1500  | Intermediate |
| 1500 - 2000  | Advanced     |
| 2000 - 2500  | Expert       |
| 2500 - 3300  | Master       |

### In-game Controls

| Key     | Action              |
|---------|---------------------|
| Enter   | Show solution       |
| o       | Open on Lichess     |
| n       | Next puzzle         |
| c       | Change category     |
| q       | Quit                |

## Requirements

- Python 3.7+
- pandas
- zstandard
