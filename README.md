# 📈 Ultimate Stock Scanner

A comprehensive stock analysis tool combining three powerful scanning methodologies:
- **Stage 2 Analysis** (Mark Minervini / Stan Weinstein)
- **MarketSurge Integration** (William O'Neil CAN SLIM)
- **Enhanced VCP Detection** (Volatility Contraction Patterns)

**Live App:** [Access Scanner Here](https://your-app-url.streamlit.app) *(Update this with your actual URL)*

---

## 🌟 Features

### 1. Stage 2 Scanner (Broad Market)
- Scans entire market universes (S&P 500, NASDAQ 100)
- Identifies stocks forming bases (Stage 1 → Stage 2 transition)
- Detects breakouts with volume confirmation
- Calculates relative strength vs S&P 500
- **Use for:** Daily broad market discovery

### 2. MarketSurge + Stage 2
- Upload MarketSurge CSV exports
- Combines fundamental quality (Comp, A/D, SMR ratings)
- Adds technical Stage 2 analysis
- Filters for elite setups
- **Use for:** Working with pre-screened quality stocks

### 3. Enhanced VCP Scanner
- True volatility contraction pattern detection
- Institutional relative strength (weighted quarterly)
- Vudu volume analysis (supply dry-up)
- Minervini Trend Template (6 criteria)
- Precise position sizing (1% risk rule)
- 0-100 comprehensive scoring
- **Use for:** Final trade confirmation and planning

---

## 🚀 Quick Start

### Option 1: Use Live App (Recommended)
1. Visit the [Live Scanner](https://your-app-url.streamlit.app)
2. Select a scanner from the sidebar
3. Start analyzing stocks!

### Option 2: Run Locally
```bash
# Clone repository
git clone https://github.com/your-username/stock-scanner.git
cd stock-scanner

# Install dependencies
pip install -r requirements.txt

# Run app
streamlit run streamlit_app.py
```

---

## 📊 How It Works

### Daily Workflow Example:

```
Morning:
1. Open app → Stage 2 Scanner
2. Select "NASDAQ 100"
3. Click "Start Scan"
4. Review "Forming Bases" (20-30 stocks)
5. Download watchlist CSV

Evening:
1. Export MarketSurge screen → CSV
2. Upload to "MarketSurge + Stage 2" tab
3. Get elite setups (10-15 stocks)
4. Switch to "Enhanced VCP" tab
5. Enter top 5 symbols for deep analysis
6. Get position sizes and R-multiples
7. Set alerts in broker
```

---

## 🎯 Scanner Comparison

| Feature | Stage 2 | MarketSurge | Enhanced VCP |
|---------|---------|-------------|--------------|
| **Speed** | Fast (2-3 mins) | Instant (CSV) | Medium (30 sec) |
| **Stocks** | 50-500 | 50-200 | 5-20 |
| **Depth** | Basic | Medium | Deep |
| **Best For** | Discovery | Quality Filter | Final Confirmation |
| **Output** | Bases/Breakouts | Elite Setups | Full Trade Plan |

---

## 🔧 Technical Details

### Scanner Methodologies

**Stage 2 Criteria:**
- Price within 15% of 52-week high
- Volatility < 5% (tight consolidation)
- MA50 > MA200 (both rising)
- Volume breakout: 40%+ above average
- RS Score (relative to S&P 500)

**VCP Detection:**
- Shrinking daily ranges (current < previous)
- Volume dry-up (< 70% of average)
- Minervini Trend Template (6/6 pass)
- Institutional RS (weighted quarterly)

**MarketSurge Enhancement:**
- Comp Rating: 95+ (elite fundamentals)
- A/D Rating: A+/A/A- (strong accumulation)
- SMR Rating: Sales/Margins/ROE quality

---

## 📈 Scoring System (Enhanced VCP)

Total: 0-100 points

- **40 pts:** Minervini Criteria
  - 20 pts: Trend Template (6/6)
  - 10 pts: VCP Tightness
  - 10 pts: Vudu Volume
- **20 pts:** Relative Strength
  - 20 pts: RS > 30 (leader)
  - 10 pts: RS 15-30 (strong)
- **20 pts:** Stage 2 Status
  - 20 pts: Breaking out
  - 10 pts: Forming base
- **20 pts:** MarketSurge Bonus
  - 10 pts: Comp 95+
  - 10 pts: A/D A+/A/A-

**Conviction Levels:**
- 70-100: 🚀 BUY NOW (★★★★★)
- 50-69: ⚠️ STRONG WATCH (★★★★)
- 30-49: 👀 WATCHLIST (★★★)
- 0-29: ❌ PASS (★)

---

## 📱 Usage Tips

### Best Practices:
1. **Start Broad** - Use Stage 2 scanner for discovery
2. **Filter Quality** - Cross-reference with MarketSurge
3. **Deep Dive** - Use VCP scanner for final confirmation
4. **Focus on Leaders** - Prioritize high RS scores
5. **Volume Confirms** - No volume = no trade

### Risk Management:
- 1% portfolio risk rule
- 5% stop loss (VCP setups)
- Position sizing calculated automatically
- R-multiple > 1.5 for entries

---

## 🛠️ Technology Stack

- **Frontend:** Streamlit
- **Data:** yfinance (Yahoo Finance API)
- **Analysis:** pandas, numpy
- **Charts:** Plotly
- **Deployment:** Streamlit Cloud
- **Version Control:** Git/GitHub

---

## 📚 Documentation

- [Streamlit Deployment Guide](STREAMLIT_DEPLOYMENT.md)
- [Scanner Comparison](SCANNER_COMPARISON.md)
- [Usage Guide](USAGE_GUIDE.md)
- [Quick Start](QUICK_START.md)

---

## 🔄 Updates

### Version 1.0 (Current)
- ✅ Stage 2 scanner
- ✅ MarketSurge integration
- ✅ Enhanced VCP analysis
- ✅ Streamlit web app
- ✅ CSV export
- ✅ Position sizing

### Coming Soon (v1.1)
- [ ] Email alerts
- [ ] Portfolio tracking
- [ ] Historical scan database
- [ ] Backtesting module
- [ ] Chart annotations

---

## 🤝 Contributing

Found a bug? Have a feature request?

1. Open an [Issue](https://github.com/your-username/stock-scanner/issues)
2. Fork the repo
3. Make your changes
4. Submit a Pull Request

---

## ⚠️ Disclaimer

This tool is for **educational purposes only**. It is not financial advice. Always do your own research and consult with a financial advisor before making investment decisions. Past performance does not guarantee future results.

---

## 📄 License

MIT License - Feel free to modify and use as needed.

---

## 🙏 Acknowledgments

Built using methodologies from:
- **Mark Minervini** - VCP patterns and Trend Template
- **Stan Weinstein** - Stage Analysis
- **William O'Neil** - CAN SLIM methodology

Data provided by **Yahoo Finance** via the yfinance library.

---

## 📧 Contact

Questions? Reach out via [GitHub Issues](https://github.com/your-username/stock-scanner/issues)

---

**Made with ❤️ by traders, for traders**

⭐ Star this repo if you find it useful!
