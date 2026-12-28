# Python Beginner Projects

Welcome to my Python Beginner Projects repository!

I am learning Python and building practical projects to strengthen my programming, logical thinking, and problem-solving skills. This repository contains projects I created while learning Python fundamentals and working on hands-on assignments.

## Projects

### 1. Text Editor

**Folder:** `Text-Editor/`

A basic desktop text editor built with Python's Tkinter library.

**Features**
- Create a new text file.
- Open an existing text file.
- Save text files.
- Use a simple graphical user interface.

**Technologies:** Python, Tkinter, pathlib

**Run**
```bash
python Text-Editor/Project1_Text_editor.py
```

**Screenshot**

![Text Editor screenshot](Screenshots/text_editor_ss.png)

---

### 2. Photo Album Slideshow

**Folder:** `Photo-Album-Slideshow/`

A simple photo slideshow application built with Tkinter and Pillow.

**Features**
- Display a collection of images.
- Start the slideshow using a button.
- Show each image for two seconds.
- Resize images before displaying them.

**Technologies:** Python, Tkinter, Pillow

**Install dependency**
```bash
pip install Pillow
```

**Run**
```bash
python Photo-Album-Slideshow/Project2_Photo_Album.py
```

**Note:** This project currently uses local Windows image paths. Update the paths in the code to match the location of your images before running it.

**Screenshots**

![Photo Album screenshot 1](Screenshots/photo_album_ss1.png)

![Photo Album screenshot 2](Screenshots/photo_album_ss2.png)

---

### 3. Expense Tracker

**Folder:** `Mini-Projects/Expense-Tracker/`

A console-based expense tracker that lets a user enter expenses and view the recorded expenses and total spending.

**Features**
- Add an expense with its date, category, description, and amount.
- View all expenses recorded during the current run.
- Calculate total spending.
- Use a menu-driven interface.

**Concepts practiced:** Python input/output, while loops, conditionals, lists, and dictionaries.

**Run**
```bash
python Mini-Projects/Expense-Tracker/Mini_Project-ExpenseTracker.py
```

**Note:** Expenses are stored in a list while the program is running; this beginner version does not save them permanently to a file or database.

**Screenshots**

![Expense Tracker screenshot 1](Screenshots/expense_tracker_ss1.png)

![Expense Tracker screenshot 2](Screenshots/expense_tracker_ss2.png)

---

### 4. Countdown Timer

**Folder:** `Mini-Projects/Countdown-Timer/`

A simple console-based countdown timer.

**Features**
- Ask the user to enter a countdown value.
- Print the countdown one number at a time.
- Wait one second between numbers.
- Display a completion message.

**Technologies:** Python, time module

**Run**
```bash
python Mini-Projects/Countdown-Timer/MiniProject_CountdownTimer.py
```

**Screenshot**

![Countdown Timer screenshot](Screenshots/countdowntimer_project_ss.png)

---

### 5. Smart Chatbot (Rule-Based)

**Folder:** `Mini-Projects/`

A beginner-friendly, rule-based chatbot that greets the user according to the current time and responds to a small set of predefined questions using keyword matching.

**Features**
- Ask the user for their name and display a time-based greeting.
- Respond to predefined phrases such as "hello", "how are you?", "who are you?", and "motivate me".
- Match user input without case sensitivity.
- Display a fallback response when a question is not recognised.
- Exit the conversation when the user types "bye".

**Concepts and modules practiced:** Python functions, dictionaries, loops, conditionals, string methods, `datetime`, and `time`.

**Run**
```bash
python Mini-Projects/Project_Smartchatbot.py
```

**Note:** This is a rule-based chatbot that uses predefined responses and keyword matching. It does not use a machine-learning model or an external AI API.

**Screenshot**

![Smart Chatbot screenshot](Screenshots/Smartchatbot_ss.png)

---

### 6. Digital Clock

**Folder:** `Mini-Projects/Digital-Clock/`

A simple graphical digital clock built with Python's Tkinter library. It displays the current time, date, and day of the week, refreshing every second.

**Features**
- Display the current time, date, and weekday.
- Refresh the displayed information every second.
- Use a black background with bright green text.

**Technologies and concepts:** Python, Tkinter, `time` module, `strftime()`, GUI labels, and Tkinter's `after()` method.

**Run**
```bash
python Mini-Projects/Digital-Clock/Project3_DigitalClock.py
```

**Screenshot**

![Digital Clock screenshot](Screenshots/Digital_Clock_SS.png)

**Note:** The clock uses the `ds-digital` font family. If that font is not installed on your computer, Tkinter may display a fallback font.

---

### 7. ATM Machine Simulation

**File:** `ATM_Machine_Project.py`

A beginner-friendly, menu-driven ATM simulation built with Python. It demonstrates basic account authentication, balance enquiry, cash withdrawal, and validation using predefined sample data.

