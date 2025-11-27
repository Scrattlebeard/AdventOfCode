"""Utility to setup a new challenge"""

from pathlib import Path
import sys


def setup_challenge(year: int, day: int) -> None:
    """Create directory structure and files for a new challenge"""

    # Determine the base directory
    base_dir = Path(__file__).parent.parent

    # Create solution directory
    solution_dir = base_dir / "solutions" / f"aoc{year}" / f"day{day}"
    solution_dir.mkdir(parents=True, exist_ok=True)

    # Create solver file from template
    solver_file = solution_dir / f"day{day}_solver.py"

    if not solver_file.exists():
        template_path = base_dir / "resources" / "template.py"
        template = template_path.read_text()

        # Replace placeholders
        solver_content = template.replace("{year}", str(year)).replace("{day}", str(day))

        solver_file.write_text(solver_content)
        print(f"Created {solver_file}")
    else:
        print(f"Solver file already exists: {solver_file}")

    # Create __init__.py
    init_file = solution_dir / "__init__.py"
    if not init_file.exists():
        init_file.write_text(f'"""Advent of Code {year} - Day {day}"""\n')

    # Create year __init__.py
    year_init = solution_dir.parent / "__init__.py"
    if not year_init.exists():
        year_init.write_text(f'"""Advent of Code {year} solutions"""\n')

    # Create solutions __init__.py
    solutions_init = solution_dir.parent.parent / "__init__.py"
    if not solutions_init.exists():
        solutions_init.write_text('"""Advent of Code solutions"""\n')

    # Input file will be auto-downloaded when the solver runs
    input_file = solution_dir / "input.txt"
    if not input_file.exists():
        print(f"Input file will be auto-downloaded to: {input_file}")

    # Create example file if it doesn't exist
    example_file = solution_dir / "example.txt"
    if not example_file.exists():
        example_file.write_text("")
        print(f"Created empty example file: {example_file}")

    print(f"\nChallenge setup complete for {year} Day {day}!")
    print(f"Edit your solution in: {solver_file}")


def main():
    """Main entry point for CLI"""
    if len(sys.argv) != 3:
        print("Usage: python -m lib.setup_challenge YEAR DAY")
        sys.exit(1)

    try:
        year = int(sys.argv[1])
        day = int(sys.argv[2])
        setup_challenge(year, day)
    except ValueError:
        print("Error: YEAR and DAY must be integers")
        sys.exit(1)


if __name__ == "__main__":
    main()
