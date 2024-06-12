import os
import dotenv
import cloudinary

from flask import Flask

app = Flask(__name__)

dotenv.load_dotenv('./.flaskenv')

cloudinary.config(
  cloud_name=os.environ.get('CLOUDINARY_CLOUD_NAME'),
  api_key=os.environ.get('CLOUDINARY_API_KEY'),
  api_secret=os.environ.get('CLOUDINARY_API_SECRET'),
)


@app.route("/")
def hello_world():
    return "<p>Hello, World!</p>"


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
