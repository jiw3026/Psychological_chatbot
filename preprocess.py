# preprocess.py
import pandas as pd
from sklearn.model_selection import train_test_split

class DataPreprocessor:
    def __init__(self, emotion_mapping=None):
        """
        emotion_mapping: 감정 라벨을 주요 카테고리로 매핑하는 딕셔너리
        """
        self.emotion_mapping = emotion_mapping or {}

    def load_and_process_data(self, file_path):
        """
        1. 데이터 로드
        2. 감정 레이블 매핑
        3. Train/Test Split
        """
        # 엑셀 파일 로드
        df = pd.read_csv("C:\Users\USER\Desktop\psychological_chatbot\data\df_emotion_all.csv",encoding='euc-kr')

        # 감정 레이블 매핑 (100여 가지 → 주요 감정 그룹)
        if self.emotion_mapping:
            df["중분류"] = df["중분류"].map(self.emotion_mapping).fillna("기타")

        # 텍스트와 라벨 추출
        df = df.rename(columns={"상담": "text", "중분류": "label"})
        df = df[["text", "label"]]

        # Train-Test Split
        train, test = train_test_split(df, test_size=0.2, random_state=42)
        return train, test
