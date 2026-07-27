# 🔥 FireSentinel

**FireSentinel** is a Fog-enabled Edge–Cloud situational awareness system designed to improve firefighter monitoring during emergency response missions. The system simulates wearable IoT sensors, performs local risk assessment at the Edge layer, aggregates mission information at the Fog layer, and stores mission summaries in AWS for cloud-based visualisation.

---

## 📖 Project Overview

FireSentinel demonstrates how an Edge–Fog–Cloud architecture can reduce latency and improve situational awareness in time-critical environments. The system continuously monitors simulated firefighters using wearable sensor data and provides real-time mission updates through a web dashboard.

---

## ✨ Features

- Multi-firefighter mission simulation
- Wearable IoT sensor simulation
- Local risk assessment at the Edge layer
- Adaptive data transmission
- Fog-based mission aggregation
- Mission completion tracking
- Real-time mission dashboard
- AWS cloud integration
- Automated deployment using GitHub Actions

---

## 🏗️ Architecture

The project follows an **Edge–Fog–Cloud** architecture.

- **Edge Layer**
  - Sensor simulation
  - Risk assessment
  - Adaptive transmission

- **Fog Layer**
  - Aggregates firefighter telemetry
  - Maintains mission state
  - Generates mission summaries

- **Cloud Layer (AWS)**
  - Amazon API Gateway
  - AWS Lambda
  - Amazon DynamoDB
  - Amazon S3 Dashboard

---

## 🛠️ Technologies Used

- Python
- FastAPI
- Requests
- HTML/CSS/JavaScript
- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB
- Amazon S3
- GitHub Actions

---

## 📁 Project Structure

```text
FireSentinel/
│
├── edge/
├── fog/
├── cloud/
├── dashboard/
├── .github/
│   └── workflows/
├── README.md
└── requirements.txt
```

---

## 🚀 Running the Project

### 1. Clone the repository

```bash
git clone https://github.com/<your-username>/FireSentinel.git
cd FireSentinel
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Start the Fog node

```bash
python fog.py
```

### 4. Start the Edge simulator

```bash
python edge.py
```

### 5. Open the Dashboard

Open `dashboard.html` or access the deployed Amazon S3 website.

---

## 📊 Dashboard

Add a screenshot of your dashboard here.

```markdown
![FireSentinel Dashboard](images/dashboard.png)
```

---

## 📚 Repository

GitHub Repository:

https://github.com/aditimohite26/FireSentinel

---

## 👩‍💻 Author

**Aditi Mohite**

MSc Cloud Computing

National College of Ireland

---

## 📄 Licence

This project was developed for academic purposes as part of the MSc Cloud Computing programme at the National College of Ireland.
