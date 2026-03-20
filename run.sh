#!/usr/bin/env bash
# ===========================================================================
# run.sh — One-command setup and launch for the GTM Strategy Builder
#
# What it does:
#   1. Creates a Python virtual environment (if one doesn't exist)
#   2. Installs all dependencies from requirements.txt
#   3. Launches the Streamlit app in the default browser
#
# Usage:
#   chmod +x run.sh && ./run.sh
# ===========================================================================

set -euo pipefail

# Resolve the directory this script lives in (handles symlinks correctly)
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

echo "============================================"
echo "  GTM Strategy Builder"
echo "  Setup & Launch"
echo "============================================"
echo ""

# --- Step 1: Virtual environment ---
if [ ! -d "venv" ]; then
    echo "[1/2] Creating virtual environment..."
    python3 -m venv venv
else
    echo "[1/2] Virtual environment already exists."
fi

# Activate the virtual environment
source venv/bin/activate

# --- Step 2: Install dependencies ---
echo "[2/2] Installing dependencies..."
pip install -q -r requirements.txt

echo ""
echo "============================================"
echo "  Launching Streamlit app..."
echo "  Press Ctrl+C to stop the server."
echo "============================================"
echo ""

# Launch Streamlit — opens the browser automatically
streamlit run app.py --server.headless=true
