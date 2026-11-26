# AEC & Parametric Design AI Automation Toolkit 🏗️✨

An open-source educational repository demonstrating how architects, BIM managers, and designers can automate repetitive CAD/Revit tasks and generate parametric SVG graphics using Python and AI-assisted workflows.

## 🎯 Purpose
Most professionals in the Architecture, Engineering, and Construction (AEC) industry still rely on manual, repetitive drafting tasks. This project provides practical, reproducible scripts and prompt patterns to bridge the gap between architectural software and computational automation.

## 📂 Repository Structure

- **`/revit-dynamo`**: Python scripts designed for Revit (via Dynamo or pyRevit) to automate BIM management tasks.
- **`/cad-automation`**: Standalone Python scripts to procedurally generate 2D CAD drawings (`.dxf` format).
- **`/parametric-svg`**: Procedural vector graphics generators for architectural diagrams, facades, and laser-cutting patterns.

## 🚀 Quick Start

### Prerequisites
- Python 3.9+
- Optional for CAD scripts: `pip install ezdxf`

### Running the Parametric SVG Generator
```bash
python parametric-svg/facade_pattern_generator.py