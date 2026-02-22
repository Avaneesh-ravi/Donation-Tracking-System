import os

class Config:
    # General Configurations
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your_secret_key')  # Replace 'your_secret_key' with a secure key
    DEBUG = os.environ.get('DEBUG', True)  # Enable or disable debug mode

    # Database Configurations
    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'SQLALCHEMY_DATABASE_URI',
        'mysql+pymysql://root:password@localhost/donation_tracking'
    )  # Replace 'root', 'password', and 'donation_tracking' with your database credentials
    SQLALCHEMY_TRACK_MODIFICATIONS = False  # Disable modification tracking to save resources

class DevelopmentConfig(Config):
    DEBUG = True

class ProductionConfig(Config):
    DEBUG = False
    SECRET_KEY = os.environ.get('SECRET_KEY', 'your_production_secret_key')  # Use a different key in production

# Load the appropriate configuration based on the environment
config = {
    'development': DevelopmentConfig,
    'production': ProductionConfig
}