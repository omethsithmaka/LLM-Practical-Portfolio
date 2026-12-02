# Lab 01 – Sentiment Analysis Using Traditional Machine Learning

## 1. Objective
To understand and implement sentiment analysis using traditional machine learning techniques.

## 2. Introduction
This laboratory session focuses on classifying text reviews as positive or negative using Natural Language Processing (NLP) and machine learning algorithms.

## 3. Dataset Description
The UCI Sentiment Labelled Sentences dataset was used. It contains customer reviews collected from Amazon, IMDb, and Yelp.

- Total records: 2,748
- Positive reviews: 1,386
- Negative reviews: 1,362

## 4. Tasks and Implementation
The following practical tasks were completed using Python:

- Loaded and explored the sentiment dataset using Pandas.
- Checked the dataset structure and missing values.
- Preprocessed text by converting it to lowercase and removing punctuation and unnecessary characters.
- Compared original and cleaned text.
- Displayed positive and negative review examples.
- Identified frequently occurring words.
- Split the dataset into training and testing sets.
- Converted text into numerical features using Bag of Words.
- Trained Logistic Regression and Support Vector Machine (SVM) models.
- Evaluated model performance using accuracy, precision, recall, and F1-score.
- Tested the trained models using new review sentences.

## 5. Results and Evidence

### Model Evaluation

| Metric | Logistic Regression | SVM |
|---|---:|---:|
| Accuracy | 81.45% | 81.45% |
| Precision | 83.02% | 82.53% |
| Recall | 79.42% | 80.14% |
| F1-score | 81.18% | 81.32% |

Both models achieved the same accuracy. Logistic Regression achieved slightly higher precision, while SVM achieved slightly higher recall and F1-score.

### Testing with New Sentences
Both models correctly classified the four test sentences used in the practical session as positive or negative.

The Jupyter Notebook contains the implementation and outputs.

## 6. Observations
- Text preprocessing helps prepare review data for machine learning.
- Bag of Words converts text into numerical features.
- Both Logistic Regression and SVM achieved an accuracy of 81.45%.
- SVM achieved a slightly higher F1-score than Logistic Regression.
- Frequent word analysis helped identify commonly used words in the reviews.

## 7. Learning Outcomes
Through this laboratory session, I gained practical experience in:
- Loading and exploring text datasets using Pandas.
- Cleaning and preprocessing text data.
- Performing basic text analysis.
- Applying Bag of Words feature extraction.
- Training Logistic Regression and SVM models.
- Evaluating classification models using performance metrics.
- Testing sentiment classification with new sentences.

## 8. Tools and Libraries
- Python 3.12
- Pandas
- NumPy
- NLTK
- Scikit-learn
- Matplotlib
- Seaborn
- Jupyter Notebook

## 9. Practical File
The Jupyter Notebook containing the code and outputs will be included in this folder.
