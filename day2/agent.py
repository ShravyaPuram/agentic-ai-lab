import tools   # import tools file


# -----------------------------
# DECISION LOGIC
# -----------------------------
def decide_tool(user_input):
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
        user_input = input("You: ").lower()

        tool = decide_tool(user_input)

        # 🔹 CALL TOOL BASED ON DECISION
        if tool == "calculator":
            expression = user_input.replace("calculate", "")
            result = tools.calculator(expression)
            print("Agent:", result)

        elif tool == "weather":
            city = user_input.split()[-1]
            result = tools.weather(city)
            print("Agent:", result)

        elif tool == "summarize":
            text = user_input.replace("summarize", "")
            result = tools.summarize(text)
            print("Agent:", result)

        else:
            print("Agent: I don't understand.")


# Run
run_agent()
