"""IsThereAnyDeal (ITAD) API requests.

Fetches latest video game deals from the ITAD API and normalizes
the raw response into a flat list of deal dicts.

Also resolves the deals URL by following redirect chain to get the final URL
(url of the shop).

Used by deals service for notifies all member of the guild with the news discounts.

© by hassanpacary
"""

# --- Standard library ---
import logging

# --- Third_party
import aiohttp

# --- Internal ---
from bot.core import environment

# --- Constants ---
_ITAD_API_URL: str = "https://api.isthereanydeal.com/deals/v2"


async def _fetch_raw_deals(country: str, api_filter: str) -> dict:
    """Fetches raw deals data from the ITAD API.

    Args:
         country: The country to use for deals.
         api_filter: The filter to use for deals.

    Returns:
        The raw API response as a dict, or an empty dict on failure.
    """
    params = {
        "key": environment.get_env_var("ITAD_API_KEY"),
        "country": country,
        "filter": api_filter,
    }

    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url=_ITAD_API_URL, params=params) as resp:
                return await resp.json()
    except aiohttp.ClientError as e:
        logging.error("Failed to fetch deals from ITAD: %s", e)
        return {}


async def _resolve_deal_url(url: str) -> str:
    """Resolves a deal URL by following redirects to get the final URL.

    Args:
        url: The raw deal URL to resolve.

    Returns:
        The final resolved URL as a string, or first url on failure.
    """
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(url=url, allow_redirects=True) as resp:
                return str(resp.url.with_query(None).with_fragment(None))
    except aiohttp.ClientError as e:
        logging.warning("Failed to resolve URL %s: %s", url, e)
        return url


# --- Exposed functions ---


async def fetch_deals(country: str, api_filter: str) -> list[dict]:
    """Fetches current deals from ITAD and normalizes them into a flat list.

    Calls the ITAD API with the configured filters and maps each raw
    deal entry into a normalized dict with consistent key names.

    The shop URL field call _resolve_deal_url for get the final redirect
    destination url, the direct shop URL and not the deal URL, to bypass trackers.

    Args:
        country: The country to use for deals.
        api_filter: The filter to use for deals.

    Returns:
        A list of normalized deal dicts, or an empty list if the API returns no data.
    """

    data = await _fetch_raw_deals(country=country, api_filter=api_filter)



    return [
        {
            "id": deal["id"],
            "title": deal["title"],
            "type": deal["type"],
            "assets": deal["assets"],
            "deal": {
                "shop": deal["deal"]["shop"],
                "new_price": deal["deal"]["price"]["amount"],
                "old_price": deal["deal"]["regular"]["amount"],
                "pourcent": deal["deal"]["cut"],
                "historyLow": (deal["deal"].get("storeLow") or {}).get("amount"),
                "limit_date": deal["deal"]["expiry"],
                "url": await _resolve_deal_url(deal["deal"]["url"]),
            },
        }
        for deal in data.get("list", [])
    ]
