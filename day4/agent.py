# -----------------------------
# STEP 1: Extract numbers
# -----------------------------
def extract_numbers(text):
    numbers = []
    words = text.split()

    for word in words:
        if word.isdigit():
            numbers.append(int(word))

    return numbers


# -----------------------------
# STEP 2: Compute average
# -----------------------------
def compute_average(numbers):
    if len(numbers) == 0:
        return 0
    return sum(numbers) / len(numbers)


# -----------------------------
# STEP 3: Generate summary
# -----------------------------
def generate_summary(avg):
    return f"The average is {avg}"


# -----------------------------
# PLANNING FUNCTION
# -----------------------------
def plan_steps(user_input):
    print("\n[PLAN] Step 1: Extract numbers")
    print("[PLAN] Step 2: Compute average")
    print("[PLAN] Step 3: Generate summary")


# -----------------------------
# MAIN AGENT
# -----------------------------
def run_agent():
    while True:
        user_input = input("You: ")

        print("\n--- AGENT START ---")

        # PLAN
        plan_steps(user_input)

        # STEP 1
        print("\n[STEP 1] Extracting numbers...")
        numbers = extract_numbers(user_input)
        print("Numbers:", numbers)

        # STEP 2
        print("\n[STEP 2] Computing average...")
        avg = compute_average(numbers)
        print("Average:", avg)

        # STEP 3
        print("\n[STEP 3] Generating summary...")
        summary = generate_summary(avg)

        # FINAL OUTPUT
        print("\n[FINAL OUTPUT]")
        print("Agent:", summary)
        print("-------------------------")


# RUN
run_agent()
