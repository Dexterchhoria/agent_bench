"""LLM integration module for OpenRouter API calls."""
from openai import OpenAI
from config import OPENROUTER_API_KEY

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY,
)

def call_llm(prompt, model):
    """Call LLM with given prompt and model.

    Args:
        prompt: The prompt text to send to the LLM.
        model: The model identifier to use.

    Returns:
        String containing the LLM response.
    """
    response = client.chat.completions.create(
        model=model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.2,
        max_tokens=300
    )
    return response.choices[0].message.content
