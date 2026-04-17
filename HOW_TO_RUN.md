# 🚀 How to Run Your Pipeline - Simple Guide

## You Have TWO Options

---

## 📊 OPTION 1: Streamlit App (Visual Interface)

**Best for:** Interactive use, visualizations, uploading different CSV files

### How to Run:

**Method 1: Command Line**
```bash
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
streamlit run run_streamlit.py
```

**Method 2: PowerShell**
```powershell
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
python -m streamlit run run_streamlit.py
```

### What Happens:
1. Opens browser at http://localhost:8501
2. You see a web interface
3. Upload your CSV file
4. Pipeline runs automatically with feature selection
5. See charts and results in browser

### Pros:
✅ Visual charts and graphs  
✅ Easy CSV upload  
✅ Interactive regime explorer  
✅ Download results as CSV  

### Cons:
❌ Slower (reloads on every interaction)  
❌ Need browser open  

---

## 💻 OPTION 2: Direct Pipeline (Fast, No GUI)

**Best for:** Testing, batch processing, getting results quickly

### How to Run:

**Method 1: Double-click batch file**
```
RUN_PIPELINE_SIMPLE.bat
```
Just double-click this file!

**Method 2: Command line**
```bash
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
python RUN_PIPELINE_SIMPLE.py
```

**Method 3: Python directly**
```python
python -c "from src.pipeline import run_pipeline; run_pipeline('outputs/_streamlit_uploaded_input.csv')"
```

### What Happens:
1. Runs in command window
2. Uses existing CSV: `outputs/_streamlit_uploaded_input.csv`
3. Shows progress in console
4. Saves results to `outputs/with_feature_selection/`
5. Prints summary at the end

### Pros:
✅ Much faster (30 seconds vs 2 minutes)  
✅ Console output shows everything  
✅ Easier to debug  
✅ No browser needed  

### Cons:
❌ No visual charts  
❌ Must edit script to change CSV file  
❌ Results are files, not interactive  

---

## 🎯 Which Should You Use?

### Use **STREAMLIT** if:
- You want to see charts
- You want to explore regimes interactively
- You're presenting to others
- You need to try different CSV files quickly

### Use **DIRECT PIPELINE** if:
- You just want results fast
- You're testing feature selection
- You're debugging
- You want to see detailed console logs
- You're comfortable with command line

---

## 📂 Where's Your Data?

Your CSV file should be at:
```
c:\Users\shehr\Desktop\KSE100_Streamlit_Project\outputs\_streamlit_uploaded_input.csv
```

**To check if it exists:**
```bash
dir outputs\_streamlit_uploaded_input.csv
```

If NOT there:
1. Use Streamlit app once to upload it
2. Or manually copy your CSV to that location
3. Or edit `RUN_PIPELINE_SIMPLE.py` line 8 to point to your CSV

---

## 🔧 Troubleshooting

### "Module not found" error
```bash
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project
pip install -r requirements.txt
```

### "CSV file not found" error
Check that file exists:
```bash
dir outputs\_streamlit_uploaded_input.csv
```

If missing, either:
- Run Streamlit app and upload CSV
- Or copy your CSV to `outputs\_streamlit_uploaded_input.csv`

### "Streamlit command not found"
```bash
pip install streamlit
```

### Still not working?
Show me the exact error message and I'll help!

---

## ⚡ Quick Start (Recommended)

**Fastest way to see feature selection working:**

1. Double-click: **`RUN_PIPELINE_SIMPLE.bat`**
2. Watch console output
3. Look for:
   ```
   [Feature Selection Enabled]
   ...
   Final: 12 features
   Removed: Momentum_10d, Vol_Ratio
   ```
4. Done! Results in `outputs/with_feature_selection/`

---

## 📊 What Feature Selection Does

**Before (14 features):**
```
Log_Return, Volatility_20d, Vol_Ratio, RSI_14, MACD_Hist,
ATR_14, BB_Width, Momentum_10d, Momentum_20d,
Price_SMA50_Ratio, Price_SMA200_Ratio,
PKR_Change, VIX, Oil_Change
```

**After (~12 features):**
```
Log_Return, Volatility_20d, RSI_14, MACD_Hist,
ATR_14, BB_Width, Momentum_20d,
Price_SMA50_Ratio, Price_SMA200_Ratio,
PKR_Change, VIX, Oil_Change

✗ Removed: Momentum_10d (high VIF)
✗ Removed: Vol_Ratio (high VIF)
```

---

## 🎬 Step-by-Step First Run

### For Streamlit (Visual):
```bash
# 1. Open terminal
# 2. Navigate to project
cd c:\Users\shehr\Desktop\KSE100_Streamlit_Project

# 3. Run Streamlit
streamlit run run_streamlit.py

# 4. Browser opens automatically
# 5. Upload CSV file
# 6. Watch it run!
```

### For Direct Pipeline (Fast):
```bash
# 1. Just double-click this file:
RUN_PIPELINE_SIMPLE.bat

# 2. Done!
```

---

## 📝 Summary

| Aspect | Streamlit | Direct Pipeline |
|--------|-----------|-----------------|
| **Speed** | Slower (2 min) | Fast (30 sec) |
| **Interface** | Browser GUI | Console text |
| **Charts** | Yes ✅ | No ❌ |
| **CSV Upload** | Easy ✅ | Manual ⚠️ |
| **Debugging** | Harder ❌ | Easier ✅ |
| **Feature Selection** | Works ✅ | Works ✅ |
| **Best For** | Presentation | Testing |

**My recommendation for testing feature selection:**
1. Use **Direct Pipeline** (`RUN_PIPELINE_SIMPLE.bat`) to see if it works
2. Then use **Streamlit** when you want to see the charts

---

**Both will run feature selection if it's enabled in CONFIG!** ✅
