from abc import ABC


class ImageAgentInterface(ABC):
    # def init_vendor_setting(self, ):


    def generate_image(self, prompt: str) -> str:
        """
        return image url or image id
        """
        pass

    def search_images(self, query: str, page: int = 1, per_page: int = 20, order: str = "relevant"):
        """
        Search images using the initialized agent service.
        """
        pass