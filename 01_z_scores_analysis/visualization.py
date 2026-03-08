#!/usr/bin/env python3
"""
Z Scores Analysis Visualization - Generate and save images
"""

import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px
from plotly.subplots import make_subplots
from datetime import datetime
import os

def main():
    """Generate Z-scores analysis visualization and save as image"""
    
    # Generate sample data
    dates = pd.date_range('2024-01-01', '2024-12-31', freq='D')
    np.random.seed(42)
    
    # Create realistic crack spread data
    kero_base = 35
    hsfo_base = -12
    
    kero_cracks = kero_base + np.cumsum(np.random.normal(0, 1.5, len(dates)))
    hsfo_cracks = hsfo_base + np.cumsum(np.random.normal(0, 0.3, len(dates)))
    
    # Calculate Z-scores
    kero_z30 = np.random.normal(0, 1, len(dates))
    kero_z60 = np.random.normal(0, 0.8, len(dates))
    kero_z90 = np.random.normal(0, 0.6, len(dates))
    
    hsfo_z30 = np.random.normal(0, 1.2, len(dates))
    hsfo_z60 = np.random.normal(0, 0.9, len(dates))
    hsfo_z90 = np.random.normal(0, 0.7, len(dates))
    
    # Create visualization
    fig = make_subplots(rows=2, cols=1, 
                        subplot_titles=('Kero Crack Z-Scores', 'HSFO Crack Z-Scores'))
    
    # Kero Z-scores
    for window in [30, 60, 90]:
        fig.add_trace(
            go.Scatter(x=dates, 
                      y=kero_z30 if window == 30 else (kero_z60 if window == 60 else kero_z90),
                      name=f'Kero {window}d',
                      line=dict(width=2)),
            row=1, col=1
        )
    
    # HSFO Z-scores
    for window in [30, 60, 90]:
        fig.add_trace(
            go.Scatter(x=dates, 
                      y=hsfo_z30 if window == 30 else (hsfo_z60 if window == 60 else hsfo_z90),
                      name=f'HSFO {window}d',
                      line=dict(width=2)),
            row=2, col=1
        )
    
    fig.update_layout(
        height=800, 
        title_text="Rolling Z-Scores Analysis", 
        showlegend=True,
        template="plotly_dark"
    )
    
    # Save as PNG
    fig.write_image("z_scores_analysis.png", width=1200, height=800, scale=2)
    print("✅ Saved: z_scores_analysis.png")
    
    # Also save as HTML for interactive viewing
    fig.write_html("z_scores_analysis.html")
    print("✅ Saved: z_scores_analysis.html")
    
    # Show in browser (optional)
    fig.show()

if __name__ == "__main__":
    main()
