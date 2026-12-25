import os
import httpx
import logging
from dotenv import load_dotenv
import os


load_dotenv()
logger = logging.getLogger(__name__)

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

class TranslationError(Exception):
    """Переводчик недоступен или исчерпан лимит."""



async def translate_word(word: str) -> str:
    auth_key = os.getenv("DEEPL_AUTH_KEY")

    if not auth_key:
        raise TranslationError("Не найден ключ DeepL API.")

    url = "https://api-free.deepl.com/v2/translate"

    headers = {
        "Authorization": f"DeepL-Auth-Key {auth_key}"
    }

    payload = {
        "text": [word],
        "source_lang": "DA",
        "target_lang": "RU"
    }

    try:
        async with httpx.AsyncClient(timeout=20) as client:
            response = await client.post(
                url,
                headers=headers,
                json=payload
            )
            response.raise_for_status()
            data = response.json()

        translation = data["translations"][0]["text"]

        if not translation.strip():
            raise TranslationError("DeepL вернул пустой перевод.")

        return translation.strip()

    except TranslationError:
        raise

    except (httpx.HTTPError, ValueError, KeyError, IndexError) as e:
        logger.exception("DeepL translation failed")
        raise TranslationError(
            "Переводчик DeepL временно недоступен."
        ) from e


async def get_danish_article(word: str) -> str | None:
    clean_word = word.strip().lower()
    url = "https://ordnet.dk/ddo/ordbog"
    params = {"query": clean_word}

    try:
        async with httpx.AsyncClient(timeout=10.0, headers=HEADERS, follow_redirects=True) as client:
            resp = await client.get(url, params=params)
    except httpx.HTTPError:
        return None  # артикль не нашли, но слово всё равно можно сохранить

    if resp.status_code != 200:
        return None

  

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