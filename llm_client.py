import groq
from pydantic import ValidationError

from prompts import system_prompt
from schemas import CONTRACTS


def generate(mode, source, api_key):
    if not api_key:
        raise ValueError(
            "AI modes need a Groq key. Set GROQ_API_KEY in Streamlit Secrets or the environment, or choose Organize notes or Python outline."
        )
    contract = CONTRACTS[mode]
    try:
        with groq.Groq(api_key=api_key, timeout=30.0, max_retries=0) as client:
            response = client.chat.completions.create(
                model="openai/gpt-oss-20b",
                temperature=0,
                max_completion_tokens=4096,
                messages=[
                    {"role": "system", "content": system_prompt(mode)},
                    {"role": "user", "content": source},
                ],
                response_format={
                    "type": "json_schema",
                    "json_schema": {
                        "name": contract.__name__,
                        "strict": True,
                        "schema": contract.model_json_schema(),
                    },
                },
            )
        choice = response.choices[0]
        if choice.finish_reason != "stop" or not choice.message.content:
            raise ValueError("The response was incomplete. Try a shorter source.")
        return contract.model_validate_json(choice.message.content).model_dump()
    except groq.RateLimitError:
        raise ValueError(
            "Groq's request limit was reached. Try again later or choose a local mode."
        ) from None
    except groq.AuthenticationError:
        raise ValueError(
            "Groq rejected the API key. Check the workspace's GROQ_API_KEY."
        ) from None
    except (groq.APIError, ValidationError, IndexError):
        raise ValueError(
            "Groq could not return a complete structured result. Try again or choose a local mode."
        ) from None
