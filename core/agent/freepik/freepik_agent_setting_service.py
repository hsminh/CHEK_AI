from decouple import config
import requests
from ai.interfaces.image_agent_interface import ImageAgentInterface


class FreePikImageAgentService(ImageAgentInterface):
    def __init__(self):
        self.base_url = "https://api.freepik.com/v1"
        api_key = config('FREEPIK_API_KEY')
        if not api_key:
            raise ValueError("FREEPIK_API_KEY not found in environment variables")
            
        self.headers = {
            "Content-Type": "application/json",
            "x-freepik-api-key": api_key,
        }

    def generate_image(self, prompt: str):
        """
        generate image from prompt
        """
        payload = {
            "prompt": prompt,
            "webhook_url": "https://a1b2c3d4.ngrok-free.app/webhooks/mystic/",
            "resolution": "2k",
            "aspect_ratio": "widescreen_16_9",
            "model": "realism",
        }

        response = requests.post(
            f"{self.base_url}/ai/mystic",
            json=payload,
            headers=self.headers,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()

    def search_images(
            self,
            query: str,
            page: int = 1,
            limit: int = 20,
            order: str = "relevance",
            filters: dict = None
    ):
        """
        Find images from Freepik API
        """
        params = {
            "term": query,
            "page": page,
            "limit": limit,
            "order": order,
        }
        
        # Add filters if provided
        if filters and isinstance(filters, dict):
            params["filters"] = filters

        response = requests.get(
            f"{self.base_url}/resources",
            params=params,
            headers=self.headers,
            timeout=30,
        )
        response.raise_for_status()
        return response.json()