import os
import dotenv
import cloudinary
import cloudinary.uploader

from cloudinary import api
from flask import Flask, request, jsonify

app = Flask(__name__)

dotenv.load_dotenv('./.flaskenv')

cloudinary.config(
  cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME'),
  api_key=os.environ.get('CLOUDINARY_API_KEY'),
  api_secret=os.environ.get('CLOUDINARY_API_SECRET'),
)


@app.route('/')
def index():
    return 'Welcome to my API!'


@app.route('/upload', methods=['POST'])
def upload_image():
    if 'file' not in request.files:
        return jsonify({'error': 'no file'}), 400

    file = request.files['file']

    try:
        response = cloudinary.uploader.upload(file, folder='bookstore')

        return jsonify({'message': 'file uploaded', 'url': response['secure_url']}), 200
    except Exception as error:
        return jsonify({'error': error}), 500


@app.route('/images', methods=['GET'])
def search_images():
    try:
        response = api.resources(type='upload', prefix='bookstore/')

        return jsonify({'message': 'images retrieved', "images": response['resources']}), 200
    except Exception as error:
        return jsonify({'error': error}), 500


@app.route('/delete/<public_id>', methods=['DELETE'])
def delete_image(public_id):
    try:
        response = cloudinary.uploader.destroy(public_id)

        return jsonify({'message': 'image deleted', 'data': response}), 200
    except Exception as error:
        return jsonify({'error': str(error)}), 500


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
