import requests
import time
import json
import hashlib 
from pythonapi.service.east_ciphertext import get_east_ciphertext
from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad
import base64


def decrypt_eastmoney(ciphertext):
    """
    对应JS中的解密逻辑：
    - 密钥：CryptoJS.MD5("getUtilsFromFile")
    - IV：CryptoJS.enc.Utf8.parse("getClassFromFile")
    - 模式：AES-CBC
    - 填充：PKCS7
    """
    # 1. 生成AES密钥（对应JS的CryptoJS.MD5("getUtilsFromFile")）
    key_raw = "getUtilsFromFile"
    md5 = hashlib.md5()
    md5.update(key_raw.encode("utf-8"))
    aes_key = md5.digest()  # MD5结果为16字节，符合AES-128密钥要求

    # 2. 生成AES IV（对应JS的CryptoJS.enc.Utf8.parse("getClassFromFile")）
    iv_raw = "getClassFromFile"
    aes_iv = iv_raw.encode("utf-8")  # 刚好16字节，符合CBC模式IV的长度要求

    try:
        # 3. 解密流程（对应JS的CryptoJS.AES.decrypt）
        # - CryptoJS默认处理Base64编码的密文，所以先解码
        ciphertext_bytes = base64.b64decode(ciphertext)
        
        # - 创建AES-CBC解密器
        cipher = AES.new(aes_key, AES.MODE_CBC, aes_iv)
        
        # - 解密 + 去除PKCS7填充（对应JS的CryptoJS.pad.Pkcs7）
        decrypted_bytes = cipher.decrypt(ciphertext_bytes)
        plaintext = unpad(decrypted_bytes, AES.block_size).decode("utf-8")

        # 4. 对应JS的eval(scriptData)：将字符串转为Python对象
        # （注意：eval存在安全风险，若密文是JSON格式，优先用json.loads）
        import json
        try:
            data = json.loads(plaintext)  # 优先用安全的JSON解析
        except:
            data = eval(plaintext)  # 若不是JSON格式，再用eval（仅信任密文时使用）

        return data

    except Exception as e:
        print(f"解密失败：{str(e)}")
        return None
    

