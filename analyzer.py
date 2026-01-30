from errors_map import ERROR_EXPLANATIONS

class ErrorAnalyzer:
    def detect_error(self, error_type: str):
        return ERROR_EXPLANATIONS.get(error_type, {})

    def explain_error(self, error_info: dict):
        explanation = self.detect_error(error_info["error_type"])
        return explanation.get("explanation", "No explanation available.")

    def suggest_fix(self, error_info: dict):
        explanation = self.detect_error(error_info["error_type"])
        return explanation.get("fix", "No fix available.")

    def wrong_code(self, error_info: dict):
        explanation = self.detect_error(error_info["error_type"])
        return explanation.get("wrong_example", "No wrong example available.")

    def correct_code(self, error_info: dict):
        explanation = self.detect_error(error_info["error_type"])
        return explanation.get("correct_example", "No correct example available.")
