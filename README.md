# 🏠 Mortgage Payment Calculator & Amortization Visualizer

An interactive web app built with Python and Streamlit that helps users understand their home loan — EMI breakdown, total interest cost, and full amortization schedule.

## Features

- **EMI Calculator** — Instantly calculates monthly payment based on loan amount, rate, and tenure
- **Summary Metrics** — Monthly EMI, total payment, total interest, and interest ratio at a glance
- **Yearly Breakdown Chart** — Stacked bar chart showing principal vs interest paid each year
- **Cumulative View** — Line chart tracking cumulative principal, interest paid, and outstanding balance
- **Payment Composition** — Donut chart showing how much of your total payment is principal vs interest
- **Amortization Schedule** — Full monthly and yearly table with all payment details
- **CSV Export** — Download the complete schedule for offline use

## Tech Stack

| Layer | Library |
|---|---|
| UI / Web App | Streamlit |
| Data Processing | Pandas, NumPy |
| Visualizations | Plotly |

## Getting Started

### 1. Clone the repository
```bash
git clone https://github.com/your-username/mortgage-calculator.git
cd mortgage-calculator
```

### 2. Create a virtual environment (recommended)
```bash
python -m venv venv
source venv/bin/activate      # On Windows: venv\Scripts\activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Run the app
```bash
streamlit run app.py
```

The app will open in your browser at `http://localhost:8501`

## Usage

1. Enter your **loan amount**, **annual interest rate**, and **loan tenure** in the sidebar
2. Summary metrics update instantly
3. Switch between chart tabs to explore different views
4. Scroll down to see the full amortization table (toggle monthly / yearly)
5. Click **Download Full Schedule** to export as CSV

## Project Structure

```
mortgage-calculator/
├── app.py              # Main Streamlit application
├── requirements.txt    # Python dependencies
└── README.md           # This file
```

## Screenshots

> _Run the app locally to see the full interactive experience._

## Formula

The EMI is calculated using the standard amortization formula:

```
EMI = P × r × (1 + r)^n / ((1 + r)^n - 1)
```

Where:
- `P` = Principal loan amount
- `r` = Monthly interest rate (annual rate / 12 / 100)
- `n` = Total number of monthly payments (years × 12)

## License

MIT License — feel free to use and modify.
