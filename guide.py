class ErrorGuide:
    def common_mistakes(self, error_type: str):
        mistakes = {
            "NameError": "You tried to use a variable before defining it.",
            "IndentationError": "Check your spacing—Python is strict about indentation."
        }
        return mistakes.get(error_type, "No common mistake recorded.")

    def prevention_tips(self, error_type: str):
        tips = {
            "ZeroDivisionError": "Always check denominators before dividing.",
            "KeyError": "Use `.get()` when accessing dictionary keys."
        }
        return tips.get(error_type, "No prevention tip recorded.")
