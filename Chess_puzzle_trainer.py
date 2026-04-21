import os
import pandas as pd
import random
import webbrowser

PUZZLE_CATEGORIES = {
    '1':  ('Fork',              'fork'),
    '2':  ('Skewer',            'skewer'),
    '3':  ('Checkmate in 1',    'mateIn1'),
    '4':  ('Checkmate in 2',    'mateIn2'),
    '5':  ('Checkmate in 3',    'mateIn3'),
    '6':  ('En Passant',        'enPassant'),
    '7':  ('Winning Material',  'hangingPiece'),
    '8':  ('Pin',               'pin'),
    '9':  ('Sacrifice',         'sacrifice'),
    '10': ('Discovered Attack', 'discoveredAttack'),
    '11': ('Back Rank Mate',    'backRankMate'),
    '12': ('Deflection',        'deflection'),
    '13': ('Promotion',         'promotion'),
    '14': ('Any Theme',         None),
}

# Load the puzzle database
print("Loading puzzles... (this may take a moment)")
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'lichess_db_puzzle.csv.zst')
df = pd.read_csv(file_path, compression='zstd')
print(f"Loaded {len(df):,} puzzles!\n")

def get_puzzle(min_rating=1000, max_rating=2500, theme=None):
    """Get a random puzzle within rating range and optional theme"""
    filtered = df[(df['Rating'] >= min_rating) & (df['Rating'] <= max_rating)]
    if theme:
        filtered = filtered[filtered['Themes'].str.contains(theme, na=False)]
    if len(filtered) == 0:
        print(f"No puzzles found for that combination. Trying without theme filter...")
        filtered = df[(df['Rating'] >= min_rating) & (df['Rating'] <= max_rating)]
    return filtered.sample(1).iloc[0]

def display_puzzle(puzzle):
    """Display puzzle info"""
    print("=" * 50)
    print(f"PUZZLE: {puzzle['PuzzleId']}")
    print(f"Rating: {puzzle['Rating']}")
    print(f"Themes: {puzzle['Themes']}")
    print("=" * 50)
    print(f"\nFEN: {puzzle['FEN']}")
    print(f"\nFind the best move(s)!")
    print(f"\nGame URL: {puzzle['GameUrl']}")
    return puzzle

def show_solution(puzzle):
    """Show the solution"""
    moves = puzzle['Moves'].split()
    print(f"\nSOLUTION: {' '.join(moves)}")
    print(f"(Total moves: {len(moves)})")

def open_in_browser(puzzle):
    """Open puzzle on Lichess"""
    puzzle_url = f"https://lichess.org/training/{puzzle['PuzzleId']}"
    webbrowser.open(puzzle_url)
    print(f"Opened in browser: {puzzle_url}")

def select_theme():
    """Show theme menu and return selected theme tag"""
    print("\nPuzzle Categories:")
    print("-" * 30)
    for key in sorted(PUZZLE_CATEGORIES, key=lambda k: int(k)):
        label, _ = PUZZLE_CATEGORIES[key]
        print(f"  [{key:>2}] {label}")
    print()

    choice = input("Pick a category (default: Any Theme): ").strip()
    if choice in PUZZLE_CATEGORIES:
        label, theme = PUZZLE_CATEGORIES[choice]
        print(f"Selected: {label}")
        return label, theme
    print("Selected: Any Theme")
    return 'Any Theme', None

def main():
    print("♟️  CHESS PUZZLE TRAINER ♟️")
    print("-" * 30)

    print("\nChoose your difficulty level:")
    print("-" * 40)
    print("  Rating Guide:")
    print("    400 - 1000  : Beginner")
    print("   1000 - 1500  : Intermediate")
    print("   1500 - 2000  : Advanced")
    print("   2000 - 2500  : Expert")
    print("   2500 - 3300  : Master")
    print("-" * 40)
    print("  (Just press Enter to use defaults)\n")

    try:
        min_r = int(input("Min puzzle rating (default 500): ") or 500)
        max_r = int(input("Max puzzle rating (default 2500): ") or 2500)
    except ValueError:
        min_r, max_r = 500, 2500

    category_label, theme = select_theme()

    print(f"\nPuzzles: {category_label} | Rating {min_r} - {max_r}\n")

    while True:
        puzzle = get_puzzle(min_r, max_r, theme)
        current = display_puzzle(puzzle)

        print("\nOptions:")
        print("  [Enter] - Show solution")
        print("  [o]     - Open on Lichess")
        print("  [n]     - Next puzzle")
        print("  [c]     - Change category")
        print("  [q]     - Quit")

        while True:
            choice = input("\nYour choice: ").strip().lower()

            if choice == '' or choice == 's':
                show_solution(current)
            elif choice == 'o':
                open_in_browser(current)
            elif choice == 'n':
                break
            elif choice == 'c':
                category_label, theme = select_theme()
                print(f"\nPuzzles: {category_label} | Rating {min_r} - {max_r}\n")
                break
            elif choice == 'q':
                print("\nThanks for practicing! ♟️")
                return
            else:
                print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
