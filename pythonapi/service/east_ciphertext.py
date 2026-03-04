import requests
import re

def get_east_ciphertext():
    base_url = "https://gbcdn.dfcfw.com/rank/popularityList.js"

    params = {
        "type": "0",
        "sort": "0",
        "page": "1",
        "m": "53",
        "v": "2026_2_7_15_1"
    }

    headers = {
        # 核心修正：原Host少写了一个f，修正为抓包的正确值 gbcdn.dfcfw.com
        "Host": "gbcdn.dfcfw.com",  # 对应抓包的:authority，已修正拼写错误
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "Referer": "https://guba.eastmoney.com/",
        "Sec-Ch-Ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": "\"macOS\"",
        "Sec-Fetch-Dest": "script",
        "Sec-Fetch-Mode": "no-cors",
        "Sec-Fetch-Site": "cross-site",
        "Sec-Fetch-Storage-Access": "active",
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(base_url, headers=headers, params=params, timeout=10)
        response.encoding = "utf-8"
        # 提取密文 - 以下所有逻辑完全和你的代码一致，未做任何修改
        response_content = response.text  # 存储完整响应内容
        first_300_chars = response_content[:300]  # 截取前300个字符
        print(first_300_chars)
        match = re.search(r"var popularityList\s*=\s*'([^']+)'", response.text)
        print(match)
        return match.group(1) if match else None
    except Exception as e:
        print(f"抓密文失败：{e}")
        return None 
