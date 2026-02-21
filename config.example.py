# Configuration Template for OutfitPlanner
# Copy this file to config.py and update with your actual credentials
# DO NOT commit config.py to version control

# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'XXXX',  # Change this!
    'database': 'OutfitPlanner',
    'port': 3306
}

# Flask Configuration
FLASK_CONFIG = {
    'host': '0.0.0.0',
    'port': 5001,
    'debug': False  # Set to False in production
}

# CORS Configuration
CORS_ORIGINS = '*'  # In production, replace with specific domain(s)

# Secret Key (for sessions, if implemented)
SECRET_KEY = 'xoxo_gossipgirl'

# Application Settings
APP_NAME = 'Outfit Planner'
APP_VERSION = '1.0.0'
