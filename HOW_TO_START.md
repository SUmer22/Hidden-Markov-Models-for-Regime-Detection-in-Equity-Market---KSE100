# 🚀 How to Start the Streamlit App

## Quick Start (Recommended)

### **Option 1: Double-click the batch file**
1. Navigate to: `c:\Users\shehr\Desktop\KSE100_Streamlit_Project`
2. Double-click: **`START_STREAMLIT.bat`**
3. Wait for "You can now view your Streamlit app in your browser"
4. Open browser to: **`http://localhost:8501`**

---

### **Option 2: Command Prompt**
```cmd
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
python -m streamlit run run_streamlit.py --server.port=8501
```

Then open: **`http://localhost:8501`**

---

### **Option 3: Python Script**
```cmd
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
python start_streamlit.py
```

Then open: **`http://localhost:8501`**

---

## What You'll See

When the server starts successfully, you'll see output like:

```
You can now view your Streamlit app in your browser.

  Local URL: http://localhost:8501
  Network URL: http://192.168.x.x:8501
```

---

## Access the App

Once running, open your web browser and go to:

### 🌐 **http://localhost:8501**

Or:

### 🌐 **http://127.0.0.1:8501**

---

## App Features Available

Once loaded, you can:

1. **Upload KSE-100 CSV data** (or use default data)
2. **Configure model parameters** (states, seeds, calibration)
3. **Run the HMM pipeline** with one click
4. **View interactive visualizations**:
   - Price chart with regime shading
   - Regime probabilities over time
   - Cumulative returns (Strategy vs Buy & Hold)
   - Regime distribution pie chart
5. **Download results** (CSV, charts, model pickle)
6. **View detailed metrics** (Sharpe, CAGR, ARI, confidence levels)

---

## Troubleshooting

### Port Already in Use
If port 8501 is busy:
```cmd
python -m streamlit run run_streamlit.py --server.port=8502
```
Then use: `http://localhost:8502`

### Module Not Found
Activate virtual environment first:
```cmd
.venv311\Scripts\activate
python -m streamlit run run_streamlit.py
```

### Streamlit Not Installed
```cmd
pip install streamlit
```

---

## Stop the Server

Press **`Ctrl + C`** in the command prompt window

Or close the command prompt window

---

## Expected Startup Time

- **Cold start**: 5-10 seconds
- **First pipeline run**: 30-60 seconds (with auto state selection)
- **Subsequent runs**: 15-30 seconds

---

## Files Created by App

When you run the pipeline, outputs are saved to:

```
KSE100_Streamlit_Project/
└── outputs/
    └── streamlit_run_YYYYMMDD_HHMMSS/
        ├── model.pkl                    # Trained HMM model
        ├── KSE100_regimes.csv          # Full results with regimes
        ├── KSE100_features.csv         # Engineered features
        ├── metrics.txt                 # Performance metrics
        ├── price_regimes.png           # Price + regime chart
        ├── regime_probs.png            # Probability evolution
        ├── cumulative_returns.png      # Strategy vs B&H
        ├── regime_distribution.png     # Regime pie chart
        └── stress_period_results.csv   # Crisis period analysis
```

---

## Current Configuration

The app uses these enhanced features:

✅ **Seed Stability (ARI)** - Measures initialization robustness (target >0.80)
✅ **Probability Calibration** - Temperature scaling for realistic confidence
✅ **Train/Val/Test Split** - 70/15/15 for proper validation
✅ **Auto State Selection** - BIC-based optimization (2-5 states)
✅ **Transaction Costs** - 15 bps (10 bps + 5 bps slippage)
✅ **14 Features** - 11 technical + 3 macro indicators
✅ **Bootstrap CIs** - Confidence intervals for regime probabilities

---

## Performance Expectations

Based on validation runs with 2,570 rows:

- **Execution Time**: ~30 seconds
- **States Typically Selected**: 3-4
- **Mean Confidence**: ~78% (calibrated)
- **ARI Score**: ~0.97 (excellent stability)
- **Out-of-Sample Sharpe**: ~1.98 (test set)
- **Strategy CAGR**: ~17% vs B&H ~17%
- **Max Drawdown**: ~-29% vs B&H ~-49%

---

## Need Help?

Check the documentation:
- **`PIPELINE_VARIABLES.md`** - Complete variable reference
- **`FIX_PANDAS_TIMESTAMP_ERROR.md`** - Visualization fixes
- **`files/v8_comparison_review.md`** - Pipeline comparison analysis

---

*Ready to explore KSE-100 market regimes!* 📊🚀
