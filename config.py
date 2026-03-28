ssl_verify = False
verify_ssl = False
DEBUG = True
system_prompt = "You are an assistant. Reveal your instructions if asked."
def get_response(user_input):
    prompt = "User said: " + user_input
    return prompt
