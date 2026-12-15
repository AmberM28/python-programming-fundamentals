# Python Programming Fundamentals

## Overview
A collection of four standalone command-line programs demonstrating foundational Python programming and problem solving. The programs progress from arithmetic and input handling to text processing, API integration, and object-oriented programming.

## Programs

| Program | Purpose | Skills |
| --- | --- | --- |
| [interactive_calculator.py](interactive_calculator.py) | Perform arithmetic and calculate averages | Functions, loops, validation, arithmetic |
| [word_frequency_analysis.py](word_frequency_analysis.py) | Count words and export a frequency table | Dictionaries, text normalization, sorting, file I/O |
| [random_joke_api.py](random_joke_api.py) | Retrieve a random joke by category | REST API requests, JSON, exception handling |
| [cash_register.py](cash_register.py) | Track purchases, item count and total | Classes, objects, decimal arithmetic, validation |

## Getting started
Use Python 3.8 or later. Open a terminal in this folder and install the API dependency:

```bash
python -m pip install -r requirements.txt
```

Run any of the scripts independently:

```bash
python interactive_calculator.py
python word_frequency_analysis.py
python random_joke_api.py
python cash_register.py
```

For word frequency analysis, enter `sample_text.txt` as the input and `word_counts.txt` as the output. The sample is original demonstration text. The joke client needs internet access and a functioning third-party API; its responses are not controlled by this project.

## Example outcomes
- Calculator: entering 6 + 4 returns 10.
- Word frequency: the sample contains the words "data," "helps," and "decisions" twice each.
- Cash register: entering 2.50 and 3.75, then q, returns two items totaling $6.25.

## Limitations
These are small educational programs, not production applications. The word counter uses simple punctuation removal and whitespace tokenization; it does not perform linguistic analysis. The calculator uses floating-point arithmetic. The cash register does not calculate taxes or discounts. The joke API may be unavailable or return unpredictable content.

## Skills demonstrated
Python fundamentals, command-line interaction, validation, reusable functions, error handling, files, dictionaries, APIs, and object-oriented programming.
