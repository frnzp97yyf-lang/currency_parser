#!/bin/bash
# ============================================
# Run script for Currency ETL pipeline
# This script activates the virtual environment,
# navigates to the project directory, and runs main.py
# ============================================

# Activate Python virtual environment (adjust path if needed)
source venv/bin/activate

# Navigate to project directory
cd /Users/lord/Desktop/src/currency_parser

# Run ETL pipeline with config.ini
python3 main.py config.ini
