from datetime import datetime   # used to get current date

# -----------------------------
# 1. INPUT HANDLER
# -----------------------------
def handle_input():
    user_input = input("You: ")
    return user_input.lower()   # convert to lowercase for easy matching


# -----------------------------
# 2. DECISION LOGIC
# -----------------------------
def decide_intent(user_input):
    if "calculate" in user_input:
        return "calculate"
    elif "date" in user_input:
        return "date"
    elif "hello" in user_input:
        return "greeting"
    else:
        return "unknown"


# -----------------------------
# 3. ACTION EXECUTION
# -----------------------------
def perform_action(intent, user_input):
    
    # 🔹 CALCULATOR
    if intent == "calculate":
        try:
            expression = user_input.replace("calculate", "")
            result = eval(expression)   # evaluates math expression
            return f"Result = {result}"
        except:
            return "Invalid calculation"

    # 🔹 DATE
    elif intent == "date":
        return f"Current date & time: {datetime.now()}"

    # 🔹 GREETING
    elif intent == "greeting":
        return "Hello! 😊 How can I help you?"

    # 🔹 UNKNOWN
    else:
        return "Sorry, I didn't understand."


# -----------------------------
# MAIN AGENT LOOP
# -----------------------------
def run_agent():
    while True:
        user_input = handle_input()
        intent = decide_intent(user_input)
        response = perform_action(intent, user_input)

        print("Agent:", response)


# Run the agent
run_agent()
