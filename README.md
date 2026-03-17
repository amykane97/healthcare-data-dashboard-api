# healthcare-data-dashboard-api


python -m venv venv
source venv/bin/activate  # Mac/Linux
# OR
venv\Scripts\activate     # Windows

pip install pandas fastapi uvicorn sqlalchemy openpyxl matplotlib

Optional for charts in the API:

pip install plotly

python -m scripts.load_data_to_db

# test data landed into db:
python -m scripts.test_db

uvicorn main:app --reload

http://127.0.0.1:8000/docs