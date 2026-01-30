import streamlit as st
from runner import CodeRunner
from analyzer import ErrorAnalyzer
from guide import ErrorGuide

st.title("Python Error Solver")

code_input = st.text_area("Paste your Python code here:")
uploaded_file = st.file_uploader("Upload a .py file", type="py")

if uploaded_file:
    code_input = uploaded_file.read().decode("utf-8")

if st.button("Run Code"):
    runner = CodeRunner()
    analyzer = ErrorAnalyzer()
    guide = ErrorGuide()

    error_info = runner.run_code(code_input)

    if error_info:
        st.error(f"{error_info['error_type']}: {error_info['error_message']}")
        st.info(analyzer.explain_error(error_info))
        st.success(analyzer.suggest_fix(error_info))

        # Show wrong and correct code examples
        st.subheader("❌ Wrong Code Example")
        st.code(analyzer.wrong_code(error_info), language="python")

        st.subheader("✅ Corrected Code Example")
        st.code(analyzer.correct_code(error_info), language="python")

        st.warning(guide.common_mistakes(error_info["error_type"]))
        st.info(guide.prevention_tips(error_info["error_type"]))
    else:
        st.success("✅ Code ran successfully!")
