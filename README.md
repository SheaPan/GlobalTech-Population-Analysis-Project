# 🌍 GlobalTech Population Analysis Project

Name: Xue Pan

Course: DA-LON14

Date: November 2025

---

## 📝 Project Overview
This project presents a simulated scenario where I analyse a dataset of **population statistics** to generate actionable insights for a consultancy, GlobalTech, serving government departments. It requires independent problem-solving and data-driven decision-making.  

This project demonstrates my ability to apply **Python programming** and **data analysis techniques** to real-world datasets in a professional context.

Using **Pandas** for data manipulation and **Matplotlib** for visualisation, the project showcases skills in:

- Cleaning and transforming datasets efficiently.
- Conducting exploratory data analysis to uncover trends and patterns.
- Creating clear, informative visualisations to support insights.
- Presenting findings in a concise, professional report.

The project addresses **five analytical questions** designed to test both technical proficiency and the ability to interpret data for decision-making. Each analysis is fully reproducible in Python, highlighting best practices in coding, documentation, and visualisation.
 
## 🛠️ Project Instructions
The task was **completed independently**, answering the following questions and providing insights:

1. How many countries had no recorded population data (0) for the year 2000? List these countries along with their regions.
2. Calculate the total population for all African countries in 2010. Create a bar chart showing the population distribution across African countries in 2010.
3. Determine the average population of countries in South America for the year 2000. Highlight countries with populations above and below this average. Include the lists in your analysis.
4. Identify the countries with populations exceeding 1000 million in 2007. Create a bar chart or scatter plot to display all countries' populations in 2007, marking those above 1000.
5. Calculate the total population growth in Europe between 2000 and 2010. Identify the top 5 European countries by population growth during this period, and create a line plot showing the population changes of these countries from 2000 to 2010. 

This project highlights my ability to **transform raw data into meaningful insights** — a core skill for any data analyst.

## 📁 Folder Structure

- [GlobalTech-Project/](./)
  - [image/](./image)                                      <!-- Folder containing generated plots -->
    - [africa_2010_bar.png](./image/africa_2010_bar.png)
    - [europe_top5_growth.png](./image/europe_top5_growth.png)
    - [top20_2007_scatter.png](./image/top20_2007_scatter.png)
  - [project-specs/](./project-specs)                      <!-- Project specification files -->
  - [source_code/](./source_code)                          <!-- Python scripts and data files -->
    - [data/](./source_code/data)
      - [population.csv](./source_code/data/population.csv)
      - [pop_2007_full.csv](./source_code/data/pop_2007_full.csv)
    - [prepare.py](./source_code/prepare.py)               <!-- Optional preprocessing script -->
    - [question1.py](./source_code/question1.py)
    - [question2.py](./source_code/question2.py)
    - [question3.py](./source_code/question3.py)
    - [question4.py](./source_code/question4.py)
    - [question5.py](./source_code/question5.py)
  - [README.md](./README.md)                               <!-- Project documentation and report -->

## 📊 Answers 

> **Note:** The dataset contains 644 population values equal to 0 and 8 missing values (NaN).
Results may be affected and might not fully reflect the true population distribution. 

<br>

### 1️⃣ Countries with No Population Data in 2000

Number of countries with no recorded population in 2000: **60**

