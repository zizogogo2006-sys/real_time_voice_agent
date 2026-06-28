def generate_response(user_text: str) -> str:
    # In a real app, this connects to OpenAI Realtime API. 
    # For portfolio demonstration, we mock the logic.
    user_text = user_text.lower()
    if "book" in user_text:
        return "I can help you book an appointment. What time works for you?"
    elif "inventory" in user_text:
        return "Let me check the database. We currently have 100 widgets in stock."
    else:
        return "Hello! How can I assist you today?"
