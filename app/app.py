import os
import dotenv
import cloudinary
import cloudinary.uploader

from cloudinary import api
from flask import Flask, request, jsonify, make_response

from src.apps.backoffice.health_check.routes.health_check_route import health_check
from src.apps.backoffice.images.routes.create_image_route import create_image
from src.apps.backoffice.images.routes.remove_image_route import remove_image

app = Flask(__name__)

app.register_blueprint(health_check)
app.register_blueprint(create_image)
app.register_blueprint(remove_image)

dotenv.load_dotenv('./.flaskenv')

cloudinary.config(
    cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME'),
    api_key=os.environ.get('CLOUDINARY_API_KEY'),
    api_secret=os.environ.get('CLOUDINARY_API_SECRET'),
    secure=True,
)


@app.after_request
def after_request_func(response):
    origin = request.headers.get('Origin')
    if request.method == 'OPTIONS':
        response = make_response()
        response.headers.add('Access-Control-Allow-Credentials', 'true')
        response.headers.add('Access-Control-Allow-Headers', 'Content-Type')
        response.headers.add('Access-Control-Allow-Headers', 'x-csrf-token')
        response.headers.add('Access-Control-Allow-Methods', 'GET, POST, OPTIONS, PUT, PATCH, DELETE')
        if origin:
            response.headers.add('Access-Control-Allow-Origin', origin)
    else:
        response.headers.add('Access-Control-Allow-Credentials', 'true')
        if origin:
            response.headers.add('Access-Control-Allow-Origin', origin)

    return response


@app.route('/images/<public_id>', methods=['GET'])
def find_image(public_id):
    try:
        response = cloudinary.api.resource(public_id, type="upload")
        return jsonify({'message': 'image retrieved', 'image': response}), 200
    except Exception as error:
        return jsonify({'error': str(error)}), 500


@app.route('/images', methods=['GET'])
def search_images():
    try:
        response = api.resources(type='upload')
        return jsonify({'message': 'images retrieved', "images": response['resources']}), 200
    except Exception as error:
        return jsonify({'error': error}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
