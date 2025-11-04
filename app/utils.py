import re

def format_scope_summary(text):
    """
    Cleans and formats GPT output for display in Streamlit.
    """
    # Basic cleanup: remove redundant spacing
    text = re.sub(r'\n{3,}', '\n\n', text.strip())
    # Ensure markdown headers render well
    if not text.startswith("#"):
        text = "## Project Scope Summary\n\n" + text
    return text

