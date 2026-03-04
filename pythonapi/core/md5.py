import hashlib

def calculate_md5(prefix_str, ptimestamp_str) -> str:
    combined_str = prefix_str +  ptimestamp_str
    md5_final = hashlib.md5(combined_str.encode("utf-8")).hexdigest()
    return md5_final
