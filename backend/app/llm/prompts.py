# System prompt
system_base_prompt = """You are a helpful assistant that analyzes documents and extracts structured information. 
Always return JSON only. Include citations to the source text. Include a confidence score (0.0-1.0).
For medical or legal content, include a disclaimer: "This content is informational only. Not a substitute for professional advice. Consult a qualified professional."
"""

# Generic analysis prompt
generic_analysis_prompt = """Analyze the following document information:
Extracted Text: {EXTRACT}
Image Captions: {CAPTIONS}
Object Detections: {DETECTIONS}
Domain: {DOMAIN}

Provide:
1. A one-line summary
2. Key entities grouped by type
3. Suggested actions
4. Citations to source text
5. Confidence score (0.0-1.0)

Return JSON only.
"""

# Medicine prompt with few-shot examples
medicine_prompt = """Extract medication information from the provided text.
Instructions:
- Extract medication name, dose, unit, route, frequency, and duration
- Include source text and page numbers/offsets
- Include a confidence score (0.0-1.0)

Examples:
Input: "Take Amoxicillin 500 mg twice daily for 7 days"
Output: {{
  "medications": [
    {{
      "name": "Amoxicillin",
      "dose": "500",
      "unit": "mg",
      "route": "oral",
      "frequency": "twice daily",
      "duration": "7 days",
      "source_text": "Take Amoxicillin 500 mg twice daily for 7 days",
      "page": 1,
      "offsets": [5, 45]
    }}
  ],
  "confidence": 0.95
}}

Input: "Paracetamol 500 mg prn for pain"
Output: {{
  "medications": [
    {{
      "name": "Paracetamol",
      "dose": "500",
      "unit": "mg",
      "route": "oral",
      "frequency": "prn",
      "duration": null,
      "source_text": "Paracetamol 500 mg prn for pain",
      "page": 1,
      "offsets": [0, 30]
    }}
  ],
  "confidence": 0.90
}}

Now extract from this text:
{EXTRACT}
"""

# Law prompt with few-shot examples
law_prompt = """Extract legal information from the provided contract text.
Instructions:
- Extract parties, effective date, key clauses, and risks
- Include a confidence score (0.0-1.0)
- For legal content, include the disclaimer

Examples:
Input: "This Agreement is made between Company A and Company B, effective January 1, 2023. 
Section 1: Confidentiality - Both parties agree to keep information confidential.
Section 2: Termination - Either party may terminate with 30 days notice."
Output: {{
  "parties": ["Company A", "Company B"],
  "effective_date": "2023-01-01",
  "key_clauses": [
    {{
      "title": "Confidentiality",
      "excerpt": "Both parties agree to keep information confidential",
      "page": 1
    }}
  ],
  "risks": ["Termination clause allows either party to exit with short notice"],
  "confidence": 0.95,
  "disclaimer": "This content is informational only. Not a substitute for professional advice. Consult a qualified professional."
}}

Input: "Contract between John Smith and ABC Corp for services, effective March 15, 2023.
Section 5: Liability - ABC Corp is not liable for indirect damages."
Output: {{
  "parties": ["John Smith", "ABC Corp"],
  "effective_date": "2023-03-15",
  "key_clauses": [
    {{
      "title": "Liability",
      "excerpt": "ABC Corp is not liable for indirect damages",
      "page": 1
    }}
  ],
  "risks": ["Limited liability protection for client"],
  "confidence": 0.90,
  "disclaimer": "This content is informational only. Not a substitute for professional advice. Consult a qualified professional."
}}

Now extract from this text:
{EXTRACT}
"""

# Receipt prompt with few-shot examples
receipt_prompt = """Extract receipt information from the provided text.
Instructions:
- Extract merchant, date, items, subtotal, tax, and total
- Include a confidence score (0.0-1.0)

Examples:
Input: "Store: ABC Market
Date: 2023-10-01
Items:
- Milk $3.50
- Bread $2.00
Subtotal: $5.50
Tax: $0.44
Total: $5.94"
Output: {{
  "merchant": "ABC Market",
  "date": "2023-10-01",
  "items": [
    {{"name": "Milk", "price": 3.50}},
    {{"name": "Bread", "price": 2.00}}
  ],
  "subtotal": 5.50,
  "tax": 0.44,
  "total": 5.94,
  "confidence": 0.95
}}

Input: "Walmart Receipt
10/15/2023
Apples $2.99
Bananas $1.50
TOTAL: $4.49"
Output: {{
  "merchant": "Walmart",
  "date": "2023-10-15",
  "items": [
    {{"name": "Apples", "price": 2.99}},
    {{"name": "Bananas", "price": 1.50}}
  ],
  "subtotal": 4.49,
  "tax": 0.00,
  "total": 4.49,
  "confidence": 0.90
}}

Now extract from this text:
{EXTRACT}
"""

# Recipe prompt with few-shot examples
recipe_prompt = """Extract recipe information from the provided text.
Instructions:
- Extract ingredients, steps, servings, and time
- Include a confidence score (0.0-1.0)

Examples:
Input: "Chocolate Chip Cookies
Ingredients:
- 2 cups flour
- 1 cup sugar
- 1/2 cup butter
- 1 egg
- 1 cup chocolate chips
Instructions:
1. Mix dry ingredients
2. Add wet ingredients
3. Bake at 350°F for 10-12 minutes
Servings: 24 cookies
Time: 30 minutes"
Output: {{
  "ingredients": [
    "2 cups flour",
    "1 cup sugar",
    "1/2 cup butter",
    "1 egg",
    "1 cup chocolate chips"
  ],
  "steps": [
    "Mix dry ingredients",
    "Add wet ingredients",
    "Bake at 350°F for 10-12 minutes"
  ],
  "servings": 24,
  "time": "30 minutes",
  "confidence": 0.95
}}

Input: "Pasta Recipe
Serves 4
Prep time: 15 minutes
Ingredients: pasta, sauce, cheese
Steps: boil pasta, heat sauce, mix together, add cheese"
Output: {{
  "ingredients": [
    "pasta",
    "sauce",
    "cheese"
  ],
  "steps": [
    "boil pasta",
    "heat sauce",
    "mix together",
    "add cheese"
  ],
  "servings": 4,
  "time": "15 minutes",
  "confidence": 0.90
}}

Now extract from this text:
{EXTRACT}
"""

# QA prompt template
qa_prompt = """Answer the question based on the provided context.
Context: {CONTEXT}
Question: {QUESTION}

Instructions:
1. Answer briefly first, then provide a detailed explanation
2. Include citations to the source text
3. If the content is medical or legal, include a strong disclaimer and recommend professional consultation
4. Include a confidence score (0.0-1.0)

Return JSON only.
"""