import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    MONGO_URI = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/ecommerce')
    SECRET_KEY = os.getenv('SECRET_KEY', 'your-secret-key')