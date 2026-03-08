# Kero Crude Attack

A comprehensive trading system for crude oil crack spread analysis with advanced statistical modeling and visualization capabilities.

## 📊 Overview

This project implements a sophisticated energy trading system focused on kerosene and HSFO crack spreads, featuring:

- **Statistical Analysis**: Rolling Z-scores, Ornstein-Uhlenbeck process modeling
- **Regime Detection**: Hidden Markov Model for market state identification
- **Interactive Visualizations**: Professional plotly dashboards
- **Data Pipeline**: Multiple data sources (Yahoo, CME, Polygon, Synthetic)
- **Risk Management**: Automated alert system and threshold monitoring

## 🎯 Key Features

### 📈 Visualizations
- **Z-Scores Analysis**: Multi-timeframe rolling analysis (30, 60, 90-day windows)
- **Statistical Dashboard**: 3-panel comprehensive analysis with thresholds
- **Regime Detection**: 4-state Hidden Markov Model probability distributions
- **Trading Dashboard**: Professional multi-panel trading interface

### 🔧 Technical Components
- **Data Pipeline**: Flexible data sourcing with fallback mechanisms
- **Feature Engineering**: Advanced statistical indicators and signals
- **Crisis Detection**: Automated market stress identification
- **Configuration Management**: Customizable parameters and presets

### 📁 Project Structure

```
kero-crude-attack/
├── kiro-crude.ipynb              # Main analysis notebook
├── data_pipeline.py              # Data fetching and processing
├── synthetic_data.py             # Synthetic data generation
├── config.py                     # Configuration management
├── 01_z_scores_analysis/         # Z-scores visualization
├── 02_statistical_dashboard/     # Statistical analysis dashboard
├── 03_regime_detection/          # Regime detection dashboard
├── 04_trading_dashboard/         # Trading dashboard (TODO)
├── CME_SETUP_GUIDE.md           # CME Datamine setup guide
├── POLYGON_SETUP_GUIDE.md        # Polygon.io setup guide
└── README_DATA_PIPELINE.md       # Data pipeline documentation
```

## 🚀 Quick Start

### Prerequisites
```bash
pip install pandas numpy plotly hmmlearn arch statsmodels yfinance polygon-api-client kaleido
```

### Run Visualizations
```bash
# Z-Scores Analysis
cd 01_z_scores_analysis
python visualization.py

# Statistical Dashboard
cd 02_statistical_dashboard
python visualization.py

# Regime Detection
cd 03_regime_detection
python visualization.py
```

### Main Notebook
```bash
jupyter notebook kiro-crude.ipynb
# Run cells sequentially for complete analysis
```

## 📊 Data Sources

### Supported Data Sources
1. **Yahoo Finance**: Free, limited historical data
2. **CME Datamine**: Professional-grade futures data
3. **Polygon.io**: Real-time and historical data
4. **Synthetic**: Generated data for testing and development

### Data Products
- **Brent Crude**: Benchmark crude oil prices
- **Singapore Jet**: Aviation fuel prices
- **HSFO 380**: Heavy fuel oil prices
- **Crack Spreads**: Kero and HSFO differentials
- **Market Indicators**: GPR Index, volatility regimes

## 🎯 Trading Strategy

### Statistical Arbitrage
- **Z-Score Thresholds**: Entry/exit signals at ±2σ and ±1.5σ
- **Mean Reversion**: Ornstein-Uhlenbeck process modeling
- **Regime-Based**: Position sizing based on market state

### Risk Management
- **Volatility Regimes**: Dynamic position sizing
- **Crisis Detection**: Automated stress alerts
- **Correlation Analysis**: Multi-asset risk assessment

## 📈 Performance Metrics

### Statistical Indicators
- **Rolling Z-Scores**: 30, 60, 90-day windows
- **OU Parameters**: Mean reversion speed and volatility
- **Regime Probabilities**: Market state transitions
- **Crisis Events**: Automated detection and alerts

### Visual Outputs
- **Interactive Charts**: Zoom, pan, hover information
- **Professional Styling**: Dark theme, color coding
- **Export Options**: PNG, HTML, PDF formats
- **Real-time Updates**: Live data integration

## 🔧 Configuration

### Customizable Parameters
- **Time Windows**: Adjust rolling periods
- **Threshold Levels**: Set signal thresholds
- **Risk Limits**: Configure position sizing
- **Data Sources**: Switch between providers

### Preset Configurations
- **Conservative**: Lower risk, higher thresholds
- **Aggressive**: Higher risk, lower thresholds
- **Balanced**: Default optimal settings

## 📚 Documentation

- **[Data Pipeline Guide](README_DATA_PIPELINE.md)**: Data setup and configuration
- **[CME Setup Guide](CME_SETUP_GUIDE.md)**: CME Datamine integration
- **[Polygon Setup Guide](POLYGON_SETUP_GUIDE.md)**: Polygon.io API setup
- **[Visualizations Guide](NOTEBOOK_VISUALIZATIONS.md)**: Complete visualization documentation

## 🚀 Deployment

### Production Setup
- **Data Updates**: Automated pipeline scheduling
- **Alert System**: Email/SMS notifications
- **Web Dashboard**: Interactive trading interface
- **API Integration**: Real-time data feeds

### Monitoring
- **Performance Tracking**: Strategy performance metrics
- **Risk Monitoring**: Position and exposure limits
- **Data Quality**: Validation and error handling
- **System Health**: Service availability monitoring

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to branch (`git push origin feature/AmazingFeature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## ⚠️ Disclaimer

This software is for educational and research purposes only. Trading financial markets involves substantial risk of loss. Past performance is not indicative of future results. Use at your own risk.

## 📞 Contact

For questions and support, please open an issue in the GitHub repository.

---

**Kero Crude Attack** - Advanced Energy Trading Analytics 🛢️📊
