# Support Ticket Classification

## Project Description

This project is about classifying support tickets based on category and priority.

## Dataset Source

Dataset: IT Ticket Triage Dataset

Source: https://huggingface.co/datasets/shreyabatra6/it-ticket-triage

The dataset contains synthetic IT support tickets.

## Dataset Description

- Total tickets: 3,996
- Text: Subject and Body combined
- Category: 8 classes
- Priority: 4 classes

## Category Distribution

| Category | Count |
|---|---:|
| Software | 755 |
| Access/Accounts | 724 |
| Hardware | 548 |
| Network | 515 |
| Email | 442 |
| Printer | 369 |
| Security | 325 |
| Other | 318 |

## Priority Distribution

| Priority | Count |
|---|---:|
| Medium | 1,522 |
| High | 1,149 |
| Low | 902 |
| Critical | 423 |

## Data Cleaning

The following cleaning steps were performed:

- Converted text to lowercase.
- Removed extra spaces.
- Combined subject and body into one text column.
- Removed duplicate tickets.

Rows after cleaning: 3,996

Duplicate tickets removed: 0

## Dataset Splitting

The dataset was split into training, validation, and testing sets using stratified sampling.

| Dataset | Rows | Percentage |
|---|---:|---:|
| Training | 2,797 | 70% |
| Validation | 599 | 15% |
| Testing | 600 | 15% |
| Total | 3,996 | 100% |

Stratification was performed using the combined category and priority labels to maintain class distribution.

## Output Files

- data/processed/train.csv
- data/processed/validation.csv
- data/processed/test.csv

## FastAPI Model Serving

### Project Description

This FastAPI application predicts the category and priority of support tickets.

### Model Files

- `models/category_model.joblib`
- `models/priority_model.joblib`

### Installation

```bash
pip install fastapi uvicorn httpx pytest
```

### Run the Application

```bash
uvicorn fastapi_app:app --reload --port 8001
```

### API Documentation

Open: `http://127.0.0.1:8001/docs`

### Health Check

**GET /health**

Example response:

```json
{
  "status": "healthy"
}
```

### Predict API

**POST /predict**

Example request:

```json
{
  "text": "I was charged twice"
}
```

Example response:

```json
{
  "category": "Security",
  "priority": "Medium",
  "confidence": 0.48
}
```

### Curl Examples

Health check:

```bash
curl -X GET http://127.0.0.1:8001/health
```

Predict:

```bash
curl -X POST http://127.0.0.1:8001/predict \
  -H "Content-Type: application/json" \
  -d '{"text":"I was charged twice"}'
```

### Input Validation

- Empty text returns HTTP 422.
- Missing text returns HTTP 422.

### Run Tests

```bash
pytest -v
```

**Test Results:** 4 tests passed.
FastAPI implementation completed.