class ImageNotExist(Exception):

    def __init__(self, image_id: str) -> None:
        super().__init__("Image with id '{0}' does not exist.".format(image_id))
