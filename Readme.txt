# OED Etymology Visualiser

Tools to parse and visualise etymological data from the Oxford English Dictionary (OED) using C++ and Python.

This project was developed for my final year project in Computer Engineering. It takes dense dictionary etymology entries, extracts language relationships, and generates visualisations such as language-family trees and geographic origin maps.

## Features

🔍 C++ Etymology Parser
  - Parses complex OED-style etymology strings.
  - Handles nested brackets and multiple language sources.
  - Extracts languages, relationships, and metadata into a structured format.

📊 Python Visualisation Tools
  - Uses `graphviz` to build language-family trees.
  - Uses `folium` to plot languages and their origins on an interactive map.
  - Generates example outputs from sample data.

 🧠 Data Processing Techniques
  - Regex-based pattern matching.
  - Tokenisation and stack-based parsing.
  - Tree/graph data structures for language relationships.
  - Metadata extraction from unstructured text.

## Repository structure

```text
cpp/           # C++ parsing code
python/        # Python visualisation scripts
data_samples/  # Small example input and output files
docs/          # Notes, write-up excerpts, and reference material

