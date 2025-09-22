# Streamlit Dataset Generator

This app allows users to generate synthetic datasets using the Faker Python library via a Streamlit web interface.
App url as below:
https://tush-data-generator.streamlit.app/

## Features
- Input custom column names
- Select data types for each column (e.g., name, email, address, etc.)
- Specify the number of rows to generate
- Generate a dataset with the selected columns and data types
- Export the generated data as a CSV file

## How to Run
1. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the Streamlit app:
   ```bash
   python -m streamlit run app.py
   or
   streamlit run app.py
   ```

## Requirements
- Python 3.7+
- Streamlit
- Faker
- pandas

## Usage
1. Enter the desired column names.
2. For each column, select the data type from the dropdown.
3. Enter the number of rows to generate.
4. Click the button to generate and preview the dataset.
5. Download the generated dataset as a CSV file.

---

Created for learning and prototyping purposes.

