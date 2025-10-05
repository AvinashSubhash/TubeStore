#!/bin/bash
set -e  # stop on first error

# Colors for better UX
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RESET="\033[0m"

echo -e "${GREEN}→ Setting up TubeStore environment...${RESET}"

# Check for python3
if ! command -v python3 &>/dev/null; then
  echo -e "${YELLOW}⚠️  Python3 not found. Please install Python 3.8+ first.${RESET}"
  exit 1
fi

# Create venv if not exists
if [ ! -d "venv" ]; then
  python3 -m venv venv
  echo -e "${GREEN}✓ Virtual environment created.${RESET}"
fi

#!/bin/bash
set -e  # stop on first error

# Colors for better UX
GREEN="\033[0;32m"
YELLOW="\033[1;33m"
RESET="\033[0m"

echo -e "${GREEN}→ Setting up TubeStore environment...${RESET}"

# Check for python3
if ! command -v python3 &>/dev/null; then
  echo -e "${YELLOW}⚠️  Python3 not found. Please install Python 3.8+ first.${RESET}"
  exit 1
fi

# Create venv if not exists
if [ ! -d "venv" ]; then
  python3 -m venv venv
  echo -e "${GREEN}✓ Virtual environment created.${RESET}"
fi

# Activate venv
source venv/bin/activate

# Install dependencies
pip install --upgrade pip
pip install -r requirements.txt
echo -e "${GREEN}✓ Dependencies installed.${RESET}"

# Add alias to shell profile
ALIAS_CMD="alias tubestore=\"cd $PWD && source venv/bin/activate && python3 main.py\""
PROFILE="$HOME/.bashrc"

# Detect zsh users
if [[ "$SHELL" == *"zsh"* ]]; then
  PROFILE="$HOME/.zshrc"
fi

if ! grep -Fxq "$ALIAS_CMD" "$PROFILE"; then
  echo "$ALIAS_CMD" >> "$PROFILE"
  echo -e "${GREEN}✓ Alias 'tubestore' added to $PROFILE.${RESET}"
else
  echo -e "${YELLOW}↺ Alias 'tubestore' already exists in $PROFILE.${RESET}"
fi

echo -e "${GREEN}🎉 Installation complete! Launching TubeStore...${RESET}"

# Directly run the same command as the alias (expanded properly)
cd "$PWD"
source venv/bin/activate
python3 main.py
