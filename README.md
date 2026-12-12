# 🚀 Undervalued Stock Screener 📈

A python based stock screener designed to identify potentially undervalued companies
with strong financial fundamentals. The benchmark calculations from the peer-benchmark calculations are used for
comparison.

---

### Screening Ideology
The screener begins by filtering for companies whose price-to-book ratio is below their
respective sector average. Since low valuations also indicate weak fundamentals, the screener adds
the following requirements to avoid "value traps":
- Consistent revenue growth
- Low or improving debt levels
- Healthy profit margins
- Altman Z-Score for financial stability

---
## 📒 Features
- **Fundamental Screening**
  - Focuses on major U.S. exchanges including NYSE, NASDAQ (all tiers), and NYSE American.
  - Select a sector to analyze
  - Evaluates:
    - Price-to-book ratio vs sector average
    - Debt-to-equity ratio at or below sector average
    - Revenue Growth
    - Profit Margins
    - Altman Z-Score of at least 2.8

---

## 📂 File Structure
```
stock-screener
├── stock_screener/
│   ├── screeners/
│   │   ├── __init__.py
│   │   └── unvervalued.py # Script for current undervalued screener
│   ├── __init__.py
│   ├── config.py # Connect to data directory
│   └── screener_main.py # Main screener script

├── README.md # Current file
└── requirements.txt # Required packages
```

---

## 🚧 Setup Instructions

1. **Clone the repo and enter it**
```bash
   git clone https://github.com/JustinWoo20/stock-screener.git
   cd stock-screener
```

2. **Create the environment and install dependencies** (choose one)

   **Option A: Conda**
```bash
   conda env create -f environment.yml
   conda activate stock-screener
```

   **Option B: venv + pip**
```bash
   python -m venv .venv
   source .venv/bin/activate      # macOS/Linux
   .\.venv\Scripts\activate       # Windows
   pip install -r requirements.txt
```

3. **Run**
```bash
   python -m stock_screener.screeners.screener_main
```

---

## 📌 Future Improvements
- Add additional screener types
- Option for inputting your own screener parameters

---

### 📜 License
MIT License – free to use, modify, and distribute.

---

### ⚠️ Disclaimer
This tool is not licensed financial advice and should not be used as the sole deciding factor for investment decisions.
Always perform independent research and consult a licensed financial professional before any stock purchases.