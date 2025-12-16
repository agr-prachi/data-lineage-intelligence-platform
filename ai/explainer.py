import os
from openai import OpenAI
from models.lineage_model import AIImpactResult
from ai.prompts import SYSTEM_PROMPT, build_impact_prompt
from ai.safety import safe_fallback

MODEL_NAME = "openai/gpt-4o-mini"

def get_client():
    api_key = os.getenv("OPENROUTER_API_KEY")
    if not api_key:
        return None

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
        default_headers={
            "HTTP-Referer": "http://localhost",
            "X-Title": "DLIP Capstone MVP"
        }
    )


def explain_impact(ctx) -> AIImpactResult:
    client = get_client()
    if client is None:
        return safe_fallback(ctx)

    try:
        prompt = build_impact_prompt(ctx)

        resp = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2
        )

        text = resp.choices[0].message.content.strip()

        return AIImpactResult(
            summary=text,
            affected_entities=ctx.downstream,
            confidence=0.6,
            warnings=[]
        )

    except Exception:
        return safe_fallback(ctx)
