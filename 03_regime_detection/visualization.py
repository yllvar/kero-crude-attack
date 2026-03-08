#!/usr/bin/env python3
"""
Regime Detection Visualization - Generate and save images
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime
import os

def main():
    """Generate regime detection dashboard and save as image"""
    
    # Generate sample data
    dates = pd.date_range('2024-01-01', '2024-12-31', freq='D')
    np.random.seed(42)
    
    # Create realistic crack spread data
    kero_base = 35
    hsfo_base = -12
    
    kero_cracks = kero_base + np.cumsum(np.random.normal(0, 2, len(dates)))
    hsfo_cracks = hsfo_base + np.cumsum(np.random.normal(0, 0.5, len(dates)))
    
    # Generate regime probabilities (simulated)
    n_regimes = 4
    regime_names = ['Normal', 'Supply-Shock', 'Bottoms-Shock', 'Full-Barrel-Stress']
    colors = ['green', 'yellow', 'orange', 'red']
    
    # Simulate regime transitions
    regime_probs = np.random.dirichlet(np.ones(n_regimes), len(dates))
    
    # Create 2-panel visualization
    fig = make_subplots(rows=2, cols=1,
                        subplot_titles=('Crack Spreads with Regimes',
                                      'Regime Probabilities'),
                        vertical_spacing=0.15,
                        row_heights=[0.6, 0.4])
    
    # Panel 1: Crack spreads with regime coloring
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
    
    # Panel 2: Regime probability stacked area chart
    for i, (regime, color) in enumerate(zip(regime_names, colors)):
        fig.add_trace(
            go.Scatter(x=dates,
                        y=regime_probs[:, i],
                        name=regime,
                        fill='tonexty',
                        line=dict(color=color))
        )
    
    fig.update_layout(height=800,
                     title_text="Regime Detection Dashboard",
                     showlegend=True,
                     template="plotly_dark")
    
    fig.update_xaxes(title_text="Date", row=2, col=1)
    fig.update_yaxes(title_text="Crack Spread ($/bbl)", row=1, col=1)
    fig.update_yaxes(title_text="Regime Probability", row=2, col=1)
    
    # Save as PNG
    fig.write_image("regime_detection.png", width=1400, height=800, scale=2)
    print("✅ Saved: regime_detection.png")
    
    # Also save as HTML
    fig.write_html("regime_detection.html")
    print("✅ Saved: regime_detection.html")
    
    # Show in browser
    fig.show()

if __name__ == "__main__":
    main()
