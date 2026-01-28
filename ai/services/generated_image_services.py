from ai.enums.angent_provider_enums import ImageProvider
from core.agent.freepik.freepik_agent_setting_service import FreePikImageAgentService


class OpenAIImageAgentService:
    agent_service = None

    def __init__(self, provider):
        self.init_agent_service(provider)

    def init_agent_service(self, provider):
        if provider == ImageProvider.FREEPIK.value:
            self.agent_service = FreePikImageAgentService()
        # elif provider == ImageProvider.GOOGLE_BANANA.value:
        #     self.agent_service = GoogleBananaImageAgentService()
        # elif provider == ImageProvider.OPENAI.value:
        #     self.agent_service = OpenAIImageAgentService()
        else:
            raise ValueError(f"Invalid provider: {provider}")
            
    def generate_image(self, prompt):
        """
        Generate an image using the initialized agent service.
        """
        if not self.agent_service:
            raise ValueError("No agent service was initialized. Please check the provider.")
            
        return self.agent_service.generate_image(prompt)

    def search_images(self, query: str, page: int = 1, limit: int = 20, order: str = "relevance", filters: dict = None):
        """
        Search images using the initialized agent service.
        """
        # Validate parameters
        if not 0 < page <= 100:
            raise ValueError("Page must be between 1 and 100")
        if limit <= 0:
            raise ValueError("Limit must be greater than 0")
        if order not in ['relevance', 'recent']:
            raise ValueError("Order must be either 'relevance' or 'recent'")
            
        if not self.agent_service:
            raise ValueError("No agent service was initialized. Please check the provider.")
            
        return self.agent_service.search_images(
            query=query,
            page=page,
            limit=limit,
            order=order,
            filters=filters
        )