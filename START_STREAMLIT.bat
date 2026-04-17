@echo off
echo ============================================================
echo Starting KSE-100 HMM Pipeline Streamlit App
echo ============================================================
echo.

cd /d "%~dp0"
echo Project directory: %CD%
echo.

echo Starting Streamlit server on port 8501...
echo.
echo ============================================================
echo Server Output:
echo ============================================================

python -m streamlit run run_streamlit.py --server.port=8501 --server.headless=true

pause
