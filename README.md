# Insurance Premium Prediction API

A Machine Learning-powered REST API built with **FastAPI** that predicts an insurance premium category based on user information. The project uses a trained machine learning model for real-time inference and provides a clean, modular backend architecture with request validation using Pydantic.

---

## Features

- 🚀 RESTful API built with FastAPI
- 🤖 Machine Learning-based insurance premium prediction
- ✅ Input validation using Pydantic
- 📦 Modular project structure
- ⚡ Real-time prediction
- 🩺 Health check endpoint
- 📄 Interactive API documentation with Swagger UI & ReDoc
- 🔄 Model versioning support
- 📊 JSON-based API responses

---

## Tech Stack

- Python
- FastAPI
- Scikit-learn
- Pandas
- NumPy
- Pydantic
- Joblib
- Uvicorn

---

## Project Structure

```text
insurance_premium_prediction/
│
├── config/
│   └── city_tier.py
│
├── model/
│   ├── model.pkl
│   └── predict.py
│
├── schema/
│   ├── user_input.py
│   └── prediction_response.py
│
├── app.py
├── requirements.txt
└── README.md
```

---

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/agarwalpranjal111-ctrl/insurance_premium_prediction.git
cd insurance_premium_prediction
```

### 2. Create a Virtual Environment

```bash
python -m venv myenv
```

### 3. Activate the Virtual Environment

#### Windows

```bash
myenv\Scripts\activate
```

#### Linux/macOS

```bash
source myenv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Run the API

Start the FastAPI server:

```bash
uvicorn app:app --reload
```

The API will be available at:

```
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI

```
http://127.0.0.1:8000/docs
```

ReDoc

```
http://127.0.0.1:8000/redoc
```

---

## API Endpoints

### Home

```http
GET /
```

Returns a welcome message.

---

### Health Check

```http
GET /health
```

Returns the current API status.

---

### Predict Insurance Premium Category

```http
POST /predict
```

#### Sample Request

```json
{
  "age": 30,
  "weight": 72,
  "height": 175,
  "income_lpa": 15,
  "smoker": "No",
  "city": "Delhi",
  "occupation": "Engineer"
}
```

#### Sample Response

```json
{
  "prediction": "Medium",
  "model_version": "1.0.0"
}
```

---

## Machine Learning Pipeline

- Data preprocessing
- Feature engineering
- Model training
- Model serialization using Joblib
- FastAPI inference pipeline
- Real-time prediction

---

## Future Enhancements

- Docker containerization
- Cloud deployment (AWS, Azure, or GCP)
- CI/CD with GitHub Actions
- Authentication & Authorization
- Request logging and monitoring
- Model retraining pipeline
- Performance benchmarking

---

## Author

**Pranjal Agarwal**

- GitHub: https://github.com/agarwalpranjal111-ctrl
- LinkedIn: https://www.linkedin.com/in/pranjalzone

---

## License

This project is open for educational and portfolio purposes.
