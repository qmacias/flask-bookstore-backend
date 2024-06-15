import json

from flask import Blueprint, request, Response

from src.apps.backoffice.images.ImageModule import container

from src.contexts.backoffice.images.application.ImageCreator import ImageCreator
from src.contexts.backoffice.images.domain.values.InvalidImageId import InvalidImageId
from src.contexts.backoffice.images.domain.values.InvalidImageSize import InvalidImageSize

create_image = Blueprint('create_image', __name__)


@create_image.route('/images/<image_id>', methods=['PUT'])
def run(image_id):
    try:
        data = request.stream.read()

        container.get(ImageCreator).create(image_id, data)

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
