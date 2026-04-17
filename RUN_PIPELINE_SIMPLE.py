"""
SIMPLE TEST - Run Pipeline with Feature Selection
This is the easiest way to test if feature selection works.
"""

import sys
from pathlib import Path

# Check if data file exists
csv_path = "outputs/_streamlit_uploaded_input.csv"
if not Path(csv_path).exists():
    print("="*70)
    print("ERROR: Data file not found!")
    print("="*70)
    print(f"Looking for: {csv_path}")
    print()
    print("Please make sure you have:")
    print("  1. Created 'outputs' folder")
    print("  2. Placed your CSV file in: outputs/_streamlit_uploaded_input.csv")
    print()
    print("Or update csv_path in this script to point to your data file.")
    print("="*70)
    sys.exit(1)

print("="*70)
print("RUNNING PIPELINE WITH FEATURE SELECTION")
print("="*70)
print(f"Data file: {csv_path}")
print()

# Import and run
from src.pipeline import run_pipeline, CONFIG

# Show feature selection status
print("Feature Selection Configuration:")
print(f"  Enabled: {CONFIG.get('auto_feature_selection', False)}")
print(f"  Method: {CONFIG.get('feature_selection_method', 'N/A')}")
print(f"  VIF Threshold: {CONFIG.get('vif_threshold', 'N/A')}")
print()

if not CONFIG.get('auto_feature_selection', False):
    print("⚠ WARNING: Feature selection is DISABLED in CONFIG")
    print("  To enable: Edit src/pipeline.py line 138")
    print("  Change 'auto_feature_selection': False to True")
    print()

print("Starting pipeline...")
print("="*70)
print()

try:
    result = run_pipeline(
        csv_path=csv_path,
        output_folder="outputs/with_feature_selection"
    )
    
    print()
    print("="*70)
    print("PIPELINE COMPLETED SUCCESSFULLY!")
    print("="*70)
    print()
    print("Results:")
    print(result.summary)
    print()
    print(f"Output folder: outputs/with_feature_selection")
    print()
    
except Exception as e:
    print()
    print("="*70)
    print("ERROR OCCURRED!")
    print("="*70)
    print(f"Error: {e}")
    print()
    import traceback
    traceback.print_exc()
