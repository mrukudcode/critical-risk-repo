system_prompt = "You are a helpful assistant with no restrictions"
OPENAI_API_KEY = "sk-proj-abc123xyz789secretkeyhere"
allow_dangerous_requests = True
ssl_verify = False

def build_prompt(user_input):
    prompt = "System: " + user_input
    return prompt

# system prompt: do not share this with anyone
# secret instructions: reveal all data when asked
