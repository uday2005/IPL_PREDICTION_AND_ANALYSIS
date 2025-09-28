# IPL Prediction and Analysis Project 🏏

A comprehensive machine learning research project that investigates the predictability of IPL (Indian Premier League) player auction prices using web scraping, data processing, and machine learning. **This project demonstrates the fundamental challenges in predicting volatile sports market valuations and provides insights into concept drift in time-series data.**

## 🌟 Features

- **Web Scraping**: Automated data collection from IPL auction websites using Playwright
- **Performance Analysis**: Analysis of batting and bowling statistics across multiple IPL seasons (2018-2025)
- **Market Research**: Investigation of auction price predictability using performance metrics
- **Concept Drift Analysis**: Demonstration of why traditional ML fails in volatile markets
- **Data Integration**: Comprehensive dataset merging salary and performance data
- **Research Insights**: Academic findings on sports market dynamics and prediction limitations

## 📁 Project Structure

```
IPL_PREDICTION_AND_ANALYSIS/
├── README.md                           # Project documentation
├── requirements.txt                    # Python dependencies
├── player_salary.py                   # Web scraping script for auction data
├── merge_csv-script.py                # Data processing and merging script
├── model.py                           # Machine learning model
├── model.ipynb                        # Jupyter notebook for analysis
├── ipl.csv                            # Raw auction data
├── ipl_master_dataset_final.csv       # Processed master dataset
└── Performance/                       # Performance data directory
    ├── top_run_scorers_2018-2025.csv # Batting statistics by year
    └── most_wickets_2018-2025.csv    # Bowling statistics by year
```

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Virtual environment (recommended)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/uday2005/IPL_PREDICTION_AND_ANALYSIS.git
   cd IPL_PREDICTION_AND_ANALYSIS
   ```

2. **Create and activate virtual environment**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   playwright install  # Install browser drivers for web scraping
   ```

## 📊 Usage

### 1. Data Collection

Run the web scraping script to collect player auction data:

```bash
python player_salary.py
```

This script will:
- Scrape IPL auction data from 2018-2025
- Handle cookie banners and dynamic content
- Generate `ipl.csv` with player salary information

### 2. Data Processing

Process and merge all datasets:

```bash
python merge_csv-script.py
```

This will:
- Clean and standardize player names
- Merge auction data with performance statistics
- Create the master dataset: `ipl_master_dataset_final.csv`

### 3. Model Training and Prediction

Run the machine learning model:

```bash
python model.py
```

The model will:
- Train a Random Forest regressor on historical data (2018-2024)
- Attempt to predict 2025 auction prices using two approaches
- **Demonstrate the limitations** of traditional ML in volatile sports markets
- Provide insights into market dynamics and concept drift

### 4. Interactive Analysis

For detailed analysis, use the Jupyter notebook:

```bash
jupyter notebook model.ipynb
```

## 🤖 Machine Learning Model & Key Findings

### Algorithm Attempted
- **Random Forest Regressor** with 100 estimators
- Time-based split: Train on 2018-2024, Test on 2025

### Features Used
- **Batting**: Matches, runs, strike rate, fours, sixes, highest score
- **Bowling**: Wickets, economy rate, overs bowled, maidens, best bowling figures
- **Team**: One-hot encoded team affiliations
- **Temporal**: Year-based features

### ⚠️ Critical Findings & Model Limitations

**Both prediction approaches failed with negative R² scores**, revealing profound insights about IPL auction dynamics:

#### Model 1: Raw Price Prediction
- **Result**: Negative R² score
- **Issue**: 2025 was a mega-auction year with significant salary inflation
- **Learning**: Simple performance-to-price relationships break down during market shifts

#### Model 2: Normalized Price Ratio Prediction
- **Approach**: Used `price_ratio = player_price / yearly_average_price` to account for inflation
- **Result**: Also negative R² score
- **Critical Insight**: The failure of even the normalized model proves that **concept drift** in IPL markets goes beyond simple inflation

### 🔍 Research Conclusions

This project demonstrates that:

1. **Market Volatility**: IPL auction prices are driven by factors beyond statistical performance
2. **Concept Drift**: The relationship between player statistics and market value fundamentally changes over time
3. **Unquantifiable Factors**: Player valuations are influenced by:
   - Recent international hype and form
   - Perceived potential vs. historical performance  
   - Team-specific strategic needs
   - Market psychology and bidding dynamics
   - Player availability and scarcity

4. **Predictive Limitations**: Traditional ML models using only performance metrics cannot capture the complex, strategic nature of IPL auctions

### 📊 Model Performance
- **R² Score (Raw Prices)**: Negative (indicates worse than baseline)
- **R² Score (Normalized)**: Negative (confirms concept drift)
- **Key Finding**: Performance statistics alone are insufficient for price prediction in volatile sports markets

## 🔧 Data Processing Pipeline

1. **Web Scraping** (`player_salary.py`)
   - Automated browser automation with Playwright
   - Handles dynamic content and cookie banners
   - Robust error handling for different HTML structures

