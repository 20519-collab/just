import streamlit as st
import pandas as pd
import plotly.express as px
import os

# 1. 페이지 기본 설정
st.set_page_config(page_title="서울시 미세먼지 대시보드", page_icon="😷", layout="wide")
st.title("😷 서울시 구별 (초)미세먼지 시각화 대시보드")

# 2. 데이터 로드 및 전처리 (디버깅/오류 진단 기능 강화)
@st.cache_data
def load_data():
    # 파일 이름을 실제 가지고 계신 파일명으로 수정했습니다!
    file_name = "서울시 시간별 (초)미세먼지_2025년.csv"
    
    # [진단 1] 파일이 폴더에 실제로 존재하는지 확인
    if not os.path.exists(file_name):
        st.error(f"❌ 오류: 같은 폴더 내에서 `{file_name}` 파일을 찾을 수 없습니다. 파일명이 정확한지 확인해주세요.")
        return None
        
    # [진단 2] 파일 크기가 0인지 확인
    file_size = os.path.getsize(file_name)
    if file_size == 0:
        st.error(f"❌ 오류: `{file_name}` 파일의 크기가 0 바이트(공백)입니다. 파일을 다시 다운로드해보세요.")
        return None

    # [진단 3] 다양한 한글 인코딩 방식을 시도하며 읽기
    encodings = ['utf-8', 'cp949', 'euc-kr', 'utf-8-sig']
    df = None
    
    for enc in encodings:
        try:
            df = pd.read_csv(file_name, encoding=enc)
            break  # 읽기 성공 시 반복문 탈출
        except UnicodeDecodeError:
            continue  # 인코딩이 안 맞으면 다음 인코딩 시도
        except pd.errors.EmptyDataError:
            st.error(f"❌ 오류: `{file_name}` 파일이 비어있거나 파이썬이 읽을 수 없는 형식입니다.")
            return None
        except Exception as e:
            st.error(f"❌ 파일 읽기 중 오류 발생: {e}")
            return None
            
    if df is None:
        st.error(f"❌ 오류: `{file_name}` 파일의 한글 형식을 분석할 수 없습니다. (UTF-8 또는 CP949 형식이어야 합니다.)")
        return None
        
    #
    st.dataframe(final_data.reset_index(drop=True), use_container_width=True)
else:
    st.warning("시작일과 종료일을 모두 선택해 주세요.")
