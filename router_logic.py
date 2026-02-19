def analyze_prompt(prompt: str):
    prompt = prompt.lower()

    if "calculate" in prompt:
        expression = prompt.replace("calculate", "").strip()
        return ("calculator", expression)

    if "remember" in prompt and "is" in prompt:
        parts = prompt.replace("remember", "").strip().split("is")
        key = parts[0].strip()
        value = parts[1].strip()
        return ("memory_save", key, value)

    if "what is" in prompt:
        key = prompt.replace("what is", "").strip()
        return ("memory_read", key)

    return ("unknown",)
