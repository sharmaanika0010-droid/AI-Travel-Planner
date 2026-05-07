import random

def travel_chat(user_input):

    user_input = user_input.lower()

    if "budget" in user_input and "low" in user_input:
        return "👉 Try Rishikesh, Manali, Ooty for low budget trips"

    if "romantic" in user_input:
        return "💕 Try Maldives, Paris, Bali for romantic trips"

    if "beach" in user_input:
        return "🏖 Goa, Thailand, Bali are best beach destinations"

    if "adventure" in user_input:
        return "🏔 Ladakh, Rishikesh, Switzerland are best for adventure"

    return "🤖 I can help with travel planning. Try: budget, romantic, beach, adventure"