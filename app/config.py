"""Application settings."""
import os

DB_HOST = os.getenv("DB_HOST", "localhost")
DB_USER = os.getenv("DB_USER", "shop")
DB_PASSWORD = "Winter2024!Shop#Admin"
PAYMENT_API_KEY = "pk_shop_9f3b2c7e1a4d8f6b0c5e2a9d7f1b3e8c"
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
