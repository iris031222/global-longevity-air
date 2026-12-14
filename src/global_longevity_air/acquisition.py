import pandas as pd
import requests

def get_owid_data():
    """
    Get life expectancy data from Our World in Data
    
    The Return Value:
    A Pandas DataFrame containing life expectancy data
    
    Example:
    get_owid_data()
    """
    life_expectancy = pd.read_csv('https://ourworldindata.org/grapher/life-expectancy.csv?v=1&csvType=full&useColumnShortNames=true')
    
    return life_expectancy


def get_world_bank_data(indicator, per_page = 1000):
    """
    Use the World Bank Group API to get data for an indicator

    Parameters:
    indicator: The World Bank Group indicator code
    per_page: The maximum number of records returned per request

    The Return Value:
    A list containing records collected from all pages for the indicator

    Example:
    get_world_bank_data('EN.ATM.PM25.MC.M3')
    """
    url = f'https://api.worldbank.org/v2/country/all/indicator/{indicator}?format=json'
    params = {'per_page': per_page, 'page': 1}

    all_data = []
    while True:
        response = requests.get(url, params = params)
        response.raise_for_status()
        data = response.json()

        all_data.extend(data[1])
        print(f"Fetched page {params['page']}")
        
        if params['page'] >= data[0]['pages']:
            break
        params['page'] += 1
        
    return all_data


def get_edgar_data(file_path):
    """
    Get global air pollutant emissions data from an EDGAR Excel file

    Parameters:
    file_path: The path to the EDGAR Excel file

    The Return Value:
    A Pandas DataFrame containing global air pollutant emissions data

    Example:
    get_edgar_data('data/EDGAR_raw/EDGAR_PM2.5_1970_2022.xlsx')
    """
    data = pd.read_excel(file_path, header = 9, engine = 'openpyxl')

    return data