from flask import Blueprint, request, Response

from src.apps.backoffice.backend.images.ImageProviders import container
from src.contexts.backoffice.images.application.ImageUploader import ImageUploader

upload_image = Blueprint('upload_image', __name__)


@upload_image.route('/images/<image_id>', methods=['PUT'])
def run(image_id):
    data = request.stream.read()

    container.get(ImageUploader).upload(id=image_id, stream=data)

    return Response(
        '', 200, {
            'Content-Type': 'application/json', 'Location': f'/images/{image_id}'
        }
    )
