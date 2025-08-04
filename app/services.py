from flask import abort
from app.storage import URLStorage
from app.utils import is_valid_url, generate_short_code

storage = URLStorage()

def shorten_url(long_url):
    if not is_valid_url(long_url):
        abort(400, description="Invalid URL format.")
    short_code = generate_short_code()
    while storage.get(short_code):  # Ensure uniqueness
        short_code = generate_short_code()
    storage.save(short_code, long_url)
    return short_code

def redirect_to_url(short_code):
    entry = storage.get(short_code)
    if not entry:
        abort(404, description="Short code not found.")
    storage.increment_click(short_code)
    return entry['url']

def get_stats(short_code):
    entry = storage.get(short_code)
    if not entry:
        abort(404, description="Short code not found.")
    return {
        'url': entry['url'],
        'clicks': entry['clicks'],
        'created_at': entry['created_at'].isoformat() + 'Z'
    }
