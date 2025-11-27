"""Core Challenge framework with DSL-like API"""

import time
from pathlib import Path
from typing import TypeVar, Generic, Callable, Optional
from dataclasses import dataclass, field

try:
    import pyperclip
    CLIPBOARD_AVAILABLE = True
except ImportError:
    CLIPBOARD_AVAILABLE = False

T = TypeVar('T')


@dataclass
class ChallengeConfig(Generic[T]):
    """Configuration for a challenge"""
    day: int
    year: int
    parser: Callable[[Path], T]
    part_one: Optional[Callable[[T], Optional[str]]] = None
    part_two: Optional[Callable[[T], Optional[str]]] = None
    input_file: str = "input.txt"
    _builder: Optional['ChallengeBuilder'] = field(default=None, repr=False)


class ChallengeBuilder(Generic[T]):
    """Builder for creating Challenge configurations"""

    def __init__(self):
        self._day: Optional[int] = None
        self._year: Optional[int] = None
        self._parser: Optional[Callable[[Path], T]] = None
        self._part_one: Optional[Callable[[T], Optional[str]]] = None
        self._part_two: Optional[Callable[[T], Optional[str]]] = None
        self._input_file: str = "input.txt"

    def day(self, day_num: int) -> 'ChallengeBuilder':
        """Set the day number"""
        self._day = day_num
        return self

    def year(self, year_num: int) -> 'ChallengeBuilder':
        """Set the year"""
        self._year = year_num
        return self

    def input(self, filename: str) -> 'ChallengeBuilder':
        """Set the input filename"""
        self._input_file = filename
        return self

    def parser(self, func: Callable[[Path], T]) -> 'ChallengeBuilder':
        """Set the parser function"""
        self._parser = func
        return self

    def part_one(self, func: Callable[[T], Optional[str]]) -> 'ChallengeBuilder':
        """Set the part one solver"""
        self._part_one = func
        return self

    def part_two(self, func: Callable[[T], Optional[str]]) -> 'ChallengeBuilder':
        """Set the part two solver"""
        self._part_two = func
        return self

    def build(self) -> ChallengeConfig[T]:
        """Build the challenge configuration"""
        if self._day is None:
            raise ValueError("Day must be set")
        if self._year is None:
            raise ValueError("Year must be set")
        if self._parser is None:
            raise ValueError("Parser must be set")

        return ChallengeConfig(
            day=self._day,
            year=self._year,
            parser=self._parser,
            part_one=self._part_one,
            part_two=self._part_two,
            input_file=self._input_file,
            _builder=self
        )


class Challenge(Generic[T]):
    """Main Challenge class that executes solutions"""

    def __init__(self, config: ChallengeConfig[T], solver_dir: Optional[Path] = None):
        self.config = config
        self.parsed_data: Optional[T] = None
        self.part_one_result: Optional[str] = None
        self.part_two_result: Optional[str] = None
        self.solver_dir = solver_dir or self._find_solver_dir()

    def _find_solver_dir(self) -> Optional[Path]:
        """Find the solver directory from the call stack"""
        import inspect

        frame = inspect.currentframe()
        while frame:
            frame_file = frame.f_globals.get('__file__')
            if frame_file:
                frame_path = Path(frame_file)
                # Check if this is a solutions file
                if 'solutions' in frame_path.parts:
                    return frame_path.parent
            frame = frame.f_back
        return None

    def _get_input_path(self) -> Path:
        """Get the path to the input file"""
        from .input_downloader import ensure_input_downloaded

        # Use the stored solver directory if available
        if self.solver_dir:
            input_path = self.solver_dir / self.config.input_file
        else:
            # Fallback to conventional path
            input_path = Path(f"solutions/aoc{self.config.year}/day{self.config.day}/{self.config.input_file}")

        # Download if needed and it's the default input file
        if self.config.input_file == "input.txt":
            ensure_input_downloaded(self.config.year, self.config.day, input_path)

        return input_path

    def _parse_input(self) -> T:
        """Parse the input file"""
        input_path = self._get_input_path()

        if not input_path.exists():
            raise FileNotFoundError(f"Input file not found: {input_path}")

        print(f"Parsing input from {input_path.name}...")
        start = time.perf_counter()

        result = self.config.parser(input_path)

        elapsed = (time.perf_counter() - start) * 1000
        print(f"Parsing took {elapsed:.2f}ms")

        return result

    def _solve_part(self, part_num: int, solver: Callable[[T], Optional[str]]) -> Optional[str]:
        """Solve a single part"""
        if self.parsed_data is None:
            raise RuntimeError("Input must be parsed before solving")

        print(f"\nSolving part {part_num}...")
        start = time.perf_counter()

        result = solver(self.parsed_data)

        elapsed = (time.perf_counter() - start) * 1000

        if result is not None:
            print(f"Part {part_num}: {result}")
            print(f"Part {part_num} took {elapsed:.2f}ms")

            # Copy to clipboard
            if CLIPBOARD_AVAILABLE:
                try:
                    pyperclip.copy(str(result))
                    print(f"(Copied to clipboard)")
                except:
                    pass
        else:
            print(f"Part {part_num}: Not implemented")

        return result

    def solve(self) -> 'Challenge[T]':
        """Solve the challenge"""
        print(f"=== Advent of Code {self.config.year} - Day {self.config.day} ===\n")

        # Parse input
        self.parsed_data = self._parse_input()

        # Solve part one
        if self.config.part_one:
            self.part_one_result = self._solve_part(1, self.config.part_one)

        # Solve part two
        if self.config.part_two:
            self.part_two_result = self._solve_part(2, self.config.part_two)

        print("\n" + "=" * 50)
        return self

    def with_input(self, filename: str) -> 'Challenge[T]':
        """Create a new challenge with a different input file"""
        new_config = ChallengeConfig(
            day=self.config.day,
            year=self.config.year,
            parser=self.config.parser,
            part_one=self.config.part_one,
            part_two=self.config.part_two,
            input_file=filename,
            _builder=self.config._builder
        )
        return Challenge(new_config, solver_dir=self.solver_dir)


def setup(config_func: Callable[[ChallengeBuilder], ChallengeBuilder]) -> Challenge:
    """Setup a challenge using the DSL"""
    builder = ChallengeBuilder()
    builder = config_func(builder)
    config = builder.build()
    return Challenge(config)
