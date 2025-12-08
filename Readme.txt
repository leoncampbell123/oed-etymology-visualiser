<p align="center"> <em>Parse. Visualise. Explore the history of words.</em> </p>*A C++ + Python toolkit for parsing, structuring, and visualising etymological data from the Oxford English Dictionary.*

This project was developed as part of my final year Computer Engineering degree at Trinity College Dublin. It transforms dense, highly technical OED etymology entries into structured data and intuitive visualisations that reveal how words evolve through languages, regions, and time.  
:contentReference[oaicite:0]{index=0}

---

## ✨ Features

### 🔍 C++ Etymology Parser  
- Parses OED-style etymology entries containing:
  - nested brackets  
  - multiple language sources  
  - cognates  
  - parent/child language structures  
- Implements:
  - stack-based nested-bracket parsing  
  - tokenisation and substring language detection  
  - colour-coded terminal output for readability  
- Built for performance and reliable handling of deeply nested entries.  
:contentReference[oaicite:1]{index=1}

---

### 📊 Python Visualisation Suite

#### 🌲 Graphviz Language Trees
- Generates hierarchical trees showing:
  - parent–child language links  
  - cognate clusters  
  - period-of-use metadata  
  - ancestral relationships (including PIE where detected)  
- Outputs both PNG diagrams and colourised terminal trees.  
:contentReference[oaicite:2]{index=2}

#### 🗺️ Folium Geographical Maps
- Plots languages using coordinates sourced from Glottolog.  
- Distinguishes parent (blue) and descendant (red) languages.  
- Interactive map enables exploration of geographical spread.  
:contentReference[oaicite:3]{index=3}

---

### 🧠 Data Processing Techniques  
The system integrates computational linguistics and structured-parsing techniques:

- Regex language identification  
- Recursive stack-based parsing  
- Tree/graph node construction  
- Period range lookup for languages  
- Metadata extraction (“words after language”, cognate lists, etc.)  
- Handling OED-style punctuation and nested structures  
:contentReference[oaicite:4]{index=4}

---

## 📁 Repository Structure

```text
cpp/            # C++ parsing code
python/         # Python visualisation scripts (Graphviz + Folium)
data_samples/   # Example input + output PNGs
docs/           # Dissertation excerpts, notes, references




