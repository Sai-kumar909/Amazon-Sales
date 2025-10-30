"""
Test Script to Validate Analysis Setup

This script checks if all components are properly set up and can run.
"""

import os
import sys

def test_files_exist():
    """Test if all required files exist"""
    required_files = [
        "DA+Workshop+Dataset.xlsx",
        "sales_analysis.py",
        "run_analysis.py",
        "Sales_Analysis_Notebook.ipynb",
        "requirements.txt",
        "README.md"
    ]
    
    print("Checking required files...")
    missing_files = []
    
    for file in required_files:
        if os.path.exists(file):
            print(f"[OK] {file}")
        else:
            print(f"[MISSING] {file}")
            missing_files.append(file)
    
    return len(missing_files) == 0, missing_files

def test_imports():
    """Test if required libraries can be imported"""
    print("\nTesting Python imports...")
    
    required_modules = [
        "pandas",
        "numpy", 
        "matplotlib",
        "seaborn"
    ]
    
    missing_modules = []
    
    for module in required_modules:
        try:
            __import__(module)
            print(f"[OK] {module}")
        except ImportError:
            print(f"[MISSING] {module} - not installed")
            missing_modules.append(module)
    
    return len(missing_modules) == 0, missing_modules

def test_dataset_loading():
    """Test if dataset can be loaded"""
    print("\nTesting dataset loading...")
    
    if not os.path.exists("DA+Workshop+Dataset.xlsx"):
        print("[ERROR] Dataset file not found")
        return False
    
    try:
        import pandas as pd
        df = pd.read_excel("DA+Workshop+Dataset.xlsx")
        print(f"[OK] Dataset loaded successfully!")
        print(f"   Shape: {df.shape}")
        print(f"   Columns: {len(df.columns)}")
        return True
    except Exception as e:
        print(f"[ERROR] Error loading dataset: {e}")
        return False

def main():
    """Run all tests"""
    print("SALES ANALYSIS SETUP TEST")
    print("=" * 50)
    
    # Test file existence
    files_ok, missing_files = test_files_exist()
    
    # Test imports
    imports_ok, missing_modules = test_imports()
    
    # Test dataset loading
    dataset_ok = test_dataset_loading()
    
    # Summary
    print("\n" + "=" * 50)
    print("TEST SUMMARY")
    print("=" * 50)
    
    if files_ok and imports_ok and dataset_ok:
        print("ALL TESTS PASSED!")
        print("Your setup is ready for analysis")
        print("\nNext steps:")
        print("1. Run: python run_analysis.py (for automated analysis)")
        print("2. Or run: python sales_analysis.py (for direct analysis)")
        print("3. Or open: Sales_Analysis_Notebook.ipynb (for interactive analysis)")
    else:
        print("SOME TESTS FAILED")
        
        if not files_ok:
            print(f"\nMissing files: {missing_files}")
        
        if not imports_ok:
            print(f"\nMissing modules: {missing_modules}")
            print("Install with: pip install -r requirements.txt")
        
        if not dataset_ok:
            print("\nDataset issue: Check if DA+Workshop+Dataset.xlsx exists and is readable")

if __name__ == "__main__":
    main()
