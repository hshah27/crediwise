# CrediWise – Credit Health Companion

**A Smart Credit Analysis and Financial Wellness Platform**

CrediWise is a web-based credit health analysis platform designed to help companies understand, monitor and evaluate customer credit profiles. It provides credit analysis, personalized improvement recommendations, a credit simulator, historical tracking and a centralized dashboard.

The project uses sample customer data to demonstrate how a credit health monitoring system can work.

> **Note:** CrediWise is an academic/company prototype. It uses fictional customer data and rule-based credit assessment. It is not connected to CIBIL or any other official credit bureau.

---

## 1. Project Overview

Understanding customer credit health is important for financial institutions and businesses when evaluating credit-related risks.

CrediWise aims to simplify this process by providing a centralized platform where users can:

- View an overview of customer credit health.
- Analyse individual customer credit profiles.
- Identify potential credit-related risks.
- Receive recommendations for improving credit health.
- Simulate different financial scenarios.
- Track previous credit analysis records.
- Explore preloaded sample customer profiles.

The main objective is to make credit information easier to understand through a simple and interactive dashboard.

---

## 2. Key Features and Modules

### 1. Dashboard (Overview)

The dashboard provides a summary of the overall customer portfolio.

**Features:**
- Total number of demo customers.
- Average credit score.
- Average credit utilization.
- Number of customers requiring attention.
- Credit score trend charts.
- Credit score distribution.

**Purpose:** Provides a quick overview of the credit health of the entire demo customer portfolio.

### 2. Credit Analysis

This module analyses an individual customer's credit profile using predefined rules.

**Features:**
- Enter or select customer credit information.
- Analyse credit score and credit-related details.
- Evaluate credit utilization.
- Consider payment history and outstanding balances.
- Identify potential risk indicators.
- Generate an analysis result.

**Purpose:** Helps users understand the credit health of an individual customer.

### 3. Recommendations

This module generates suggestions based on the customer's credit profile and analysis results.

**Examples:**
- Maintain timely payments.
- Reduce outstanding credit balances.
- Maintain responsible credit utilization.
- Avoid unnecessary credit enquiries.
- Build a consistent credit history.

**Purpose:** Provides actionable suggestions to help customers maintain or improve their credit health.

### 4. Credit Simulator

The simulator allows users to experiment with hypothetical financial scenarios.

**Examples:**
- Changing outstanding balances.
- Adjusting credit limits.
- Observing changes in credit utilization.

**Purpose:** Helps users understand how different financial decisions may affect credit-related indicators.

**Note:** The simulator demonstrates hypothetical calculations. It does not predict an official future credit score.

### 5. History

This module maintains records of previous credit analyses.

**Features:**
- View previous analysis records.
- Track credit-related changes.
- Compare historical analysis results.
- Access stored analysis information.

**Purpose:** Helps users monitor changes in customer credit profiles over time.

### 6. Demo Customers

This module contains preloaded fictional customer profiles.

**Features:**
- Sample customer information.
- Credit scores.
- Credit limits.
- Outstanding balances.
- Payment-related information.
- Credit utilization details.

**Purpose:** Allows users and company representatives to explore the platform using sample data without requiring real customer information.

---

## 3. Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js |
| Backend | Python – FastAPI |
| Database | SQLite |
| API Communication | REST API |
| Frontend Styling | CSS |
| Charts and Visualizations | Frontend chart components |
| Development Environment | Visual Studio Code |
| Version Control | Git and GitHub |

### Frontend – React

React is used to build the user interface and interactive dashboard.

It handles:
- Navigation between modules.
- Customer information forms.
- Dashboard visualizations.
- Displaying analysis results.
- Communicating with backend APIs.

### Backend – FastAPI

FastAPI handles the application logic and processes requests received from the frontend.

It handles:
- Receiving customer information.
- Validating input data.
- Performing rule-based credit analysis.
- Generating recommendations.
- Managing simulation calculations.
- Communicating with the SQLite database.

### Database – SQLite

SQLite is used to store and retrieve application data.

It maintains:
- Demo customer profiles.
- Customer credit information.
- Historical analysis records.
- Other application-related records.

---

## 4. System Architecture

CrediWise follows a three-layer architecture.

```text
          USER
            |
            v
   REACT FRONTEND
   (User Interface)
            |
            | REST API Requests
            v
    FASTAPI BACKEND
    (Application Logic)
            |
            v
   CREDIT ANALYSIS ENGINE
     (Rule-Based Logic)
            |
       +----+----+
       |         |
       v         v
 RECOMMENDATIONS SIMULATOR
       |         |
       +----+----+
            |
            v
      SQLITE DATABASE
            |
            v
     RESULTS AND HISTORY
            |
            v
    REACT DASHBOARD
```

### How the System Works

1. The user opens the CrediWise web application.
2. The React frontend displays the available modules.
3. The user selects a demo customer or enters customer credit information.
4. The frontend sends the information to the FastAPI backend through REST APIs.
5. The backend validates the information and processes the request.
6. The credit analysis engine applies predefined rules to evaluate the credit profile.
7. Recommendations are generated based on the analysis.
8. Relevant records are stored in the SQLite database.
9. The frontend retrieves the results and displays them through the dashboard.

---

## 5. Project Workflow

The general workflow of CrediWise is:

**Step 1 – Customer Data Input**

The system receives customer credit information through the Credit Analysis module or preloaded Demo Customers module.

**Step 2 – Data Processing**

The FastAPI backend receives and validates the submitted information.

**Step 3 – Credit Analysis**

The system evaluates the available credit information using predefined assessment rules.

**Step 4 – Recommendation Generation**

Based on the analysis, the system generates relevant credit improvement suggestions.

**Step 5 – Simulation**

