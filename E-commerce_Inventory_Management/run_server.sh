#!/bin/bash
# Start the E-commerce Inventory Management API Server
cd "$(dirname "$0")"
python -m uvicorn inventory_api.main:app --reload
