ERROR_EXPLANATIONS = {
    "ZeroDivisionError": {
        "explanation": "You tried dividing by zero.",
        "fix": "Ensure denominator is not zero.",
        "wrong_example": "result = 10 / 0",
        "correct_example": "denominator = 5\nresult = 10 / denominator"
    },
    "NameError": {
        "explanation": "You used a variable that wasn’t defined.",
        "fix": "Define the variable before using it.",
        "wrong_example": "print(total)",
        "correct_example": "total = 10\nprint(total)"
    },
    "SyntaxError": {
        "explanation": "Your code structure is invalid.",
        "fix": "Check missing colons, parentheses, or quotes.",
        "wrong_example": "if True print('Hello')",
        "correct_example": "if True:\n    print('Hello')"
    },
    "IndentationError": {
        "explanation": "Your code indentation is incorrect.",
        "fix": "Ensure consistent spaces/tabs.",
        "wrong_example": "def func():\nprint('Hi')",
        "correct_example": "def func():\n    print('Hi')"
    }
}
