# Data Cleaning & Reporting Automation

## Project Overview
This project automates basic data cleaning and reporting tasks using Python. It helps improve data quality by removing duplicate records, handling missing values, and generating summary reports and visualizations.

## Features
- Load data from CSV file
- Remove duplicate records
- Handle missing values using mean imputation
- Generate summary statistics report
- Save cleaned dataset automatically
- Create simple salary visualization

## Technologies Used
- Python
- Pandas
- Matplotlib

## Project Structure

DataCleaningAutomation/
│
├── data.csv
├── cleaning.py
├── cleaned_data.csv
├── report.txt
└── README.md

## Dataset Example

| Name | Age | Salary |
|------|-----|--------|
| John | 25 | 50000 |
| Alice | 28 | 60000 |
| John | 25 | 50000 |
| Bob | | 45000 |
| Charlie | 30 | |

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/DataCleaningAutomation.git
```

2. Navigate to project folder:

```bash
cd DataCleaningAutomation
```

3. Install required libraries:

```bash
pip install pandas matplotlib
```

## Run the Project

```bash
python cleaning.py
```

## Output

The program generates:

- `cleaned_data.csv` → Cleaned dataset
- `report.txt` → Summary statistics report
- Salary visualization chart

## Learning Outcomes

- Data preprocessing
- Missing value handling
- Duplicate removal
- Report automation
- Basic data visualization

## Future Enhancements

- Excel file support
- Interactive dashboard using Power BI
- Automated email reporting
- Advanced data quality checks

## Author

Akshita Kamlae

B.Tech Artificial Intelligence & Machine Learning
Vignan Institute of Technology and Science