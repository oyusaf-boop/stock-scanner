"""
Ultimate Stock Scanner - Streamlit App
Three powerful scanners in one interface:
1. Stage 2 Scanner (Broad Market)
2. MarketSurge + Stage 2 (Quality + Technical)
3. Enhanced VCP Scanner (Deep Analysis)
"""

import streamlit as st
import pandas as pd
import numpy as np
import yfinance as yf
from datetime import datetime
import plotly.graph_objects as go
from typing import Dict, List, Tuple
import time

# Page config
st.set_page_config(
    page_title="Ultimate Stock Scanner",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        font-weight: bold;
        text-align: center;
        color: #1f77b4;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 20px;
        border-radius: 10px;
        margin: 10px 0;
    }
    .score-high {
        color: #00cc00;
        font-weight: bold;
    }
    .score-medium {
        color: #ff9900;
        font-weight: bold;
    }
    .score-low {
        color: #cc0000;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)

# Stock universes
STOCK_UNIVERSES = {
    'S&P 500 (Sample)': [
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'V', 'JNJ', 'WMT',
        'JPM', 'MA', 'PG', 'UNH', 'HD', 'DIS', 'BAC', 'ADBE', 'CRM', 'NFLX',
        'CMCSA', 'XOM', 'PFE', 'KO', 'CSCO', 'VZ', 'INTC', 'PEP', 'TMO', 'ABT',
        'AVGO', 'COST', 'ACN', 'DHR', 'NKE', 'MRK', 'LIN', 'TXN', 'NEE', 'WFC',
        'UPS', 'PM', 'LOW', 'AMD', 'ORCL', 'HON', 'UNP', 'QCOM', 'IBM', 'CVX'
    ],
    'NASDAQ 100 (Sample)': [
        'AAPL', 'MSFT', 'GOOGL', 'AMZN', 'NVDA', 'META', 'TSLA', 'AVGO', 'COST', 'ASML',
        'NFLX', 'AMD', 'PEP', 'ADBE', 'CSCO', 'TMUS', 'QCOM', 'TXN', 'CMCSA', 'INTU',
        'AMAT', 'HON', 'AMGN', 'SBUX', 'ADI', 'GILD', 'BKNG', 'VRTX', 'ADP', 'REGN',
        'ISRG', 'LRCX', 'MU', 'PANW', 'MDLZ', 'PYPL', 'SNPS', 'KLAC', 'CDNS', 'MRVL'
    ]
}


# ============================================================================
# SCANNER CLASSES
# ============================================================================

class Stage2Scanner:
    """Original Stage 2 Scanner for broad market"""
    
    def __init__(self):
        self.sp500_data = None
        
    @st.cache_data(ttl=3600)
    def download_data(_self, symbols: List[str]) -> Dict[str, pd.DataFrame]:
        """Download stock data with caching"""
        data = {}
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, symbol in enumerate(symbols):
            try:
                status_text.text(f"Downloading {symbol}... ({i+1}/{len(symbols)})")
                ticker = yf.Ticker(symbol)
                df = ticker.history(period='1y')
                if len(df) > 0:
                    data[symbol] = df
                progress_bar.progress((i + 1) / len(symbols))
            except:
                pass
        
        progress_bar.empty()
        status_text.empty()
        return data
    
    def analyze(self, universe: str) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """Scan stocks for Stage 2 setups"""
        symbols = STOCK_UNIVERSES[universe]
        
        # Download S&P 500
        st.info("📊 Downloading S&P 500 benchmark...")
        self.sp500_data = yf.Ticker('^GSPC').history(period='1y')
        
        # Download stocks
        st.info(f"📥 Downloading {len(symbols)} stocks...")
        stock_data = self.download_data(symbols)
        
        bases = []
        breakouts = []
        
        st.info("🔍 Analyzing stocks...")
        progress_bar = st.progress(0)
        
        for i, (symbol, df) in enumerate(stock_data.items()):
            try:
                df = self._calculate_indicators(df)
                
                if len(df) < 200:
                    continue
                
                rs_score = self._calculate_rs(df, self.sp500_data)
                is_base, base_info = self._check_base(df)
                is_breakout, breakout_info = self._check_breakout(df)
                
                current_price = df['Close'].iloc[-1]
                
                if is_base:
                    bases.append({
                        'Symbol': symbol,
                        'Price': round(current_price, 2),
                        'RS Score': rs_score,
                        '% from High': base_info['pct_from_high'],
                        'Volatility': base_info['volatility'],
                        'MA50': base_info['ma50'],
                        'MA200': base_info['ma200']
                    })
                
                if is_breakout:
                    breakouts.append({
                        'Symbol': symbol,
                        'Price': round(current_price, 2),
                        'RS Score': rs_score,
                        'Pivot': breakout_info['pivot'],
                        'Breakout %': breakout_info['breakout_pct'],
                        'Vol Ratio': breakout_info['volume_ratio']
                    })
                
                progress_bar.progress((i + 1) / len(stock_data))
            except:
                continue
        
        progress_bar.empty()
        
        df_bases = pd.DataFrame(bases).sort_values('RS Score', ascending=False) if bases else pd.DataFrame()
        df_breakouts = pd.DataFrame(breakouts).sort_values('RS Score', ascending=False) if breakouts else pd.DataFrame()
        
        return df_bases, df_breakouts
    
    def _calculate_indicators(self, df: pd.DataFrame) -> pd.DataFrame:
        df['MA50'] = df['Close'].rolling(50).mean()
        df['MA200'] = df['Close'].rolling(200).mean()
        df['Volume_MA'] = df['Volume'].rolling(50).mean()
        return df
    
    def _calculate_rs(self, stock_df: pd.DataFrame, sp500_df: pd.DataFrame) -> float:
        try:
            stock_3m = (stock_df['Close'].iloc[-1] / stock_df['Close'].iloc[-63] - 1) * 100 if len(stock_df) > 63 else 0
            sp500_3m = (sp500_df['Close'].iloc[-1] / sp500_df['Close'].iloc[-63] - 1) * 100 if len(sp500_df) > 63 else 0
            return round(stock_3m - sp500_3m, 2)
        except:
            return 0
    
    def _check_base(self, df: pd.DataFrame) -> Tuple[bool, Dict]:
        try:
            current_price = df['Close'].iloc[-1]
            high_52w = df['Close'].rolling(252).max().iloc[-1]
            pct_from_high = ((current_price / high_52w) - 1) * 100
            
            recent_closes = df['Close'].tail(20)
            volatility = (recent_closes.std() / recent_closes.mean()) * 100
            
            ma50 = df['MA50'].iloc[-1]
            ma200 = df['MA200'].iloc[-1]
            
            is_base = (
                pct_from_high >= -15 and
                volatility < 5 and
                current_price > ma50 and
                ma50 > ma200
            )
            
            return is_base, {
                'pct_from_high': round(pct_from_high, 2),
                'volatility': round(volatility, 2),
                'ma50': round(ma50, 2),
                'ma200': round(ma200, 2)
            }
        except:
            return False, {}
    
    def _check_breakout(self, df: pd.DataFrame) -> Tuple[bool, Dict]:
        try:
            current_price = df['Close'].iloc[-1]
            pivot = df['High'].tail(20).max()
            current_volume = df['Volume'].iloc[-1]
            avg_volume = df['Volume_MA'].iloc[-1]
            volume_ratio = current_volume / avg_volume if avg_volume > 0 else 0
            breakout_pct = ((current_price / pivot) - 1) * 100
            
            is_breakout = (
                current_price > pivot and
                volume_ratio >= 1.4 and
                breakout_pct <= 5
            )
            
            return is_breakout, {
                'pivot': round(pivot, 2),
                'breakout_pct': round(breakout_pct, 2),
                'volume_ratio': round(volume_ratio, 2)
            }
        except:
            return False, {}


class EnhancedVCPScanner:
    """Enhanced Minervini VCP Scanner"""
    
    def __init__(self, account_balance: float = 100000):
        self.account_balance = account_balance
        self.spy_hist = None
    
    def analyze_stock(self, symbol: str, ms_data: Dict = None) -> Dict:
        """Complete VCP analysis"""
        try:
            stock = yf.Ticker(symbol)
            hist = stock.history(period='1y')
            
            if hist.empty or len(hist) < 200:
                return {'symbol': symbol, 'error': 'Insufficient data'}
            
            # Download SPY if needed
            if self.spy_hist is None:
                self.spy_hist = yf.Ticker('SPY').history(period='1y')
            
            hist = self._calculate_indicators(hist)
            current_price = hist['Close'].iloc[-1]
            
            # Analysis
            rs_score = self._get_institutional_rs(hist, self.spy_hist)
            is_tight, is_vudu, range_pct = self._check_vcp_tightness(hist)
            trend_pass, trend_score = self._trend_template(hist)
            
            # Trading plan
            pivot = hist['High'].tail(20).max()
            stop_loss = pivot * 0.95
            risk_per_share = pivot - stop_loss
            
            risk_amt = self.account_balance * 0.01
            shares = int(risk_amt / risk_per_share) if risk_per_share > 0 else 0
            
            # Score
            score = self._calculate_score(trend_pass, is_tight, is_vudu, rs_score, ms_data)
            
            return {
                'symbol': symbol,
                'price': round(current_price, 2),
                'rs_score': round(rs_score, 2),
                'trend_pass': trend_pass,
                'trend_score': trend_score,
                'is_tight': is_tight,
                'is_vudu': is_vudu,
                'range_pct': round(range_pct, 2),
                'pivot': round(pivot, 2),
                'stop_loss': round(stop_loss, 2),
                'shares': shares,
                'score': score,
                'comp': ms_data.get('Comp', 0) if ms_data else 0,
                'ad': ms_data.get('A/D', '') if ms_data else ''
            }
        except Exception as e:
            return {'symbol': symbol, 'error': str(e)}
    
    def _calculate_indicators(self, hist: pd.DataFrame) -> pd.DataFrame:
        hist['SMA50'] = hist['Close'].rolling(50).mean()
        hist['SMA150'] = hist['Close'].rolling(150).mean()
        hist['SMA200'] = hist['Close'].rolling(200).mean()
        return hist
    
    def _get_institutional_rs(self, stock_hist: pd.DataFrame, spy_hist: pd.DataFrame) -> float:
        def get_return(data, days):
            if len(data) < days:
                return 0
            return (data['Close'].iloc[-1] / data['Close'].iloc[-days]) - 1
        
        try:
            s_ret = (get_return(stock_hist, 63) * 0.4 + 
                    get_return(stock_hist, 126) * 0.2 + 
                    get_return(stock_hist, 189) * 0.2 + 
                    get_return(stock_hist, 252) * 0.2)
            
            m_ret = (get_return(spy_hist, 63) * 0.4 + 
                    get_return(spy_hist, 126) * 0.2 + 
                    get_return(spy_hist, 189) * 0.2 + 
                    get_return(spy_hist, 252) * 0.2)
            
            return (s_ret - m_ret) * 100
        except:
            return 0
    
    def _check_vcp_tightness(self, hist: pd.DataFrame) -> Tuple[bool, bool, float]:
        recent = hist.tail(10)
        vol_avg = hist['Volume'].rolling(50).mean().iloc[-1]
        
        current_range = (recent['High'].max() - recent['Low'].min()) / recent['Low'].min()
        
        if len(hist) >= 20:
            prev_range = (hist.iloc[-20:-10]['High'].max() - 
                         hist.iloc[-20:-10]['Low'].min()) / hist.iloc[-20:-10]['Low'].min()
            is_tight = current_range < prev_range
        else:
            is_tight = False
        
        is_vudu = recent['Volume'].mean() < (vol_avg * 0.7)
        
        return is_tight, is_vudu, current_range * 100
    
    def _trend_template(self, hist: pd.DataFrame) -> Tuple[bool, int]:
        h = hist.iloc[-1]
        h_prev = hist.iloc[-22] if len(hist) >= 22 else hist.iloc[0]
        
        conditions = [
            h['Close'] > h['SMA150'] > h['SMA200'],
            h['SMA200'] > h_prev['SMA200'],
            h['SMA50'] > h['SMA150'],
            h['Close'] > h['SMA50'],
            h['Close'] > (hist['Low'].min() * 1.3),
            h['Close'] > (hist['High'].max() * 0.75)
        ]
        
        return all(conditions), sum(conditions)
    
    def _calculate_score(self, trend_pass: bool, is_tight: bool, is_vudu: bool, 
                        rs_score: float, ms_data: Dict = None) -> int:
        score = 0
        
        if trend_pass:
            score += 20
        if is_tight:
            score += 10
        if is_vudu:
            score += 10
        if rs_score > 30:
            score += 20
        elif rs_score > 15:
            score += 10
        
        if ms_data:
            comp = ms_data.get('Comp', 0)
            ad = ms_data.get('A/D', '')
            
            if comp >= 95:
                score += 10
            elif comp >= 90:
                score += 5
            
            if ad in ['A+', 'A', 'A-']:
                score += 10
            elif ad in ['B+', 'B']:
                score += 5
        
        return score


# ============================================================================
# STREAMLIT APP
# ============================================================================

def main():
    # Header
    st.markdown('<h1 class="main-header">📈 Ultimate Stock Scanner</h1>', unsafe_allow_html=True)
    st.markdown("---")
    
    # Sidebar
    with st.sidebar:
        st.image("https://via.placeholder.com/300x100/1f77b4/ffffff?text=Stock+Scanner", use_container_width=True)
        st.markdown("### ⚙️ Configuration")
        
        scanner_mode = st.radio(
            "Select Scanner:",
            ["🌎 Stage 2 (Broad Market)", "💎 MarketSurge + Stage 2", "🎯 Enhanced VCP"]
        )
        
        st.markdown("---")
        st.markdown("### 📊 Account Settings")
        account_balance = st.number_input("Account Balance ($)", value=100000, step=10000)
        
        st.markdown("---")
        st.info("💡 **Tip:** Start with Stage 2 scanner for broad discovery, then use VCP for deep analysis!")
    
    # Main content based on selection
    if scanner_mode == "🌎 Stage 2 (Broad Market)":
        show_stage2_scanner()
    elif scanner_mode == "💎 MarketSurge + Stage 2":
        show_marketsurge_scanner()
    else:
        show_vcp_scanner(account_balance)


def show_stage2_scanner():
    """Tab 1: Stage 2 Scanner"""
    st.header("🌎 Stage 2 Scanner - Broad Market")
    st.markdown("Scan entire market sectors for Stage 2 bases and breakouts")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        universe = st.selectbox("Select Universe:", list(STOCK_UNIVERSES.keys()))
    
    with col2:
        scan_button = st.button("🚀 Start Scan", type="primary", use_container_width=True)
    
    if scan_button:
        scanner = Stage2Scanner()
        
        with st.spinner("🔍 Scanning stocks..."):
            df_bases, df_breakouts = scanner.analyze(universe)
        
        st.success(f"✅ Scan complete! Found {len(df_bases)} bases and {len(df_breakouts)} breakouts")
        
        # Display results in tabs
        tab1, tab2 = st.tabs(["📋 Forming Bases", "🚀 Breaking Out"])
        
        with tab1:
            st.subheader(f"Forming Bases ({len(df_bases)})")
            if len(df_bases) > 0:
                st.dataframe(
                    df_bases.style.background_gradient(subset=['RS Score'], cmap='RdYlGn'),
                    use_container_width=True
                )
                
                # Download button
                csv = df_bases.to_csv(index=False)
                st.download_button(
                    "📥 Download Bases CSV",
                    csv,
                    f"stage2_bases_{datetime.now().strftime('%Y%m%d')}.csv",
                    "text/csv"
                )
            else:
                st.info("No bases found in current scan")
        
        with tab2:
            st.subheader(f"Breaking Out ({len(df_breakouts)})")
            if len(df_breakouts) > 0:
                st.dataframe(
                    df_breakouts.style.background_gradient(subset=['RS Score'], cmap='RdYlGn'),
                    use_container_width=True
                )
                
                csv = df_breakouts.to_csv(index=False)
                st.download_button(
                    "📥 Download Breakouts CSV",
                    csv,
                    f"stage2_breakouts_{datetime.now().strftime('%Y%m%d')}.csv",
                    "text/csv"
                )
            else:
                st.info("No breakouts found in current scan")


def show_marketsurge_scanner():
    """Tab 2: MarketSurge Scanner"""
    st.header("💎 MarketSurge + Stage 2 Scanner")
    st.markdown("Upload MarketSurge CSV for enhanced analysis")
    
    uploaded_file = st.file_uploader("📤 Upload MarketSurge CSV", type=['csv'])
    
    if uploaded_file is not None:
        try:
            # Try reading with utf-8-sig encoding
            df = pd.read_csv(uploaded_file, encoding='utf-8-sig')
        except:
            # Fallback to default encoding
            uploaded_file.seek(0)
            df = pd.read_csv(uploaded_file)
        
        st.success(f"✅ Loaded {len(df)} stocks from MarketSurge")
        
        # Detect column format
        has_comp = 'Comp Rating' in df.columns
        has_rs = 'RS Rating' in df.columns
        has_eps = 'EPS Rating' in df.columns
        
        # Show quality breakdown
        st.subheader("📊 Quality Breakdown")
        
        col1, col2, col3, col4 = st.columns(4)
        
        if has_comp:
            df['Comp_Numeric'] = pd.to_numeric(df['Comp Rating'], errors='coerce').fillna(0).astype(int)
            
            with col1:
                elite_99 = len(df[df['Comp_Numeric'] == 99])
                st.metric("Comp 99 (Perfect)", elite_99)
            
            with col2:
                elite_95 = len(df[df['Comp_Numeric'] >= 95])
                st.metric("Comp 95-99 (Elite)", elite_95)
            
            with col3:
                avg_comp = df['Comp_Numeric'].mean()
                st.metric("Avg Comp Rating", f"{avg_comp:.1f}")
        
        if has_rs:
            df['RS_Numeric'] = pd.to_numeric(df['RS Rating'], errors='coerce').fillna(0).astype(int)
            with col4:
                avg_rs = df['RS_Numeric'].mean()
                st.metric("Avg RS Rating", f"{avg_rs:.1f}")
        
        # Show column info
        st.info(f"📋 Detected columns: {', '.join(df.columns[:10])}..." if len(df.columns) > 10 else f"📋 Columns: {', '.join(df.columns)}")
        
        # A/D Rating distribution (if available)
        if 'A/D Rating' in df.columns:
            st.subheader("💰 Accumulation/Distribution")
            ad_counts = df['A/D Rating'].value_counts().sort_index(ascending=False)
            st.bar_chart(ad_counts)
        
        # Top picks
        st.subheader("🎯 Top Picks")
        
        if has_comp and 'A/D Rating' in df.columns:
            st.markdown("**Comp 99 + Strong A/D**")
            top_picks = df[
                (df['Comp_Numeric'] == 99) & 
                (df['A/D Rating'].isin(['A+', 'A', 'A-']))
            ]
            
            if len(top_picks) > 0:
                display_cols = ['Symbol', 'Name', 'Current Price', 'Comp Rating', 'RS Rating', 'A/D Rating', 'SMR Rating']
                available_cols = [col for col in display_cols if col in top_picks.columns]
                
                st.dataframe(
                    top_picks[available_cols],
                    use_container_width=True
                )
            else:
                st.info("No Comp 99 + Strong A/D stocks in this export")
        
        elif has_rs:
            st.markdown("**High RS Rating (90+)**")
            top_rs = df[df['RS_Numeric'] >= 90].sort_values('RS_Numeric', ascending=False).head(20)
            
            display_cols = ['Symbol', 'Name', 'Current Price', 'RS Rating', 'EPS Rating']
            if has_comp:
                display_cols.append('Comp Rating')
            if 'A/D Rating' in df.columns:
                display_cols.append('A/D Rating')
            
            available_cols = [col for col in display_cols if col in top_rs.columns]
            
            st.dataframe(
                top_rs[available_cols],
                use_container_width=True
            )
        
        # Full data preview
        st.subheader("📄 All Data Preview")
        st.dataframe(df.head(20), use_container_width=True)
        
        # Download processed data
        csv = df.to_csv(index=False)
        st.download_button(
            "📥 Download Full Data CSV",
            csv,
            f"marketsurge_processed_{datetime.now().strftime('%Y%m%d')}.csv",
            "text/csv"
        )


def show_vcp_scanner(account_balance: float):
    """Tab 3: Enhanced VCP Scanner"""
    st.header("🎯 Enhanced VCP Scanner")
    st.markdown("Deep Minervini analysis with position sizing")
    
    # Input symbols
    symbols_input = st.text_input(
        "Enter symbols (comma-separated):",
        "NVDA, AAPL, MSFT, GOOGL, TSLA"
    )
    
    symbols = [s.strip().upper() for s in symbols_input.split(',')]
    
    # Optional MarketSurge upload
    st.markdown("**Optional:** Upload MarketSurge CSV for bonus points")
    ms_file = st.file_uploader("Upload MarketSurge CSV (Optional)", type=['csv'], key='vcp_ms')
    
    ms_data_dict = None
    if ms_file:
        ms_df = pd.read_csv(ms_file, encoding='utf-8-sig')
        ms_data_dict = {}
        for _, row in ms_df.iterrows():
            ms_data_dict[row['Symbol']] = {
                'Comp': int(row['Comp Rating']),
                'A/D': row['A/D Rating'],
                'SMR': row['SMR Rating']
            }
        st.success(f"✅ Loaded MarketSurge data for {len(ms_data_dict)} stocks")
    
    analyze_button = st.button("🔍 Analyze Stocks", type="primary", use_container_width=True)
    
    if analyze_button and len(symbols) > 0:
        scanner = EnhancedVCPScanner(account_balance)
        
        results = []
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i, symbol in enumerate(symbols):
            status_text.text(f"Analyzing {symbol}... ({i+1}/{len(symbols)})")
            
            ms_data = ms_data_dict.get(symbol) if ms_data_dict else None
            result = scanner.analyze_stock(symbol, ms_data)
            
            if 'error' not in result:
                results.append(result)
            
            progress_bar.progress((i + 1) / len(symbols))
        
        progress_bar.empty()
        status_text.empty()
        
        if len(results) > 0:
            df_results = pd.DataFrame(results)
            df_results = df_results.sort_values('score', ascending=False)
            
            st.success(f"✅ Analyzed {len(results)} stocks")
            
            # Top pick
            best = df_results.iloc[0]
            
            st.markdown("### 🏆 Best Setup")
            
            col1, col2, col3, col4 = st.columns(4)
            
            with col1:
                st.metric("Symbol", best['symbol'])
                st.metric("Score", f"{best['score']}/100")
            
            with col2:
                st.metric("Price", f"${best['price']}")
                st.metric("RS Score", f"{best['rs_score']:.1f}")
            
            with col3:
                st.metric("Trend", f"{best['trend_score']}/6")
                st.metric("VCP Tight", "✓" if best['is_tight'] else "✗")
            
            with col4:
                st.metric("Pivot", f"${best['pivot']}")
                st.metric("Position", f"{best['shares']} shares")
            
            # All results
            st.markdown("### 📊 All Results")
            
            display_cols = ['symbol', 'price', 'score', 'rs_score', 'trend_score', 
                           'is_tight', 'is_vudu', 'pivot', 'shares']
            
            if ms_data_dict:
                display_cols.extend(['comp', 'ad'])
            
            st.dataframe(
                df_results[display_cols].style.background_gradient(subset=['score'], cmap='RdYlGn'),
                use_container_width=True
            )
            
            # Download
            csv = df_results.to_csv(index=False)
            st.download_button(
                "📥 Download Results",
                csv,
                f"vcp_analysis_{datetime.now().strftime('%Y%m%d')}.csv",
                "text/csv"
            )
        else:
            st.warning("No valid results found")


if __name__ == "__main__":
    main()
