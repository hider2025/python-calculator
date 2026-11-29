# Python Calculator

A beginner-friendly command-line calculator written in Python. It reads two numbers and an operator, performs one arithmetic operation, and prints the result.

## Features

- Addition with `+`
- Subtraction with `-`
- Multiplication with `*` or `X`
- Division with `/` or `÷`
- Accepts integers and decimal numbers
- Displays whole-number results of input conversion as integers (for example, `5.0` is displayed as `5`)
- Handles invalid input, unsupported operators, and division by zero

## Requirements

- Python 3
- No external libraries are required

## Run the program

Open a terminal in the project directory and run:

```bash
python calculator.py
```

Enter two numbers and an operator, separated by spaces.

### Example: addition

```text
Enter: number operator number: 12 + 5
تبدیل شد به: 12 (نوع: <class 'int'>)
تبدیل شد به: 5 (نوع: <class 'int'>)
17
```

### Example: division

```text
Enter: number operator number: 9 / 3
تبدیل شد به: 9 (نوع: <class 'int'>)
تبدیل شد به: 3 (نوع: <class 'int'>)
3.0
```

## Python concepts practiced

- Defining and calling functions
- Reading user input with `input()`
- Splitting input with `split()`
- Converting strings to numbers with `float()`
- Checking whether a float is a whole number with `is_integer()`
- Using `if / elif / else` conditions
- Returning values with `return`
- Handling errors with `try / except`

## Project scope

The calculator performs **one operation each time it runs**. The input must contain exactly three space-separated parts: the first number, the operator, and the second number.

The program uses Python's built-in features and is intended as a small practice project while learning Python.

## Language

The input prompt is in English. Status and error messages are in Persian.
