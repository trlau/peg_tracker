# On-Chain Peg Verification Guide

This guide details the exact process for querying raw decentralized exchange (DEX) data to verify historical stablecoin pegs or asset prices during stress events. We rely on GeckoTerminal's API to bypass the volume-weighted inaccuracies of centralized price aggregators.

## 1. Finding Your Parameters

Before running the script, you must define exactly what you are looking for.

### Identifying the Network ID
GeckoTerminal requires the specific internal network ID. 
* Ethereum = `eth`
* Solana = `solana`
* Arbitrum = `arbitrum`
* Base = `base`
* Optimism = `optimism`

### Finding the Pool Address
You need the smart contract address of the **Liquidity Pool**, not the token itself.
1. Go to GeckoTerminal.com or DexScreener.com.
2. Search for your target asset (e.g., USDe).
3. Find the pair with the highest liquidity and volume (usually paired against USDC, USDT, or crvUSD).
4. Look for the "Pool Address" or "Pair Address" in the interface and copy it.

### Calculating the UNIX Timestamp
The API requires time in UNIX format (seconds since Jan 1, 1970).
1. Go to `epochconverter.com`.
2. Input your target date and time in UTC. 
3. *Crucial Rule:* The API pulls data looking *backwards*. If you want data for October 10, generate the timestamp for exactly October 11 at 00:00:00 UTC.
4. Copy the resulting "Epoch timestamp".

---

## 2. Executing the Script

Because modern operating systems block global Python package installations to preserve system stability, you must execute this script inside an isolated virtual environment.

### Step-by-Step Execution
Open your terminal and execute these commands in order:

1. **Navigate to your workspace:**
   `cd path/to/your/peg_tracker`

2. **Activate the virtual environment:**
   `source v_env/bin/activate`
   *(Your terminal prompt will change to show `(v_env)`).*

3. **Modify the configuration:**
   Open the script (e.g. `usde_tracker/check_usde_peg.py` or `template.py`) in a text editor and update the network, pool address, timestamp, and limit as needed. Save the file.

4. **Run the script:**
   `python usde_tracker/check_usde_peg.py`
   or
   `python template.py`

5. **Exit the environment (when finished):**
   `deactivate`

---

## 3. Interpreting the Data

The output table provides OHLCV (Open, High, Low, Close, Volume) data for the specified timeframe. 

* **The "Low" Column:** This is your definitive metric for assessing liquidation risk. It represents the absolute worst price executed on-chain during that candle. If this number breaches your liquidation threshold, your position would have been liquidated, regardless of where the asset closed the hour.
* **The "Volume" Column:** High volume validates the price action. A massive price drop on low volume often indicates isolated slippage. A massive price drop on high volume indicates structural market selling.
* **The 180-Day Limit:** The free public API only retains minute and hourly data for 6 months (180 days). If your UNIX timestamp exceeds this limit, the API will return a 401 Unauthorized error.
