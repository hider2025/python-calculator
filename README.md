# Python Calculator

A simple command-line calculator built with Python.

This project is an early Python learning project. It practices functions, numeric type conversion, conditional statements, and error handling.

## Features

- Addition: `+`
- Subtraction: `-`
- Multiplication: `*` or `X`
- Division: `/` or `÷`
- Converts whole-number inputs (for example, `5.0`) to integers for display
- Handles invalid input, unsupported operators, and division by zero
- Uses only Python's standard features. No external packages are required.

## Requirements

- Python 3

## How to run

Open a terminal in the project directory and run:

```bash
python calculator.py
```

Enter the first number, an operator, and the second number, separated by spaces.

Example:

```text
Enter: number operator number: 12 + 5
تبدیل شد به: 12 (نوع: <class 'int'>)
تبدیل شد به: 5 (نوع: <class 'int'>)
17
```

Another example:

```text
Enter: number operator number: 9 / 3
تبدیل شد به: 9 (نوع: <class 'int'>)
تبدیل شد به: 3 (نوع: <class 'int'>)
3.0
```

## Concepts practiced

- Defining and calling functions
- Converting strings to numbers with `float()`
- Checking whole-number floats with `is_integer()`
- Using `if / elif / else`
- Returning values with `return`
- Handling invalid input and division by zero

## Current scope

The calculator performs one operation per run and accepts exactly three space-separated parts: a number, an operator, and another number. It is intentionally kept small as a beginner project.

## Language

The prompts and error messages shown by the program are in Persian, while this documentation is in English.
