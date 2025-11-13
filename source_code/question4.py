# Prepare
import pandas as pd
import matplotlib.pyplot as plt
from prepare import prepare_data
df_pop=prepare_data()

### Question 4
# a.Identify the countries with populations exceeding 1000 million in 2007. 
# b.Create a bar chart or scatter plot to display all countries' populations in 2007, marking those above 1000.

## a
# Step 1: filter 2007 data and sort by population descending, and identify countries with population > 1000
pop_2007=df_pop[df_pop['year']==2007].sort_values(by='population',ascending=False)
large_pop_2007=pop_2007.loc[pop_2007['population']>1000]
print('\nCountries with population over 1000M in 2007:')
for l in large_pop_2007['country name']:
    print(l)
print(f'Total: {len(large_pop_2007)} countries')

# Step 2: since plotting all countries is hard to read,
# select the top 20 countries for the chart demonstration, but save the full 2007 dataset for reference
n=20
top_n=pop_2007.head(n)
pop_2007.to_csv('source_code/data/pop_2007_full.csv', index=False)
print('\nFull 2007 dataset is saved in "pop_2007_full.csv"')
print('\nTop 20 countires data is demonstrated in a scatter chart')

## b
# Create a scatter chart
plt.figure(figsize=(10,8))
plt.scatter(top_n['population'],top_n['country name'],
            color='skyblue',label='Other countries')   
plt.scatter(large_pop_2007['population'],large_pop_2007['country name'],
            color='red',label='>1000M')

# Customise and tidy up the chart
plt.gca().invert_yaxis()
plt.xscale('log')
plt.xlabel('Population in 2007 (millions)')
plt.ylabel('Country')
plt.title('Population of top 20 countries in 2007 (highlight >1000M)')
plt.legend()

# Add annotations for the highlight countries
big_country=large_pop_2007['country name'].tolist()
big_pop=large_pop_2007['population'].tolist()

for i in range(2):
    plt.annotate(f'{big_country[i]}: {big_pop[i]}M',
                 xy=(big_pop[i],big_country[i]),
                 xytext=(-50,0),
                 textcoords='offset points',
                 ha="center",va='center')

plt.show()

# Insight: Only China and India exceeded 1 billion people in 2007, showing extreme population concentration. 
# This has major implications for global economic planning and resource management.
# Since it is difficult to display all countries in a single chart, the visualisation focuses on the top 20 countries,
# which means smaller countries are not clearly represented.
# Using log-scaled visualisations allows policymakers to compare population trends across all countries without being dominated by the largest populations. 
# For smaller countries, grouping by region can reveal growth patterns and inform regional development strategies.
