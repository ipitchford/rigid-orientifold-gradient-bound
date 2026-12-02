#!/bin/sh
set -eu
cd "$(dirname "$0")"
EP_TEX_OUTPUT=${1:-build}
EP_PDFLATEX=${EP_PDFLATEX:-pdflatex}
mkdir -p "$EP_TEX_OUTPUT"
"$EP_PDFLATEX" -interaction=nonstopmode -halt-on-error -output-directory="$EP_TEX_OUTPUT" orientifold.tex
"$EP_PDFLATEX" -interaction=nonstopmode -halt-on-error -output-directory="$EP_TEX_OUTPUT" orientifold.tex
