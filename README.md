# 💳 Payment Gateway Simulation (Flask + SQLite)

 API Integration for Payment Gateway (Mini Project).

---

##  Features
- Payment simulation with API
- Transaction logging in SQLite
- Frontend table with transaction history
- Random success/failure for demo purposes
- Auto-incremented transaction IDs

---

## 📂 Project Structure
payment_gateway_project/
│── app.py
│── database.py
│── requirements.txt
│── README.md
│── templates/
│ └── index.html
│── screenshots/
│ ├── transactions (2).png
│ └── transactions.png
│── .gitignore


##  Tech Stack
- Backend: Flask (Python)
- Database: SQLite
- Frontend: HTML + CSS + JavaScript (Fetch API)
- Webhooks & API simulation

---

##  Installation & Run

1. **Clone the repository**
    git clone <your-repo-url>
    cd payment_gateway_project

2. Create & activate virtual environment
   python -m venv venv       # create virtual environment
   venv\Scripts\activate     # activate it on Windows
   # On Mac/Linux use: source venv/bin/activate

3. Install dependencies
   pip install -r requirements.txt

4. Run the app
   Option 1: Using Flask CLI (recommended)

   python -m flask run --app app.py --debug

   Option 2: Using Python directly

   python app.py

   Note: This requires your app.py to have:
          if __name__ == "__main__":
          app.run(debug=True)

5. Open in browser
   http://127.0.0.1:5000
