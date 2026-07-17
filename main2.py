import streamlit as st
import yfinance as yf
import plotly.graph_objects as go

st.set_page_config(page_title="한국 AI 반도체 분석", layout="wide")

st.title("🇰🇷 한국 AI 반도체 핵심 종목 분석")

# 한국 AI 반도체 관련 주요 티커 (야후 파이낸스 기준)
tickers = {
    "삼성전자": "005930.KS",
    "SK하이닉스": "000660.KS",
    "한미반도체": "042700.KS"
}

# 사이드바 설정
selected_name = st.sidebar.selectbox("기업 선택", list(tickers.keys()))
ticker = tickers[selected_name]

@st.cache_data
def load_data(ticker):
    return yf.download(ticker, period="1y")

data = load_data(ticker)

st.subheader(f"{selected_name} ({ticker}) 최근 주가 흐름")

# 캔들스틱 차트
fig = go.Figure(data=[go.Candlestick(
    x=data.index,
    open=data['Open'],
    high=data['High'],
    low=data['Low'],
    close=data['Close']
)])

fig.update_layout(title=f"{selected_name} 주가 차트", xaxis_rangeslider_visible=False, template="plotly_white")
st.plotly_chart(fig, use_container_width=True)

# 지표 요약
col1, col2 = st.columns(2)
with col1:
    st.write("### 최근 5일 데이터")
    st.dataframe(data.tail(5))
with col2:
    st.write("### 기술적 통계")
    st.write(data['Close'].describe())
