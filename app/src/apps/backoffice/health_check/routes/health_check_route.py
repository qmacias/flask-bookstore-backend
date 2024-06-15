from flask import Blueprint, Response, request

health_check = Blueprint('health_check', __name__)


@health_check.route('/health_check', methods=['GET'])
def run():
    return Response(
        '', 200, {
            'Content-Type': 'application/json', 'Location': f'{request.url_rule.rule}'
        }
    )
