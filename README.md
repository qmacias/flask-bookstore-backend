# Getting Started

Bookstore [backend] webapp. We're using Python v3.10.0 and Flask v3.0.3

## Backoffice routes

Here the client interacts with the provided API endpoints.

| Method | Url                                     | Description            |
|--------|-----------------------------------------|------------------------|
| GET    | http://127.0.0.1:5000/health_check      | Health check           |
| PUT    | http://127.0.0.1:5000/images/{image_id} | Add a new image        |
| DELETE | http://127.0.0.1:5000/images/{image_id} | Remove a current image |
