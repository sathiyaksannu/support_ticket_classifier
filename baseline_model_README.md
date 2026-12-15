# Support Ticket Classification

## Project Description
This project is used to classify support tickets based on category and priority using Python and Machine Learning.

## Models Used
- TF-IDF Vectorizer
- Logistic Regression
- GridSearchCV

## Dataset
- Training data: 2797
- Validation data: 599
- Testing data: 600

## Model Results

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Category | 1.00 | 1.00 |
| Priority | 0.6861 | 0.6773 |

## Error Analysis
I checked 10 incorrectly predicted tickets and noted possible reasons for the wrong predictions.

## Bonus
I also tested Character TF-IDF.

- Category Accuracy: 1.00
- Priority Accuracy: 0.6995

## Model Saving
Both models were saved using Joblib:
- category_model.joblib
- priority_model.joblib

## Conclusion
I built two models to predict ticket category and priority. I also tested different parameters and compared the model results.