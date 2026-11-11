# Browser Extensions — How Much Access Do They Ask For?

## Project Information
- Course: FC315 – Ethics and Professionalism in Cyber Security
- Project Number: 18
- Project Type: Browser Extension Permission Analysis

## Project Description
This project examines the permissions requested by browser extensions and evaluates whether the requested access is related to their stated functionality.

The analysis is based on publicly available information collected from browser extension stores and other public sources.

The project does not install, modify, or actively test browser extensions.

## Objectives
- Analyze permissions recorded for 45 browser extensions.
- Identify extensions requesting broad website access.
- Evaluate permission justification based on the dataset classifications.
- Compare permission patterns across extension categories.
- Analyze selected permission types.
- Generate statistics and visualizations using Python.
- Analyze publicly recorded browser extension ownership changes.

## Technologies Used
- Python
- Pandas
- Matplotlib
- OpenPyXL
- CSV and Excel
- GitHub

## Project Structure

FC315_Browser_Extensions/
- main.py
- extensions_data.xlsx
- requirements.txt
- README.md
- charts/
- output/

## How to Run the Project

1. Install Python 3.
2. Open the project folder in VS Code.
3. Install the required libraries:

   python3 -m pip install -r requirements.txt

4. Run the analysis:

   python3 main.py

5. Review the generated charts and CSV files.

## Dataset
The dataset contains 45 browser extensions across 13 categories.

The data includes extension names, publishers, categories, recorded permissions, broad access classifications, permission justification assessments, and Firefox availability information.

## Analysis Results
- Total extensions: 45
- Total categories: 13
- Broad access: 33 extensions (73.33%)
- Justified: 32 extensions (71.11%)
- Questionable: 11 extensions (24.44%)
- Unjustified: 2 extensions (4.44%)
- Average recorded permissions per extension: 2.11
- Firefox availability recorded as Yes: 23 extensions (51.11%)
- No recorded ownership change: 27 extensions (60%).
- Unknown ownership history: 18 extensions (40%).

## Generated Visualizations
1. Broad Access by Category
2. Permission Justification Distribution
3. Average Permissions by Category
4. Permission Types Distribution
5. Firefox Availability
6. Recorded Ownership Change Status

## Output Files
The program generates CSV files containing the original dataset and analysis summaries.

All generated charts are saved in the charts folder, and CSV files are saved in the output folder.

## Ethical Considerations
Broad permissions do not necessarily indicate malicious behavior. Some extensions require extensive access to perform their functions.

The analysis focuses on permission transparency, proportionality, user privacy, and responsible access to browsing data.

The findings reflect the recorded dataset and do not establish that an extension is malicious or has accessed user information.

## Limitations
- The analysis is limited to 45 selected extensions.
- The results depend on publicly available information.
- Extensions were not installed or dynamically tested.
- Permission justification is based on documented classification assessments.
- Firefox availability is based on recorded dataset information rather than live verification.
- No ownership change was confirmed in the dataset.
- Unknown ownership history does not indicate that an ownership change occurred.
- A "no" classification indicates no recorded change, not proof that ownership has never changed.
