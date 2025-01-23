from emotion_analysis import EmotionAnalyzer
from mbct_guidelines import MBCTGuidelines

class PsychologicalChatbot:
    def __init__(self, model_path="./data/model"):
        self.emotion_analyzer = EmotionAnalyzer(model_path)
        self.mbct = MBCTGuidelines()

    def chat(self, user_input):
        emotion, confidence = self.emotion_analyzer.analyze(user_input)
        if emotion == 1:  # 예: 1 = "불안"
            return self.mbct.get_step("3단계 호흡법")
        return "제가 도와드릴 수 있는 상담 내용이 무엇인지 말씀해주세요."
