from typing import Tuple

def classify_domain_by_keywords(text: str) -> Tuple[str, float]:
    """
    Classify document domain based on keywords with confidence score
    """
    # Define keyword rules for each domain
    # TODO: Expand these rules with more comprehensive keyword sets
    medicine_keywords = [
        "medication", "prescription", "dosage", "mg", "tablet", "capsule",
        "doctor", "patient", "pharmacy", "take", "times daily", "prn"
    ]
    
    receipt_keywords = [
        "receipt", "total", "subtotal", "tax", "amount", "paid", "cash",
        "credit card", "merchant", "store", "item", "price", "quantity"
    ]
    
    law_keywords = [
        "contract", "agreement", "party", "clause", "effective date",
        "termination", "liability", "warranty", "dispute", "jurisdiction"
    ]
    
    recipe_keywords = [
        "ingredients", "recipe", "cook", "bake", "servings", "prep time",
        "mix", "add", "stir", "boil", "simmer", "chop", "dice"
    ]
    
    # Count keyword matches for each domain
    scores = {
        "medicine": sum(1 for keyword in medicine_keywords if keyword.lower() in text.lower()),
        "receipt": sum(1 for keyword in receipt_keywords if keyword.lower() in text.lower()),
        "law": sum(1 for keyword in law_keywords if keyword.lower() in text.lower()),
        "recipe": sum(1 for keyword in recipe_keywords if keyword.lower() in text.lower())
    }
    
    # Find domain with highest score
    if any(score > 0 for score in scores.values()):
        # Convert to list of items for max function
        score_items = list(scores.items())
        best_domain, best_score = max(score_items, key=lambda x: x[1])
        max_possible_score = len(locals()[f"{best_domain}_keywords"])
        confidence = best_score / max_possible_score if max_possible_score > 0 else 0
        return best_domain, min(confidence, 1.0)
    
    # Default to general if no keywords match
    return "general", 0.1

def classify_domain_with_llm(text: str) -> Tuple[str, float]:
    """
    Classify document domain using LLM with fallback stub
    TODO: Replace with actual LLM implementation
    """
    # This is a placeholder implementation
    # In a real implementation, you would call an LLM to classify the text
    return "general", 0.5

def classify_domain(text: str, confidence_threshold: float = 0.3) -> Tuple[str, float]:
    """
    Classify document domain using keyword rules first, then LLM fallback
    """
    # Try keyword-based classification first
    domain, confidence = classify_domain_by_keywords(text)
    
    # If confidence is low, use LLM fallback
    if confidence < confidence_threshold:
        domain, confidence = classify_domain_with_llm(text)
    
    return domain, confidence