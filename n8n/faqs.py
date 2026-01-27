FAQS = {
    "price": "Our prices start from ₹499.",
    "location": "We are located in Hyderabad.",
    "contact": "You can call us at +91-XXXXXXXXXX."
}

def lookup_faq(message: str) -> str:
    for k, v in FAQS.items():
        if k in message.lower():
            return v
    return ""
