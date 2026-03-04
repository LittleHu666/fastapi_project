import requests
from bs4 import BeautifulSoup

def crawl_baidu():

    url = "https://www.baidu.com"

    headers = {
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    try:
        response = requests.get(url, headers=headers)
        response.encoding = "utf-8"

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string if soup.title else "无标题"
        link_list = []

        links = soup.find_all("a")
        print("\n页面中的链接：")
        for link in links:
            href = link.get("href")
            text = link.get_text(strip=True)
            if href and text: 
                link_list.append(f"{text} → {href}")
        return{
                "status": "success",
                "data": {
                    "title": title,
                    "links": link_list        
                }
        }
    except Exception as e:
        print(f"采集报错: {str(e)}")
        return {"status": "error", "message": f"采集失败：{str(e)}"}