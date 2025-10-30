#!/usr/bin/env python
"""
Jupyter Notebook Launcher for Sales Analysis

This script launches Jupyter notebook with the sales analysis notebook.
"""

import subprocess
import sys
import os
import webbrowser
import time

def launch_jupyter():
    """Launch Jupyter notebook"""
    print("🚀 Launching Jupyter Notebook for Sales Analysis...")
    
    # Check if we're in the right directory
    if not os.path.exists("Sales_Analysis_Notebook.ipynb"):
        print("[ERROR] Sales_Analysis_Notebook.ipynb not found!")
        print("Please run this script from the project directory.")
        return
    
    try:
        # Method 1: Try jupyter command
        print("Attempting to launch Jupyter...")
        result = subprocess.run(["jupyter", "notebook", "Sales_Analysis_Notebook.ipynb"], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print("✅ Jupyter launched successfully!")
            return
    except (subprocess.TimeoutExpired, FileNotFoundError):
        pass
    
    try:
        # Method 2: Try python -m notebook
        print("Trying alternative launch method...")
        subprocess.Popen([sys.executable, "-m", "notebook", "Sales_Analysis_Notebook.ipynb"])
        print("✅ Jupyter launched via Python module!")
        print("📋 The notebook should open in your default browser.")
        print("📋 If not, check the console output for the local URL.")
        return
    except Exception as e:
        pass
    
    try:
        # Method 3: Try jupyterlab
        print("Trying JupyterLab...")
        subprocess.Popen([sys.executable, "-m", "jupyterlab", "Sales_Analysis_Notebook.ipynb"])
        print("✅ JupyterLab launched!")
        return
    except Exception as e:
        pass
    
    # If all methods fail
    print("❌ Could not launch Jupyter automatically.")
    print("\n📋 Manual alternatives:")
    print("1. Try: python -m notebook")
    print("2. Try: python -m jupyterlab") 
    print("3. Try: jupyter notebook")
    print("4. Or open the .ipynb file directly in VS Code/your IDE")

if __name__ == "__main__":
    launch_jupyter()



