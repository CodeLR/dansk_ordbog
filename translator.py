import os
import httpx
import logging

logger = logging.getLogger(__name__)
class TranslationError(Exception):
    """Переводчик недоступен или исчерпан лимит."""


async def translate_word(word: str) -> str:
    url = "https://api.mymemory.translated.net/get"

    params = {
        "q": word,
        "langpair": "da|ru",
    }

    email = os.getenv("MYMEMORY_EMAIL")
    if email:
        params["de"] = email

    try:
        async with httpx.AsyncClient(timeout=15) as client:
            response = await client.get(url, params=params)
            if response.status_code == 429:
                logger.error("MyMemory 429 response: %s", response.text)

            response.raise_for_status()
            data = response.json()

    except (httpx.HTTPError, ValueError):
        logger.exception("MyMemory request failed")
        raise TranslationError(
            "Переводчик временно недоступен. Попробуй позже."
        )

    text = (data.get("responseData") or {}).get("translatedText") or ""

    if (
        str(data.get("responseStatus")) != "200"
        or "MYMEMORY WARNING" in text.upper()
        or not text.strip()
    ):
        logger.error(
            "MyMemory API error: status=%s, quotaFinished=%s, details=%s",
            data.get("responseStatus"),
            data.get("quotaFinished"),
            data.get("responseDetails"),
        )

        raise TranslationError(
            "Переводчик временно недоступен или исчерпан дневной лимит."
        )

    logger.info("MyMemory translation successful")

    return text

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
}

async def get_danish_article(word: str) -> str | None:
    clean_word = word.strip().lower()
    url = url = "https://" + "ordnet.dk" + "/ddo/ordbog"
    params = {"query": clean_word}

    try:
        async with httpx.AsyncClient(timeout=10.0, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url, params=params)
    except httpx.HTTPError:
        return None  # артикль не нашли, но слово всё равно можно сохранить

    if resp.status_code != 200:
        return None

    if True:

        html = resp.text

        # Проверяем, что открылась именно статья для этого слова, а не страница "слово не найдено"
        if "intetkøn" in html and "fælleskøn" not in html:
            return "et"
        if "fælleskøn" in html and "intetkøn" not in html:
            return "en"

        # Если на странице встречаются оба слова (например, в омонимах), берём первый встретившийся род основной статьи
        idx_et = html.find("substantiv, intetkøn")
        idx_en = html.find("substantiv, fælleskøn")

        if idx_et != -1 and (idx_en == -1 or idx_et < idx_en):
            return "et"
        if idx_en != -1 and (idx_et == -1 or idx_en < idx_et):
            return "en"

    return None