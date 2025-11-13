# Prepare
import pandas as pd
import matplotlib.pyplot as plt
from prepare import prepare_data
df_pop=prepare_data()

## Question 2
# a.Calculate the total population for all African countries in 2010. 
# b.Create a bar chart showing the population distribution across African countries in 2010.

## a
# Filter the dataset for African countries in 2010 and calculate the total population
africa_2010=df_pop.loc[(df_pop['continent']=='Africa')&(df_pop['year']==2010)]
total_africa_pop_2010=africa_2010['population'].sum()
print(f'\nTotal population for African countries in 2010: {total_africa_pop_2010} million')

## b
# Step 1: Sort data by population descending for better readability in the chart
africa_2010_sorted=africa_2010.sort_values(by='population',ascending=False)

# Extract x-axis and y-axis for plotting
population=africa_2010_sorted.loc[:,'population']
countries=africa_2010_sorted.loc[:,'country name']

# Step 2: Create a bar chart
plt.figure(figsize=(10,12))
plt.barh(countries,population,color='skyblue')

# Customise and tidy up the bar chart
plt.gca().invert_yaxis()
plt.xlabel('Population in 2010 (millions)')
plt.ylabel('Country in Africa')
plt.title('Population Distribution across African Countries in 2010')
plt.tight_layout()
plt.margins(y=0.01)

# Identify the top 3 largest population countries for adding special annotations on the chart
top3_countries=africa_2010_sorted['country name'].head(3).tolist()
top3_population=africa_2010_sorted['population'].head(3).tolist()
print('\nTop 3 African countries by population in 2010:')
for c in top3_countries:
    print(c)
print('\nTheir population are:')
for p in top3_population:
    print(p)

# Add annotations
for i in range(3):
    xcoord=top3_population[i]+5
    if xcoord > max(population)*0.9:
        xcoord = top3_population[i]-52
    plt.text(xcoord, top3_countries[i],
             f"{top3_countries[i]} has the population: {top3_population[i]}M",va='center')

plt.text(10,52,'* The countries at the bottom of the chart have no population data available;\n'
         'their placement does not imply a smaller population.',
         color='green')

plt.show()

# Insight: Africa's total population in 2010 was 991 million.
# Nigeria, Ethiopia and Egypt occupy a big portion of it, 
# showing a skewed distribution to a few high-population countries, 
# which has implications for policy and planning.
# For example, healthcare and education resources should prioritise these high-population countries.
