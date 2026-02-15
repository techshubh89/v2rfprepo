#!/bin/bash
# Run RFP Analysis Agent - Streamlit portal
cd "$(dirname "$0")"

echo "Checking dependencies..."
if ! python3 -c "import streamlit" 2>/dev/null; then
  echo "Installing dependencies..."
  python3 -m pip install -r requirements.txt
fi

echo ""
echo "Starting RFP Analysis Agent..."
echo "Portal URL: http://localhost:8501"
echo "Network URL: http://$(hostname -f 2>/dev/null || echo '127.0.0.1'):8501"
echo ""
echo "Press Ctrl+C to stop."
echo ""

exec python3 -m streamlit run app.py --server.port 8501 --server.address 0.0.0.0
