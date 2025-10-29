# UTI Diagnostic Search Tree Project

## Project Overview
This project implements a search tree system for diagnosing urinary tract infections (UTI) based on symptoms using DFS (Depth-First Search) and BFS (Breadth-First Search) algorithms.

## Key Components
- **Search Tree Implementation**: Tree structure representing diagnostic paths
- **DFS Algorithm**: Depth-first traversal for thorough symptom analysis
- **BFS Algorithm**: Breadth-first traversal for systematic diagnosis
- **Symptom Database**: Medical knowledge base for UTI symptoms
- **Diagnostic Engine**: Core logic for processing symptoms and generating diagnoses
- **GUI Visualization**: Tkinter-based animated interface showing algorithm traversal

## Development Guidelines
- Follow medical accuracy standards for symptom-diagnosis relationships
- Implement proper error handling for medical data
- Use clear variable names for medical terminology
- Include comprehensive testing for diagnostic accuracy
- Document all medical logic and decision paths
- Ensure GUI animations clearly show algorithm differences
- IMPORTANT: System only detects diseases, does NOT provide treatments or prescribe medicines

## File Structure
- `src/`: Main source code
- `models/`: Data models for symptoms and diagnoses
- `algorithms/`: DFS and BFS implementations
- `data/`: Medical knowledge base
- `tests/`: Unit and integration tests
- `main.py`: Console version
- `gui_visualization.py`: Graphical interface with animation

## Usage
- Console version: `python main.py`
- GUI version: `python gui_visualization.py` (recommended)
- The GUI shows real-time algorithm traversal with color-coded nodes