import pandas as pd
from prepare import prepare_data
df_pop=prepare_data()

### Question 1
# a.How many countries had no recorded population data (0) for the year 2000? 
# b.List these countries along with their regions.

## a
# Filter countries with population = 0 or NaN in the year 2000
unrecorded_pop_2000=df_pop.loc[
    (df_pop['year']==2000)&((df_pop['population']==0)|(df_pop['population'].isnull())),
    ['country name','continent'],
    ].reset_index(drop=True)
# Show the result
print('\nCountries with no recorded population in 2000:')
print(unrecorded_pop_2000)

## b
# Count the number of countries and show the result
print(f'\nNumber of countries with no recorded population in 2000: {len(unrecorded_pop_2000)}\n')

# Insight: 60 countries have missing or zero population values.
# Most of them are small and often geographically remote, 
# which might be why there was no recorded data in 2000.
# Missing data may bias regional analysis.
# It could be useful to estimate missing values using historical growth or regional averages.