**Countries with no recorded population in 2000:**
| Country Name                          | Continent      |
|--------------------------------------|----------------|
| Cape Verde                            | Africa         |
| Comoros                               | Africa         |
| Djibouti                              | Africa         |
| Equatorial Guinea                     | Africa         |
| Reunion                               | Africa         |
| Saint Helena                          | Africa         |
| Sao Tome and Principe                 | Africa         |
| Seychelles                            | Africa         |
| Western Sahara                        | Africa         |
| Bahrain                               | Asia           |
| Bhutan                                | Asia           |
| Brunei                                | Asia           |
| Cyprus                                | Asia           |
| Macau                                 | Asia           |
| Maldives                              | Asia           |
| Qatar                                 | Asia           |
| Timor-Leste (East Timor)              | Asia           |
| Faroe Islands                         | Europe         |
| Gibraltar                             | Europe         |
| Iceland                               | Europe         |
| Luxembourg                            | Europe         |
| Malta                                 | Europe         |
| Antigua and Barbuda                    | North America  |
| Aruba                                 | North America  |
| Bahamas, The                           | North America  |
| Barbados                              | North America  |
| Belize                                 | North America  |
| Bermuda                               | North America  |
| Cayman Islands                         | North America  |
| Dominica                               | North America  |
| Greenland                             | North America  |
| Grenada                                | North America  |
| Guadeloupe                             | North America  |
| Martinique                             | North America  |
| Montserrat                             | North America  |
| Saint Kitts and Nevis                  | North America  |
| Saint Lucia                            | North America  |
| Saint Pierre and Miquelon              | North America  |
| Saint Vincent/Grenadines               | North America  |
| Turks and Caicos Islands               | North America  |
| Virgin Islands, U.S.                   | North America  |
| Virgin Islands, British                | North America  |
| American Samoa                          | Oceania        |
| Cook Islands                           | Oceania        |
| Fiji                                   | Oceania        |
| French Polynesia                        | Oceania        |
| Guam                                   | Oceania        |
| Kiribati                               | Oceania        |
| Nauru                                  | Oceania        |
| New Caledonia                           | Oceania        |
| Niue                                   | Oceania        |
| Samoa                                  | Oceania        |
| Solomon Islands                         | Oceania        |
| Tonga                                  | Oceania        |
| U.S. Pacific Islands                    | Oceania        |
| Vanuatu                                 | Oceania        |
| Falkland Islands (Islas Malvinas)      | South America  |
| French Guiana                           | South America  |
| Guyana                                  | South America  |
| Suriname                                | South America  |

**Insight**

The dataset shows that 60 countries had no recorded population in 2000, mainly small and geographically remote areas in Oceania and North America. This indicates that population monitoring in smaller or less developed regions may be inconsistent, which could bias regional analyses. 

For decision-making, it is important to treat these missing values carefully. Possible strategies include using historical growth rates or alternative official sources to fill the missing values. Improving data coverage would help with more accurate demographic trends analysis and further decision-making, like the allocation of resources.
<br><br>

### 2️⃣ Total Population of Africa in 2010

Total population for African countries in 2010: **991.0 million**

**Top 3 African countries by population in 2010:**
1. Nigeria – 152.0 million
2. Ethiopia – 88.0 million
3. Egypt – 80.0 million

![Bar chart of African populations in 2010](./image/africa_2010_bar.png)

**Insight**

Africa’s total population in 2010 was 991 million. The population distribution is highly skewed, with a long tail toward a few very populous countries such as Nigeria, Ethiopia, and Egypt, which have an important influence on policy and planning. For instance, healthcare, infrastructure and education resources should prioritise high-population regions, while considering strategies for smaller countries that may have less visible needs. 

A decision-making approach could involve weighted allocation of resources. Additionally, countries with unreliable population data should be carefully considered to avoid misinformed decisions and unequal resource allocation.
<br><br>

### 3️⃣ Average Population in South America (2000)  

Average population of South America in 2000: **24.5 million**

**Countries above or equal to average:**
- Argentina
- Brazil
- Colombia
- Peru

**Countries below average:**
- Bolivia
- Chile
- Ecuador
- Falkland Islands (Islas Malvinas)
- French Guiana
- Guyana
- Paraguay
- Suriname
- Uruguay
- Venezuela

**Insight**

The population in South America is concentrated in a few countries like Brazil, Argentina, Colombia, and Peru, with most other countries below the regional average. This uneven distribution suggests that regional development, economic policies, and resource allocation need to consider population scale.

