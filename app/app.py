import os
import dotenv
import cloudinary
import cloudinary.uploader

from cloudinary import api
from flask import Flask, request, jsonify, make_response, Response

from src.apps.backend.images.ImageProviders import container
from src.contexts.images.application.ImageCreator import ImageCreator

app = Flask(__name__)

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


@app.route('/')
def index():
    return {'hello': 'world'}


@app.route('/images/<image_id>', methods=['PUT'])
def create_image(image_id):
    data = request.stream.read()

    container.get(ImageCreator).create_image(id=image_id, stream=data)

    return Response(
        '', 201, {
            'Content-Type': 'application/json', 'Location': f'/images/{image_id}'
        }
    )


@app.route('/images/<public_id>', methods=['PATCH'])
def update_image(public_id):
    file = request.stream.read()
    try:
        response = cloudinary.uploader.upload(file, resource_type="image", public_id=public_id, overwrite=True)
        return jsonify({'message': 'image updated', 'url': response['secure_url']}), 200
    except Exception as error:
        return jsonify({'error': str(error)}), 500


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


@app.route('/images/<public_id>', methods=['DELETE'])
def delete_image(public_id):
    try:
        response = cloudinary.uploader.destroy(public_id)
        return jsonify({'message': 'image deleted', 'data': response}), 200
    except Exception as error:
        return jsonify({'error': str(error)}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
