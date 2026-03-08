# Singapore Energy Data Pipeline - Setup Guide

## Quick Start

The enhanced `kiro-crude.ipynb` notebook now supports **real market data** from multiple sources. Here's how to get started:

### 1. Yahoo Finance (Easiest - Free)
```python
# No setup required - just run the notebook!
DATA_SOURCE = 'yahoo'  # Already configured
```

**Available Data:**
- Brent Crude (BZ=F)
- Singapore Jet Kerosene (RKF=F) 
- Singapore Gasoil (SGB=F)
- Proxy crack spreads calculated automatically

### 2. CME Datamine (Best Quality - Free Registration)
1. Register at: https://www.cmegroup.com/market-data/datamine-historical-data.html
2. Download CSV files for:
   - **ASD** - Singapore Jet/Dubai Crack Spread
   - **SF3** - Singapore HSFO/Brent Crack Spread
3. Save CSV files to `./cme_downloads/` folder
4. Set `DATA_SOURCE = 'cme_csv'` in notebook

### 3. Polygon.io (API - Freemium)
1. Get API key: https://polygon.io/
2. Set environment variable:
   ```bash
   export POLYGON_API_KEY=your_api_key_here
   ```
3. Set `DATA_SOURCE = 'polygon'` in notebook

### 4. Synthetic Data (Always Available)
```python
DATA_SOURCE = 'synthetic'  # Enhanced realistic patterns
```

## Data Quality Comparison

| Source | Coverage | Accuracy | Cost | Setup Time |
|--------|----------|----------|------|------------|
| Yahoo Finance | Good | Fair | Free | 1 min |
| CME Datamine | Excellent | Official | Free | 10 min |
| Polygon.io | Very Good | Good | Freemium | 5 min |
| Synthetic | Complete | Simulated | Free | 0 min |

## Running the Notebook

1. **Install dependencies** (Cell 1 runs automatically):
   ```bash
   pip install yfinance polygon-api-client
   ```

2. **Choose your data source** in Cell 3:
   ```python
   DATA_SOURCE = 'yahoo'  # Change as needed
   ```

3. **Run all cells** - the pipeline will:
   - Fetch real market data
   - Validate data quality
   - Fall back to synthetic if needed
   - Calculate crack spreads automatically

## Data Features

### Real Data Sources Include:
- **Price levels**: Brent, Singapore Jet, HSFO
- **Calculated spreads**: Kero Crack, HSFO Crack, Regrade
- **Quality metrics**: Missing data percentages, validation scores

### Enhanced Synthetic Data Includes:
- **Seasonal patterns**: Summer travel demand, winter heating
- **Crisis simulation**: March 2026 Hormuz shock
- **Realistic volatility**: Stochastic vol, regime changes
- **Market microstructure**: Price noise, jump dynamics

## Troubleshooting

### Yahoo Finance Issues:
- **No data found**: Try different date ranges
- **Missing columns**: Some products have limited history
- **Solution**: Use CME or Polygon for better coverage

### CME CSV Issues:
- **File not found**: Check folder path `./cme_downloads/`
- **Date format errors**: Ensure Trade Date column exists
- **Solution**: Use the provided CSV format template

### Polygon Issues:
- **API key error**: Set POLYGON_API_KEY environment variable
- **Rate limits**: Free tier has limited requests
- **Solution**: Upgrade to paid tier for production use

## Production Recommendations

For **serious quantitative analysis**:

1. **Primary**: CME Datamine (official settlements)
2. **Backup**: Polygon.io (clean API)
3. **Development**: Yahoo Finance (quick testing)
4. **Stress testing**: Synthetic data (crisis scenarios)

## Next Steps

1. **Test with Yahoo Finance** first (instant setup)
2. **Validate results** against your market knowledge
3. **Upgrade to CME** for production-grade accuracy
4. **Customize** the pipeline for your specific needs

The enhanced notebook now provides a robust foundation for real-world crack spread analysis!
