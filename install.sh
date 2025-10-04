#!/bin/bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
echo alias tubestore=\"cd $PWD \; source venv/bin/activate \; python3 main.py\" >> ~/.bashrc
