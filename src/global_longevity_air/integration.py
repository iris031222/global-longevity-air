import pandas as pd

def merge_world_bank_data(pm25_clean, health_expend_clean, urban_popu_clean):
    """
    Merge three cleaned datasets from the World Bank Group

    Parameters:
    pm25_clean: A Pandas DataFrame containing cleaned data for PM2.5 air pollution
    health_expend_clean: A Pandas DataFrame containing cleaned data for health expenditure per capita
    urban_popu_clean: A Pandas DataFrame containing cleaned data for urban population

    The Return Value:
    A Pandas DataFrame containing three World Bank Group indicators merged by country code and year
    """
    world_bank_merge1 = pd.merge(pm25_clean, health_expend_clean[['code', 'year', 'health_expend_per_capita']],
                                 how = 'inner', on = ['code', 'year'])
    world_bank_merge = pd.merge(world_bank_merge1, urban_popu_clean[['code', 'year', 'urban_population']],
                                how = 'inner', on = ['code', 'year'])
    return world_bank_merge


def merge_edgar_data(pm25_clean1, pm10_clean, NOx_clean):
    """
    Merge three cleaned datasets from EDGAR

    Parameters:
    pm25_clean1: A Pandas DataFrame containing cleaned PM2.5 emissions data
    pm10_clean: A Pandas DataFrame containing cleaned PM10 emissions data
    NOx_clean: A Pandas DataFrame containing cleaned NOx emissions data

    The Return Value:
    A Pandas DataFrame containing three EDGAR indicators merged by country code and year
    """
    edgar_merge1 = pd.merge(pm25_clean1, pm10_clean[['code', 'year', 'pm10_emissions']],
                            how = 'inner', on = ['code', 'year'])
    edgar_merge = pd.merge(edgar_merge1, NOx_clean[['code', 'year', 'NOx_emissions']],
                           how = 'inner', on = ['code', 'year'])
    return edgar_merge


def merge_all_data(life_expectancy_clean, world_bank_merge, edgar_merge):
    """
    Merge data from Our World in Data, World Bank Group, and EDGAR

    Parameters:
    life_expectancy_clean: A Pandas DataFrame containing cleaned life expectancy data
    world_bank_merge: A Pandas DataFrame containing three merged World Bank Group indicators
    edgar_merge: A Pandas DataFrame containing three merged EDGAR indicators

    The Return Value:
    A Pandas DataFrame containing all these indicators merged by country code and year
    """
    data_merge2 = pd.merge(life_expectancy_clean, world_bank_merge[['code', 'year', 'pm2.5_air_pollution',
                                                                    'health_expend_per_capita', 'urban_population']],
                           how = 'inner', on = ['code', 'year'])
    data_merge_final = pd.merge(data_merge2, edgar_merge[['code', 'year', 'pm2.5_emissions',
                                                          'pm10_emissions', 'NOx_emissions']],
                                how = 'inner', on = ['code', 'year'])
    return data_merge_final