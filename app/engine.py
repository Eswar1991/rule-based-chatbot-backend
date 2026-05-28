from app.rules import RULES

def get_rule_based_response(message: str):
    normalized = message.lower().strip()

    debug_steps = [
        {"step": "received_message", "details": message},
        {"step": "normalized_message", "details": normalized},
    ]

    for rule in RULES:
        matched_keywords = [kw for kw in rule["keywords"] if kw in normalized]
        if matched_keywords:
            debug_steps.append({
                "step": "matched_rule",
                "details": f'{rule["name"]} via keywords: {", ".join(matched_keywords)}'
            })
            return {
                "answer": rule["response"],
                "backend_type": "rule_based",
                "debug": {
                    "matched_rule": rule["name"],
                    "matched_keywords": matched_keywords,
                    "steps": debug_steps
                }
            }

    debug_steps.append({
        "step": "fallback",
        "details": "No keywords matched"
    })

    return {
        "answer": "Sorry, I can only answer questions about hours, pricing, or support.",
        "backend_type": "rule_based",
        "debug": {
            "matched_rule": None,
            "matched_keywords": [],
            "steps": debug_steps
        }
    }