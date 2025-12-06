Automation QA Framework - HTTPBin Testing
A production-ready API testing framework built with Python, pytest, and httpbin.org.
This framework provides everything you need for comprehensive API testing including retry mechanisms, data generation, 
detailed logging, Allure reporting, Prometheus metrics, and Docker containerization.
---------------------
Table of Contents
Features
Project Structure
Prerequisites
Quick Start
Local Setup
Docker Setup
Running Tests
Reports and Metrics
Configuration
Advanced Usage
CI/CD Integration
---------------------
Features
The framework includes support for testing multiple response formats (JSON, HTML, XML) and HTTP methods (GET, POST, PUT, PATCH, DELETE).
It comes with detailed request logging, dynamic test data generation using Faker,
YAML-based configuration with environment variable overrides, automatic retry logic with exponential backoff, 
comprehensive reporting with Allure and HTML outputs, and file and console logging.
---------------------
For Local Development
You need Python 3.11 or newer, pip for package management, and git for version control.
Docker 20.10 and Docker Compose 2.0 or newer are required.
---------------------
Quick Start
Step 1: Clone the Repository
git clone https://github.com/Atina00/automation-qa-framework.git
cd automation-qa-framework
Docker 20.10 and Docker Compose 2.0 or newer are required.
---------------------
Step 2: Local Setup (5 minutes)
Create a Python virtual environment and install dependencies:
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
mkdir -p logs allure-results html-reports
cp config/.env.example .env
pytest tests/ -v
Step 3: View Reports
After running tests, you can view the results:
open html-reports/report.html
---------------------
Basic Test Execution
To run all tests with verbose output:
pytest tests/ -v --html=html-reports/report.html --self-contained-html