**Features**
- Verify a user's PIN with a maximum of three attempts.
- Display an ATM menu with withdrawal, balance enquiry, and exit options.
- Check whether the ATM has sufficient cash before processing a withdrawal.
- Check whether the account has sufficient balance.
- Accept withdrawals only in multiples of 100.
- Update the account balance and ATM cash after a successful withdrawal.
- Display a message after three unsuccessful PIN attempts.

**Concepts practiced:** Dictionaries, `while` loops, nested loops, `if/elif/else` conditions, user input, comparisons, arithmetic operations, and state updates.

**Run**
```bash
python ATM_Machine_Project.py
```

**Screenshot**

![ATM Machine screenshot](Screenshots/ATM_Machine_SS.png)

**Important notes and limitations**
- This is an educational console simulation, not a real banking or ATM application.
- The sample PINs, account balances, and ATM cash amount are hard-coded for practice. Do not use real PINs or financial information.
- Account balances and ATM cash are stored in memory and reset to their initial values when the program restarts.
- The current version expects numeric input; non-numeric input may raise a `ValueError`.
- PINs are stored as plain values in the source code; this is not secure authentication.

**Possible future improvements:** Add input validation, separate functions for each operation, transaction history, and file/database storage.

---

### 8. Basic Python Programs

**Folder:** `Mini-Projects/Basic-Python-Programs/`

A collection of beginner-level exercises covering number swapping and number reversal.

**Programs included:**
- `Swapping_Numbers.py` — demonstrates two ways to swap numbers without a third variable: multiple assignment (tuple unpacking) and addition/subtraction.
- `Swapping_numbers_project.py` — swaps two numbers using a third temporary variable.
- `Reverse_Number.py` — reverses a positive integer using a `while` loop, modulo (`%`), and floor division (`//`).

**Run**
```bash
python Mini-Projects/Basic-Python-Programs/Swapping_Numbers.py
python Mini-Projects/Basic-Python-Programs/Swapping_numbers_project.py
python Mini-Projects/Basic-Python-Programs/Reverse_Number.py
```

**Output screenshots**

**Swapping without a third variable — Method 1**
![Swapping numbers method 1](Screenshots/Swapping_numberwithout3rdvariable_1stmethod_SS.png)

**Swapping without a third variable — Method 2**
![Swapping numbers method 2](Screenshots/Swapping_numberwithout3rdvariable_2ndmethod_SS.png)

**Swapping using a third variable**
![Swapping numbers using a third variable](Screenshots/swapping_numbers_SS.png)

**Reverse number**
![Reverse number output](Screenshots/reverse_number_SS.png)

**Details:** See the [Basic Python Programs README](Mini-Projects/Basic-Python-Programs/README.md) for explanations and current limitations.

---

## Skills and Concepts Practiced

- Python fundamentals and basic input/output
- Conditional statements and loops
- Lists and dictionaries
- Functions and file handling
- Basic GUI development with Tkinter
- Updating a GUI at regular intervals using Tkinter's `after()` method
- Using external libraries such as Pillow
- String handling and keyword matching for a rule-based chatbot
- Dictionaries, nested loops, conditional validation, and balance updates in an ATM simulation
- Swapping numbers with and without a third variable; multiple assignment, arithmetic swapping, modulo, and floor division in basic Python exercises
- Working with Python's built-in modules, including `datetime` and `time`

## Repository Structure

```text
python-beginner-projects/
├── README.md
├── ATM_Machine_Project.py
├── Text-Editor/
│   └── Project1_Text_editor.py
├── Photo-Album-Slideshow/
│   └── Project2_Photo_Album.py
├── Screenshots/
│   ├── ATM_Machine_SS.png
│   ├── Digital_Clock_SS.png
│   ├── Smartchatbot_ss.png
│   ├── Swapping_numberwithout3rdvariable_1stmethod_SS.png
│   ├── Swapping_numberwithout3rdvariable_2ndmethod_SS.png
│   ├── reverse_number_SS.png
│   ├── swapping_numbers_SS.png
│   ├── countdowntimer_project_ss.png
│   ├── expense_tracker_ss1.png
│   ├── expense_tracker_ss2.png
│   ├── photo_album_ss1.png
│   ├── photo_album_ss2.png
│   └── text_editor_ss.png
└── Mini-Projects/
    ├── Countdown-Timer/
    │   └── MiniProject_CountdownTimer.py
    ├── Digital-Clock/
    │   └── Project3_DigitalClock.py
    ├── Basic-Python-Programs/
    │   ├── README.md
    │   ├── Reverse_Number.py
    │   ├── Swapping_Numbers.py
    │   └── Swapping_numbers_project.py
    ├── Expense-Tracker/
    │   └── Mini_Project-ExpenseTracker.py
    └── Project_Smartchatbot.py
```

## About Me

I am continuously learning Python and building hands-on projects to strengthen my development skills. I will keep adding more projects as I progress in my learning journey.

---

**Author:** Shubhaam Bansal

**GitHub:** [shubhamb976-cpu](https://github.com/shubhamb976-cpu)
