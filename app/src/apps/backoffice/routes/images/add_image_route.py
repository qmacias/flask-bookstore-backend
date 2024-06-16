import json

from flask import Blueprint, request, Response

from src.apps.backoffice.deps.BackofficeModule import container
from src.contexts.backoffice.images.application.ImageAdder import ImageAdder

from src.contexts.backoffice.images.domain.fields.InvalidImageId import InvalidImageId
from src.contexts.backoffice.images.domain.fields.InvalidImageSize import InvalidImageSize

add_image = Blueprint('add_image', __name__)


@add_image.route('/images/<image_id>', methods=['PUT'])
def run(image_id):
    try:
        data = request.stream.read()

        container.get(ImageAdder).add(image_id, data)

        return Response(
            '', 200, {
                'Content-Type': 'application/json', 'Location': f'{request.url_rule.rule}'
            }
        )
    except (InvalidImageId, InvalidImageSize) as e:
        return Response(
            json.dumps(str(e)), 400, {
                'Content-Type': 'application/json', 'Location': f'{request.url_rule.rule}'
            }
        )
