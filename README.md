# U.S. Monthly Exports and Imports Data Visualization

This project downloads and visualizes monthly U.S. exports and imports of goods and services data from the Federal Reserve Economic Data (FRED) database.

## Overview

The project retrieves historical trade data and creates a comprehensive chart showing both exports and imports trends over time. The data is sourced from FRED and includes all available monthly observations from 1992 to the present.

## Data Sources

### FRED Series Used

- **BOPTEXP**: Exports of Goods and Services, Balance of Payments Basis
  - Units: Millions of Dollars (Seasonally Adjusted)
  - Frequency: Monthly
  - Available from: January 1992 - Present

- **BOPTIMP**: Imports of Goods and Services, Balance of Payments Basis
  - Units: Millions of Dollars (Seasonally Adjusted)
  - Frequency: Monthly
  - Available from: January 1992 - Present

**Source**: U.S. Census Bureau and U.S. Bureau of Economic Analysis via FRED, Federal Reserve Bank of St. Louis

## Files in This Repository

- `fetch_and_visualize_trade_data.py` - Python script to download data and generate visualization
- `exports_imports_data.csv` - Downloaded and merged dataset (408 monthly observations)
- `exports_imports_chart.png` - Visualization showing both exports and imports
- `README.md` - This file

## Requirements

```bash
pip install pandas matplotlib requests
```

## Usage

Run the script to download the latest data and generate the chart:

```bash
python fetch_and_visualize_trade_data.py
```

The script will:
1. Download the latest exports and imports data from FRED
2. Merge the datasets
3. Generate summary statistics
4. Create a professional visualization
5. Save both the data (CSV) and chart (PNG) files

## Chart Features

The generated visualization includes:

- ✅ Clear, descriptive title
- ✅ Properly labeled axes (Date and Millions of Dollars)
- ✅ Units of measurement clearly stated
- ✅ Data source attribution
- ✅ Legend distinguishing between exports and imports
- ✅ Professional color scheme and formatting
- ✅ High resolution (300 DPI) for publication quality

## Sample Output

![U.S. Monthly Exports and Imports Chart](exports_imports_chart.png)

## Key Insights

- **Data Period**: January 1992 - October 2025 (408 monthly observations)
- **Trend**: Both exports and imports show strong long-term growth
- **Trade Balance**: Imports consistently exceed exports throughout the period
- **Notable Events**:
  - 2008 Financial Crisis: Sharp decline in both series
  - COVID-19 Pandemic (2020): Significant drop followed by rapid recovery
  - Recent highs in 2025

## Data Note

> **Note**: The requested start date was 1980, but FRED's BOPTEXP and BOPTIMP series only have data available from January 1992 onwards. This is the earliest available monthly data for exports and imports of goods and services on a balance of payments basis.

## License

Data is sourced from FRED (Federal Reserve Economic Data) and is in the public domain.

## Author

Created for economic data analysis and visualization.

## References

- [FRED - Exports of Goods and Services (BOPTEXP)](https://fred.stlouisfed.org/series/BOPTEXP)
- [FRED - Imports of Goods and Services (BOPTIMP)](https://fred.stlouisfed.org/series/BOPTIMP)
- [U.S. Census Bureau - Foreign Trade Data](https://www.census.gov/foreign-trade/data/index.html)