Users can experiment with hypothetical financial changes using the Credit Simulator.

**Step 6 – Data Storage**

Analysis records are saved in the SQLite database.

**Step 7 – Dashboard and History**

Users can view portfolio summaries, analysis results and historical records.

---

## 6. Database Overview

CrediWise uses SQLite as its database.

The database stores the information required for the different modules.

The main data categories include:

| Data Category | Description |
|---|---|
| Customer Profiles | Fictional customer details |
| Credit Information | Credit scores, limits and outstanding balances |
| Analysis Records | Results of submitted credit analyses |
| Historical Data | Previously stored analysis information |

The database is populated with sample customer data to demonstrate the application's functionality.

---

## 7. Sample Demo Data

The project includes **8 fictional customer profiles** for demonstration purposes.

The sample data helps demonstrate:

- Different credit score ranges.
- Different credit utilization levels.
- Different outstanding balances.
- Different payment histories.
- Different credit risk indicators.

All preloaded customer information is fictional and is used only for testing and demonstration.

No actual customer or financial information is included.

---

## 8. Project Folder Structure

```text
CrediWise/
│
├── frontend/
│   ├── public/
│   ├── src/
│   │   ├── components/
│   │   ├── pages/
│   │   ├── assets/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── ...
│   ├── package.json
│   └── ...
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── ...
│   └── requirements.txt
│
├── docs/
│   ├── project-flow.md
│   └── screenshots/
│
├── README.md
└── .gitignore
```

*Note: The folder structure above illustrates the intended organization. Actual filenames and subfolders may differ depending on your implementation.*

---

## 9. Installation and Setup

Follow these instructions to run CrediWise locally.

### Prerequisites

Install the following:

- Python 3.10 or later.
- Node.js and npm.
- Visual Studio Code.
- Git (optional).

### Step 1 – Clone the Repository

```bash
git clone https://github.com/hshah27/crediwise
```

Alternatively, download the repository as a ZIP file and extract it.

### Step 2 – Open the Project

Open the extracted CrediWise folder in Visual Studio Code.

### Step 3 – Start the Backend

Open a terminal in VS Code.

Navigate to the backend folder:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Start the FastAPI server:

```bash
uvicorn main:app --reload
```

The backend should be available at:

```text
http://127.0.0.1:8000
```

FastAPI documentation:

```text
http://127.0.0.1:8000/docs
```

### Step 4 – Start the Frontend

Open another terminal in VS Code.

Navigate to the frontend folder:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the React development server:

```bash
npm run dev
```

Open the application in your browser using the local URL displayed by Vite, usually:

```text
http://localhost:5173
```

---

## 10. API Integration

The React frontend communicates with the FastAPI backend through REST API endpoints.

The backend is responsible for processing requests and returning responses in JSON format.

The API documentation can be accessed through FastAPI Swagger UI:

```text
http://127.0.0.1:8000/docs
```

The available endpoints depend on the implemented backend routes.

---

## 11. Current Implementation and Limitations

CrediWise is a functional prototype developed to demonstrate a credit health analysis platform.

### Implemented Capabilities

- Interactive React dashboard.
- FastAPI backend.
- SQLite database integration.
- Preloaded fictional customer profiles.
- Rule-based credit analysis.
- Credit improvement recommendations.
- Hypothetical credit utilization simulation.
- Historical analysis storage.
- Dashboard charts and visualizations.

### Current Limitations

- No live integration with CIBIL or other credit bureaus.
- No real customer financial data.
- Credit assessments use predefined rules.
- Recommendations are generated using rule-based logic.
- The simulator does not predict actual future credit scores.
- The system is not intended for real-world lending or credit approval decisions.

---

## 12. Future Enhancements

The project can be extended with the following features:

1. Integration with authorized credit bureau APIs.
2. Machine learning-based credit risk assessment.
3. Advanced credit score trend prediction.
4. Secure user authentication and role management.
5. More detailed financial analytics.
6. Automated alerts for potential credit risks.
7. Enhanced customer-specific reports.
8. Deployment to a cloud platform.

---

## 13. Screenshots

Screenshots of the application can be added to the `docs/screenshots/` folder.

Example:

### Dashboard

![CrediWise Dashboard](docs/screenshots/dashboard.png)

### Credit Analysis

![Credit Analysis](docs/screenshots/credit-analysis.png)

### Recommendations

![Recommendations](docs/screenshots/recommendations.png)

### Credit Simulator

![Credit Simulator](docs/screenshots/simulator.png)

### History

![History](docs/screenshots/history.png)

### Demo Customers

![Demo Customers](docs/screenshots/demo-customers.png)

*Replace these image paths with your actual screenshots. If a screenshot is not yet available, add it later.*

---

## 14. Project Objective

The main objective of CrediWise is to demonstrate how technology can simplify credit health monitoring and customer credit profile analysis.

By combining React, FastAPI and SQLite, the project provides an interactive platform that demonstrates customer data management, rule-based credit assessment, recommendations, simulation and historical tracking.

---

## 15. Conclusion

CrediWise demonstrates a practical implementation of a credit health monitoring platform using modern web development technologies.

It combines a user-friendly frontend, a Python-based backend and a lightweight database to provide a complete prototype for exploring customer credit profiles.

The project serves as a foundation for developing more advanced credit analytics and financial wellness applications in the future.

---

**Project Name:** CrediWise – Credit Health Companion  
**Project Type:** Web-Based Application / Functional Prototype  
**Frontend:** React.js  
**Backend:** Python FastAPI  
**Database:** SQLite  
**Data:** Fictional Demo Customer Profiles

**Disclaimer:** This project is developed for educational and demonstration purposes only. It does not provide official credit scores, financial advice or lending decisions.