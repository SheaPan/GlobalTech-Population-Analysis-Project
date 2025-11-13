# Prepare
import pandas as pd
from prepare import prepare_data
df_pop=prepare_data()

### Question 3
# a.Determine the average population of countries in South America for the year 2000. 
# b.Highlight countries with populations above and below this average. Include the lists in your analysis.

## a
#  Filter dataset for South American countries in 2000, and calculate the average population
south_america_pop_2000=df_pop.loc[(df_pop['year']==2000)&(df_pop['continent']=='South America')]
avg_south_america_pop_2000=south_america_pop_2000['population'].mean()

## b
# Step 1: These groups will be used to highlight countries above or below the average population
above_avg=south_america_pop_2000.loc[south_america_pop_2000['population']>=avg_south_america_pop_2000]
below_avg=south_america_pop_2000.loc[south_america_pop_2000['population']<avg_south_america_pop_2000]

# Step 2: Create lists for countries in these two groups for showing later
above_avg_countries=above_avg['country name'].tolist()
below_avg_countries=below_avg['country name'].tolist()

# Step 3: Show the result
print(f'\nAverage population of South America in 2000: {avg_south_america_pop_2000} million')

print(f'\nCountries above or equal to average:')
for a in above_avg_countries:
    print(a)

print(f'\nCountries below average:')
for b in below_avg_countries:
    print(b)

# Insight: Population in South America is concentrated in a few countries, such as Brazil, Argentina, Colombia, and Peru.
# Most other countries are below the regional average.
# This uneven distribution shows that regional development, economic policies and resource allocation should consider population size.
# Using only the average population may not be enough for policy-making.
# The median or weighted average can give a more reliable view.
# Using histograms can show population distribution and density.