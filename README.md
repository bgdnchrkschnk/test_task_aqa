# FastAPI Load Test Task

## 📌 Overview
This project demonstrates a simple FastAPI server (`main.py`) and a load testing script using Locust (`locustfile.py`). The included Dockerfile provides containerization for the FastAPI server, ensuring easy build and reproducible execution.

## ⚙️ Project Structure
├── main.py          # FastAPI application entrypoint
├── locustfile.py    # Locust load testing tasks
├── data_models/     # Data models (e.g., Contact.py)
├── requirements.txt # Python dependencies
└── Dockerfile       # Docker build instructions

## 🔧 Prerequisites
Make sure **Docker** is installed and running on your system.  
- [Install Docker](https://docs.docker.com/get-docker/) if it is not already available.  
- Verify installation with:
  ```bash
  docker --version

## 🚀 Running the FastAPI Server in Docker
1. Build the image:
   docker build -t fastapi-task .
2. Run the container:
   docker run -p 8000:8000 fastapi-task
3. Verify the API:
   curl http://127.0.0.1:8000
   Or open in your browser: http://127.0.0.1:8000

## 🧪 Load Testing with Locust
Locust is not included in the FastAPI Docker image to keep the server container lightweight. Run Locust separately, either locally or using the official Locust Docker image.

Interactive mode (web UI):
   locust -f locustfile.py
Open the web interface at http://127.0.0.1:8089

Headless mode (automated run):
   locust -f locustfile.py --headless -u 100 -r 10 --run-time 1m --html=locust_report.html
- -u 100 → simulate 100 users
- -r 10 → spawn 10 users per second
- --run-time 1m → run for 1 minute
- --html=locust_report.html → generate an HTML report

## 📊 Viewing the Locust Report
Interactive mode: Open http://127.0.0.1:8089 in your browser during the test. The dashboard shows live metrics and charts.
Headless mode: After the test finishes, a file named locust_report.html will be created in the project directory. Open it in your browser:

The report includes response times (average, median, percentiles), number of requests per second, failures and error rates, and charts for performance visualization.

## 📦 Dependencies
- Python 3.11
- FastAPI
- Uvicorn
- Locust
All dependencies are listed in requirements.txt.

## ✅ Summary
- FastAPI server runs inside a Docker container.
- Locust is executed separately for load testing.
- The repository includes all code, models, and Dockerfile for easy review and execution.
- This separation of application and testing tools follows best practices for clean architecture.