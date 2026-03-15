import requests
import datetime

# ==============================================================================
# CONFIGURATION BLOCK
# Replace these variables before executing the script.
# ==============================================================================

# 1. The blockchain network ID (e.g., 'eth', 'solana', 'arbitrum', 'base')
NETWORK = "eth"

# 2. The exact smart contract address of the liquidity pool (NOT the token address)
POOL_ADDRESS = "0x02950460e2b9529d0e00284a5fa2d7bdf3fa4d72"

# 3. The resolution of the data ('minute', 'hour', or 'day')
TIMEFRAME = "hour"

# 4. The UNIX timestamp for the exact end of your target window.
# The API will pull data looking BACKWARDS from this exact second.
TARGET_TIMESTAMP = 1760140800 

# 5. The number of candles to pull (Max: 1000 for minute/hour)
LIMIT = 24 

# ==============================================================================
# EXECUTION LOGIC (Do not modify below this line)
# ==============================================================================

def fetch_historical_data():
    url = f"https://api.geckoterminal.com/api/v2/networks/{NETWORK}/pools/{POOL_ADDRESS}/ohlcv/{TIMEFRAME}"
    
    params = {
        "aggregate": 1,
        "before_timestamp": TARGET_TIMESTAMP,
        "limit": LIMIT,
        "currency": "usd"
    }
    
    headers = {
        "Accept": "application/json;version=20230203"
    }
    
    print(f"Querying {NETWORK.upper()} pool: {POOL_ADDRESS}...")
    
    response = requests.get(url, params=params, headers=headers)
    
    if response.status_code == 200:
        data = response.json()
        ohlcv_list = data.get("data", {}).get("attributes", {}).get("ohlcv_list", [])
        
        if not ohlcv_list:
            print("Query successful, but no trading data found for this specific timeframe.")
            return

        print("\nDate/Time (UTC)      | Open   | High   | Low    | Close  | Volume (USD)")
        print("-" * 75)
        
        for candle in reversed(ohlcv_list):
            timestamp, open_price, high, low, close, volume = candle
            # Updated to utilize timezone-aware datetime objects to prevent deprecation warnings
            dt = datetime.datetime.fromtimestamp(timestamp, datetime.timezone.utc).strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"{dt}  | {open_price:.4f} | {high:.4f} | {low:.4f} | {close:.4f} | ${volume:,.2f}")
    
    elif response.status_code == 401:
         print("Error 401: Unauthorized. You requested data older than 180 days. The free API tier does not support this.")
    elif response.status_code == 404:
         print("Error 404: Not Found. Verify your NETWORK and POOL_ADDRESS are correct.")
    else:
        print(f"Data extraction failed. HTTP Status Code: {response.status_code}")
        print(response.text)

if __name__ == "__main__":
    fetch_historical_data()
