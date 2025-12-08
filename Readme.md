# OED Etymology Visualiser
### A modern, visual, and interactive approach to understanding historical word origins.

<p align="center">
  <em>Parse. Visualise. Explore the history of words.</em>
</p>

---

## ✨ Overview

The **OED Etymology Visualiser** transforms dense Oxford English Dictionary etymology entries into clear, interactive representations.  
Combining **C++ high-performance parsing** with **Python expressive visualisation**, this project makes the evolution of language intuitive, explorable, and visually engaging.

---

## 🌟 Features At a Glance

### 🔍 C++ Etymology Parser

Handles complex OED entries with:

- nested brackets  
- multiple language sources  
- cognates & variant forms  
- stack-based parsing for accurate hierarchy reconstruction  
- colour-coded terminal output for instant readability  

---

### 📊 Python Visualisation Suite

#### 🌲 Graphviz Language Trees
- Elegant linguistic family trees  
- Parent → child → grandparent tracing  
- Period-of-use metadata  
- Colour-coded for clarity  
- Exported as high-resolution PNGs  

#### 🗺️ Folium Interactive Maps
- Geographic origins & spread of languages  
- Pulls coordinates from Glottolog  
- Clickable markers for exploration  
- Colour-coded lineage display  

---

## 🧠 Under the Hood

- Regex-driven language detection  
- Recursive parsing with stack logic  
- Custom `LanguageNode` graph structure  
- Metadata enrichment:
  - temporal ranges  
  - geographical coordinates  
  - cognates  
  - contextual OED fragments  

---

## 📁 Repository Structure
cpp/ # C++ parsing logic
python/ # Python visualisation tools
data_samples/ # Raw inputs + generated PNG outputs
docs/ # Notes, dissertation excerpts, references



### Included Visual Samples

- **rawdata.png** — example OED entry  
- **cpp_output.png** — parsed colourised output  
- **folium_output.png** — geographic visualisation  
- **tree_output.png** — Graphviz etymology tree  

---

## 🚀 How It Works

1. User pastes an OED etymology entry  
2. C++ parser extracts structure & relationships  
3. Python enriches data (periods, coordinates, cognates)  
4. Visual outputs are generated automatically:
   - Interactive map  
   - Tree diagram  
   - Terminal tree display  

---

## 🧪 Performance Summary

| Metric | Result |
|--------|--------|
| Language Detection | ⭐ 100% precision, 87.5% recall |
| Period Extraction | ⚠️ ~27% (limited by OED metadata) |
| Words-After-Language | ⭐ 78.5% F1 |

**Strengths:** excellent language parsing, strong visuals  
**Weaknesses:** temporal data inconsistencies in sources  

---

## 🎓 Academic Context

This project accompanies the dissertation:  
**“Portrayal of Etymologies from the Oxford English Dictionary (OED)” — Trinity College Dublin, 2024**

Its goal is to increase public accessibility to complex linguistic data through interactive visual tools.

---

## 🛠️ Installation

### C++ Parser
```bash
cd cpp/
g++ parser.cpp -o parse
./parse

### Python Visualiser
cd python/
pip install -r requirements.txt
python visualise.py

