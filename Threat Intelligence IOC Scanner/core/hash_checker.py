import hashlib

def check_hash(filepath):
    try:
        with open(filepath, "rb") as f:
            data = f.read()
    except:
        return False

    file_hash = hashlib.sha256(data).hexdigest()

    try:
        with open("data/blacklist_hash.txt") as f:
            blacklist = f.read().splitlines()
    except:
        return False

    return file_hash in blacklist