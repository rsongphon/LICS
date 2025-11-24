#!/bin/bash
echo "Installing LICS Edge Agent..."

# Install dependencies
pip install -r requirements.txt

# Create config if not exists
if [ ! -f config.ini ]; then
    cp config.ini.example config.ini
    echo "Created config.ini from example. Please edit it with your backend URL."
fi

echo "Setup complete. Run 'python agent.py' to start."
