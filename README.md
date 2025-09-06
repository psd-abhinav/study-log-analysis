# 📊 Study Log Analysis with Python

This project analyzes a personal **study log** (Excel) using Python to track study time, compute statistics, and apply probability concepts.

## Project structure
```
study-log-analysis/
├── study log.xlsx      # Excel file containing daily study records
├── my_project.py       # Python script for analysis
└── README.md           # Project documentation
```

## Data
- File: `study log.xlsx`
- Columns used:
  - `Date` — date of the study session
  - `Total Time Spent` — hours studied on that day

## Requirements
- Python 3.8+  
- Install required packages:
```bash
pip install pandas numpy matplotlib seaborn scipy openpyxl
```

## Setup & Running
1. Put `study log.xlsx` and `my_project.py` in the same folder as this `README.md`, **or** update the Excel path in `my_project.py` to the correct location:
```python
df = pd.read_excel("study log.xlsx", usecols=["Date", "Total Time Spent"])
```
2. Run:
```bash
python my_project.py
```
3. Expected outputs:
- Printed sample statistics, confidence interval, and (if present) MLE-based probabilities.
- A histogram plot of study hours.

## Privacy note
- Your Excel file contains personal data. If you plan to upload to GitHub:
  - Consider making the repository **Private**.
  - Remove or anonymize any sensitive information before committing.
  - Use a `.gitignore` to exclude files you don't want tracked.

## Helpful `.gitignore` (example)
```
__pycache__/
*.pyc
.vscode/
.env
.ipynb_checkpoints/
```

## Tips
- If GitHub rejects large files (>100 MB), use Git Large File Storage (Git LFS) or avoid committing large binaries.
- Prefer relative file paths in scripts so they work both locally and when cloned.

## Author
**Abhinav Prasad**
Personal project to track study performance and practice Python data analysis.
