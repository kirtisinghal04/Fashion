from flask import Flask
from app.extensions import mongo
from app.routes import user_routes, product_routes, order_routes, cart_routes



def create_app():
    app = Flask(__name__)
    app.config.from_object('app.config.Config')
    app.config["MONGO_URI"] = "mongodb+srv://happy2:ZFLmnSahwQXjSabv@cluster0.1bjwaes.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0"
    mongo.init_app(app)

    # Register blueprints
    app.register_blueprint(user_routes.bp, url_prefix='/api/user')
    app.register_blueprint(product_routes.bp, url_prefix='/api/product')
    app.register_blueprint(order_routes.bp, url_prefix='/api/order')
    app.register_blueprint(cart_routes.bp, url_prefix='/api/cart')

    return app