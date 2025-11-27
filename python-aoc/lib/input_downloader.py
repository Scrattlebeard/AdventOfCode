"""Automatic input downloading from Advent of Code"""

from pathlib import Path
import requests


def get_session_cookie() -> str:
    """Get the session cookie from the resources file"""
    # Try multiple possible locations
    possible_paths = [
        Path(__file__).parent.parent / "resources" / "session",
        Path("python-aoc/resources/session"),
        Path("resources/session"),
    ]

    for session_file in possible_paths:
        if session_file.exists():
            return session_file.read_text().strip()

    raise FileNotFoundError(
        "Session cookie not found. Please create a file at "
        "python-aoc/resources/session with your AoC session cookie"
    )


def download_input(year: int, day: int) -> str:
    """Download input from Advent of Code"""
    session = get_session_cookie()

    url = f"https://adventofcode.com/{year}/day/{day}/input"
    cookies = {"session": session}

    response = requests.get(url, cookies=cookies)
    response.raise_for_status()

    return response.text


def ensure_input_downloaded(year: int, day: int, input_path: Path) -> None:
    """Ensure input file exists, downloading if necessary"""
    if input_path.exists():
        return

    print(f"Downloading input for {year} day {day}...")

    try:
        input_text = download_input(year, day)

        # Create parent directory if needed
        input_path.parent.mkdir(parents=True, exist_ok=True)

        # Write input file
        input_path.write_text(input_text)

        print(f"Input saved to {input_path}")

    except FileNotFoundError as e:
        print(f"Warning: {e}")
        print("Input file will need to be created manually")
    except Exception as e:
        print(f"Warning: Failed to download input: {e}")
        print("Input file will need to be created manually")
