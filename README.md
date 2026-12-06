# BERT-Based Check-In Classification

A fine-tuned BERT model that automatically classifies employee check-in messages into **Relevant, Vague, and Not Relevant** categories using Natural Language Processing (NLP).

🌐 **Live Application:** https://bert-checkin-classifier.streamlit.app/

🤗 **Hugging Face Model:** https://huggingface.co/harish2410/bert-checkin-classifier

---

## 1. Project Overview

Employee check-ins provide updates about daily activities, tasks, and project progress. However, not every check-in contains useful information. Some updates are meaningful, some are unclear, and others are completely unrelated to work.

This project uses a fine-tuned BERT (Bidirectional Encoder Representations from Transformers) model to automatically classify check-in messages into three categories:

- **Relevant:** Contains meaningful work updates, task progress, or completed activities.
- **Vague:** Contains unclear or insufficient information about work progress.
- **Not Relevant:** Contains information unrelated to work activities or project updates.

The application allows users to enter a check-in message and receive its predicted category through a Streamlit interface.

## 2. Dataset Description

The dataset was downloaded from Hugging Face and is designed for text-based check-in classification.

**Dataset characteristics:**
- Total records: 2,210
- Input feature: `check-in` – Text containing the check-in message.
- Target feature: `label` – Classification category.
- Number of classes: 3

**Class distribution:**

| Class | Records | Percentage |
|---|---:|---:|
| Vague | 1,031 | 46.7% |
| Relevant | 616 | 27.9% |
| Not Relevant | 563 | 25.5% |
| **Total** | **2,210** | **100%** |

The dataset was used to train a model capable of distinguishing meaningful work updates from unclear and unrelated messages.

## 3. Data Preprocessing

The following steps were performed before training:

1. Loaded the dataset using Pandas.
2. Examined the dataset structure, class distribution, and missing values.
3. Removed duplicate records.
4. Converted the dataset into Hugging Face Dataset format.
5. Tokenized the text using the `bert-base-uncased` tokenizer.
6. Split the dataset into training, validation, and testing sets.

**Dataset splitting:**

| Dataset | Percentage |
|---|---:|
| Training | 70% |
| Validation | 10% |
| Testing | 20% |

## 4. Model Development and Fine-Tuning

The pretrained `bert-base-uncased` model was used as the base architecture.

The original classification head was replaced with a task-specific classification head designed for three output classes.

**Model configuration:**

- Base Model: `bert-base-uncased`
- Tokenizer: `bert-base-uncased`
- Architecture: BERT for Sequence Classification
- Number of Output Classes: 3
- Classification Labels:
  - 0 – Not Relevant
  - 1 – Relevant
  - 2 – Vague
- Training Epochs: 10

The model was fine-tuned on the training dataset to learn contextual representations and classify check-in messages accurately.

The validation dataset was used to monitor model performance during training, while the test dataset was used for final evaluation.

## 5. Model Evaluation

The fine-tuned model was evaluated using Precision, Recall, F1-score, and Accuracy.

**Classification Report:**

| Class | Precision | Recall | F1-Score | Support |
|---|---:|---:|---:|---:|
| Not Relevant | 0.76 | 0.75 | 0.76 | 113 |
| Relevant | 0.85 | 0.90 | 0.87 | 123 |
| Vague | 0.82 | 0.79 | 0.80 | 206 |
| **Macro Average** | **0.81** | **0.82** | **0.81** | **442** |
| **Weighted Average** | **0.81** | **0.81** | **0.81** | **442** |

**Overall Accuracy: 81%**

The model achieved an overall accuracy of 81% on the test dataset. It performed particularly well in identifying relevant check-in messages, achieving an F1-score of 0.87.

## 6. Model Saving and Deployment

After completing the fine-tuning process:

1. Saved the trained model and tokenizer locally.
2. Downloaded the trained model from Google Colab.
3. Uploaded the model files to Hugging Face Hub.
4. Connected the Hugging Face model to the Streamlit application.
5. Uploaded the application source code to GitHub.
6. Deployed the application using Streamlit Community Cloud.

**Deployment Architecture:**

- **Model Training:** Google Colab
- **Base Model:** Hugging Face Transformers
- **Model Hosting:** Hugging Face Hub
- **Source Code Hosting:** GitHub
- **Frontend:** Streamlit
- **Deployment:** Streamlit Community Cloud

## 7. Application

The Streamlit application provides a simple interface where users can:

1. Enter an employee check-in message.
2. Click the Predict button.
3. View the predicted classification.
4. View the model's prediction confidence.

🔗 **Try the Live Application:** https://bert-checkin-classifier.streamlit.app/

## 8. Technologies Used

- Python
- PyTorch
- Hugging Face Transformers
- Hugging Face Datasets
- BERT (`bert-base-uncased`)
- Pandas
- Scikit-learn
- Streamlit
- Google Colab
- Hugging Face Hub
- GitHub

## 9. Project Structure

```text
BERT-Checkin-Classifier/
│
├── app.py
├── requirements.txt

```

The fine-tuned model is hosted separately on Hugging Face Hub and loaded directly by the Streamlit application.

## 10. Future Improvements

- Improve classification performance using additional training data.
- Experiment with different pretrained Transformer models.
- Improve the model's ability to understand ambiguous check-in messages.
- Optimize model loading and inference speed.
- Explore real-time employee check-in analytics.

---

**Developed using BERT, Hugging Face Transformers, and Streamlit.**
