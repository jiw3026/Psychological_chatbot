# Psychological_chatbot — Emotion-aware MBCT guidance chatbot (prototype)

A Streamlit prototype that classifies the emotion in a user's message and answers with a matching
**Mindfulness-Based Cognitive Therapy (MBCT)** exercise, such as 3-step breathing, body scan, mindful walking, or raisin meditation.

```
user text ──► emotion classifier (fine-tuned Transformer) ──► emotion label ──► MBCT exercise guide
```

## Contents

| File | What it is |
|---|---|
| `app.py` | Streamlit chat UI with session history |
| `chatbot.py` | Glue between the emotion classifier and the MBCT guide |
| `emotion_analysis.py` | Loads the trained classifier and predicts an emotion |
| `train_model.py` | Fine-tunes a sequence-classification model with Hugging Face `Trainer` |
| `preprocess.py` | Loads the labeled sentences and makes the train/test split |
| `mbct_guidelines.py` | Emotion → MBCT exercise mapping and step-by-step guides (Korean) |
| `df_emotion_all.*`, `df_others_all.*` | Labeled emotion sentences (Korean, EUC-KR) |

## Status

Prototype only — not a medical device and not a substitute for professional care.
`app.py` imports a `db_handler` module that is not in this repository, and `preprocess.py` points to a local path, so the app does not run as-is.

## Data

The source and license of the emotion sentence data still need to be confirmed. Do not reuse it until that is settled.
