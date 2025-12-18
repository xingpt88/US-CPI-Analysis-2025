
# US CPI 2025 Data Extraction and Visualization

## Project Overview
This project provides a professional Python solution for fetching, processing, and visualizing US Consumer Price Index (CPI) sub-item data for 2025. By using the U.S. Bureau of Labor Statistics (BLS) Public Data API, the script tracks inflation trends across 130 categories and generates a high-definition infographic in the Nano Banana aesthetic style.

## Key Features
* **Automated Data Pipeline**: Batched API requests to handle 130 series efficiently.
* **Real-time Analysis**: Calculates Year-over-Year (YoY) percentage changes for the latest available data in 2025.
* **Bilingual Mapping**: Automatically translates BLS Series IDs into Chinese and English labels.
* **Nano Banana Aesthetic**: A clean and modern visualization style featuring card-style layouts with rounded corners and gradient-filled sparkline charts.
* **Robustness**: Handles missing data points such as the October 2025 government shutdown gap.

## 2025 Inflation Insights
Based on the latest data from the BLS:

### Top 5 Risers
* **Gardening and lawncare services (+13.9%)**: Driven by rising labor costs and service demand.
* **Beverage materials including coffee and tea (+12.1%)**: Influenced by global supply chain pressures and climate impacts.
* **Fuel oil (+11.3%)**: Reflecting energy inventory fluctuations and seasonal demand.
* **Care of invalids and elderly at home (+10.8%)**: Increasing demand in an aging society.
* **Motor vehicle repair (+9.7%)**: Rising technician wages and complex parts costs.

### Top 5 Fallers
* **Eggs (-13.2%)**: A significant correction following the supply shocks of 2024.
* **Smartphones (-9.4%)**: Continuous tech deflation and chip supply normalization.
* **Propane, kerosene, and firewood (-5.9%)**: Impacted by competitive energy pricing.
* **Dishes and flatware (-5.8%)**: Lower demand for durable household goods.
* **Other lodging away from home (-5.8%)**: Post-peak travel season adjustments.

## Methodology
The YoY inflation rate is calculated as:

$$
Percentage = (Current Month Index 2025 - Same Month Index 2024) / Same Month Index 2024 * 100
$$

## Getting Started

### Prerequisites
* Python 3.9+
* A BLS API Key (Register at bls.gov)

### Installation
1. Clone the repository:
```bash
git clone https://github.com/YOUR_USERNAME/US-CPI-Analysis-2025.git
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3.Usage
Run the main script to generate the visualization:
```bash
python CNCPI_finan.py
```

### Credits
* Data Source: U.S. Bureau of Labor Statistics (BLS).
* Visualization: Created by XinGPT Investment Channel.
* Author: X: @xingpt
