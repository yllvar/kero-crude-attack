# CME Datamine Setup Guide
# Step-by-step instructions for production-grade crack spread data

## Overview
CME Group provides official settlement data for Singapore energy crack spreads. This is the **gold standard** for professional analysis.

## Registration Process

### 1. Create Account
1. Visit: https://www.cmegroup.com/market-data/datamine-historical-data.html
2. Click "Register" for free access
3. Fill out registration form (company/individual both accepted)
4. Verify email and activate account

### 2. Navigate to Data Download
1. Login to your CME Datamine account
2. Search for these products:
   - **Singapore Jet/Dubai Crack Spread** → Symbol: `ASD`
   - **Singapore HSFO/Brent Crack Spread** → Symbol: `SF3`
   - **Singapore Jet Kerosene Swap** → Symbol: `AKS` (optional)

### 3. Download Historical Data

#### For Jet/Dubai Crack (ASD):
1. Search "ASD" or "Singapore Jet Dubai Crack"
2. Select "Daily Settlement" data
3. Choose date range (recommend 2020-present)
4. Download as CSV format
5. Save as: `./cme_downloads/ASD_daily.csv`

#### For HSFO/Brent Crack (SF3):
1. Search "SF3" or "Singapore HSFO Brent Crack"
2. Select "Daily Settlement" data
3. Choose date range (recommend 2020-present)
4. Download as CSV format
5. Save as: `./cme_downloads/SF3_daily.csv`

#### Optional - Jet Swap (AKS):
1. Search "AKS" or "Singapore Jet Swap"
2. Download if available for additional validation

## File Structure Setup

Create the required directory structure:
```bash
mkdir -p ./cme_downloads
```

Your folder should look like:
```
kiro-crack/
├── cme_downloads/
│   ├── ASD_daily.csv      # Singapore Jet/Dubai Crack
│   ├── SF3_daily.csv      # Singapore HSFO/Brent Crack
│   └── AKS_daily.csv      # Optional: Singapore Jet Swap
├── kiro-crude.ipynb
├── data_pipeline.py
└── ...
```

## CSV Format Requirements

CME downloads should have these columns (may vary slightly):
- **Trade Date**: Settlement date
- **Settle**: Settlement price
- **Volume**: Trading volume (optional)
- **Open Interest**: Open interest (optional)

### Example ASD_daily.csv:
```
Trade Date,Settle,Volume,Open Interest
2024-01-02,35.25,1245,8765
2024-01-03,35.80,1356,8890
2024-01-04,36.15,1423,9012
```

## Configuration in Notebook

Once files are downloaded and placed correctly:

1. **Open** `kiro-crude.ipynb`
2. **Find** the configuration section in Cell 3
3. **Change** the data source:
   ```python
   DATA_SOURCE = 'cme_csv'  # Changed from 'synthetic'
   ```

4. **Run** the notebook - it will automatically:
   - Load all CSV files from `./cme_downloads/`
   - Merge by date
   - Validate data quality
   - Calculate additional spreads

## Data Quality Validation

The pipeline will automatically check:
- ✅ Date continuity (no gaps)
- ✅ Price reasonableness (no outliers)
- ✅ Missing data percentages
- ✅ Settlement price consistency

## Troubleshooting

### Common Issues:

#### "No CSV files found"
- **Solution**: Check folder path `./cme_downloads/`
- **Verify**: Files have `.csv` extension

#### "Date format errors"
- **Solution**: Ensure "Trade Date" column exists
- **Check**: Date format is YYYY-MM-DD

#### "Empty data after merge"
- **Solution**: Check date ranges overlap
- **Verify**: All files have same date format

### Data Quality Issues:

#### Missing Settlements
- **Normal**: Some holidays have no settlements
- **Solution**: Pipeline handles gaps automatically

#### Price Jumps
- **Check**: For contract rollovers (quarterly)
- **Normal**: Small gaps between contract months

## Advanced Configuration

### Multiple Contract Years:
For higher frequency data, download individual contracts:
- `ASDH26` (March 2026)
- `ASDM26` (June 2026)
- `ASDU26` (September 2026)

### Custom Date Ranges:
Download specific periods:
- Crisis periods (2020, 2022, 2024)
- Recent data (last 90 days)
- Historical backtesting (2020-present)

## Production Best Practices

### Data Updates:
1. **Daily**: Download latest settlements
2. **Weekly**: Update complete dataset
3. **Monthly**: Archive historical data

### Automation:
```bash
# Example cron script for daily updates
0 18 * * 1-5 /usr/bin/python3 /path/to/update_cme_data.py
```

### Backup:
1. **Cloud storage**: Archive CSV files
2. **Version control**: Track data changes
3. **Redundancy**: Multiple download sources

## Next Steps After Setup

1. **Test with CME data**: Set `DATA_SOURCE = 'cme_csv'`
2. **Validate results**: Compare with known crisis periods
3. **Adjust thresholds**: Based on real data ranges
4. **Set up alerts**: Configure real-time monitoring

## Support Resources

- **CME Help**: https://www.cmegroup.com/help/
- **Data Documentation**: Available in download portal
- **Contract Specs**: Check product specifications for details

---

**✅ Ready for Production**: Once CME data is loaded, you'll have official settlement data for professional crack spread analysis!
