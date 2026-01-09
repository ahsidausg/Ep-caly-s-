#!/bin/bash
echo "🚀 Starting Epícàlyús..."
echo "Installing dependencies..."
pkg install python python-pip -y
pip install telethon
python epic.py
