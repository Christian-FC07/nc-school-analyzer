# North Carolina School Performance Analyzer (2023-2024)

## Project Overview
This project automates the analysis and consolidation of educational datasets from the State of North Carolina. The tool processes massive Excel datasets to generate unified reports regarding the academic performance and geographic distribution of public schools.

### Key Skills Demonstrated:
* **Data Engineering:** Processing and cleaning large volumes of raw data using Python.
* **Problem Solving:** Resolving data type conflicts and column misalignment in complex Excel files.
* **Technical Auditing:** Ensuring data integrity by merging datasets via unique agency codes and location identifiers.

## Technologies Used
* **Python 3.12+**
* **Pandas:** For high-performance data manipulation and DataFrame merging.
* **Openpyxl:** Engine used for reading and writing .xlsx files.

## Data Sources
The data is sourced from the North Carolina Department of Public Instruction (NCDPI):
* `rcd_acc_spg1.xlsx`: School Performance Grades.
* `rcd_location.xlsx`: Geographic and institutional identification data.
* `rcd_acc_lowperf.xlsx`: Identification of schools requiring additional support.

## How to Run
1. Clone the repository.
2. Install dependencies: `pip install -r requirements.txt`.
3. Run the main script: `python src/main.py`.

---
**Developer's Note:** *This project was developed as a personal initiative to solve real-world data challenges and support strategic decision-making regarding employment and geographical locations within North Carolina. It showcases my ability to implement automation logic, perform technical debugging, and refactor code to optimize data auditing and reporting processes.*