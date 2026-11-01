#  Project-01  :  terminal-toolkit

A tiny command-line multi-tool: unit converter, tip calculator, and text stats.

Built in Week 01 of INTERN.EXE (ALPHA track).

![menu](docs/menu.png)


## Features

- Unit converter: C/F, km/mi, kg/lb
![Unit_converte](docs/Unit_converte.png)
- Tip calculator with per-person split
![Tip_calculator](docs/Tip_calculator.png)
- Text statistics with reading time
![Text_states](docs/Text_states.png)

## Requirements

- Python 3.14+ and uv

## How to Run
```bash
cd week-01/day-6-project/terminal-toolkit
uv run toolkit.py
```

## Example Session
```bash
[1] Unit converter
[2] Tip calculator
[3] Text stats
[q] Quit

> 2
-- Tip calculator --
Bill amount: 100000
Tip percentage: 15
Number of people: 3
Tip: 15,000.00
Total: 115,000.00
Per person: 38,333.33
```

## Testing

Manual test plan and results: see [TESTING.md](Test.md).

## Known Limitations

- Non-numeric input may cause a ValueError.
- Entering zero people may cause a division error.
- Some invalid inputs are not handled yet.

## What I Learned

- Python variables, loops, and conditions.
- Getting input from users.
- Working with strings and numbers.
- Building a command-line application.

## AI Usage 

- AI helped me understand Python concepts and errors.
- AI helped me review parts of the code.
- I tested the code and learned how it works.