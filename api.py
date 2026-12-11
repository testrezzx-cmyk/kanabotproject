
import os
import time
import json
import aiohttp
import re
import unicodedata
from dotenv import load_dotenv

load_dotenv()

API_BASE = "https://tmpanel.shop/api.php"
API_TOKEN = os.getenv("API_TOKEN")

HEADERS = {
    "Authorization": f"Bearer {API_TOKEN}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

_cache = {}
CACHE_TTL = 300


async def call(action, params=None, method="GET"):
    params = dict(params or {})

    if not API_TOKEN:
        raise RuntimeError("API_TOKEN табылмады")

    timeout = aiohttp.ClientTimeout(total=30)

    async with aiohttp.ClientSession(
        headers=HEADERS,
        timeout=timeout
    ) as s:

        if method == "GET":
            params["action"] = action
            request = s.get(API_BASE, params=params)

        else:
            params["action"] = action
            request = s.post(API_BASE, json=params)

        async with request as r:
            print("API ACTION:", action)
            print("API STATUS:", r.status)

            body = await r.text()

            try:
                data = json.loads(body)
            except json.JSONDecodeError:
                raise RuntimeError(
                    f"API JSON қайтармады. HTTP: {r.status}"
                )

            if r.status >= 400 or not data.get("ok", False):
                raise RuntimeError(
                    data.get("error", "API қатесі")
                )

            return data


async def cached(action):
    now = time.time()

    if action in _cache:
        timestamp, data = _cache[action]

        if now - timestamp < CACHE_TTL:
            return data

    data = await call(action)
    _cache[action] = (now, data)

    return data


async def get_products():
    response = await cached("plans")
    data = response.get("data", {})

    if isinstance(data, list):
        plans = data
    elif isinstance(data, dict):
        plans = data.get("plans")
        if plans is None:
            plans = data.get("products")
        if not isinstance(plans, list):
            raise RuntimeError("API plans тізімі табылмады")
    else:
        raise RuntimeError("API форматы белгісіз")

    result = []

    for p in plans:
        if not p.get("api_enabled"):
            continue

        name = unicodedata.normalize(
            "NFKC", p["product_name"]
        )

        duration = unicodedata.normalize(
            "NFKC", p["duration_name"]
        )

        validity = 0
        unit = ""

        match = re.search(
            r"(\d+)\s*(hour|day|month|year)",
            duration.lower()
        )

        if match:
            validity = int(match.group(1))
            unit = match.group(2)

            if unit == "hour" and validity % 24 == 0:
                validity //= 24
                unit = "day"

            if unit == "year":
                validity *= 365
                unit = "day"

        result.append({
            "product_id": int(p["product_id"]),
            "product_name": name,
            "variant_id": int(p["plan_id"]),
            "variant_name": duration,
            "price": float(p["reseller_usd"]),
            "currency": "USD",
            "validity": validity,
            "validity_unit": unit,
            "in_stock": int(p.get("stock_available") or 0),
            "unlimited": False
        })

    return result
async def generate(vid, qty=1, android_id=None):
    body = {
        "plan_id": int(vid),
        "quantity": int(qty)
    }

    if android_id:
        body["android_id"] = android_id

    return await call("generate_key", body, "POST")