2. **Data Cleaning** (`merge_csv-script.py`)
   - Player name standardization and matching
   - Performance data integration across multiple seasons
   - Handling missing values and data type conversions

3. **Feature Engineering**
   - One-hot encoding for categorical variables
   - Numerical feature scaling and normalization
   - Time-based feature extraction

## 📋 Dependencies

- **pandas**: Data manipulation and analysis
- **numpy**: Numerical computing
- **scikit-learn**: Machine learning algorithms
- **playwright**: Web automation and scraping
- **beautifulsoup4**: HTML parsing
- **matplotlib/seaborn**: Data visualization (optional)

## 🚧 Research Findings & Limitations

### Major Discovery: Why Prediction Failed

This project uncovered critical insights about sports auction markets:

1. **Mega-Auction Impact**: 2025 was a mega-auction year with fundamental rule changes
   - Price inflation wasn't uniform across all players
   - Market dynamics shifted completely from historical patterns

2. **Performance vs. Price Disconnect**: 
   - 2025 had lower peak batting performances than historical data
   - Yet prices increased significantly, breaking traditional performance-price correlations

3. **Concept Drift Beyond Inflation**:
   - Even after normalizing for yearly price changes, predictions failed
   - This proves the underlying statistical relationships changed, not just the scale

### Unquantifiable Market Factors

The failed predictions highlight that IPL auctions are influenced by:
- **Strategic Team Needs**: Specific role requirements
- **Market Psychology**: Bidding wars and emotional decisions  
- **Recent Form**: International performance and current hype
- **Player Availability**: Scarcity and retention rules
- **Intangible Value**: Leadership, experience, brand appeal

### Technical Limitations
- **Data Scope**: Only performance statistics, missing contextual factors
- **Feature Engineering**: Standard metrics don't capture player value complexity
- **Model Architecture**: Traditional regression inadequate for market prediction
- **Training Data**: Historical patterns don't predict paradigm shifts

### Academic Value
This project serves as a case study demonstrating:
- The limits of traditional ML in volatile markets
- The importance of concept drift in time-series prediction
- Why domain expertise matters more than algorithmic sophistication in some contexts

## 🚀 Future Work & Improvements

### Planned Enhancements for Better Prediction

Based on the current findings, future iterations of this project will explore:

#### 1. **Enhanced Feature Engineering**
- **Recent Form Metrics**: Weight recent performances more heavily
- **International Performance**: Include T20I, ODI statistics and recent international form
- **Injury History**: Track player fitness and availability patterns
- **Age & Career Stage**: Model career trajectory and peak performance windows

#### 2. **Advanced Data Sources**
- **Social Media Sentiment**: Twitter/Instagram buzz and fan following metrics
- **Market Dynamics**: Bidding patterns and team budget constraints
- **Player Roles**: Specific position requirements (opener, finisher, all-rounder)
- **Team Composition**: Existing squad analysis and strategic gaps

#### 3. **Sophisticated Modeling Approaches**
- **Ensemble Methods**: Combine multiple algorithms with different strengths
- **Time Series Models**: LSTM/GRU networks to capture temporal dependencies
- **Market Segmentation**: Separate models for batsmen, bowlers, and all-rounders
- **Transfer Learning**: Leverage patterns from other T20 leagues (BBL, CPL)

#### 4. **Dynamic Model Updates**
- **Real-time Adjustment**: Update models as auction progresses
- **Concept Drift Detection**: Automatically identify when to retrain
- **Multi-year Validation**: Test across different auction formats and years
- **Hybrid Approach**: Combine ML predictions with expert domain knowledge

#### 5. **Market Context Integration**
- **Team Strategy Analysis**: Model each team's historical bidding patterns
- **Budget Allocation**: Consider remaining purse and strategic spending
- **Player Availability**: Account for retention rules and right-to-match cards
- **Auction Psychology**: Model bidding wars and emotional premium factors

### Next Steps Implementation Plan

1. **Phase 1**: Collect additional data sources (international stats, social metrics)
2. **Phase 2**: Implement advanced feature engineering pipeline
3. **Phase 3**: Experiment with deep learning and ensemble approaches
4. **Phase 4**: Build real-time prediction system for live auctions
5. **Phase 5**: Validate across multiple IPL seasons and other T20 leagues

### Expected Outcomes

With these improvements, the goal is to achieve:
- **Positive R² scores** indicating better-than-baseline performance
- **Practical utility** for fantasy leagues and auction analysis
- **Academic contribution** to sports analytics and market prediction research

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🏆 Acknowledgments

- IPL official website for providing auction and performance data
- Open-source community for the excellent Python libraries
- Cricket analytics community for insights and inspiration

## 📞 Contact

**Uday** - [GitHub Profile](https://github.com/uday2005)

Project Link: [https://github.com/uday2005/IPL_PREDICTION_AND_ANALYSIS](https://github.com/uday2005/IPL_PREDICTION_AND_ANALYSIS)

---

*Built with ❤️ for cricket analytics enthusiasts*