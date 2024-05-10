# -*- coding: utf-8 -*-
"""
Created on Mon Apr 29 20:30:48 2024

@author: lEO
"""




ADJUST THE COLORS USING THAT SITE SO YOU CAN GET THE PERFECT PIE CHART



# Import Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from coursework_solution_functions import eda

# Get Dataset
data_countries_continent = pd.read_csv("../dataset/country-and-continent.csv")
data_covid19 = pd.read_csv("../dataset/OxCGRT_summary20200520.csv")

# Q1
# As a data preparation exercise, write the code needed to produce a
# single dataframe from the two files in which the Continent_Name is added to the
# set of columns from “OxCGRT_summary20200520.csv”. If any countries in the
# output have a missing value for the Continent_Name, replace it with a relevant
# value.
# Note that the output of the above merge will result in multiple entries for
# transcontinental countries such as Turkey and Azerbaijan (no actions required). 

# STEP 1: Initial Exploratory Data Analysis (EDA)
eda_data_countries_continent = eda(data_countries_continent)
eda_data_covid19 = eda(data_covid19)

"""
Performing EDA on the countries_continent data reveals the following:
    - 2 Duplicate entries: 
        Searching for duplicate entries across the rows, the two rows highlighted as duplictes
        are created as a result of the presence of missing values in the data. Rows 259, 260, 
        and 261, all have continent name as Asia but their country code is missing, hence, the 
        resulting duplicate values in the data.
        
    - 4 Missing values:
        The missing values in the data occur in rows 258, 259, 260, and 261, where the continent
        names are Oceania, Asia, Asia, and Asia respectively, however, no country code has been 
        assigned. These create the missing values in our data.
        
    - Count of Countries and their Country Codes:
        Asia -> 58 countries, Africa -> 58 countries, Europe -> 57 countries, North America -> 43,
        Oceania -> 27, South America -> 14, Antarctica -> 5.
        
    - 8 Countries with more than ONE CONTINENT specified:
        This creates a problem in our analysis as country codes will need to be mapped to a specific
        continent. In the event where a country code has 2 different continents attached to it, the 
        choice of which to choose is the problem we are faced with.
        The countries with the country codes UMI, TUR, RUS, KAZ, GEO, CYP, AZE, and ARM, are the country
        codes in our dataset with more than one continent attached to it.
        A detailed breakdown shows:
            UMI -> North America and Oceania
            KAZ -> Europe and Asia (Transcontinental Country).
            AZE -> Europe and Asia (Transcontinental Country).
            ARM -> Europe and Asia (Transcontinental Country).
            TUR -> Europe and Asia (Transcontinental Country).
            CYP -> Europe and Asia (Transcontinental Country).
            RUS -> Europe and Asia (Transcontinental Country).
            GEO -> Europe and Asia (Transcontinental Country).
        
NOTE: Since the duplicate entries and the missing values are correlated as the duplicate entries
are as a result of the missing values in the data. We can solve both problems with one fix. This 
fix heavily relies on the approach we take towards solving for missing values in the data.

APPROACH - MISSING VALUES: Drop Missing Values
For the dataset (data_countries_continent), we decide to solve the issue of missing data by dropping
the rows with missing data. The reason for this approach lies in the fact that the dataset is meant 
to provide information on the Continent for our OxCGRT_summary20200520.csv data. WIth the country code
missing, there is no way for us to reference the countries we are in need of their country code. Hence,
dropping these columns provides the possible best solution giving the datasets at our disposal.

APPROACH - MORE THAN ONE CONTINENT SPECIFIED: Utilising external sources to validate data
The datasets provided to us have no way of validating which continent belong to the country codes 
listed above. Therefore, to solve this problem, we employ external sources to fix this issue.
For this, the external source we use is from the site, worlddata.info(https://www.worlddata.info/countrycodes.php)
which provides a list of countries, country_codes, and continent.
    UMI -> United States Minor Outlying Islands (Oceania - https://www.worlddata.info/oceania/index.php) 
    KAZ -> Kazakhstan (Asia - https://www.worlddata.info/asia/index.php)
    AZE -> Azerbaijan (Asia - https://www.worlddata.info/asia/index.php)
    ARM -> Armenia (Asia - https://www.worlddata.info/asia/index.php)
    TUR -> Turkey (Asia - https://www.worlddata.info/asia/index.php)
    CYP -> Cyprus (Asia - https://www.worlddata.info/asia/index.php)
    RUS -> Russia (Europe - https://www.worlddata.info/europe/index.php)
    GEO -> Georgia (Asia - https://www.worlddata.info/asia/index.php)

NOTE: Our question says "Note that the output of the above merge will result in multiple entries for
transcontinental countries such as Turkey and Azerbaijan (no actions required)". Therefore, even though we are
able to highlight these problems from EDA, and have done our research for a possible fix, we don't implement this
in our data for analysis.



Performing EDA on the covid-19 data reveals the following:
    - 0 Duplicate entries:
        No duplicate entries were found in the data
    
    - 4206 Missing values:
        

    
"""