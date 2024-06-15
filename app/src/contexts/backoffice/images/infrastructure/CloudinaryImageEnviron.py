from dotenv import load_dotenv

from src.contexts.backoffice.shared.infrastructure.environ.EnvironLector import EnvironLector
from src.contexts.backoffice.shared.infrastructure.environ.EnvironVariable import EnvironVariable

load_dotenv(verbose=True)


class CloudinaryImageEnviron:

    @staticmethod
    def create() -> 'CloudinaryImageEnviron':
        environ = CloudinaryImageEnviron(
            cloud_name=EnvironLector.get(EnvironVariable.CLOUDINARY_CLOUD_NAME),
            api_key=EnvironLector.get(EnvironVariable.CLOUDINARY_API_KEY),
            api_secret=EnvironLector.get(EnvironVariable.CLOUDINARY_API_SECRET),
            secure=EnvironLector.get(EnvironVariable.CLOUDINARY_SECURE, parser=bool),
        )

        return environ

    def __init__(self, cloud_name, api_key, api_secret, secure) -> None:
        self.cloud_name = cloud_name
        self.api_key = api_key
        self.api_secret = api_secret
        self.secure = secure

