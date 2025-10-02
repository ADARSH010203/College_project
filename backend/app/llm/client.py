from typing import Dict, Any, List
import json
from groq import Groq
from app.core.config import settings
from app.llm import prompts

# Import prompts
system_base_prompt = prompts.system_base_prompt
generic_analysis_prompt = prompts.generic_analysis_prompt
medicine_prompt = prompts.medicine_prompt
law_prompt = prompts.law_prompt
receipt_prompt = prompts.receipt_prompt
recipe_prompt = prompts.recipe_prompt
qa_prompt = prompts.qa_prompt

class LLMClient:
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        self.model = "moonshotai/kimi-k2-instruct-0905"
        if self.api_key:
            self.client = Groq(api_key=self.api_key)
        else:
            self.client = None
        
    def _call_llm(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Call the Groq API or return a stub response if no API key is provided
        """
        if not self.api_key or not self.client:
            # Return a stub response when no API key is provided
            return self.stub_response(messages)
        
        try:
            # Call the Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=0.1,
                max_tokens=2048
            )
            
            # Parse the response
            content = response.choices[0].message.content
            try:
                return json.loads(content)
            except json.JSONDecodeError:
                # If it's not valid JSON, return as text
                return {"text": content}
        except Exception as e:
            print(f"Error calling Groq API: {e}")
            # Fallback to stub response
            return self.stub_response(messages)
    
    def stub_response(self, messages: List[Dict[str, str]]) -> Dict[str, Any]:
        """
        Safe stub function that returns structured JSON from prompts.py few-shots
        """
        # This is a deterministic stub that returns example responses
        last_message = messages[-1]["content"]
        
        if "medicine" in last_message.lower():
            return {
                "summary": "Medicine analysis",
                
                "suggested_actions": ["Take medication as prescribed", "Complete full course"],
                "citations": ["Page 1, Line 5-10"],
                "confidence": 0.95
            }
        elif "receipt" in last_message.lower():
            return {
                "summary": "Receipt analysis",
                "entities": {"total": 123.45},
                "suggested_actions": ["Pay bill", "Contact merchant"],
                "citations": ["Page 1, Line 5-10"],
                "confidence": 0.90
            }
        else:
            return {
                "summary": "Generic document analysis",
                "entities": {"key_points": ["Point 1", "Point 2"]},
                "suggested_actions": ["Review document", "Take appropriate action"],
                "citations": ["Page 1"],
                "confidence": 0.80
            }
    
    def classify_text(self, text: str) -> Dict[str, Any]:
        """
        Classify text domain using LLM
        """
        prompt = f"{system_base_prompt}\n\nClassify the following text:\n\n{text}"
        messages = [
            {"role": "system", "content": system_base_prompt},
            {"role": "user", "content": f"Classify the following text:\n\n{text}"}
        ]
        return self._call_llm(messages)
    
    def analyze_document(self, domain: str, extract: str, captions: List[str], detections: List[str]) -> Dict[str, Any]:
        """
        Analyze document using LLM based on domain
        """
        # Select appropriate prompt based on domain
        if domain == "medicine":
            prompt_template = medicine_prompt
        elif domain == "receipt":
            prompt_template = receipt_prompt
        elif domain == "law":
            prompt_template = law_prompt
        elif domain == "recipe":
            prompt_template = recipe_prompt
        else:
            prompt_template = generic_analysis_prompt
            
        # Format prompt with inputs
        prompt = prompt_template.format(
            EXTRACT=extract,
            CAPTIONS=captions,
            DETECTIONS=detections,
            DOMAIN=domain
        )
        
        messages = [
            {"role": "system", "content": system_base_prompt},
            {"role": "user", "content": prompt}
        ]
        
        return self._call_llm(messages)
    
    def answer_question(self, context: str, question: str) -> Dict[str, Any]:
        """
        Answer question using LLM with context
        """
        prompt = qa_prompt.format(CONTEXT=context, QUESTION=question)
        messages = [
            {"role": "system", "content": system_base_prompt},
            {"role": "user", "content": prompt}
        ]
        return self._call_llm(messages)

# Create a global instance
llm_client = LLMClient()