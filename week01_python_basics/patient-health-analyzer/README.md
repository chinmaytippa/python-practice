# Patient Health Analyzer

## Project Description

Patient Health Analyzer is a beginner-friendly Python project that collects patient information and calculates Body Mass Index (BMI).

The program allows users to add patient records, view all saved records during the program session, and exit using a menu-driven interface.

## Features

- Add patient details (name, age, weight, and height).
- Calculate BMI automatically.
- Display the BMI category.
- View multiple patient records.
- Menu-driven interface.
- Validate positive age, weight, and height values.

## BMI Categories

| BMI Range    | Category      |
| ------------ | ------------- |
| Below 18.5   | Underweight   |
| 18.5 – 24.9  | Normal weight |
| 25 – 29.9    | Overweight    |
| 30 and above | Obesity       |

## Technologies Used

- Python 3
- VS Code

## Python Concepts Practiced

- Variables and data types
- Lists and dictionaries
- Functions
- Conditional statements
- While loops and for loops
- User input
- BMI calculations
- Menu-driven programming

## How to Run the Project

1. Install Python.
2. Open the project folder in VS Code.
3. Open the terminal.
4. Run the following command:

```bash
python main.py
```

5. Select an option from the menu:
   - 1: Add patient
   - 2: View patient records
   - 3: Exit

## Example

**Input:**

- Name: Anu
- Age: 25
- Weight: 60 kg
- Height: 165 cm

**Output:**

- BMI: 22.04
- Category: Normal weight

## Note

Patient records are currently stored in a Python list and are available only while the program is running. Permanent storage will be added in a future version.

## Author

Chinmay Tippa
