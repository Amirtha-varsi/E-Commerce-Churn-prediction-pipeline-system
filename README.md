# E-Commerce-Churn-prediction-pipeline-system
Real-time customer churn prediction system with Streamlit frontend, Flask backend, Hugging Face ML deployment, batch scoring, and automated retention email triggers.# 🛒 Real-Time Customer Churn Prediction System

An end-to-end machine learning system that predicts e-commerce customer churn in real-time and automatically triggers retention emails for high-risk users.

This project demonstrates full ML lifecycle implementation including training, deployment, real-time inference, batch scoring, and automated business actions.

---

## 🚀 Live Architecture

User Interaction  
⬇  
Streamlit Frontend  
⬇  
Flask Backend (Business Logic)  
⬇  
Hugging Face Deployed ML Model  
⬇  
Automated Retention Email  

---

## 🔥 Key Features

- ✅ Real-time churn prediction
- ✅ Streamlit interactive frontend
- ✅ Flask backend API
- ✅ Hugging Face model deployment
- ✅ Automated retention email trigger
- ✅ Batch scoring via CSV upload
- ✅ Scheduled batch prediction (GitHub Actions ready)
- ✅ Secure environment variable management
- ✅ Docker-ready structure

---

## 🧠 ML Model Details

- Model: RandomForestClassifier
- Features (11 behavioral metrics):
  - tenure_months
  - total_spent
  - avg_purchase_frequency
  - avg_order_value
  - days_since_last_purchase
  - percentage_returns
  - complaint_count
  - loyalty_program_member
  - page_views_last_30d
  - cart_abandon_rate
  - discount_used_last_6m
- Scaler: StandardScaler
- Deployment: Hugging Face Spaces (FastAPI)

---

## 📂 Project Structure
eShop-Churn-Pipeline/
│
├── app.py # Streamlit frontend
├── stub_backend.py # Flask backend API
├── batch_predict.py # Batch scoring script
├── train_and_export.py # Model training pipeline
├── models/ # Saved model artifacts
├── data/ # Sample dataset
---

## 🟢 Real-Time Inference Flow

1. User enters customer data in Streamlit
2. Streamlit sends JSON to Flask backend
3. Flask calls Hugging Face ML API
4. Model returns churn prediction
5. If high risk → automated retention email sent
6. Result displayed instantly in UI

---

## 📊 Batch Scoring

- Upload CSV with multiple customers
- Each row is scored via backend
- Predictions appended to dataset
- Download updated results
- Can be automated via GitHub Actions

---




