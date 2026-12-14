# Global Longevity and Air Pollution

## Package Overview
This package provides country-year data related to life expectancy and air pollution. It collects life expectancy data from [Our World in Data](https://ourworldindata.org/grapher/life-expectancy), PM2.5 air pollution, health expenditure per capita, and urban population data from the [World Bank Group](https://data.worldbank.org/indicator), and PM2.5 emissions, PM10 emissions, and nitrogen oxides emissions data from the [Emissions Database for Global Atmospheric Research (EDGAR)](https://edgar.jrc.ec.europa.eu/dataset_ap81). This package provides functionality for the acquisition, cleaning, integration, and final loading of data for these indicators.

## Data Source References
- United Nations, Department of Economic and Social Affairs, Population Division (2024). World Population Prospects 2024, Online Edition. Data obtained from Our World in Data. https://ourworldindata.org/grapher/life-expectancy

- Institute for Health Metrics and Evaluation (IHME), World Health Organization (WHO), and UN Population Division. Data obtained from the World Bank Group. https://data.worldbank.org/indicator

- European Commission, Joint Research Centre (EC-JRC). Emissions Database for Global Atmospheric Research (EDGAR), release EDGAR v8.1 (1970 - 2022) of August 2024. https://edgar.jrc.ec.europa.eu/dataset_ap81

## Installation
Python 3.13 or later is required.

To install the package from TestPyPI, add the following to your `pyproject.toml`:

```toml
[[tool.uv.index]]
name = "testpypi"
url = "https://test.pypi.org/simple/"
explicit = true

[tool.uv.sources]
global-longevity-air = { index = "testpypi" }
```

Then run:

```bash
uv add global-longevity-air
```

No API key is required.

## License
The MIT License applies to the package code.
The data are subject to the terms and conditions of their original sources.