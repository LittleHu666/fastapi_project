from datetime import datetime

def get_today_date() -> str:
    current_datetime = datetime.now()
    today_date_str = current_datetime.strftime("%Y-%m-%d")
    
    return today_date_str