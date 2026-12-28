# Basic Python Programs

This folder contains small Python exercises created while practicing programming fundamentals and problem-solving.

## 1. Swapping Numbers Without a Third Variable

**File:** `Swapping_Numbers.py`

This program demonstrates two ways to swap the values of two integer variables without creating a third temporary variable.

### Method 1: Multiple assignment (tuple unpacking)

```python
num1, num2 = num2, num1
```

Python evaluates the right-hand side and assigns the values in the opposite order.

### Method 2: Addition and subtraction

The program uses addition and subtraction to exchange the values:

```python
num1 = num1 + num2
num2 = num1 - num2
num1 = num1 - num2
```

**Concepts practiced:** user input, integer conversion, variables, multiple assignment, arithmetic operators, and output.

**Run:**
```bash
python Mini-Projects/Basic-Python-Programs/Swapping_Numbers.py
```

**Output screenshots**

**Method 1 — Multiple assignment**
![Swapping without third variable, method 1](../../../Screenshots/Swapping_numberwithout3rdvariable_1stmethod_SS.png)

**Method 2 — Addition and subtraction**
![Swapping without third variable, method 2](../../../Screenshots/Swapping_numberwithout3rdvariable_2ndmethod_SS.png)

**Note:** The arithmetic method is intended as a learning exercise. For normal Python code, multiple assignment is clearer and avoids potential integer overflow concerns in languages with fixed-width integer types.

## 2. Reverse a Number

**File:** `Reverse_Number.py`

This program reverses a positive integer using a `while` loop.

### Logic

1. Use modulo (`%`) to get the last digit.
2. Append that digit to the reversed number.
3. Use floor division (`//`) to remove the last digit from the original number.
4. Repeat until the remaining number is no longer greater than zero.

**Concepts practiced:** user input, integer conversion, `while` loops, modulo, floor division, and arithmetic operations.

**Run:**
```bash
python Mini-Projects/Basic-Python-Programs/Reverse_Number.py
```

**Output screenshot**

![Reverse number output](../../../Screenshots/reverse_number_SS.png)

**Current limitation:** The supplied implementation is designed for positive integers. A negative input is not handled as a negative number, and leading zeroes in the reversed result are not retained because the result is an integer.



## 3. Swapping Numbers Using a Third Variable

**File:** `Swapping_numbers_project.py`

This program asks the user to enter two integers and swaps their values using a third temporary variable.

### Logic
1. Store the value of `num1` in `num3`.
2. Assign the value of `num2` to `num1`.
3. Assign the saved value in `num3` to `num2`.

**Concepts practiced:** user input, integer conversion, variables, temporary variables, assignment statements, and output.

**Run:**
```bash
python Mini-Projects/Basic-Python-Programs/Swapping_numbers_project.py
```

**Output screenshot**

![Swapping numbers using a third variable](../../../Screenshots/swapping_numbers_SS.png)

## Folder Structure

```text
Basic-Python-Programs/
├── README.md
├── Swapping_Numbers.py
├── Swapping_numbers_project.py
└── Reverse_Number.py
```
