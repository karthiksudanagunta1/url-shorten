import threading
from datetime import datetime

class URLStorage:
    def __init__(self):
        self.lock = threading.Lock()
        self.data = {}

    def save(self, short_code, long_url):
        with self.lock:
            self.data[short_code] = {
                'url': long_url,
                'clicks': 0,
                'created_at': datetime.utcnow()
            }

    def get(self, short_code):
        return self.data.get(short_code)

    def increment_click(self, short_code):
        with self.lock:
            if short_code in self.data:
                self.data[short_code]['clicks'] += 1
