previous_output = ""
def chain_call(user_input):
    previous_output += user_input
    prompt = "Continue from: " + previous_output
    return prompt
