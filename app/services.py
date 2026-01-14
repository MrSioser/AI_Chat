import os
import openai
from dotenv import load_dotenv

load_dotenv()
OPENAI_MODEL = os.getenv("OPENAI_MODEL")

if not OPENAI_MODEL:
    raise RuntimeError("OPENAI_MODEL is not set in .env")

aclient = openai.AsyncOpenAI(api_key=os.getenv("OPENAI_API_KEY"))

PRICING = {
    "gpt-4o": {
        "input": 0.0025,  
        "output": 0.01   
    },
    "gpt-3.5-turbo": {    
        "input": 0.0005,  
        "output": 0.0015  
    },
    "gpt-4o-mini": {      
        "input": 0.00015, 
        "output": 0.0006  
    }
}

def calculate_cost(model, prompt_tokens, completion_tokens):
    prices = PRICING[model]
    
    if OPENAI_MODEL not in PRICING:
        raise RuntimeError(
        f"Pricing for model '{OPENAI_MODEL}' is not defined"
    )


    input_cost = (prompt_tokens / 1000) * prices["input"]
    output_cost = (completion_tokens / 1000) * prices["output"]

    return {
        "input_cost": input_cost,
        "output_cost": output_cost,
        "total_cost": input_cost + output_cost
    }

async def get_ai_response(messages_history):
    try:
        response = await aclient.chat.completions.create(
            model=OPENAI_MODEL,
            messages=messages_history,
            temperature=0.7
        )

        answer_text = response.choices[0].message.content
        usage = response.usage

        cost = calculate_cost(
            OPENAI_MODEL, 
            usage.prompt_tokens, 
            usage.completion_tokens
        )
        
        return {
            "content": answer_text,
            "prompt_tokens": usage.prompt_tokens,
            "completion_tokens": usage.completion_tokens,
            "input_cost": cost["input_cost"],
            "output_cost": cost["output_cost"],
            "total_cost": cost["total_cost"],
        }

        
    except Exception as e:
        raise RuntimeError(f"OpenAI error: {e}")
