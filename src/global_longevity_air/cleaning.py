import pandas as pd
from pandas import json_normalize

def clean_owid_data(data):
    """
    Clean life expectancy data from Our World in Data
    
    Parameters:
    data: A Pandas DataFrame containing original life expectancy data

    The Return Value:
    A Pandas DataFrame containing cleaned life expectancy data

    Example:
    clean_owid_data(life_expectancy)
    """
    df_nonmiss = data.dropna()
    df_unique = df_nonmiss.drop_duplicates(subset = ['code', 'year'], keep = 'first')
    df_clean = df_unique.rename(columns = {'entity': 'country', 'life_expectancy_0': 'life_expectancy'})

    return df_clean


def clean_world_bank_data(data, indicator_name):
    """
    Clean data collected from the World Bank Group API

    Parameters:
    data: A list containing records for the indicator
    indicator_name: The column name set for the indicator

    The Return Value:
    A Pandas DataFrame containing cleaned data for the indicator

    Example:
    clean_world_bank_data(pm25_data, 'pm2.5_air_pollution')
    """
    df = json_normalize(data)
    
    df_select = df[['country.value', 'countryiso3code', 'date', 'value']]
    
    df_rename = df_select.rename(columns = {'country.value': 'country', 'countryiso3code': 'code',
                                             'date': 'year', 'value': indicator_name})
    
    df_convert = df_rename.astype({'year': int})
    
    df_convert['year'].dtype

    df_nonmiss = df_convert.dropna()

    df_exist = df_nonmiss[df_nonmiss['code'] != '']

    df_clean = df_exist.drop_duplicates(subset = ['code', 'year'], keep = 'first')

    return df_clean


def clean_edgar_data(data, indicator_name):
    """
    Clean global air pollutant emissions data from EDGAR

    Parameters:
    data: A Pandas DataFrame containing original emissions data for a pollutant
    indicator_name: The column name set for the pollutant

    The Return Value:
    A Pandas DataFrame containing cleaned emissions data for the pollutant

    Example:
    clean_edgar_data(pm25, 'pm2.5_emissions')
    """
    df_select = data.iloc[:, 2:]

    df_trans = df_select.melt(id_vars = ['Country_code_A3', 'Name', 'ipcc_code_2006_for_standard_report',
                                     'ipcc_code_2006_for_standard_report_name', 'Substance', 'fossil_bio'],
                              value_vars = df_select.columns[6:])
    
    df_rename = df_trans.rename(columns = {'Country_code_A3': 'code', 'Name': 'country',
                                           'variable': 'year', 'value': indicator_name})

    df_rename['year'] = df_rename['year'].str.replace('Y_', '')

    df_convert = df_rename.astype({'year': int})

    df_nonmiss = df_convert.dropna()

    df_clean = df_nonmiss.groupby(['country', 'code', 'year'])[indicator_name].sum().reset_index()

    return df_clean