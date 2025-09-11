#!/bin/bash

./getkilling.sh

echo "Starting pagee"
bash -c ". venv/bin/activate && streamlit run app.py" 2>&1 &
echo "yo $!"
