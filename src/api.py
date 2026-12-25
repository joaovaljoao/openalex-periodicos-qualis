import aiohttp


async def fetch_issn_from_openalex(issn):
    async with aiohttp.ClientSession() as session:
        url_base = "https://api.openalex.org/sources/issn:"
        async with session.get(url_base + issn) as response:
            return await response.json()
        
async def fetch_author_from_openalex(issn):
    async with aiohttp.ClientSession() as session:
        url_base = "https://api.openalex.org/sources/authors/"
        async with session.get(url_base + issn) as response:
            return await response.json()

# nome usado em main.py
get_data = fetch_issn_from_openalex
