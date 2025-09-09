import yaml
import os
import json


from aiohttp import ClientSession, ClientResponse


class TokenManager:
    async def _init(self, access_token=None, save_token=False):
        """Initialize the Token Manager."""
        self.cache_location = os.path.join(os.getcwd(), "poka.yaml")
        if not access_token:
            await self.fetch_access_token()
        else:
            self.access_token = access_token
        if save_token:
            await self.save_access_token()

    async def fetch_access_token(self):
        try:
            with open(self.cache_location) as file:
                token_info = yaml.full_load(file)
            self.access_token = token_info["access_token"]
        except FileNotFoundError:
            raise ValueError(
                "No access token in poka.yaml, or file is corrupted or missing."
            )

    async def save_access_token(self):
        with open(self.cache_location, "w") as file:
            yaml.dump(
                {"access_token": self.access_token,}, file,
            )

    async def is_token_valid(self):
        return True

    async def is_token_expired(self):
        return False

    async def is_refresh_token_valid(self):
        return True

    async def refresh_access_token(self):
        pass
