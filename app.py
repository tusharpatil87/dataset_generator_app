import streamlit as st
import pandas as pd
from faker import Faker

# Supported Faker data types
FAKER_TYPES = {
    'Name': 'name',
    'Address': 'address',
    'Email': 'email',
    'Phone Number': 'phone_number',
    'Job': 'job',
    'Company': 'company',
    'Text': 'text',
    'Date': 'date',
    'City': 'city',
    'Country': 'country',
    'URL': 'url',
    'User Name': 'user_name',
    'Integer': 'random_int',
    'Float': 'pyfloat',
}

st.title('Synthetic Dataset Generator')
fake = Faker()

st.header('Step 1: Define Columns')
col_names = st.text_area('Enter column names (comma separated):', 'Name,Email,Address')
col_list = [c.strip() for c in col_names.split(',') if c.strip()]

if col_list:
    st.header('Step 2: Select Data Types')
    col_types = {}
    col_uniques = {}
    for col in col_list:
        dtype = st.selectbox(f"Select data type for '{col}':", list(FAKER_TYPES.keys()), key=col)
        unique = st.checkbox(f"Unique values for '{col}'?", key=f"unique_{col}")
        col_types[col] = dtype
        col_uniques[col] = unique

    st.header('Step 3: Number of Rows')
    n_rows = st.number_input('Number of rows:', min_value=1, max_value=100000, value=10)

    if st.button('Generate Dataset'):
        data = {}
        for col in col_list:
            faker_method = FAKER_TYPES[col_types[col]]
            unique = col_uniques[col]
            values = set() if unique else None
            generated = []
            attempts = 0
            max_attempts = n_rows * 10 if unique else n_rows
            while len(generated) < n_rows and attempts < max_attempts:
                if faker_method == 'random_int':
                    value = fake.random_int(min=0, max=100000)
                elif faker_method == 'pyfloat':
                    value = fake.pyfloat(left_digits=3, right_digits=2, positive=True)
                else:
                    value = getattr(fake, faker_method)()
                if unique:
                    if value in values:
                        attempts += 1
                        continue
                    values.add(value)
                generated.append(value)
                attempts += 1
            if unique and len(generated) < n_rows:
                st.warning(f"Could not generate {n_rows} unique values for column '{col}'. Only {len(generated)} unique values generated.")
            data[col] = generated
        df = pd.DataFrame(data)
        st.dataframe(df)
        csv = df.to_csv(index=False).encode('utf-8')
        st.download_button('Download CSV', csv, 'synthetic_data.csv', 'text/csv')
