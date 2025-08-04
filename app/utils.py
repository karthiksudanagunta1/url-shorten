# TODO: Implement utility functions here
# Consider functions for:
# - Generating short codes
# - Validating URLs
# - Any other helper functions you need

import re
import random
import string

def is_valid_url(url):
    pattern = re.compile(
        r'^(https?|ftp):\/\/'  # http://, https://, ftp://
        r'(\S+(:\S*)?@)?'  # user:pass authentication
        r'((([a-zA-Z0-9-]+\.)+[a-zA-Z]{2,})|localhost)'  # domain or localhost
        r'(:\d+)?(\/[^\s]*)?$'  # optional port and path
    )
    return re.match(pattern, url)

def generate_short_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))
