from fastapi import FastAPI, HTTPException
import httpx

API_URL = "https://uselessfacts.jsph.pl/api/v2/facts/random"

app = FastAPI()


@app.get("/")
async def get_useless_fact() -> dict[str, str]:
    try:
        async with httpx.AsyncClient(timeout=10) as client:
            response = await client.get(API_URL)
            response.raise_for_status()
    except httpx.HTTPError as exc:
        raise HTTPException(status_code=502, detail="Upstream API error") from exc

    data = response.json()
    text = data.get("text")
    if not text:
        raise HTTPException(status_code=502, detail="Upstream API missing text")

    return {"text": text}
