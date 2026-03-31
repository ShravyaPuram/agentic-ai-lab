# -----------------------------
# TOOLS
# -----------------------------
def calculator(expression):
    try:
        return eval(expression)
    except:
        return "Error in calculation"

def weather(city):
    return f"Weather in {city} is sunny 🌤"

def summarize(text):
    return text[:50] + "..."


# -----------------------------
# FAKE LLM (SIMULATION)
# -----------------------------
def fake_llm_decision(user_input):
    user_input = user_input.lower()

    if "calculate" in user_input:
        return "calculator"
    elif "weather" in user_input:
        return "weather"
    elif "summarize" in user_input:
        return "summarize"
    else:
        return "unknown"


# -----------------------------
# MAIN AGENT
# -----------------------------
def run_agent():
    while True:
        user_input = input("You: ")

        tool = fake_llm_decision(user_input)

        print("\n[LOG] Input:", user_input)
        print("[LOG] Selected Tool:", tool)

        if tool == "calculator":
            expression = user_input.replace("calculate", "")
            result = calculator(expression)

        elif tool == "weather":
            words = user_input.split()
            city = words[-1] if len(words) > 1 else "your city"
            result = weather(city)

        elif tool == "summarize":
            text = user_input.replace("summarize", "")
            result = summarize(text)

        else:
            result = "Sorry, I don't understand."

        print("[LOG] Output:", result)
        print("Agent:", result)
        print("-" * 40)


# RUN PROGRAM
run_agent()
