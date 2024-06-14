from flask import Blueprint, Response

from src.apps.backoffice.images.ImageProviders import container
from src.contexts.backoffice.images.application.ImageRemover import ImageRemover

remove_image = Blueprint('remove_image', __name__)


@remove_image.route('/images/<image_id>', methods=['DELETE'])
def run(image_id):
    container.get(ImageRemover).remove(id=image_id)

    return Response(
        '', 200, {
            'Content-Type': 'application/json', 'Location': f'/images/{image_id}'
        }
    )
