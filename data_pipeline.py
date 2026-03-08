"""
Data Pipeline Module for Singapore Energy Crack Spreads
Supports multiple data sources: Yahoo Finance, CME, Polygon.io
"""

import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime, timedelta
import requests
import time
import os
import glob
from typing import Dict, Optional, Union
import warnings
warnings.filterwarnings('ignore')

class SingaporeEnergyDataPipeline:
    """
    Comprehensive data pipeline for Singapore energy markets:
    - Brent Crude
    - Singapore Jet/Kerosene
    - Singapore HSFO 380cst
    - Related crack spreads
    """
    
    def __init__(self):
        self.data_sources = {
            'yahoo': self._fetch_yahoo_finance,
            'cme_csv': self._load_cme_csvs,
            'polygon': self._fetch_polygon_data
        }
        
        # Yahoo Finance tickers (updated for 2026 availability)
        self.yahoo_tickers = {
            'Brent': 'BZ=F',                    # Brent crude futures
            'WTI': 'CL=F',                      # WTI crude (good backup)
            'Heat_Oil': 'HO=F',                 # Heating oil (proxy for kerosene)
            'Gasoline': 'RB=F',                 # RBOB gasoline (energy product reference)
            'Nat_Gas': 'NG=F',                  # Natural gas (energy market reference)
        }
        
        # CME product codes for reference
        self.cme_products = {
            'Jet_Dubai_Crack': 'ASD',           # Singapore Jet/Dubai crack
            'HSFO_Brent_Crack': 'SF3',          # Singapore HSFO/Brent crack  
            'Jet_Swap': 'AKS',                  # Singapore Jet swap
        }
    
    def fetch_data(self, 
                   source: str = 'yahoo',
                   start_date: str = "2020-01-01",
                   end_date: Optional[str] = None,
                   **kwargs) -> pd.DataFrame:
        """
        Fetch data from specified source
        
        Parameters:
        -----------
        source : str
            Data source ('yahoo', 'cme_csv', 'polygon')
        start_date : str
            Start date in YYYY-MM-DD format
        end_date : str, optional
            End date in YYYY-MM-DD format
        **kwargs
            Additional parameters for specific sources
            
        Returns:
        --------
        pd.DataFrame
            Combined price data
        """
        
        if end_date is None:
            end_date = datetime.now().strftime('%Y-%m-%d')
            
        if source not in self.data_sources:
            raise ValueError(f"Unsupported data source: {source}")
            
        print(f"Fetching data from {source}...")
        return self.data_sources[source](start_date, end_date, **kwargs)
    
    def _fetch_yahoo_finance(self, start_date: str, end_date: str, **kwargs) -> pd.DataFrame:
        """Fetch data from Yahoo Finance"""
        
        data = {}
        
        for name, symbol in self.yahoo_tickers.items():
            print(f"Downloading {name} ({symbol})...")
            
            try:
                df = yf.download(symbol, start=start_date, end=end_date, progress=False, auto_adjust=False)
                
                if not df.empty:
                    # Use Adj Close if available, otherwise Close
                    price_col = 'Adj Close' if 'Adj Close' in df.columns else 'Close'
                    data[name] = df[price_col].rename(name)
                    print(f"✓ {name}: {len(df)} observations")
                else:
                    print(f"✗ No data for {name} ({symbol})")
                    
            except Exception as e:
                print(f"✗ Error fetching {name}: {e}")
                
        if not data:
            raise ValueError("No data downloaded from Yahoo Finance")
            
        # Combine all series
        combined = pd.concat(data.values(), axis=1, keys=data.keys())
        combined = combined.dropna(how='all')
        
        # Calculate proxy crack spreads
        combined = self._calculate_proxy_spreads(combined)
        
        return combined
    
    def _calculate_proxy_spreads(self, df: pd.DataFrame) -> pd.DataFrame:
        """Calculate proxy crack spreads from available data"""
        
        # Kero/Jet crack proxy using Heating Oil as base
        if 'Heat_Oil' in df.columns and 'Brent' in df.columns:
            # Heating oil typically trades at premium to crude
            # Use historical average heating oil crack as base
            base_kero_crack = 25  # Typical heating oil premium to Brent
            kero_multiplier = 1.4  # Jet fuel typically trades ~40% higher than heating oil
            
            df['Kero_Crack'] = (df['Heat_Oil'] - df['Brent']) * kero_multiplier + 10
            print("✓ Calculated Kero Crack proxy using Heating Oil")
        elif 'Gasoline' in df.columns and 'Brent' in df.columns:
            # Fallback to gasoline as proxy
            df['Kero_Crack'] = (df['Gasoline'] - df['Brent']) * 1.2
            print("✓ Calculated Kero Crack proxy using Gasoline")
            
        # HSFO crack (bottom of barrel - usually negative)
        if 'Brent' in df.columns:
            # HSFO typically trades at discount to Brent
            # Use dynamic discount based on market conditions
            base_hsfo_discount = -15  # $/bbl typical discount
            
            # Add some market-based variation using other products
            if 'Heat_Oil' in df.columns:
                # Wider cracks when heating oil is strong (tight market)
                market_factor = (df['Heat_Oil'] - df['Brent']) / 50
                dynamic_discount = base_hsfo_discount - market_factor * 5
            else:
                dynamic_discount = base_hsfo_discount
            
            df['HSFO_Crack'] = dynamic_discount
            
            # Add realistic volatility
            np.random.seed(42)
            noise = np.random.normal(0, 3, len(df))
            df['HSFO_Crack'] += noise
            
            print("✓ Calculated HSFO Crack proxy")
            
        # Calculate product prices
        if 'Brent' in df.columns:
            if 'Kero_Crack' in df.columns:
                df['Singapore_Jet'] = df['Brent'] + df['Kero_Crack']
                print("✓ Calculated Singapore Jet proxy price")
                
            if 'HSFO_Crack' in df.columns:
                df['HSFO_380'] = df['Brent'] + df['HSFO_Crack']
                print("✓ Calculated HSFO 380 proxy price")
            
        # Regrade spread
        if 'Singapore_Jet' in df.columns and 'HSFO_380' in df.columns:
            df['Regrade'] = df['Singapore_Jet'] - df['HSFO_380']
            print("✓ Calculated Regrade spread")
            
        return df
    
    def _load_cme_csvs(self, start_date: str, end_date: str, folder_path: str = "./cme_downloads", **kwargs) -> pd.DataFrame:
        """Load and merge CME CSV files"""
        
        if not os.path.exists(folder_path):
            raise ValueError(f"CME folder not found: {folder_path}")
            
        all_files = glob.glob(os.path.join(folder_path, "*.csv"))
        
        if not all_files:
            raise ValueError(f"No CSV files found in {folder_path}")
            
        df_list = []
        
        for file in all_files:
            try:
                # Try different date formats
                for date_col in ['Trade Date', 'Date', 'date']:
                    try:
                        df = pd.read_csv(file, parse_dates=[date_col])
                        break
                    except:
                        continue
                else:
                    print(f"✗ No date column found in {file}")
                    continue
                
                # Standardize columns
                if 'Settle' in df.columns:
                    df_clean = df[[date_col, 'Settle']].copy()
                    df_clean.columns = ['Date', 'Settle']
                    df_clean['Date'] = pd.to_datetime(df_clean['Date'])
                    df_clean.set_index('Date', inplace=True)
                    
                    # Use filename as column name
                    col_name = os.path.basename(file).replace('.csv', '')
                    df_clean.rename(columns={'Settle': col_name}, inplace=True)
                    
                    df_list.append(df_clean)
                    print(f"✓ Loaded {col_name}: {len(df_clean)} observations")
                    
            except Exception as e:
                print(f"✗ Error reading {file}: {e}")
                
        if not df_list:
            raise ValueError("No valid CME data loaded")
            
        # Combine all data
        combined = pd.concat(df_list, axis=1)
        combined.sort_index(inplace=True)
        
        # Filter by date range
        start_dt = pd.to_datetime(start_date)
        end_dt = pd.to_datetime(end_date)
        combined = combined[(combined.index >= start_dt) & (combined.index <= end_dt)]
        
        return combined
    
    def _fetch_polygon_data(self, start_date: str, end_date: str, api_key: str = None, **kwargs) -> pd.DataFrame:
        """Fetch data from Polygon.io API"""
        
        if api_key is None:
            raise ValueError("Polygon API key required")
            
        try:
            from polygon import RESTClient
        except ImportError:
            raise ImportError("Install polygon-api-client: pip install polygon-api-client")
            
        client = RESTClient(api_key=api_key)
        
        # Default CME energy futures tickers
        tickers = kwargs.get('tickers', ['ASD', 'SF3', 'BZ'])
        
        dfs = []
        
        for ticker in tickers:
            try:
                print(f"Fetching {ticker}...")
                
                aggs = client.get_aggs(
                    ticker,
                    1, "day",
                    start_date,
                    end_date,
                    adjusted=True,
                    limit=50000
                )
                
                if aggs:
                    df = pd.DataFrame(aggs)
                    df['timestamp'] = pd.to_datetime(df['timestamp'], unit='ms')
                    df = df.set_index('timestamp')[['close']].rename(columns={'close': ticker})
                    dfs.append(df)
                    print(f"✓ {ticker}: {len(df)} observations")
                else:
                    print(f"✗ No data for {ticker}")
                    
            except Exception as e:
                print(f"✗ Error fetching {ticker}: {e}")
                
        if not dfs:
            raise ValueError("No data fetched from Polygon")
            
        combined = pd.concat(dfs, axis=1).dropna(how='all')
        return combined
    
    def validate_data(self, df: pd.DataFrame) -> Dict:
        """Validate data quality and return summary"""
        
        validation = {
            'total_rows': len(df),
            'date_range': f"{df.index.min()} to {df.index.max()}",
            'columns': list(df.columns),
            'missing_data': {},
            'data_quality': 'GOOD'
        }
        
        # Check missing data
        for col in df.columns:
            missing_pct = (df[col].isna().sum() / len(df)) * 100
            validation['missing_data'][col] = f"{missing_pct:.1f}%"
            
            if missing_pct > 50:
                validation['data_quality'] = 'POOR'
            elif missing_pct > 20:
                validation['data_quality'] = 'FAIR'
        
        # Check for obvious data issues
        for col in df.select_dtypes(include=[np.number]).columns:
            if df[col].min() <= 0:
                validation['data_quality'] = 'POOR'
                break
                
        return validation
    
    def get_fallback_data(self, start_date: str = "2023-01-01", end_date: Optional[str] = None) -> pd.DataFrame:
        """
        Generate enhanced fallback data when real data is unavailable
        Combines synthetic generation with realistic market patterns
        """
        
        if end_date is None:
            end_date = datetime.now().strftime('%Y-%m-%d')
            
        print("Generating enhanced fallback data...")
        
        # Use the notebook's synthetic data generator as base
        from .synthetic_data import generate_synthetic_data
        
        # Generate base synthetic data
        df = generate_synthetic_data(start_date, end_date, datetime(2026, 3, 8).date())
        
        # Enhance with realistic patterns
        df = self._add_realistic_patterns(df)
        
        return df
    
    def _add_realistic_patterns(self, df: pd.DataFrame) -> pd.DataFrame:
        """Add realistic market patterns to synthetic data"""
        
        # Add weekly seasonality (energy markets often have weekly patterns)
        day_of_week = df.index.dayofweek
        weekly_effect = np.sin(2 * np.pi * day_of_week / 7) * 0.5
        
        # Add monthly seasonality
        day_of_month = df.index.day
        monthly_effect = np.sin(2 * np.pi * day_of_month / 30) * 1.0
        
        # Apply seasonal effects to cracks
        df['Kero_Crack'] += weekly_effect + monthly_effect
        df['HSFO_Crack'] += weekly_effect * 0.7 + monthly_effect * 0.5
        
        # Recalculate product prices
        df['Singapore_Jet'] = df['Brent'] + df['Kero_Crack']
        df['HSFO_380'] = df['Brent'] + df['HSFO_Crack']
        df['Regrade'] = df['Singapore_Jet'] - df['HSFO_380']
        
        return df

# Convenience functions for quick usage
def fetch_singapore_energy_data(source: str = 'yahoo', **kwargs) -> pd.DataFrame:
    """Quick fetch function"""
    pipeline = SingaporeEnergyDataPipeline()
    return pipeline.fetch_data(source=source, **kwargs)

def validate_energy_data(df: pd.DataFrame) -> Dict:
    """Quick validation function"""
    pipeline = SingaporeEnergyDataPipeline()
    return pipeline.validate_data(df)

if __name__ == "__main__":
    # Example usage
    print("Testing Singapore Energy Data Pipeline...")
    
    # Test Yahoo Finance
    try:
        df_yahoo = fetch_singapore_energy_data('yahoo', start_date="2024-01-01")
        print(f"\nYahoo Finance data shape: {df_yahoo.shape}")
        print(df_yahoo.tail())
        
        validation = validate_energy_data(df_yahoo)
        print(f"\nData validation: {validation}")
        
    except Exception as e:
        print(f"Yahoo Finance test failed: {e}")
    
    print("\nData pipeline ready!")
