#!/bin/bash
# kullanım: ./calistir.sh hero.py çıktı.svg
cd "$(dirname "$0")" && exec uv run -q --no-project --with fonttools --with uharfbuzz --with pillow --with cairosvg --with playwright python "$@"
