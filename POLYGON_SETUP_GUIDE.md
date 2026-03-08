# Polygon.io API Setup Guide
# Real-time energy futures data for production analysis

## Overview
Polygon.io provides clean, API-accessible historical data for CME energy futures. Excellent for automated trading systems.

## Account Setup

### 1. Create Account
1. Visit: https://polygon.io/
2. Sign up for account (free tier available)
3. Choose plan:
   - **Free**: 5 API calls/minute (good for testing)
   - **Starter**: $99/month (100 calls/minute)
   - **Pro**: $399/month (1,000 calls/minute)

### 2. Get API Key
1. Login to Polygon dashboard
2. Navigate to "API Keys" section
3. Copy your API key (starts with "pk_...")
4. Keep secure - treat like password

## Environment Setup

### Set API Key (Required)
```bash
# For current session
export POLYGON_API_KEY=your_actual_api_key_here

# For permanent setup (add to ~/.bashrc or ~/.zshrc)
echo 'export POLYGON_API_KEY=your_actual_api_key_here' >> ~/.bashrc
source ~/.bashrc
```

### Verify Setup
```bash
# Test API key
echo $POLYGON_API_KEY
```

## Available Energy Futures

### Singapore Energy Products:
```python
# Primary symbols for crack spreads
energy_tickers = {
    'Brent': 'C:BRN1',           # Brent Crude (ICE)
    'WTI': 'C:CL1',              # WTI Crude (NYMEX)
    'Jet_Dubai_Crack': 'C:ASD1', # Singapore Jet/Dubai Crack
    'HSFO_Brent_Crack': 'C:SF31', # Singapore HSFO/Brent Crack
    'Singapore_Jet': 'C:JET1',   # Singapore Jet Kerosene (if available)
    'Natural_Gas': 'C:NG1',      # Natural Gas (reference)
}
```

### Alternative Symbols (if above unavailable):
```python
fallback_tickers = {
    'Brent': 'BZ',               # Brent Futures
    'WTI': 'CL',                 # WTI Futures  
    'Heat_Oil': 'HO',            # Heating Oil (proxy)
    'Gasoline': 'RB',            # Gasoline (proxy)
}
```

## Configuration in Notebook

### 1. Set Environment Variable
```bash
export POLYGON_API_KEY=pk_your_key_here
```

### 2. Update Notebook Configuration
In `kiro-crude.ipynb`, Cell 3:
```python
DATA_SOURCE = 'polygon'  # Changed from 'synthetic'
```

### 3. Optional: Custom Tickers
```python
# Add custom tickers if needed
POLYGON_TICKERS = ['C:ASD1', 'C:SF31', 'C:BRN1']
```

## API Rate Limits

### Free Tier (5 calls/minute):
- **Good for**: Testing, small datasets
- **Limitation**: 300 calls/hour
- **Recommendation**: Use for initial testing only

### Starter Plan ($99/month):
- **Good for**: Daily updates, moderate usage
- **Limitation**: 6,000 calls/hour
- **Recommendation**: Production for small teams

### Pro Plan ($399/month):
- **Good for**: Real-time systems, high frequency
- **Limitation**: 60,000 calls/hour
- **Recommendation**: Professional trading systems

## Data Quality

### Polygon Advantages:
✅ **Clean data**: No missing settlements
✅ **Consistent format**: Standardized across products
✅ **Real-time**: Live data available
✅ **API access**: Programmatic downloads
✅ **Historical**: Deep history available

### Limitations:
⚠️ **Cost**: Paid plans required for production
⚠️ **Rate limits**: Need to manage API calls
⚠️ **Symbol changes**: Verify correct CME symbols

## Implementation Examples

### Basic Data Fetch:
```python
from polygon import RESTClient
import pandas as pd
from datetime import date

client = RESTClient(api_key=os.getenv('POLYGON_API_KEY'))

def fetch_polygon_data(ticker, start_date, end_date):
    aggs = client.get_aggs(
        ticker,
        1, "day",
        start_date,
        end_date,
        adjusted=True,
        limit=50000
    )
    
    df = pd.DataFrame(aggs)
    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
    df = df.set_index('timestamp')[['close']].rename(columns={'close': ticker})
    return df
```

