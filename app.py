import streamlit as st
import pandas as pd
import plotly.express as px

# 1. 페이지 설정
st.set_page_config(page_title="서울시 미세먼지 대시보드", page_icon="😷", layout="wide")
st.title("😷 서울시 구별 시간별 (초)미세먼지 시각화 (2025년)")

# 2. 데이터 불러오기 (캐싱을 통해 속도 향상)
@st.cache_data
def load_data():
    # 파일 인코딩 에러 발생 시 encoding='cp949' 또는 'euc-kr'로 변경하세요.
    df = pd.read_csv("서울시 시간별 (초)미세먼지_2025년.csv", encoding="utf-8")
    
    # 일시 컬럼을 날짜/시간 형식으로 변환하고 정렬
    df['일시'] = pd.to_datetime(df['일시'])
    df = df.sort_values('일시')
    return df

try:
    data = load_data()
except Exception as e:
    st.error(f"데이터를 불러오는 중 오류가 발생했습니다: {e}")
    st.stop()

# 3. 사이드바 - 검색 및 필터링 기능
st.sidebar.header("🔍 검색 필터")

# 구(District) 선택 목록 추출
districts = data['구분'].dropna().unique().tolist()
# 기본값을 '평균'으로 설정 (없으면 첫 번째 구)
default_idx = districts.index('평균') if '평균' in districts else 0

selected_district = st.sidebar.selectbox("구(지역)를 선택하세요:", districts, index=default_idx)

# 선택된 구에 맞게 데이터 필터링
filtered_data = data[data['구분'] == selected_district]

# 날짜 범위 선택 기능
min_date = filtered_data['일시'].min().date()
max_date = filtered_data['일시'].max().date()

st.sidebar.write("날짜 범위를 선택하세요:")
date_range = st.sidebar.date_input("기간", [min_date, max_date], min_value=min_date, max_value=max_date)

# 날짜가 두 개(시작, 끝) 모두 선택되었을 때만 그래프 업데이트
if len(date_range) == 2:
    start_date, end_date = date_range
    mask = (filtered_data['일시'].dt.date >= start_date) & (filtered_data['일시'].dt.date <= end_date)
    final_data = filtered_data.loc[mask]
    
    # 4. 시각화 (Plotly Line Chart)
    st.subheader(f"📊 {selected_district} 미세먼지 및 초미세먼지 농도 추이")
    
    fig = px.line(
        final_data, 
        x='일시', 
        y=['미세먼지(PM10)', '초미세먼지(PM25)'],
        labels={'value': '농도 (µg/m³)', 'variable': '항목', '일시': '시간'},
        color_discrete_map={'미세먼지(PM10)': '#1f77b4', '초미세먼지(PM25)': '#d62728'}
    )
    
    fig.update_layout(hovermode="x unified")
    st.plotly_chart(fig, use_container_width=True)

    # 5. 상세 데이터 표
    st.subheader("📋 상세 데이터")
    st.dataframe(final_data.reset_index(drop=True), use_container_width=True)
else:
    st.warning("시작일과 종료일을 모두 선택해 주세요.")
