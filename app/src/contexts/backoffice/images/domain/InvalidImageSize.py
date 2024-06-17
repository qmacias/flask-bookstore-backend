class InvalidImageSize(Exception):

    def __init__(self, image_size: int) -> None:
        super().__init__('Invalid image size: {0}'.format(image_size))
