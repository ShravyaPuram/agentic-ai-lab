# -----------------------------
# TOOL 1: Calculator
# -----------------------------
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error in calculation"


# -----------------------------
# TOOL 2: Weather (Mocked)
# -----------------------------
def weather(city):
    return f"Weather in {city} is sunny 🌤 (mock data)"


# -----------------------------
# TOOL 3: Summarizer
# -----------------------------
def summarize(text):
    return text[:50] + "..."