### Batch Download:
```python
tickers = ['C:ASD1', 'C:SF31', 'C:BRN1']
start_date = "2024-01-01"
end_date = "2024-12-31"

all_data = []
for ticker in tickers:
    try:
        data = fetch_polygon_data(ticker, start_date, end_date)
        all_data.append(data)
        print(f"✓ {ticker}: {len(data)} observations")
    except Exception as e:
        print(f"✗ {ticker}: {e}")

combined = pd.concat(all_data, axis=1)
```

## Error Handling

### Common API Errors:

#### "401 Unauthorized"
- **Cause**: Invalid API key
- **Solution**: Verify POLYGON_API_KEY environment variable

#### "429 Too Many Requests"
- **Cause**: Rate limit exceeded
- **Solution**: Add delays between calls
```python
import time
time.sleep(12)  # Wait 12 seconds between calls (5/min limit)
```

#### "404 Not Found"
- **Cause**: Invalid ticker symbol
- **Solution**: Check Polygon documentation for correct symbols

### Robust Error Handling:
```python
def safe_fetch_polygon(ticker, start_date, end_date, max_retries=3):
    for attempt in range(max_retries):
        try:
            return fetch_polygon_data(ticker, start_date, end_date)
        except Exception as e:
            if attempt == max_retries - 1:
                raise e
            print(f"Attempt {attempt + 1} failed, retrying...")
            time.sleep(30)  # Wait 30 seconds
```

## Production Setup

### Daily Update Script:
```python
#!/usr/bin/env python3
# update_polygon_data.py

import os
from datetime import datetime, timedelta
from data_pipeline import SingaporeEnergyDataPipeline

def daily_update():
    # Get yesterday's data
    end_date = (datetime.now() - timedelta(days=1)).strftime('%Y-%m-%d')
    start_date = (datetime.now() - timedelta(days=90)).strftime('%Y-%m-%d')
    
    pipeline = SingaporeEnergyDataPipeline()
    df = pipeline.fetch_data('polygon', start_date, end_date)
    
    # Save with timestamp
    timestamp = datetime.now().strftime('%Y%m%d')
    df.to_csv(f'polygon_data_{timestamp}.csv')
    
    print(f"✅ Updated with {len(df)} observations")

if __name__ == "__main__":
    daily_update()
```

### Cron Job Setup:
```bash
# Daily at 6 PM (after market close)
0 18 * * 1-5 /usr/bin/python3 /path/to/update_polygon_data.py
```

## Cost Optimization

### Reduce API Calls:
1. **Batch requests**: Fetch multiple tickers in single calls
2. **Cache data**: Store locally to avoid re-fetching
3. **Daily updates**: Only fetch new data
4. **Efficient windows**: Use appropriate date ranges

### Monitoring Usage:
```python
# Track API calls
import time
from collections import defaultdict

call_tracker = defaultdict(int)

def tracked_api_call(ticker):
    call_tracker[ticker] += 1
    print(f"API calls for {ticker}: {call_tracker[ticker]}")
    # Make actual API call here
```

## Comparison: Polygon vs CME

| Feature | Polygon.io | CME Datamine |
|---------|------------|--------------|
| **Cost** | $99-399/month | Free |
| **Access** | API | Manual CSV |
| **Real-time** | Yes | No |
| **Automation** | Easy | Manual |
| **Data Quality** | Excellent | Official |
| **History** | Deep | Complete |
| **Setup Time** | 5 minutes | 30 minutes |

## Recommendation

### For Testing:
- **Start with**: Synthetic data (already configured)
- **Then try**: Polygon free tier

### For Production:
- **Best choice**: CME Datamine (free, official data)
- **Alternative**: Polygon Starter plan ($99/month)
- **High frequency**: Polygon Pro plan ($399/month)

## Next Steps

1. **Set up API key**: `export POLYGON_API_KEY=your_key`
2. **Test with notebook**: Change `DATA_SOURCE = 'polygon'`
3. **Verify data**: Check for correct symbols and ranges
4. **Monitor usage**: Track API call consumption
5. **Choose plan**: Upgrade based on usage patterns

---

**✅ Ready for API Integration**: Polygon provides excellent programmatic access for automated trading systems!
