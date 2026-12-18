# AI Sales Analysis Workbench

## Project Overview
The AI Sales Analysis Workbench analyzes sales data using Python, Pandas, FastAPI, and LangFlow. It provides sales summaries, product performance, order status, monthly shipped-sales trends, and business recommendations.

## Technologies Used
- Python
- Pandas
- FastAPI
- LangFlow
- HTML, CSS, and JavaScript
- Google Gemini

## Main Features
- Sales data analysis from CSV
- Product performance analysis
- Order status summary
- Monthly shipped-sales trend
- Best-performing product and region
- AI business recommendations
- Web dashboard
- REST API endpoints

## API Endpoints
- `/` — Main dashboard
- `/sales/summary` — Sales summary
- `/sales/insights` — Detailed sales insights

## Dataset Results
- Total orders: 18
- Total sales: $16,911
- Shipped sales: $13,071
- Best shipped-sales product: Laptop
- Best shipped-sales region: Lahore

## How to Run
1. Install Python 3.12.
2. Install dependencies: `pip install fastapi uvicorn pandas`
3. Open the project folder in a terminal.
4. Run: `python -m uvicorn app:app --reload --port 8000`
5. Open `http://127.0.0.1:8000` in your browser.

## Project Status
The FastAPI backend and sales dashboard are working. The LangFlow workflow has been created. Full RAG citation display and complete backend-to-LangFlow integration remain pending.
