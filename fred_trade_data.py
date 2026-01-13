"""
FRED Data Analysis - U.S. Exports and Imports (1980-Present)
This script downloads and visualizes monthly U.S. trade data from FRED.
"""

import pandas as pd
import matplotlib.pyplot as plt
from pandas_datareader import data as pdr
from datetime import datetime

# FRED series codes for U.S. exports and imports
EXPORTS_SERIES = "EXPGS"  # Exports of Goods and Services
IMPORTS_SERIES = "IMPGS"  # Imports of Goods and Services

# Date range
START_DATE = "1980-01-01"
END_DATE = datetime.now().strftime("%Y-%m-%d")


def download_fred_data():
    """Download exports and imports data from FRED."""
    print("Downloading data from FRED...")

    try:
        # Download exports data
        exports = pdr.DataReader(EXPORTS_SERIES, "fred", START_DATE, END_DATE)
        exports.columns = ["Exports"]

        # Download imports data
        imports = pdr.DataReader(IMPORTS_SERIES, "fred", START_DATE, END_DATE)
        imports.columns = ["Imports"]

        # Combine data
        trade_data = pd.concat([exports, imports], axis=1)

        print(f"Data downloaded successfully!")
        print(f"Date range: {trade_data.index[0]} to {trade_data.index[-1]}")
        print(f"Number of observations: {len(trade_data)}")

        return trade_data

    except Exception as e:
        print(f"Error downloading data: {e}")
        return None


def create_chart(trade_data):
    """Create a chart displaying exports and imports."""

    # Create figure and axis
    fig, ax = plt.subplots(figsize=(14, 8))

    # Plot both series
    ax.plot(
        trade_data.index,
        trade_data["Exports"],
        label="Exports",
        linewidth=2,
        color="#2E86AB",
    )
    ax.plot(
        trade_data.index,
        trade_data["Imports"],
        label="Imports",
        linewidth=2,
        color="#A23B72",
    )

    # Set title and labels
    ax.set_title(
        "U.S. Monthly Exports and Imports of Goods and Services (1980-Present)",
        fontsize=16,
        fontweight="bold",
        pad=20,
    )
    ax.set_xlabel("Year", fontsize=12, fontweight="bold")
    ax.set_ylabel("Billions of Dollars", fontsize=12, fontweight="bold")

    # Add legend
    ax.legend(loc="upper left", fontsize=11, frameon=True, shadow=True)

    # Add grid for better readability
    ax.grid(True, alpha=0.3, linestyle="--")

    # Add data source
    fig.text(
        0.99,
        0.01,
        "Source: FRED, Federal Reserve Bank of St. Louis",
        ha="right",
        va="bottom",
        fontsize=10,
        style="italic",
    )

    # Format the plot
    plt.tight_layout()

    # Save the chart
    output_file = "us_trade_chart.png"
    plt.savefig(output_file, dpi=300, bbox_inches="tight")
    print(f"\nChart saved as: {output_file}")

    # Display the chart
    plt.show()


def save_data_to_csv(trade_data):
    """Save the downloaded data to a CSV file."""
    output_file = "us_trade_data.csv"
    trade_data.to_csv(output_file)
    print(f"Data saved to: {output_file}")


def main():
    """Main function to execute the analysis."""
    print("=" * 60)
    print("U.S. Exports and Imports Analysis")
    print("=" * 60)

    # Download data
    trade_data = download_fred_data()

    if trade_data is not None:
        # Display basic statistics
        print("\n" + "=" * 60)
        print("Summary Statistics (Billions of Dollars)")
        print("=" * 60)
        print(trade_data.describe())

        # Save data to CSV
        print("\n" + "=" * 60)
        save_data_to_csv(trade_data)

        # Create and save chart
        print("=" * 60)
        print("Creating visualization...")
        create_chart(trade_data)

        print("\n" + "=" * 60)
        print("Analysis complete!")
        print("=" * 60)
    else:
        print(
            "Failed to download data. Please check your internet connection and try again."
        )


if __name__ == "__main__":
    main()
