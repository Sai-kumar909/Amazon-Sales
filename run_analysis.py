"""
Quick Setup and Run Script for Sales Analysis

This script will:
1. Install required dependencies
2. Run the comprehensive sales analysis
3. Display results and save visualizations
"""

import subprocess
import sys
import os

def install_requirements():
    """Install required packages"""
    print("[INSTALL] Installing required packages...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("[OK] Dependencies installed successfully!")
    except subprocess.CalledProcessError as e:
        print(f"[ERROR] Error installing dependencies: {e}")
        return False
    return True

def run_analysis():
    """Run the sales analysis"""
    print("\n[START] Starting Sales Analysis...")
    try:
        # Import and run the analysis
        from sales_analysis import main
        main()
    except ImportError as e:
        print(f"[ERROR] Error importing analysis module: {e}")
        return False
    except Exception as e:
        print(f"[ERROR] Error running analysis: {e}")
        return False
    return True

def main():
    """Main function"""
    print("="*60)
    print("SALES ANALYSIS - QUICK START")
    print("="*60)
    
    # Check if dataset exists
    if not os.path.exists("DA+Workshop+Dataset.xlsx"):
        print("[ERROR] Dataset file 'DA+Workshop+Dataset.xlsx' not found!")
        print("Please ensure the Excel file is in the same directory.")
        return
    
    print("[OK] Dataset file found!")
    
    # Install dependencies
    if not install_requirements():
        print("[ERROR] Failed to install dependencies. Please install manually using:")
        print("pip install -r requirements.txt")
        return
    
    # Run analysis
    if run_analysis():
        print("\n" + "="*60)
        print("[SUCCESS] ANALYSIS COMPLETED SUCCESSFULLY!")
        print("="*60)
        print("[INFO] Check the generated PNG files for visualizations")
        print("[INFO] Review the console output for detailed insights")
    else:
        print("\n[ERROR] Analysis failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
