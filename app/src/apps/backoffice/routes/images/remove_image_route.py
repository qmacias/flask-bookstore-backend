import json

from flask import Blueprint, Response, request

from src.apps.backoffice.deps.BackofficeModule import container
from src.contexts.backoffice.images.application.ImageRemover import ImageRemover

from src.contexts.backoffice.images.domain.ImageNotExist import ImageNotExist
from src.contexts.backoffice.images.domain.fields.InvalidImageId import InvalidImageId

remove_image = Blueprint('remove_image', __name__)


@remove_image.route('/images/<image_id>', methods=['DELETE'])
def run(image_id):
    try:
        container.get(ImageRemover).remove(image_id)

        return Response(
            '', 200, {
                'Content-Type': 'application/json', 'Location': f'{request.url_rule.rule}'
            }
        )
    except (InvalidImageId, ImageNotExist) as e:
        return Response(
            json.dumps(str(e)), 400, {
                'Content-Type': 'application/json', 'Location': f'{request.url_rule.rule}'
            }
        )
