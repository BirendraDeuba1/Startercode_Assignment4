# Movie Ticket Booking System

CSCN73010 Assignment 4: packaging and automated acceptance testing.

## Build the package

```
python -m pip install --upgrade build
python -m build
```

Creates `dist/movie_booking_system-1.0.0.tar.gz` (source distribution) and
`dist/movie_booking_system-1.0.0-py3-none-any.whl` (wheel).

## Install in a clean virtual environment and run

```
python -m venv cleanenv
cleanenv\Scripts\activate          # Windows  (Linux/macOS: source cleanenv/bin/activate)
pip install dist/movie_booking_system-1.0.0-py3-none-any.whl
movie-booking --title "The Batman" --seats 20 --age 25 --tickets 2
```

## Run the tests against the installed package

```
pip install pytest
python -m pytest
```

- `tests/unit/`: unit tests
- `tests/acceptance/acceptance_scenarios.md`: Given/When/Then acceptance criteria
- `tests/acceptance/test_acceptance.py`: automated acceptance tests
- `drivers/booking_driver.py`: Application Driver Layer used by the acceptance tests
