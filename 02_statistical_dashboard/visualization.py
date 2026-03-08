#!/usr/bin/env python3
"""
Statistical Dashboard Visualization - Generate and save images
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime
import os

def main():
    """Generate statistical dashboard and save as image"""
    
    # Generate sample data
    dates = pd.date_range('2024-01-01', '2024-12-31', freq='D')
    np.random.seed(42)
    
    # Create realistic crack spread data
    kero_base = 35
    hsfo_base = -12
    
    kero_cracks = kero_base + np.cumsum(np.random.normal(0, 2, len(dates)))
    hsfo_cracks = hsfo_base + np.cumsum(np.random.normal(0, 0.5, len(dates)))
    
    # Calculate moving averages
    kero_ma = pd.Series(kero_cracks).rolling(90).mean()
    hsfo_ma = pd.Series(hsfo_cracks).rolling(90).mean()
    
    # Calculate Z-scores
    kero_z30 = np.random.normal(0, 1.5, len(dates))
    hsfo_z30 = np.random.normal(0, 1.2, len(dates))
    
    # Calculate OU deviations
    kero_ou_theta = np.mean(kero_cracks)
    kero_ou_sigma = np.std(kero_cracks)
    kero_ou_dev = (kero_cracks - kero_ou_theta) / kero_ou_sigma
    
    hsfo_ou_theta = np.mean(hsfo_cracks)
    hsfo_ou_sigma = np.std(hsfo_cracks)
    hsfo_ou_dev = (hsfo_cracks - hsfo_ou_theta) / hsfo_ou_sigma
    
    # Create 3-panel visualization
    fig = make_subplots(rows=3, cols=1,
                        subplot_titles=('Crack Spreads vs Mean',
                                      'Z-Scores with Thresholds',
                                      'OU Process Deviations'),
                        vertical_spacing=0.1,
                        row_heights=[0.4, 0.3, 0.3])
    
    # Panel 1: Crack spreads with mean lines
    fig.add_trace(
        go.Scatter(x=dates, y=kero_cracks,
                   name='Kero Crack', line=dict(color='blue')),
        row=1, col=1
    )
    fig.add_trace(
        go.Scatter(x=dates, y=hsfo_cracks,
                   name='HSFO Crack', line=dict(color='red')),
        row=1, col=1
    )
    
    # Add mean lines
    fig.add_trace(
        go.Scatter(x=dates, y=kero_ma,
                   name='Kero 90d Mean', line=dict(color='blue', dash='dash')),
        row=1, col=1
    )
    fig.add_trace(
        go.Scatter(x=dates, y=hsfo_ma,
                   name='HSFO 90d Mean', line=dict(color='red', dash='dash')),
        row=1, col=1
    )
    
    # Panel 2: Z-scores with thresholds
    fig.add_trace(
        go.Scatter(x=dates, y=kero_z30,
                   name='Kero Z-score', line=dict(color='blue')),
        row=2, col=1
    )
    fig.add_trace(
        go.Scatter(x=dates, y=hsfo_z30,
                   name='HSFO Z-score', line=dict(color='red')),
        row=2, col=1
    )
    
    # Add threshold lines
    fig.add_hline(y=2.0, line_dash="dash", line_color="yellow",
                  annotation_text="Short Signal", row=2, col=1)
    fig.add_hline(y=-1.5, line_dash="dash", line_color="green",
                  annotation_text="Long Signal", row=2, col=1)
    
    # Panel 3: OU deviations
    fig.add_trace(
        go.Scatter(x=dates, y=kero_ou_dev,
                  name='Kero Crack OU σ',
                  line=dict(color='blue')),
        row=3, col=1
    )
    fig.add_trace(
        go.Scatter(x=dates, y=hsfo_ou_dev,
                  name='HSFO Crack OU σ',
                  line=dict(color='red')),
        row=3, col=1
    )
    
    # Add 3-sigma threshold lines
    fig.add_hline(y=3, line_dash="dash", line_color="red",
                  annotation_text="3σ", row=3, col=1)
    fig.add_hline(y=-3, line_dash="dash", line_color="red",
                  annotation_text="-3σ", row=3, col=1)
    
    fig.update_layout(height=1000, showlegend=True,
                     title_text="Statistical Observation Dashboard",
                     template="plotly_dark")
    
    # Save as PNG
    fig.write_image("statistical_dashboard.png", width=1400, height=1000, scale=2)
    print("✅ Saved: statistical_dashboard.png")
    
    # Also save as HTML
    fig.write_html("statistical_dashboard.html")
    print("✅ Saved: statistical_dashboard.html")
    
    # Show in browser
    fig.show()

if __name__ == "__main__":
    main()
