#!/bin/bash
# Compile LaTeX paper using pdflatex

cd "$(dirname "$0")"

echo "Compiling KDS2Code paper..."
echo ""

# First pass
echo "Pass 1: Generating document..."
pdflatex -interaction=nonstopmode main.tex

# BibTeX
echo ""
echo "Processing bibliography..."
bibtex main

# Second pass
echo ""
echo "Pass 2: Adding citations..."
pdflatex -interaction=nonstopmode main.tex

# Third pass
echo ""
echo "Pass 3: Finalizing references..."
pdflatex -interaction=nonstopmode main.tex

echo ""
echo "✅ Compilation complete! Output: main.pdf"

# Clean up auxiliary files (optional)
# rm -f main.aux main.bbl main.blg main.log main.out
