import os
from config import settings

class LLMClient:
    def __init__(self):
        self.provider = settings.llm_provider.lower()
        
    async def generate_json(self, prompt: str) -> str:
        """
        Calls the selected LLM provider and returns a JSON string response.
        This is a placeholder wrapper that mocks the implementation.
        """
        if self.provider == "openai":
            if not settings.openai_api_key:
                raise ValueError("OPENAI_API_KEY is not set.")
            return await self._call_openai(prompt)
            
        elif self.provider == "anthropic":
            if not settings.anthropic_api_key:
                raise ValueError("ANTHROPIC_API_KEY is not set.")
            return await self._call_anthropic(prompt)
            
        elif self.provider == "groq":
            if not settings.groq_api_key:
                raise ValueError("GROQ_API_KEY is not set.")
            return await self._call_groq(prompt)
            
        else:
            raise ValueError(f"Unsupported LLM provider: {self.provider}")

    async def _call_openai(self, prompt: str) -> str:
        # Mock OpenAI Implementation
        # In production:
        # import openai
        # client = openai.AsyncOpenAI(api_key=settings.openai_api_key)
        # response = await client.chat.completions.create(..., response_format={"type": "json_object"})
        # return response.choices[0].message.content
        return self._mock_response()

    async def _call_anthropic(self, prompt: str) -> str:
        # Mock Anthropic Implementation
        # In production:
        # import anthropic
        # client = anthropic.AsyncAnthropic(api_key=settings.anthropic_api_key)
        # response = await client.messages.create(...)
        # return response.content[0].text
        return self._mock_response()

    async def _call_groq(self, prompt: str) -> str:
        # Mock Groq Implementation
        # In production:
        # import groq
        # client = groq.AsyncGroq(api_key=settings.groq_api_key)
        # response = await client.chat.completions.create(...)
        # return response.choices[0].message.content
        return self._mock_response()

    def _mock_response(self) -> str:
        """Fallback mock response for local testing without API keys."""
        return '''
        {
            "title": "Review the latest AI design docs",
            "owner": "Engineering Team",
            "due_date": "2026-05-20",
            "priority": "high",
            "rationale": "Mentioned as a critical blocker in the team sync."
        }
        '''

llm_client = LLMClient()
