import re

def extract_iocs(filepath):
    try:
        with open(filepath, "rb") as f:
            data = f.read().decode(errors="ignore")
    except:
        return {}

    urls = re.findall(r"http[s]?://[^\s\"']+", data)
    ips = re.findall(r"\b\d{1,3}(?:\.\d{1,3}){3}\b", data)

    return {"urls": urls[:3], "ips": ips[:3]}