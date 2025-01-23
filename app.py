import streamlit as st
from chatbot import PsychologicalChatbot
from db_handler import ChatHistoryDB

# 초기화
st.title("심리상담 챗봇")
bot = PsychologicalChatbot()
db = ChatHistoryDB()

# 세션 상태 초기화
if "history" not in st.session_state:
    st.session_state["history"] = []

# 사용자 입력 처리
user_input = st.text_input("상담 내용을 입력해주세요:")
if st.button("보내기"):
    response = bot.chat(user_input)
    st.session_state["history"].append((user_input, response))
    db.store_message("user", user_input)
    db.store_message("bot", response)

# 대화 기록 표시
st.write("### 대화 기록")
for user_msg, bot_msg in st.session_state["history"]:
    st.write(f"**사용자**: {user_msg}")
    st.write(f"**챗봇**: {bot_msg}")
