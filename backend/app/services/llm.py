import httpx
from app.core.config import get_settings


async def generate_with_openai(message: str, context: str) -> str | None:
    settings = get_settings()
    if not settings.openai_api_key:
        return None

    headers = {
        "Authorization": f"Bearer {settings.openai_api_key}",
        "Content-Type": "application/json",
    }
    payload = {
        "model": settings.openai_model,
        "messages": [
            {
                "role": "system",
                "content": (
                    "You are Sleep Calm Premium AI, a supportive sleep and anxiety coach. "
                    "Do not diagnose. Do not encourage dependency. Suggest grounded sleep support. "
                    "Escalate immediately if user may be in danger."
                ),
            },
            {"role": "system", "content": context},
            {"role": "user", "content": message},
        ],
        "temperature": 0.6,
    }
    async with httpx.AsyncClient(timeout=20) as client:
        resp = await client.post("https://api.openai.com/v1/chat/completions", headers=headers, json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data["choices"][0]["message"]["content"]
