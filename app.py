from flask import Flask, render_template, request

app = Flask(__name__)

# Memory for learning agent (multiple domains)
memory = {
    "electronics": {},
    "programming": {},
    "mechanical": {}
}

# Learning agent function
def learning_agent(domain, user_input):
    domain_memory = memory[domain]
    user_input = user_input.lower()

    # If already learned
    if user_input in domain_memory:
        return "I remember this issue! ✅ " + domain_memory[user_input]

    else:
        # SMART RESPONSES (keyword-based)

        if domain == "electronics":
            if "no output" in user_input:
                response = "Check power supply, op-amp connections, and input signal."
            elif "noise" in user_input:
                response = "Check grounding, shielding, and filter circuits."
            else:
                response = "Check components, wiring, and voltage levels."

        elif domain == "programming":
            if "error" in user_input:
                response = "Check error message, syntax, and line number."
            elif "loop" in user_input:
                response = "Check loop condition and termination."
            else:
                response = "Check logic, syntax, and debugging steps."

        elif domain == "mechanical":
            if "overheat" in user_input:
                response = "Check cooling system and lubrication."
            elif "vibration" in user_input:
                response = "Check alignment and balance of components."
            else:
                response = "Check mechanical parts and system efficiency."

        # Store in memory
        domain_memory[user_input] = response

        return "New issue detected 🧠 Learning... Suggestion: " + response


@app.route("/", methods=["GET", "POST"])
def home():
    response = ""

    if request.method == "POST":
        domain = request.form["domain"]
        user_input = request.form["user_input"]

        response = learning_agent(domain, user_input)

    return render_template("index.html", response=response)


if __name__ == "__main__":
    app.run(debug=True, host='0.0.0.0')