"""
Synthetic data generator for Singapore Energy Markets
Enhanced version with realistic market patterns
"""

import numpy as np
import pandas as pd
from datetime import datetime, timedelta
from typing import Optional

def generate_synthetic_data(start_date: str, end_date: str, shock_date: Optional[datetime.date] = None) -> pd.DataFrame:
    """
    Generate enhanced synthetic daily price data with realistic market patterns
    
    Parameters:
    -----------
    start_date : str
        Start date in YYYY-MM-DD format
    end_date : str
        End date in YYYY-MM-DD format
    shock_date : datetime.date, optional
        Date for crisis shock simulation
        
    Returns:
    --------
    pd.DataFrame
        Synthetic price data with enhanced patterns
    """
    
    # Generate date range (business days)
    dates = pd.date_range(start=start_date, end=end_date, freq='B')
    n_days = len(dates)
    
    if shock_date is None:
        shock_date = datetime(2026, 3, 8).date()
    
    # Base market parameters (realistic for 2025-2026)
    brent_mean, brent_vol = 85.0, 0.018  # Brent around $85/bbl, 1.8% daily vol
    kero_premium_mean, kero_vol = 35.0, 0.025  # Normal kero crack ~$35/bbl
    hsfo_discount_mean, hsfo_vol = -12.0, 0.022  # Normal HSFO discount ~-$12/bbl
    
    # Generate Brent prices with enhanced mean reversion and trends
    brent_prices = np.zeros(n_days)
    brent_prices[0] = brent_mean
    
    # Add trend components (geopolitical risk premium)
    trend = np.zeros(n_days)
    for i in range(n_days):
        # Gradual trend increase (simulating rising tensions)
        trend[i] = 0.0001 * i  # Small upward trend
        
        # Add periodic volatility spikes
        if i % 60 == 0:  # Monthly volatility events
            trend[i] += np.random.normal(0, 2)
    
    for t in range(1, n_days):
        shock = 1 if dates[t].date() == shock_date else 0
        
        # Enhanced mean reversion with trend
        equilibrium = brent_mean + trend[t]
        drift = 0.08 * (equilibrium - brent_prices[t-1])
        
        # Stochastic volatility
        vol_modifier = 1 + shock * 2  # Triple vol during shock
        current_vol = brent_vol * vol_modifier
        
        diffusion = current_vol * np.random.randn()
        
        # Jump component (larger during crisis)
        jump_size = 0.12 if shock else 0.02  # 12% jump vs normal 2%
        jump = shock * jump_size * brent_prices[t-1]
        
        brent_prices[t] = brent_prices[t-1] + drift + diffusion + jump
    
    # Generate Kero premium with seasonal patterns
    kero_cracks = np.zeros(n_days)
    kero_cracks[0] = kero_premium_mean
    
    # Seasonal factors (jet fuel demand)
    for i in range(n_days):
        day_of_year = dates[i].dayofyear
        
        # Summer travel season (June-August) increases jet demand
        summer_factor = 5 * np.sin(2 * np.pi * (day_of_year - 80) / 365)
        
        # Winter heating season (Nov-Feb) also affects kerosene
        winter_factor = 3 * np.sin(2 * np.pi * (day_of_year + 100) / 365)
        
        seasonal_effect = summer_factor + winter_factor
        
        for t in range(1, n_days):
            if t == i:
                shock = 1 if dates[t].date() == shock_date else 0
                
                # Mean reversion to seasonal-adjusted equilibrium
                equilibrium = kero_premium_mean + seasonal_effect
                drift = 0.12 * (equilibrium - kero_cracks[t-1])
                
                # Crisis response (jet fuel spikes first)
                diffusion = kero_vol * np.random.randn()
                jump = shock * 46  # +$46 spike on shock date (based on March 2026)
                
                kero_cracks[t] = kero_cracks[t-1] + drift + diffusion + jump
    
    # Generate HSFO discount with different dynamics
    hsfo_cracks = np.zeros(n_days)
    hsfo_cracks[0] = hsfo_discount_mean
    
    for t in range(1, n_days):
        shock = 1 if dates[t].date() == shock_date else 0
        
        # HSFO has different dynamics - slower to react but dramatic flips
        equilibrium = hsfo_discount_mean
        drift = 0.10 * (equilibrium - hsfo_cracks[t-1])
        
        diffusion = hsfo_vol * np.random.randn()
        
        # HSFO flip during crisis (from discount to premium)
        jump = shock * 32  # +$32 jump to flip positive
        
        hsfo_cracks[t] = hsfo_cracks[t-1] + drift + diffusion + jump
    
    # Calculate product prices
    kero_prices = brent_prices + kero_cracks
    hsfo_prices = brent_prices + hsfo_cracks
    
    # Generate enhanced GPR index (Geopolitical Risk)
    gpr_base = 100
    gpr_index = np.zeros(n_days)
    gpr_index[0] = gpr_base
    
    for t in range(1, n_days):
        shock = 1 if dates[t].date() == shock_date else 0
        
        # GPR has persistence and clustering
        drift = 0.05 * (gpr_base - gpr_index[t-1])
        diffusion = 1.5 * np.random.randn()
        
        # Crisis spike with persistence
        jump = shock * 150
        if shock and t > 0:
            # Add persistence after shock
            gpr_index[t] = gpr_index[t-1] * 1.5  # 50% sustained increase
        
        gpr_index[t] = gpr_index[t-1] + drift + diffusion + jump
    
    # Add market microstructure noise
    noise_level = 0.1
    brent_prices += np.random.normal(0, noise_level, n_days)
    kero_cracks += np.random.normal(0, noise_level * 1.2, n_days)
    hsfo_cracks += np.random.normal(0, noise_level * 0.8, n_days)
    
    # Create DataFrame
    df = pd.DataFrame({
        'Date': dates,
        'Brent': brent_prices,
        'Singapore_Jet': kero_prices,
        'HSFO_380': hsfo_prices,
        'Kero_Crack': kero_cracks,
        'HSFO_Crack': hsfo_cracks,
        'GPR_Index': gpr_index
    })
    
    # Add derived spreads
    df['Regrade'] = df['Singapore_Jet'] - df['HSFO_380']
    
    # Add additional market indicators
    df['Crack_Spread_Ratio'] = df['Kero_Crack'] / abs(df['HSFO_Crack'])
    df['Total_Barrel_Premium'] = df['Kero_Crack'] + df['HSFO_Crack']
    
    # Add volatility regime indicator
    df['Vol_Regime'] = np.where(df['GPR_Index'] > 150, 'HIGH', 
                               np.where(df['GPR_Index'] > 120, 'MEDIUM', 'LOW'))
    
    return df.set_index('Date')

if __name__ == "__main__":
    # Test the generator
    print("Testing enhanced synthetic data generator...")
    
    df_test = generate_synthetic_data("2025-01-01", "2026-06-30")
    
    print(f"Generated {len(df_test)} observations")
    print(f"Date range: {df_test.index.min()} to {df_test.index.max()}")
    print("\nSample data:")
    print(df_test.head())
    print("\nShock period statistics:")
    shock_date = datetime(2026, 3, 8).date()
    shock_data = df_test[df_test.index.date == shock_date]
    if not shock_data.empty:
        print(shock_data[['Kero_Crack', 'HSFO_Crack', 'GPR_Index']])
    
    print("\nSynthetic data generator working!")
