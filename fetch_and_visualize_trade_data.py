"""
Download and visualize U.S. monthly exports and imports data from FRED.

This script downloads data for:
- BOPTEXP: Exports of Goods and Services, Balance of Payments Basis
- BOPTIMP: Imports of Goods and Services, Balance of Payments Basis

Data starts from January 1980 and extends to the most recent month available.
"""

import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime
import requests
from io import StringIO

# FRED series IDs
EXPORTS_SERIES = 'BOPTEXP'
IMPORTS_SERIES = 'BOPTIMP'

# Start date for data
START_DATE = '1980-01-01'

def download_fred_data(series_id):
    """
    Download data from FRED using the CSV download URL.
    
    Args:
        series_id: FRED series identifier
        
    Returns:
        pandas DataFrame with date and value columns
    """
    url = f'https://fred.stlouisfed.org/graph/fredgraph.csv?id={series_id}'
    print(f"Downloading {series_id} from FRED...")
    
    response = requests.get(url)
    response.raise_for_status()
    
    # Parse CSV data
    data = pd.read_csv(StringIO(response.text))
    data.columns = ['DATE', series_id]
    data['DATE'] = pd.to_datetime(data['DATE'])
    
    # Filter to start from 1980
    data = data[data['DATE'] >= START_DATE]
    
    # Handle missing values (replace '.' with NaN)
    data[series_id] = pd.to_numeric(data[series_id], errors='coerce')
    
    print(f"  Downloaded {len(data)} observations")
    print(f"  Date range: {data['DATE'].min().strftime('%Y-%m')} to {data['DATE'].max().strftime('%Y-%m')}")
    
    return data

def create_visualization(merged_data):
    """
    Create a line chart showing both exports and imports.
    
    Args:
        merged_data: DataFrame with DATE, BOPTEXP, and BOPTIMP columns
    """
    print("\nCreating visualization...")
    
    # Set up the figure with a larger size for better readability
    fig, ax = plt.subplots(figsize=(14, 8))
    
    # Plot both series
    ax.plot(merged_data['DATE'], merged_data[EXPORTS_SERIES], 
            label='Exports of Goods and Services', 
            color='#2E86AB', linewidth=2)
    
    ax.plot(merged_data['DATE'], merged_data[IMPORTS_SERIES], 
            label='Imports of Goods and Services', 
            color='#A23B72', linewidth=2)
    
    # Set title and labels
    ax.set_title('U.S. Monthly Exports and Imports of Goods and Services (1980-Present)',
                 fontsize=16, fontweight='bold', pad=20)
    
    ax.set_xlabel('Date', fontsize=12, fontweight='bold')
    ax.set_ylabel('Millions of Dollars (Seasonally Adjusted)', fontsize=12, fontweight='bold')
    
    # Format x-axis to show dates nicely
    ax.xaxis.set_major_locator(mdates.YearLocator(5))
    ax.xaxis.set_major_formatter(mdates.DateFormatter('%Y'))
    ax.xaxis.set_minor_locator(mdates.YearLocator(1))
    
    # Rotate date labels for better readability
    plt.xticks(rotation=45, ha='right')
    
    # Add grid for better readability
    ax.grid(True, alpha=0.3, linestyle='--')
    
    # Add legend
    ax.legend(loc='upper left', fontsize=11, framealpha=0.9)
    
    # Add data source attribution
    fig.text(0.12, 0.02, 'Source: FRED, Federal Reserve Bank of St. Louis', 
             fontsize=10, style='italic', ha='left')
    
    # Adjust layout to prevent label cutoff
    plt.tight_layout()
    plt.subplots_adjust(bottom=0.08)
    
    # Save the figure
    output_file = 'exports_imports_chart.png'
    plt.savefig(output_file, dpi=300, bbox_inches='tight')
    print(f"Chart saved to: {output_file}")
    
    return fig

def main():
    """Main execution function."""
    print("=" * 70)
    print("U.S. Exports and Imports Data Download and Visualization")
    print("=" * 70)
    print()
    
    # Download exports data
    exports_data = download_fred_data(EXPORTS_SERIES)
    
    # Download imports data
    imports_data = download_fred_data(IMPORTS_SERIES)
    
    # Merge the datasets
    print("\nMerging datasets...")
    merged_data = pd.merge(exports_data, imports_data, on='DATE', how='outer')
    merged_data = merged_data.sort_values('DATE')
    
    # Save merged data to CSV
    csv_file = 'exports_imports_data.csv'
    merged_data.to_csv(csv_file, index=False)
    print(f"Data saved to: {csv_file}")
    
    # Display summary statistics
    print("\n" + "=" * 70)
    print("Summary Statistics")
    print("=" * 70)
    print(f"\nTotal observations: {len(merged_data)}")
    print(f"Date range: {merged_data['DATE'].min().strftime('%B %Y')} to {merged_data['DATE'].max().strftime('%B %Y')}")
    
    print(f"\nExports ({EXPORTS_SERIES}):")
    print(f"  Mean: ${merged_data[EXPORTS_SERIES].mean():,.0f} million")
    print(f"  Min:  ${merged_data[EXPORTS_SERIES].min():,.0f} million ({merged_data.loc[merged_data[EXPORTS_SERIES].idxmin(), 'DATE'].strftime('%B %Y')})")
    print(f"  Max:  ${merged_data[EXPORTS_SERIES].max():,.0f} million ({merged_data.loc[merged_data[EXPORTS_SERIES].idxmax(), 'DATE'].strftime('%B %Y')})")
    
    print(f"\nImports ({IMPORTS_SERIES}):")
    print(f"  Mean: ${merged_data[IMPORTS_SERIES].mean():,.0f} million")
    print(f"  Min:  ${merged_data[IMPORTS_SERIES].min():,.0f} million ({merged_data.loc[merged_data[IMPORTS_SERIES].idxmin(), 'DATE'].strftime('%B %Y')})")
    print(f"  Max:  ${merged_data[IMPORTS_SERIES].max():,.0f} million ({merged_data.loc[merged_data[IMPORTS_SERIES].idxmax(), 'DATE'].strftime('%B %Y')})")
    
    # Create visualization
    create_visualization(merged_data)
    
    print("\n" + "=" * 70)
    print("Process completed successfully!")
    print("=" * 70)

if __name__ == "__main__":
    main()
