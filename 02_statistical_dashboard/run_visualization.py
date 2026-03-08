#!/usr/bin/env python3
"""
Standalone execution script for Statistical Dashboard
"""

import sys
import os
sys.path.append('.')

# Import the visualization
from visualization import main as viz_main

if __name__ == '__main__':
    print(f'🚀 Running {viz_type.replace('_', ' ').title()}...')
    viz_main()
    print('✅ Visualization complete!')
