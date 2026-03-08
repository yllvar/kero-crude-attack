"""
Configuration Module for BarrelCrack Sentinel
Customizable parameters for crisis detection and analysis
"""

from dataclasses import dataclass
from typing import Dict, List, Tuple
import numpy as np

@dataclass
class CrisisThresholds:
    """Customizable crisis detection thresholds"""
    
    # Kero/Jet Crack thresholds ($/bbl)
    kero_crack_normal: float = 40.0      # Normal upper bound
    kero_crack_high: float = 70.0         # High stress level
    kero_crack_extreme: float = 85.0      # Extreme crisis level
    
    # HSFO Crack thresholds ($/bbl)
    hsfo_crack_normal: float = -5.0      # Normal range (negative)
    hsfo_crack_positive: float = 15.0    # Turns positive (rare crisis signal)
    hsfo_crack_extreme: float = 30.0      # Extreme positive
    
    # Geopolitical Risk Index
    gpr_normal: float = 120.0             # Normal background risk
    gpr_high: float = 150.0               # Elevated risk
    gpr_extreme: float = 200.0            # Extreme geopolitical stress
    
    # Combined crisis indicators
    simultaneous_crisis: bool = True       # Both spreads in crisis
    regrade_widening: float = 50.0        # Regrade spread threshold
    
    def get_crisis_level(self, kero_crack: float, hsfo_crack: float, gpr: float) -> str:
        """Determine crisis level based on current values"""
        
        kero_level = self._get_kero_level(kero_crack)
        hsfo_level = self._get_hsfo_level(hsfo_crack)
        gpr_level = self._get_gpr_level(gpr)
        
        # Combined assessment
        if (kero_level == 'EXTREME' or hsfo_level == 'EXTREME' or gpr_level == 'EXTREME'):
            return 'EXTREME'
        elif (kero_level == 'HIGH' and hsfo_level == 'HIGH') or gpr_level == 'HIGH':
            return 'HIGH'
        elif kero_level == 'HIGH' or hsfo_level == 'HIGH':
            return 'ELEVATED'
        else:
            return 'NORMAL'
    
    def _get_kero_level(self, value: float) -> str:
        if value >= self.kero_crack_extreme:
            return 'EXTREME'
        elif value >= self.kero_crack_high:
            return 'HIGH'
        elif value >= self.kero_crack_normal:
            return 'ELEVATED'
        else:
            return 'NORMAL'
    
    def _get_hsfo_level(self, value: float) -> str:
        if value >= self.hsfo_crack_extreme:
            return 'EXTREME'
        elif value >= self.hsfo_crack_positive:
            return 'HIGH'
        elif value >= self.hsfo_crack_normal:
            return 'ELEVATED'
        else:
            return 'NORMAL'
    
    def _get_gpr_level(self, value: float) -> str:
        if value >= self.gpr_extreme:
            return 'EXTREME'
        elif value >= self.gpr_high:
            return 'HIGH'
        elif value >= self.gpr_normal:
            return 'ELEVATED'
        else:
            return 'NORMAL'

@dataclass
class TimeWindows:
    """Customizable time windows for analysis"""
    
    # Z-score calculation windows
    zscore_short: int = 30        # Short-term (1 month)
    zscore_medium: int = 60       # Medium-term (2 months)
    zscore_long: int = 90        # Long-term (3 months)
    
    # Volatility and trend windows
    vol_window: int = 90         # Volatility calculation
    trend_window: int = 252      # Annual trend (trading days)
    
    # Crisis detection windows
    crisis_lookback: int = 10    # Days to confirm crisis
    crisis_duration: int = 5     # Minimum crisis duration
    
    # Rolling correlations
    correlation_window: int = 60  # Rolling correlation window
    
    def get_all_windows(self) -> List[int]:
        """Get all unique windows for optimization"""
        return list(set([
            self.zscore_short, self.zscore_medium, self.zscore_long,
            self.vol_window, self.trend_window, self.crisis_lookback,
            self.crisis_duration, self.correlation_window
        ]))

@dataclass
class ModelParameters:
    """Parameters for statistical models"""
    
    # Hidden Markov Model
    hmm_n_states: int = 3         # Number of market regimes
    hmm_n_iter: int = 100        # Maximum iterations
    hmm_covariance_type: str = 'full'  # Covariance type
    
    # GARCH volatility model
    garch_p: int = 1              # GARCH(p,q) order
    garch_q: int = 1
    garch_vol_window: int = 90    # Window for GARCH fitting
    
    # Mean reversion (Ornstein-Uhlenbeck)
    ou_window: int = 90           # Window for OU parameter estimation
    ou_min_half_life: float = 5   # Minimum half-life (days)
    ou_max_half_life: float = 60  # Maximum half-life (days)
    
    # Statistical significance
    confidence_level: float = 0.95  # For hypothesis testing
    min_observations: int = 30    # Minimum for reliable statistics

@dataclass
class TradingParameters:
    """Parameters for trading strategy and risk management"""
    
    # Position sizing
    max_position_size: float = 1.0    # Maximum position (as fraction)
    position_sizing_method: str = 'volatility'  # 'volatility', 'equal', 'kelly'
    
    # Risk management
    max_drawdown: float = 0.20        # Maximum 20% drawdown
    stop_loss: float = 0.05           # 5% stop loss
    profit_target: float = 0.10       # 10% profit target
    
    # Portfolio allocation
    kero_weight: float = 0.6          # 60% kero crack allocation
    hsfo_weight: float = 0.4          # 40% HSFO crack allocation
    
    # Trading costs
    transaction_cost: float = 0.0002   # 2 bps per trade
    slippage: float = 0.0001          # 1 bps slippage

