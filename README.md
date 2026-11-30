# SMS Spam Detector

## Project Overview

The SMS Spam Detector is a machine learning application that classifies SMS messages as either spam or ham (not spam). It uses Natural Language Processing (NLP) techniques and machine learning algorithms to identify patterns in text messages and detect potentially unwanted messages.

The project was developed as part of the AI and Machine Learning Capstone Project.

## Dataset

The project uses the SMS Spam Collection dataset from the UCI Machine Learning Repository.

- Dataset: [SMS Spam Collection](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)
- Original dataset size: 5,574 messages (the downloaded file used in this project contained 5,572 records).

## Methodology

The project followed these steps:

1. Loaded and explored the SMS dataset.
2. Checked for duplicate records.
3. Cleaned text by converting messages to lowercase and removing punctuation.
4. Converted text into numerical features using TF-IDF.
5. Split the dataset into training and testing sets.
6. Trained and compared two machine learning algorithms:
   - Multinomial Naive Bayes
   - Logistic Regression
7. Evaluated both models using accuracy, precision, recall, F1-score and confusion matrices.
8. Selected Logistic Regression as the final model.
9. Saved the trained pipeline using Pickle.
10. Developed a Streamlit web application for SMS classification.

## Model Evaluation

Two models were evaluated on the test dataset.

| Metric | Naive Bayes | Logistic Regression |
|---|---:|---:|
| Accuracy | 95% | 96% |
| Spam Precision | 100% | 96% |
| Spam Recall | 60% | 72% |
| Spam F1-score | 75% | 82% |

Logistic Regression was selected because it achieved better accuracy, recall and F1-score, providing a better balance between identifying spam messages and avoiding false alarms.

## Application Features

- Accepts SMS messages as user input.
- Predicts whether a message is spam or not spam.
- Displays the prediction confidence.
- Provides a simple and interactive interface using Streamlit.

## Technologies Used

- Python
- Pandas
- Scikit-learn
- Natural Language Processing
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Streamlit
- Pickle

## Project Structure

```text
SMS-SPAM-DETECTOR/
│
├── sms_spam_analysis.ipynb
├── streamlit_app.py
├── text_preprocessing.py
├── spam_detector.pkl
├── requirements.txt
├── README.md
└── SMSSpamCollection
```

## Run the Application Locally

1. Clone this repository.
2. Install the dependencies:

```bash
pip install -r requirements.txt
```

3. Run the Streamlit application:

```bash
streamlit run streamlit_app.py
```

## Author
Daniel Abodike

Developed as part of the AI and Machine Learning Capstone Project.