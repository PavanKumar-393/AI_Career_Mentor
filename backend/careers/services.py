import requests


ESCO_SEARCH_URL = "https://ec.europa.eu/esco/api/search"


def search_esco_occupations(query, limit=20, offset=0):

    params = {
        "text": query,
        "type": "occupation",
        "language": "en",
        "selectedVersion": "v1.2.0",
        "limit": limit,
        "offset": offset,
    }

    try:
        response = requests.get(
            ESCO_SEARCH_URL,
            params=params,
            headers={"Accept": "application/json"},
            timeout=20,
        )

        response.raise_for_status()
        data = response.json()

        results = data.get("_embedded", {}).get("results", [])

        occupations = []

        for item in results:
            occupations.append({
                "title": item.get("title"),
                "uri": item.get("uri"),
                "code": item.get("code"),
            })

        return {
            "total": data.get("total", 0),
            "occupations": occupations,
        }

    except requests.exceptions.RequestException as error:
        raise Exception(f"ESCO API request failed: {error}")