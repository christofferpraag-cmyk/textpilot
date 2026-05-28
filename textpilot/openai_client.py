import os
from typing import Optional

OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
USE_OPENAI = bool(OPENAI_API_KEY)

if USE_OPENAI:
    try:
        import openai
        openai.api_key = OPENAI_API_KEY
    except Exception:
        USE_OPENAI = False


MOCK_RESPONSES = {
    'improve': 'Här är en förbättrad version av din text:\n\n(Detta är ett mock-svar för test.)',
    'summarize': 'Sammanfattning:\n\n(Detta är ett mock-svar för test.)',
}


def _call_openai_chat(system: str, user_prompt: str, max_tokens: int = 300, temperature: float = 0.6) -> str:
    try:
        resp = openai.ChatCompletion.create(
            model='gpt-3.5-turbo',
            messages=[{'role': 'system', 'content': system}, {'role': 'user', 'content': user_prompt}],
            max_tokens=max_tokens,
            temperature=temperature,
        )
        return resp['choices'][0]['message']['content'].strip()
    except Exception as e:
        return f'OpenAI error: {e}'


def process_text_with_ai(text: str, mode: str = 'improve') -> str:
    """Process text either via OpenAI or return a mocked response."""
    if USE_OPENAI:
        if mode == 'summarize':
            system = 'Du är en svensktalande sammanfattningsassistent.'
            prompt = f'Sammanfatta följande text kort och koncist:\n\n{text}'
            return _call_openai_chat(system, prompt, max_tokens=200, temperature=0.3)
        else:
            system = 'Du är en svensktalande textförbättrare.'
            prompt = f'Förbättra följande text språkligt och gör den mer tydlig:\n\n{text}'
            return _call_openai_chat(system, prompt, max_tokens=700, temperature=0.7)

    # Fallback mock
    if mode == 'summarize':
        return MOCK_RESPONSES['summarize'] + '\n\n' + (text[:500] + ('...' if len(text) > 500 else ''))
    return MOCK_RESPONSES['improve'] + '\n\n' + text
