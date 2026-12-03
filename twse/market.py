import time
import requests
import pandas as pd


def get_market_data(start, end):                    
    """
    Download daily market trading data from the Taiwan Stock Exchange (TWSE).

    Parameters
    ----------
    start : str
        Start year-month, e.g. "202611"
    end : str
        End year-month, e.g. "202702"

    Returns
    -------
    pandas.DataFrame
        Daily market data from start to end (inclusive).
    """
    start_date = pd.to_datetime(start, format="%Y%m")
    end_date = pd.to_datetime(end, format="%Y%m")
    month_list = pd.date_range(start_date, end_date, freq="MS").strftime("%Y%m%d").tolist()

    request_url = "https://www.twse.com.tw/rwd/zh/afterTrading/FMTQIK"   
    df_list = []

    for month in month_list:
        Query = {
            "date": month,
            "response": "json"                       
        }
        response = requests.get(request_url, params=Query)
        data = response.json()

        if data["stat"] == "OK":
            df = pd.DataFrame(data["data"], columns=data["fields"])
            df_list.append(df)
            print(f"{month[:6]} downloaded: {len(df)} rows")
        else:
            print(f"{month[:6]} no data: {data['stat']}")

        time.sleep(3)

    if not df_list:
        print("No data was downloaded.")
        return pd.DataFrame()

    return pd.concat(df_list, ignore_index=True)