class ConfigManager:
    """Manage configuration presets for different use cases"""
    
    @staticmethod
    def get_conservative_config() -> Dict:
        """Conservative risk management setup"""
        return {
            'crisis_thresholds': CrisisThresholds(
                kero_crack_high=60.0,      # Lower threshold = more alerts
                kero_crack_extreme=75.0,
                hsfo_crack_positive=10.0,  # More sensitive
                hsfo_crack_extreme=25.0,
                gpr_high=140.0,            # Lower GPR threshold
                gpr_extreme=180.0
            ),
            'time_windows': TimeWindows(
                zscore_short=20,           # Shorter windows = more responsive
                zscore_medium=45,
                zscore_long=75,
                vol_window=60
            ),
            'trading': TradingParameters(
                max_position_size=0.5,    # Smaller positions
                max_drawdown=0.15,        # Lower drawdown tolerance
                stop_loss=0.03            # Tighter stops
            )
        }
    
    @staticmethod
    def get_aggressive_config() -> Dict:
        """Aggressive trading setup"""
        return {
            'crisis_thresholds': CrisisThresholds(
                kero_crack_high=80.0,      # Higher threshold = fewer false signals
                kero_crack_extreme=95.0,
                hsfo_crack_positive=20.0,  # Less sensitive
                hsfo_crack_extreme=35.0,
                gpr_high=160.0,            # Higher GPR threshold
                gpr_extreme=220.0
            ),
            'time_windows': TimeWindows(
                zscore_short=45,           # Longer windows = smoother signals
                zscore_medium=75,
                zscore_long=120,
                vol_window=120
            ),
            'trading': TradingParameters(
                max_position_size=1.5,    # Larger positions
                max_drawdown=0.25,        # Higher drawdown tolerance
                stop_loss=0.08            # Wider stops
            )
        }
    
    @staticmethod
    def get_research_config() -> Dict:
        """Research and backtesting setup"""
        return {
            'crisis_thresholds': CrisisThresholds(),
            'time_windows': TimeWindows(
                zscore_short=30,
                zscore_medium=60,
                zscore_long=90,
                vol_window=90,
                trend_window=504          # 2 years for research
            ),
            'model': ModelParameters(
                hmm_n_states=4,           # More regimes for research
                hmm_n_iter=200,           # More iterations
                garch_vol_window=252      # Annual window for GARCH
            )
        }
    
    @staticmethod
    def get_production_config() -> Dict:
        """Production trading system setup"""
        return {
            'crisis_thresholds': CrisisThresholds(),
            'time_windows': TimeWindows(),
            'model': ModelParameters(),
            'trading': TradingParameters(
                position_sizing_method='volatility',
                max_drawdown=0.20,
                transaction_cost=0.0003    # Realistic costs
            )
        }

# Default configuration (used in notebook)
DEFAULT_CONFIG = ConfigManager.get_production_config()

def validate_config(config: Dict) -> bool:
    """Validate configuration parameters"""
    
    thresholds = config.get('crisis_thresholds', CrisisThresholds())
    windows = config.get('time_windows', TimeWindows())
    
    # Check threshold logic
    if not (thresholds.kero_crack_normal < thresholds.kero_crack_high < thresholds.kero_crack_extreme):
        raise ValueError("Kero crack thresholds must be increasing")
    
    if not (thresholds.hsfo_crack_normal < thresholds.hsfo_crack_positive < thresholds.hsfo_crack_extreme):
        raise ValueError("HSFO crack thresholds must be increasing")
    
    # Check window logic
    if not (windows.zscore_short < windows.zscore_medium < windows.zscore_long):
        raise ValueError("Z-score windows must be increasing")
    
    # Check reasonable ranges
    if windows.zscore_short < 5 or windows.zscore_long > 252:
        raise ValueError("Z-score windows should be between 5 and 252 days")
    
    return True

if __name__ == "__main__":
    # Test configuration
    print("Testing configuration module...")
    
    # Test default config
    config = DEFAULT_CONFIG
    validate_config(config)
    print("✓ Default configuration valid")
    
    # Test crisis level detection
    thresholds = config['crisis_thresholds']
    
    test_cases = [
        (35.0, -12.0, 100.0, "NORMAL"),
        (75.0, 20.0, 160.0, "HIGH"),
        (90.0, 35.0, 220.0, "EXTREME"),
    ]
    
    for kero, hsfo, gpr, expected in test_cases:
        level = thresholds.get_crisis_level(kero, hsfo, gpr)
        assert level == expected, f"Expected {expected}, got {level}"
        print(f"✓ Crisis level test passed: {level}")
    
    # Test different presets
    for preset_name, preset_func in [
        ("Conservative", ConfigManager.get_conservative_config),
        ("Aggressive", ConfigManager.get_aggressive_config),
        ("Research", ConfigManager.get_research_config),
        ("Production", ConfigManager.get_production_config)
    ]:
        config = preset_func()
        validate_config(config)
        print(f"✓ {preset_name} configuration valid")
    
    print("\n✅ All configuration tests passed!")
