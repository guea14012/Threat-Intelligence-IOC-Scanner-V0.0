def load_blacklist(path):
    try:
        with open(path) as f:
            return set(f.read().splitlines())
    except:
        return set()

def calculate_risk(iocs, hash_flag):
    score = 0

    blacklist_ips = load_blacklist("data/blacklist_ip.txt")
    blacklist_urls = load_blacklist("data/blacklist_url.txt")

    # IOC presence
    if iocs.get("urls") or iocs.get("ips"):
        score += 20

    # IP match
    for ip in iocs.get("ips", []):
        if ip in blacklist_ips:
            score += 30

    # URL match
    for url in iocs.get("urls", []):
        if url in blacklist_urls:
            score += 30

    # Hash match
    if hash_flag:
        score += 50

    return min(score, 100)