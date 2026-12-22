@echo off
cd /d "%~dp0"
python -m venv venv
call venv\Scripts\activate
pip install -r requirements.txt
pytest -v --html=report.html --self-contained-html
start report.html
pause
