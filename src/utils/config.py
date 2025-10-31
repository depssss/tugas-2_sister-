import os
from dotenv import load_dotenv

load_dotenv()

NODE_ID = os.getenv('NODE_ID', 'node1')
HOST = os.getenv('HOST', '127.0.0.1')
PORT = int(os.getenv('PORT', '8000'))
REDIS_URL = os.getenv('REDIS_URL', 'redis://localhost:6379/0')
