# -*- coding: utf-8 -*-
"""
Functions utilised towards scraping, exploring, understanding, and analysing the
OxCGRT dataset.
"""

# Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Defining Functions
def eda(dataset: pd.DataFrame,
        bin_size: int or list = None,
        graphs: bool = False,
        only_graphs: bool = False,
        hist_figsize: tuple = (15, 10),
        corr_heatmap_figsize: tuple = (15, 10),
        pairplot_figsize: tuple = (15, 10),
        get_nan: str = "any") -> dict:

    if only_graphs != True:
        data_unique = {}
        data_category_count = {}
        data_numeric_count = {}
        dataset.info()
        data_head = dataset.head()
        data_tail = dataset.tail()
        data_mode = dataset.mode().iloc[0]
        data_descriptive_stats = dataset.describe()
        data_more_descriptive_stats = dataset.describe(include = "all",
                                                       datetime_is_numeric=True)
        data_correlation_matrix = dataset.corr(numeric_only = True)
        data_distinct_count = dataset.nunique()
        data_count_duplicates = dataset.duplicated().sum()
        data_count_null = dataset.isnull().sum()
        data_total_null = dataset.isnull().sum().sum()
        for each_column in dataset.columns: # Loop through each column and get the unique values
            data_unique[each_column] = dataset[each_column].unique()
        for each_column in dataset.select_dtypes(object).columns:
            # Loop through the categorical columns and count how many values are in each category
            data_category_count[each_column] = dataset[each_column].value_counts()
        for each_column in dataset.select_dtypes(exclude = object).columns:
            # Loop through the numeric columns and count how many values are in each category
            data_numeric_count[each_column] = dataset[each_column].value_counts()

        if get_nan == "all":
            nan_data = dataset[dataset.isna().all(axis = 1)]
            duplicate_data = dataset[dataset.duplicated()]
        elif get_nan == "any":
            nan_data = dataset[dataset.isna().any(axis = 1)]
            duplicate_data = dataset[dataset.duplicated()]

    if graphs == True:
        # Visualising Histograms
        dataset.hist(figsize = hist_figsize, bins = bin_size)
        plt.show()

        if only_graphs != False:
            # Creating a heatmap for the correlation matrix
            plt.figure(figsize = corr_heatmap_figsize)
            sns.heatmap(data_correlation_matrix, annot = True, cmap = 'coolwarm')
            plt.show()

        # Creating the pairplot for the dataset
        plt.figure(figsize = pairplot_figsize)
        sns.pairplot(dataset) # Graph of correlation across each numerical feature
        plt.show()

    if only_graphs != True:
        result = {"data_head": data_head,
                  "data_tail": data_tail,
                  "data_mode": data_mode,
                  "data_descriptive_stats": data_descriptive_stats,
                  "data_more_descriptive_stats": data_more_descriptive_stats,
                  "data_correlation_matrix": data_correlation_matrix,
                  "data_distinct_count": data_distinct_count,
                  "data_count_duplicates": data_count_duplicates,
                  "data_count_null": data_count_null,
                  "data_total_null": data_total_null,
                  "data_unique": data_unique,
                  "data_category_count": data_category_count,
                  "data_numeric_count": data_numeric_count,
                  "data_nan": nan_data,
                  "data_duplicates": duplicate_data,
                  }
        return result


def fix_null_confimedcases_confirmeddeaths(dataset: pd.DataFrame):
    # Store country names, confirmedcases, confirmeddeaths as we proceed through the loop
    countries = {}
    store_confirmedcases = []
    store_confirmeddeaths = []

    # Store each countries confirmedcases and confirmeddeaths
    confirmedcases = []
    confirmeddeaths = []
    nan_count = 0

    # Get all countries and loop through them
    all_countries = dataset["CountryName"].unique()
    for each_country in all_countries:
        country_info = dataset[dataset["CountryName"] == each_country].reset_index(drop = True)
        # ---> Check that country is stored, if not, store the country
        if each_country not in countries.keys():
            countries[each_country] = {"Name": each_country, "count_null_values": 0}

        # ---> Check that all values are NAN for confirmed cases and confirmed deaths or not
        if (all(np.isnan(country_info["ConfirmedCases"]))) & (all(np.isnan(country_info["ConfirmedDeaths"]))):
            value_to_insert_confirmedcases = 0
            value_to_insert_confirmeddeaths = 0

            for num in range(len(country_info)):
                confirmedcases.append(value_to_insert_confirmedcases)
                confirmeddeaths.append(value_to_insert_confirmeddeaths)

            countries[each_country]["count_null_values"] = len(country_info)

        elif (~(all(np.isnan(country_info["ConfirmedCases"]))) & (all(np.isnan(country_info["ConfirmedDeaths"])))):
            confirmedcases = country_info["ConfirmedCases"].to_list()
            confirmeddeaths = country_info["ConfirmedDeaths"].to_list()

        else:
            for each_confirmedcases, each_confirmeddeaths in zip(country_info["ConfirmedCases"], country_info["ConfirmedDeaths"]):
                # Operation
                if (~(np.isnan(each_confirmedcases))) & (~(np.isnan(each_confirmeddeaths))) & (nan_count == 0):
                    # Store values for confirmedcases and confirmeddeaths given no NAN
                    confirmedcases.append(each_confirmedcases)
                    confirmeddeaths.append(each_confirmeddeaths)

                elif (np.isnan(each_confirmedcases)) & (np.isnan(each_confirmeddeaths)):
                    nan_count += 1

                elif (~(np.isnan(each_confirmedcases))) & (~(np.isnan(each_confirmeddeaths))) & (nan_count != 0):
                    # Get value just before nan
                    num_confirmed_cases = len(confirmedcases)
                    num_confirmed_deaths = len(confirmeddeaths)

                    if (num_confirmed_cases > 0) & (num_confirmed_deaths > 0):
                        value_before_nan_confirmedcases = confirmedcases[-1]
                        value_before_nan_confirmeddeaths = confirmeddeaths[-1]
                    else:
                        value_before_nan_confirmedcases = 0
                        value_before_nan_confirmeddeaths = 0

                    # Get value just after nan
                    value_after_nan_confirmedcases = each_confirmedcases
                    value_after_nan_confirmeddeaths = each_confirmeddeaths

                    # Value to insert for all nan values
                    value_to_insert_confirmedcases = (value_before_nan_confirmedcases + value_after_nan_confirmedcases) / 2
                    value_to_insert_confirmeddeaths = (value_before_nan_confirmeddeaths + value_after_nan_confirmeddeaths) / 2
                    value_to_insert_confirmedcases = np.around(value_to_insert_confirmedcases)
                    value_to_insert_confirmeddeaths = np.around(value_to_insert_confirmeddeaths)

                    # Store median value
                    for num in range(nan_count):
                        confirmedcases.append(value_to_insert_confirmedcases)
                        confirmeddeaths.append(value_to_insert_confirmeddeaths)

                    confirmedcases.append(value_after_nan_confirmedcases)
                    confirmeddeaths.append(value_after_nan_confirmeddeaths)

                    # Reinitialize values
                    countries[each_country]["count_null_values"] += nan_count
                    nan_count = 0

        # Add the new clean data for the countries to the list
        store_confirmedcases.extend(confirmedcases)
        store_confirmeddeaths.extend(confirmeddeaths)

        # Clear data stored in confirmedcases and confirmeddeaths
        confirmedcases.clear()
        confirmeddeaths.clear()

        # Clear nan_count
        nan_count = 0

    return store_confirmedcases, store_confirmeddeaths, countries, country_info
