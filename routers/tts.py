import os
import httpx

from fastapi import APIRouter, HTTPException, Query
from fastapi.responses import Response

tts_router = APIRouter(prefix="/tts", tags=["Text to Speech"])

VOICE_ID = "PztScMkAO7oQNmgyfB6P"


@tts_router.get("/")
async def speak_word(text: str = Query(..., min_length=1, max_length=500)):
    api_key = os.getenv("ELEVENLABS_API_KEY")

    if not api_key:
        raise HTTPException(
            status_code=500,
            detail="ELEVENLABS_API_KEY не найден"
        )

    url = f"https://api.elevenlabs.io/v1/text-to-speech/{VOICE_ID}"

    headers = {
        "xi-api-key": api_key,
        "Content-Type": "application/json"
    }

    payload = {
        "text": text,
        "model_id": "eleven_multilingual_v2"
    }

    try:
        async with httpx.AsyncClient(timeout=30) as client:
            response = await client.post(
                url,
                headers=headers,
                json=payload
            )
            response.raise_for_status()

        return Response(
            content=response.content,
            media_type="audio/mpeg"
        )

    except httpx.HTTPStatusError as e:
        print("ElevenLabs error:", e.response.text)
        raise HTTPException(
            status_code=502,
            detail="Ошибка ElevenLabs"
        )

    except httpx.HTTPError as e:
        print("ElevenLabs connection error:", str(e))
        raise HTTPException(
            status_code=502,
            detail="ElevenLabs временно недоступен"
        )
