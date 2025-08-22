import aiohttp
import discord
import requests

class LMSet:
    def __init__(self, lmclient: discord.Client, token: str, legacyurl: bool = False):
        if not isinstance(lmclient, discord.Client):
            raise TypeError("Something went wrong: lmclient must be a discord.Client instance.")
        if not isinstance(token, str) or not token:
            raise ValueError("Something went wrong: Invalid token provided.")

        self.client = lmclient
        self.token = token

        if legacyurl:
            self.base_url = 'https://lm.cpdv.net'
        else:
            self.base_url = 'https://botlist.app'

    async def post_stats(self, guilds: int):
        if self.client.user is None:
            raise ValueError("Something went wrong: Client user is null.")
        bot_id = str(self.client.user.id)

        if not isinstance(guilds, int):
            raise TypeError("Something went wrong: guilds must be an integer.")

        payload = {
            'guilds': guilds,
        }
        headers = {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': self.token,
        }

        async with aiohttp.ClientSession() as session:
            try:
                async with session.post(f'{self.base_url}/{bot_id}/post', json=payload, headers=headers) as response:
                    response.raise_for_status()
                    data = await response.json()
                    return data.get('message')
            except aiohttp.ClientResponseError as error:
                print("Something went wrong:")
                print(f"HTTP Error {error.status}: {error.message}")
                print(f"URL: {error.url}")
                return None
            except Exception as error:
                print(f"Something went wrong: {error}")
                return None
