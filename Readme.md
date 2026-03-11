# 🎓 Automated Certificate Generation System

This project is a streamlined, full-stack web application designed to automatically generate print-ready, customized training certificates from a database of participant records. 

It was built to fulfill the requirements of **Assignment 2: Automated Certificate Generation System**.

## ✨ System Features

* **Record Management:** Displays a tabular view of all stored participant records fetched from an embedded database.
* **One-Click Generation:** Generates a custom, print-ready PDF certificate for standard training types immediately upon request.
* **Conditional Logic (Recurrent Training):** Dynamically prompts the user to select specific completed modules (e.g., Air Law, Aircraft Systems) if a "Recurrent" training type is selected, appending these modules to the final PDF.
* **Automated Validity:** Automatically calculates and prints the certificate's validity date as exactly one year (365 days) from the training completion date.
* **Modern UI:** Built with an interactive dashboard that updates in real-time without requiring page reloads.

## 🛠️ System Design & Tech Stack

This system utilizes a unified Python architecture to ensure rapid deployment and zero external server dependencies:

* **Frontend & Backend Interface:** [Streamlit](https://streamlit.io/) handles both the user interface and the backend routing/state management.
* **Database:** `SQLite3` is used as an embedded, zero-configuration database. On its first run, the system automatically initializes the `training.db` file and populates it with sample participant records.
* **PDF Rendering Engine:** [FPDF2](https://pyfpdf.github.io/fpdf2/) is used to programmatically draw the certificate layout, handle text styling, and render the final document as an in-memory byte string for immediate download.

## 📂 Project Structure

```text
certificate_system/
│
├── app.py                # Main application and UI dashboard
├── database.py           # SQLite connection and data initialization logic
├── pdf_generator.py      # FPDF drawing engine and date calculation logic
├── requirements.txt      # Project dependencies
└── README.md             # System documentation
```
## 🚀 How to Run Locally
Follow these steps to run the application on your local machine.

### Prerequisites
Ensure you have Python 3.8 or higher installed on your system.

### 1. Set Up a Virtual Environment (Recommended)
Open your terminal or command prompt, navigate to the project folder, and create a virtual environment:


For Windows:

```Bash
python -m venv venv
venv\Scripts\activate
For macOS/Linux:
```
```Bash
python3 -m venv venv
source venv/bin/activate
```

### 2. Install Dependencies
With your virtual environment activated, install the required Python packages:

```Bash
pip install -r requirements.txt
```

### 3. Run the Application
Start the Streamlit server:

```Bash
streamlit run app.py
```

The application will automatically open in your default web browser at http://localhost:8501.

(Note: The training.db database file will be created automatically in your folder the first time you run the app.)

## 🌐 Live Deployment
The application is deployed and accessible here: https://automated-certificate-generation-system.streamlit.app/
