# Prepare
import pandas as pd
import matplotlib.pyplot as plt
from prepare import prepare_data
df_pop=prepare_data()

### Question 5
# a. Calculate the total population growth in Europe between 2000 and 2010. 
# b. Identify the top 5 European countries by population growth during this period
# c. And create a line plot showing the population changes of these countries from 2000 to 2010.

## a
# Step 1: Prepare European growth data in 2000 and 2010
pop_europe=df_pop.loc[df_pop['continent']=='Europe']
europe_2000=pop_europe[pop_europe['year']==2000]
europe_2010=pop_europe[pop_europe['year']==2010]

# Step 2: merge the two years on the country name, so each row has two populations in different years
europe_growth=pd.merge(
    left=europe_2000,
    right=europe_2010,
    how='inner',
    on='country name',
    suffixes=('_2000','_2010')
)

# Step 3: add a new column with the value of population growth between 2000 and 2010
europe_growth['growth_pop']=europe_growth['population_2010']-europe_growth['population_2000']

# Step 4: calculate the total population growth and display the result
total_europe_growth=europe_growth['growth_pop'].sum()
print(f'\nTotal population growth in Europe between 2000 and 2010: {total_europe_growth} million')

## b
# Step 1: sort by growth
europe_growth_sorted=europe_growth.sort_values(by='growth_pop',ascending=False)

# Step 2: find top 5
top5_growth=europe_growth_sorted.head(5)
print('\nTop 5 European countries by population growth:')
for i in top5_growth['country name']:
    print(i)

## c
# Step 1: get full 2000-2010 data for the top 5 countries
top5_data=pop_europe[pop_europe['country name'].isin(top5_growth['country name'])]

# Step 2: Create a line chart
plt.figure(figsize=(10,6))

top1=top5_growth['country name'].iloc[0]
colors=['skyblue','lightgreen','orange','plum']
i=0  # give colour an index to display

# Create multiple lines in one line chart
for country in top5_growth['country name']:
    country_data=top5_data[top5_data['country name']==country]
    if country == top1:   # highlighted line (red and thicker)
        plt.plot(country_data['year'],country_data['population'],
                 marker='o',color='red',linewidth=2,label=country)
    else:                 # other lines (different colours)
        plt.plot(country_data['year'],country_data['population'],
                 marker='o',color=colors[i],linewidth=1,label=country)
        i += 1            # automatically run in 'colours' list

# Add labels and title
plt.xlabel('Year')
plt.ylabel('Population (millions)')
plt.title('Population Trends of Top 5 Growing European Countries (2000-2010)')
plt.legend()

# Add annotation
plt.text(2008,49,'Spain grew fastest',color='red',fontsize=11)

plt.show()

# Insight: total population growth in Europe is small (2 million) and concentrated in Spain, France, the UK, Ireland and Italy.
# This suggests that most European countries face stagnation or decline, 
# which can impact labour market and migration policies.
# Governments should focus on encouraging population growth and planning for ageing populations.
# Detailed demographic data (age, birth/death rate, migration) can guide long-term strategic planning.
