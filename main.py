import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
from datetime import datetime, timedelta

# 페이지 설정
st.set_page_config(page_title="주식 데이터 분석 대시보드", layout="wide")

st.title("📈 인터랙티브 주식 분석 앱")
st.sidebar.header("설정")

# 사이드바 설정
ticker = st.sidebar.text_input("티커 심볼 입력 (예: AAPL, TSLA, 005930.KS)", "AAPL")
start_date = st.sidebar.date_input("시작일", datetime.now() - timedelta(days=365))
end_date = st.sidebar.date_input("종료일", datetime.now())

# 데이터 가져오기
@st.cache_data
def load_data(ticker, start, end):
    data = yf.download(ticker, start=start, end=end)
    return data

data = load_data(ticker, start_date, end_date)

if not data.empty:
    st.subheader(f"{ticker} 주가 차트")
    
    # 플롯리 캔들스틱 차트 생성
    fig = go.Figure(data=[go.Candlestick(x=data.index,
                    open=data['Open'],
                    high=data['High'],
                    low=data['Low'],
                    close=data['Close'],
                    name="주가")])
    
    fig.update_layout(xaxis_rangeslider_visible=False, template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
    
    # 데이터 상세 보기
    st.subheader("데이터 상세 정보")
    st.write(data.tail(10))
    
    # 간단한 기술 지표 (종가 그래프)
    st.subheader("종가 추이")
    st.line_chart(data['Close'])
else:
    st.error("데이터를 찾을 수 없습니다. 티커를 확인해주세요.")
