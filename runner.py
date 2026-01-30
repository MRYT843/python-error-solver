import traceback

class CodeRunner:
    def run_code(self, code: str):
        try:
            exec(code, {})
            return None
        except Exception as e:
            return self.capture_error(e)

    def capture_error(self, error: Exception):
        return {
            "error_type": type(error).__name__,
            "error_message": str(error),
            "traceback": traceback.format_exc()
        }