def crawl_eastmoney(): 

    url = "https://push2.eastmoney.com/api/qt/ulist.np/get"

    # -------------------------- 仅做必要改正：密文判空，避免传None给解密函数 --------------------------
    CIPHERTEXT = get_east_ciphertext()
    # 必要改正1：密文为空时，直接用默认secids
    if not CIPHERTEXT:
        secids = "0.002155,1.601212,0.002131,1.600916,0.000547,0.000630,0.300058,1.600519,1.600759,1.601899,0.002716,1.600313,0.002165,1.601600,0.300394,1.600986,0.002342,0.000858,0.300189,1.600487"
    else:
        eastmoney_data = decrypt_eastmoney(CIPHERTEXT)
        # 必要改正2：解密失败时，用默认secids
        if not eastmoney_data:
            secids = "0.002155,1.601212,0.002131,1.600916,0.000547,0.000630,0.300058,1.600519,1.600759,1.601899,0.002716,1.600313,0.002165,1.601600,0.300394,1.600986,0.002342,0.000858,0.300189,1.600487"
        else:
            secids = ",".join([item["code"] for item in eastmoney_data.get("data", [])])
    # -------------------------------------------------------------------------------------------------

    # 保留你原始的默认secids逻辑
    default_secids = "0.002155,1.601212,0.002131,1.600916,0.000547,0.000630,0.300058,1.600519,1.600759,1.601899,0.002716,1.600313,0.002165,1.601600,0.300394,1.600986,0.002342,0.000858,0.300189,1.600487"
    secids = secids if secids else default_secids

    # 保留你原始的params
    params = {
        "fltt": "2",
        "np": "3",
        "ut": "a79f54e3d4c8d44e494efb8f748db291",
        "invt": "2",
        "secids": secids,
        "fields": "f1,f2,f3,f4,f12,f13,f14,f152,f15,f16",  # 补全抓包的f152
        "cb": "qa_wap_jsonpCB1769760063965"
    }

    # 保留你原始的headers
    headers = {
        "Accept": "*/*",
        "Accept-Encoding": "gzip, deflate, br, zstd",
        "Accept-Language": "zh-CN,zh;q=0.9,en;q=0.8",
        "Cache-Control": "no-cache",
        "Pragma": "no-cache",
        "Connection": "keep-alive",
        "Sec-Fetch-Dest": "empty",
        "Sec-Fetch-Mode": "cors",
        "Sec-Fetch-Site": "same-site",  # 东方财富是跨域请求，改为same-site
        "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36",
        "Sec-Ch-Ua": "\"Google Chrome\";v=\"143\", \"Chromium\";v=\"143\", \"Not_A Brand\";v=\"8\"",
        "Sec-Ch-Ua-Mobile": "?0",
        "Sec-Ch-Ua-Platform": "\"macOS\"",
        "Origin": "https://www.eastmoney.com",  # 东方财富真实域名
        "Referer": "https://www.eastmoney.com/"   # 东方财富真实页面路径
    }

    # 保留你原始的cookies
    cookies = {
        "qgqp_b_id": "5ec55397cd36cf06cb7f00972b17a729",
        "websitepoptg_api_time": "1769758829775",
        "st_si": "40259324721879",
        "st_nvi": "fwx5gbN5CEm3Le8IRM8yTc9ca",
        "nid18": "0f512d6ee90e691d53d979bde12a1561",
        "nid18_create_time": "1769758830287",
        "gviem": "1La0n5nomkCGNreAFCOlsde20",
        "gviem_create_time": "1769758830287",
        "fullscreengg": "1",
        "fullscreengg2": "1",
        "p_origin": "https%3A%2F%2Fpassport2.eastmoney.com",
        "mtp": "1",
        "ct": "oXyQfzOIaThF1qZRaeLedbHhEDQCbr0dXOP6wq3PhbKp4kQj6Nd0EVJ91-zcdF1fKTl4CeDP-LL526QXU-KoNZuc_LmmKvx0c2qpQ-CinMAjIBJJA7e6KW49wAVmJgsetRksf16hfkCkrCpqXYSeP_L_vxGZYyUybuOYPBG9w2M",
        "ut": "FobyicMgeV6SKrOicruKo0pkxFgNIlss6BmLZp7lWAw1bZ2PyeQh3u-TFmTWRFMMG-CY7cYVQxd-lkzhSU5GB1w-jO7NpJnANGOsBptYFm_zP53GPXd_fpLBg9wtU41gSYYvtgKUGRHve0bFCcbtajjjfXDUdqnq9dZ2jn8F-2QxQ4iGO57798-05I0gi3Y_bWpEfvBUc7l4Yc8BG4dj3scyetIBulTU-8_Kwlt72vnnVvzY_z1x5qP5Lh0mMPV5K33zEw-gXyP269YYw-n1b2LBOB7PlOUi",
        "pi": "3819067697589488%3Bp3819067697589488%3B%E8%82%A1%E5%8F%8B08309D69R8%3BRVgUBz5BAPsJ9up7stXBt86eqSCIKfCUaNGZJCjRnD4E9p7I%2Fjrv6OkpN0c7VzUkpEH6xbcl0Qg57pJrnWK8CMY9BWDMhGfk%2FuGxKYl9s%2BhBtacC%2FzPZxUgNYFhy01cooJ63cA6XDPsEXSmTDrgE3SvkC1vDstj5uciWbwbv1d7SKncD25ufgQMDtQI9PLhtE2VaEoBC%3BkG7brRMCkdeVJh5hGT%2FGhXz8Y8Z75yWYxSuon52%2Bz5nwIEi2oEqli1NDmQ0h4axJUSb51fUW7zz6bRry9Tc5ZGIy6CdU%2BBenNoxcAIysXdpCOHk%2BRq7KE%2FvcbH5t%2BehcYt9Np368iPfDpKlYu5rHbblXvOzW8Q%3D%3D",
        "uidal": "3819067697589488%e8%82%a1%e5%8f%8b08309D69R8",
        "sid": "",
        "vtpst": "|",
        "st_asi": "delete",
        "st_pvi": "08387775865024",
        "st_sp": "2026-01-30%2015%3A40%3A29",
        "st_inirUrl": "https%3A%2F%2Fwww.baidu.com%2Flink",
        "st_sn": "11",
        "st_psi": "20260130160103862-117001314791-5020577579"
    }

    # 保留你原始的请求逻辑
    try:
        time.sleep(2)

        response = requests.get(
            url=url,
            headers=headers,
            cookies=cookies,
            params=params,  # GET请求的参数用params传递
            timeout=10
        )
        response.encoding = response.apparent_encoding or "utf-8"

        print(f"请求状态码：{response.status_code}")

        response_text = response.text
        if response_text.startswith(params["cb"]) and response_text.endswith(")"):
            json_str = response_text[len(params["cb"])+1 : -1]
        else:
            json_str = response_text

        # 解析JSON
        try:
            parsed_dict = json.loads(json_str)
            return parsed_dict
        except json.JSONDecodeError as e:
            return {
                "status": "error",
                "message": f"JSON解析失败: {str(e)}",
                "原始响应": response_text[:500]
            }

    except Exception as e:
        print(f"采集报错: {str(e)}")
        return {
            "status": "error",
            "message": f"采集失败：{str(e)}"
        }