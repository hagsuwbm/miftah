#!/data/data/com.termux/files/usr/bin/bash
set -e

cd "$HOME/hashim-security"

if [ ! -f "main.py" ]; then
    echo "Error: main.py not found in $HOME/hashim-security"
    exit 1
fi

python -m py_compile main.py
exec python main.py
