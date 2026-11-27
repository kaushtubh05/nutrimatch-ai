NUTRIMATCH AI - BUYER / SELLER PROTOTYPE

SIGN-IN
The app first asks for a name and role.

BUYER PAGES
1. Preference Quiz
2. Build My Box

SELLER / BUSINESS PAGES
1. Purchase Predictor
2. Price Simulator

REMOVED
- Model Audit page
- Market Sizing page
- Academic prototype / fictional catalogue / synthetic modelling sidebar line

RUN ON WINDOWS
1. Open CMD in this folder.
2. Run:
   python -m pip install -r requirements.txt
3. Run:
   python -m streamlit run app.py

PHONE ON SAME WI-FI
1. Run:
   python -m streamlit run app.py --server.address 0.0.0.0
2. Run ipconfig in another Command Prompt.
3. Find the laptop IPv4 address.
4. Open http://YOUR-IP:8501 on the phone.

SELLER PURCHASE PREDICTOR UPDATE
- Seller now selects a fictional customer by name.
- Customer segment, age band, monthly snack budget, price sensitivity and online-shopping frequency load automatically.
- Seller changes only the NutriMatch box price (Rs 299 / 399 / 499).
- The page shows the selected customer's illustrative purchase probability and classification.
- All profiles are synthetic; no real customer data is used.
