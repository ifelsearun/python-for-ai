import os

# Read from environment
api_key = os.environ.get('API_KEY')
database = os.environ.get('DATABASE_NAME')

print(f"Using API_KEY: {api_key}")