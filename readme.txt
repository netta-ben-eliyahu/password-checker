for mac:
python3 -m venv venv
source venv/bin/activate

than install:
pip install -r requirements.txt     


to activate the app run :
uvicorn main:app --reload

than open the browser and go to :
http://127.0.0.1:8000/docs

