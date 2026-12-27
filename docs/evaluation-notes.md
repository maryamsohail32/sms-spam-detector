# Evaluation notes

How to judge this spam detector beyond headline accuracy.

## Why accuracy is not enough

Most SMS messages are legitimate, so a model that labels everything "ham"
can look accurate while catching no spam at all. Report these instead:

- **Precision**: of the messages flagged as spam, how many really were?
  Low precision means real messages (bank alerts, OTPs) get buried.
- **Recall**: of the real spam, how much was caught?
  Low recall means scams reach the inbox.
- **Confusion matrix**: read the false-positive and false-negative counts directly.

## Checking for leakage and drift

- Split train/test before fitting TF-IDF, or vocabulary leaks across the split.
- Keep duplicate messages in one split only; duplicates inflate scores.
- Spam wording changes over time, so re-evaluate on recent messages, not only the original dataset.
- Test formatting tricks separately (links, phone numbers, capitals) using `message_features.py`.
