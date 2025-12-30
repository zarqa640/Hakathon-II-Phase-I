#!/bin/bash
# Launcher script for Todo CLI

cd "$(dirname "$0")/src"
source ../.venv/bin/activate
python main.py
