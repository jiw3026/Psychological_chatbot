# Psychological_chatbot — Emotion-aware MBCT guidance chatbot (prototype)

A Streamlit prototype that classifies the emotion or symptom in a user's message and answers with a matching
**Mindfulness-Based Cognitive Therapy (MBCT)** exercise, such as 3-step breathing, body scan, mindful walking, or raisin meditation.

```
user text ──► emotion classifier (fine-tuned Transformer) ──► emotion label ──► MBCT exercise guide
```

## Data

The labeled sentences come from the **Wellness Conversation Script dataset (웰니스 대화 스크립트 데이터셋)** on [AI Hub](https://aihub.or.kr), a public Korean counseling-dialogue corpus. All rights and terms of use belong to AI Hub and the dataset's providers; download the original from AI Hub.

How I used it:
- Kept the user-side counseling sentences with their category labels (`상담, 대분류, 중분류`).
- Split them into two tables: `df_emotion_all` — 2,777 sentences in 40 emotion subcategories (e.g. worry, anger, irritation, anxiety, depressed mood); `df_others_all` — 328 sentences in 14 physical-symptom subcategories (e.g. insomnia, fatigue, headache).
- Grouped subcategories into the emotions that map to MBCT exercises, then fine-tuned a sequence classifier on them.

## Contents

| File | What it is |
|---|---|
| `app.py` | Streamlit chat UI with session history |
| `chatbot.py` | Glue between the emotion classifier and the MBCT guide |
| `emotion_analysis.py` | Loads the trained classifier and predicts an emotion |
| `train_model.py` | Fine-tunes a sequence-classification model with Hugging Face `Trainer` |
| `preprocess.py` | Loads the labeled sentences and makes the train/test split |
| `mbct_guidelines.py` | Emotion → MBCT exercise mapping and step-by-step guides (Korean) |
| `df_emotion_all.*`, `df_others_all.*` | The processed sentence tables described above (EUC-KR) |

## Status

Prototype only — not a medical device and not a substitute for professional care.
`app.py` imports a `db_handler` module that is not in this repository, and `preprocess.py` points to a local path, so the app does not run as-is.
