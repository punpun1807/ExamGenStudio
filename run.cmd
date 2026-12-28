@echo off
setlocal
cd /d "%~dp0"
set PYTHONUTF8=1
if not exist ".venv\Scripts\python.exe" (
  py -3 -m venv .venv
  if errorlevel 1 goto failed
)
".venv\Scripts\python.exe" -c "import fastapi, uvicorn, reportlab, numpy" >nul 2>&1
if errorlevel 1 (
  ".venv\Scripts\python.exe" -m pip install -r requirements.txt
  if errorlevel 1 goto failed
)
echo ExamGen Studio: http://127.0.0.1:8765
".venv\Scripts\python.exe" launch.py
exit /b
:failed
echo Khong the khoi dong. Can Python 3.11 tro len va ket noi Internet de cai thu vien.
pause
exit /b 1
