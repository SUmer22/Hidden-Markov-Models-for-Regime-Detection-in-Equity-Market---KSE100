# KSE-100 TFE-GHMM Streamlit App

A standalone Streamlit codebase for KSE-100 regime detection.

## Features

- End-to-end HMM pipeline (data load, feature engineering, training, evaluation)
- Stress period analysis
- Charts and file exports
- Full tabs for all outputs in the Streamlit UI:
  - Executive summary
  - Recent rows
  - Full result table
  - Metrics table
  - Regime stats
  - Stress-period stats
  - Stationarity report
  - Metrics summary text
  - Full pipeline logs
  - Charts gallery
  - Download files

## Setup

1. Open terminal in this folder.
2. Install dependencies:

   pip install -r requirements.txt

3. Run Streamlit app:

   streamlit run run_streamlit.py

4. In the UI:
   - Upload a CSV with at least Date, Open, High, Low, Close columns.
   - Choose hidden states.
   - Click Run Full Pipeline.

## Input CSV Notes

- Date formats supported by pandas parsing
- Volume is optional (filled automatically if missing)
- Data before 2015 is excluded by default
