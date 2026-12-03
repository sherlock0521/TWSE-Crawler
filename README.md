# TWSE-Crawler

A simple Python crawler for downloading data from the Taiwan Stock Exchange (TWSE).

## Installation

```bash
git clone https://github.com/sherlock0521/TWSE-Crawler.git
cd TWSE-Crawler
pip install requests pandas
```

## Usage

### Daily trading data of a single stock

```python
from twse.stock import get_stock_data

df = get_stock_data("2330", "202610", "202612")
print(df.head())
```

#### `get_stock_data(stock_no, start, end)`

| Parameter  | Type  | Description                        | Example    |
|------------|-------|------------------------------------|------------|
| `stock_no` | `str` | Stock code                         | `"2330"`   |
| `start`    | `str` | Start year-month (YYYYMM)          | `"202610"` |
| `end`      | `str` | End year-month (YYYYMM), inclusive | `"202612"` |

Returns a `pandas.DataFrame` with columns:
日期, 成交股數, 成交金額, 開盤價, 最高價, 最低價, 收盤價, 漲跌價差, 成交筆數, 註記

### Daily market trading data

```python
from twse.market import get_market_data

df = get_market_data("202610", "202612")
print(df.head())
```

#### `get_market_data(start, end)`

| Parameter | Type  | Description                        | Example    |
|-----------|-------|------------------------------------|------------|
| `start`   | `str` | Start year-month (YYYYMM)          | `"202610"` |
| `end`     | `str` | End year-month (YYYYMM), inclusive | `"202612"` |

Returns a `pandas.DataFrame` with columns:
日期, 成交股數, 成交金額, 成交筆數, 發行量加權股價指數, 漲跌點數

## Notes

- All parameters must be **strings**. Use `"0050"`, not `0050`.
- Each function waits 3 seconds between requests to avoid being blocked by TWSE.
  Downloading 12 months takes about 36 seconds.
- All values are returned as strings (e.g. `"2,330.00"`) and dates use the
  ROC calendar (e.g. `"115/12/01"`). Data cleaning is left to the user.

## Project Structure

```
TWSE-Crawler/
├── twse/
│   ├── stock.py     # get_stock_data
│   └── market.py    # get_market_data
├── README.md
└── LICENSE
```

## Data Source

Data is provided by the [Taiwan Stock Exchange](https://www.twse.com.tw/).
Please follow TWSE's terms of use when using the data.

## License

MIT
## License

MIT