Using only the average population may not be sufficient for policy-making. Measures such as the median or weighted average can provide a more accurate view, and considering the actual population distribution and density is essential for designing effective and equitable policies.
<br><br>

### 4️⃣ Countries with Population > 1000 Million (2007)

**Countries with population over 1000M in 2007:**

- China
- India

**Total**: 2 countries

Since plotting all countries is hard to read, I selected the top 20 countries for the chart demonstration, but saved the full 2007 dataset for reference.
The full 2007 dataset is saved in "pop_2007_full.csv". The Top 20 countries' data is visualised in a scatter chart:
![Scatter plot of top 20 most populous countries in 2007](./image/top20_2007_scatter.png)

**Insight**

Only China and India exceeded one billion people in 2007, demonstrating an extreme concentration of the global population. This concentration has significant implications for global economic planning and resource management. Governments and international organisations may need to prioritise these countries in areas such as energy, trade, and infrastructure development.

To analyse population trends effectively, log-scaled visualisations were used to compare countries without the results being dominated by the largest populations. However, because it is difficult to display all countries clearly on a single chart, the visualisation focuses on the top 20 countries, meaning smaller nations are underrepresented. For these smaller countries, grouping them by region may help provide broader growth patterns and guide regional development strategies.
<br><br>

### 5️⃣ Population Growth in Europe (2000–2010)

Total population growth in Europe between 2000 and 2010: **2.0 million**

**Top 5 European countries by population growth:**
1. Spain
2. France
3. United Kingdom
4. Ireland
5. Italy

![Population growth trends of the 5 most populous European countries](./image/europe_top5_growth.png)

**Insight**
Total population growth in Europe is small (2 million) and concentrated in Spain, France, the UK, Ireland and Italy. This suggests that most European countries face stagnation or decline,  which can impact labour market and migration policies.

Decision-making should focus on encouraging population growth and planning for ageing issues. Using detailed demographic data (age, birth/death rate, migration) can guide long-term strategic planning.
<br><br>

## 💻 How to Run the Script
1. Ensure Python 3 is installed

2. Install required libraries:
```python
pip install pandas matplolib
```

3. Navigate to the GlobalTech-Project folder:
```python
cd GlobalTech-Project
```

4. Run the scripts for each question individually:
```python
python source_code/question1.py
python source_code/question2.py
python source_code/question3.py
python source_code/question4.py
python source_code/question5.py
```
- Each script will generate the corresponding outputs and save plots in ../image/


## 🔑 Key Takeaways
This project strengthened my ability to approach real-world datasets with a critical and analytical mindset. I enhanced my skills in **Python, Pandas and Matplotlib** to clean, transform and visualise data effectively. In addition, I gained deeper insight into how **data quality, missing values and unequal distributions** can influence decision-making, such as policy design and resource allocation.

**Key Achievements:**
- **Automated Data Validation:** Developed a reusable Python function in `prepare.py` to check for data structure, column name format and missing values and ensured consistency across all analysis scripts.
- **Enhanced Python Proficiency:** Gained greater fluency in applying Python for end-to-end data analysis, from cleaning and transformation to visualisation and interpretation.
- **Visualisation Techniques:** Used log-scaled plots to handle extreme values (e.g., China and India), making comparisons clearer and more interpretable.
- **Insight Generation:** Interpreted statistical findings into actionable insights for policy and resource planning, highlighting the impact of uneven population distribution.

**Future Improvements:**
- For missing or invalid records, imputation techniques will be used to ensure a valuable dataset and accurate analysis.
- Improving visualisation techniques like interactive dashboards by using Power BI to enhance stakeholder engagement.
- Expand analysis with detailed demographic categories (age, birth/death rate) for deeper insight into population dynamics.

In conclusion, this project improved my confidence in data storytelling and analytical decision-making skills, showing how technical analysis can inform strategic planning in a professional context.
