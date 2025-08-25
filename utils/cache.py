import json
import os

CACHE_FILE = "converter_cache.json"

def load_cache():
    """Load cached data from file"""
    if not os.path.exists(CACHE_FILE):
        return None
    
    try:
        with open(CACHE_FILE, 'r') as f:
            return json.load(f)
    except:
        return None

def save_cache(data):
    """Save data to cache file"""
    try:
        with open(CACHE_FILE, 'w') as f:
            json.dump(data, f)
    except:
        pass