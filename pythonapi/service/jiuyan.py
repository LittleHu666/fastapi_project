import requests
import time
import json
from pythonapi.core.md5 import calculate_md5
from pythonapi.core.date import get_today_date
from bs4 import BeautifulSoup

def crawl_jiuyan():

    url = "https://app.jiuyangongshe.com/jystock-app/api/v1/action/field"

    current_timestamp = int(time.time() * 1000)
    date = get_today_date()
    token = calculate_md5("Uu0KfOB8iUP69d3c:", str(current_timestamp))
    headers = {
        "Accept": "application/json, text/plain, */*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9",
        "Cache-Control": "no-cache",
        "Connection": "keep-alive",
        "Content-Type": "application/json",
        "Host": "app.jiuyangongshe.com", 
        "Origin": "https://www.jiuyangongshe.com",
        "Platform": "3",
        "Pragma": "no-cache",
        "Referer": "https://www.jiuyangongshe.com/",
        "Sec-Ch-Ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not A(Brand\";v=\"24\"",
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": "\"macOS\"",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",
        "Timestamp": str(current_timestamp),
        "Token": token,
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36"
    }
    requests_body = {
        "date": str(date),
        "pc": 1
    }
    cookies = {
        "SESSION": "NTExNjlkZTMtMmViZS00NmY3LWJlNzctNmY0NTM5NjYxMjhl",
        "Hm_lvt_58aa18061df7855800f2a1b32d6da7f4":"1769587993",
        "Hm_lpvt_58aa18061df7855800f2a1b32d6da7f4":"176966969566"
    }
    try:
        time.sleep(2)
        response = requests.post(url, headers=headers,cookies=cookies,json=requests_body)
        response.encoding = "utf-8"

        print(f"请求状态码：{response.status_code}")  # 200=请求成功，403=被拦截，401=未登录
        try:
            parsed_dict = json.loads(response.text)
            return parsed_dict  # 返回干净的无转义JSON串
        except json.JSONDecodeError as e:
            return {
                "status": "error",
                "message": f"JSON解析失败:{str(e)}",
                "原始响应": response.text[:500]
            }
        
    except Exception as e:
        print(f"采集报错: {str(e)}")
        return {
            "status": "error",
            "message": f"采集失败：{str(e)}"
        }