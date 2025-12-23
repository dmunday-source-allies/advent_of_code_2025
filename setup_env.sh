#!/bin/bash
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

rm -rf $SCRIPT_DIR/.venv
uv venv -p 3.13
source $SCRIPT_DIR/.venv/bin/activate
uv pip install -r $SCRIPT_DIR/requirements.txt
