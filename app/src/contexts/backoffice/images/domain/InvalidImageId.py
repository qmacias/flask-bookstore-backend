class InvalidImageId(Exception):

    def __init__(self, image_id: str) -> None:
        super().__init__("Invalid image id: '{0}'".format(image_id))
