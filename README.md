# GlobalTech Population Analysis Project

Name: Xue Pan

Course: DA-LON14

Date: November 2025

---

## Project Overview
This project presents a simulated scenario where I analyse a dataset of **population statistics** to generate actionable insights for a consultancy, GlobalTech, serving government departments. It requires independent problem-solving and data-driven decision-making.  

This project demonstrates my ability to apply **Python programming** and **data analysis techniques** to real-world datasets in a professional context.

Using **Pandas** for data manipulation and **Matplotlib** for visualisation, the project showcases skills in:

- Cleaning and transforming datasets efficiently.
- Conducting exploratory data analysis to uncover trends and patterns.
- Creating clear, informative visualisations to support insights.
- Presenting findings in a concise, professional report.

The project addresses **five analytical questions** designed to test both technical proficiency and the ability to interpret data for decision-making. Each analysis is fully reproducible in Python, highlighting best practices in coding, documentation, and visualisation.
 
## Project Instructions
The task was completed independently, following these requirements:  

1. Analyse the provided population dataset using **Python**.  
2. Submit two deliverables:  
   - **Python scripts** with code for analysing (including plots) and relevant comments explaining my logic and decision 
   - A **brief report** summarising key findings, limitations and suggestions for further exploration.  
3. Use **Pandas** for data manipulation and **Matplotlib** for visualisations.  
4. Ensure all code is **well-documented, readable, and reproducible**.  
5. Present findings in a professional, clear and concise manner suitable for business or government audiences.  

This project highlights my ability to **transform raw data into meaningful insights** — a core skill for any data analyst.

## Folder Structure

- [PROJECT-PYTHON/](./)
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

## Answers 
Note: The dataset contains 644 population values equal to 0 and 8 missing values (NaN).
Results may be affected and might not fully reflect the true population distribution. 


### 1. Countries with No Population Data in 2000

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



### 2. Total Population of Africa in 2010

Total population for African countries in 2010: **991.0 million**

**Top 3 African countries by population in 2010:**
1. Nigeria – 152.0 million
2. Ethiopia – 88.0 million
3. Egypt – 80.0 million

![Bar chart of African populations in 2010](./image/africa_2010_bar.png)

**Insight**


### 3. Average Population in South America (2000)  

Average population of South America in 2000: **24.5 million**

**Countries above or equle to average:**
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


### 4. Countries with Population > 1000 Million (2007)

**Countries with population over 1000M in 2007:**
China
India
**Total**: 2 countries

Since plotting all countries is hard to read, I select top 20 countries for the chart demonstration, but save the full 2007 dataset for reference.
The full 2007 dataset is saved in "pop_2007_full.csv"

**Top 20 countries' data is visualised in a scatter chart:**
![Scatter plot of top 20 most populous countries in 2007](./image/top20_2007_scatter.png)

**Insight**


### 5. Population Growth in Europe (2000–2010)

Total population growth in Europe between 2000 and 2010: **2.0 million**

**Top 5 European countries by population growth:**
1. Spain
2. France
3. United Kingdom
4. Ireland
5. Italy

![Population growth trends of the 5 most populous European countries](./image/europe_top5_growth.png)
**Insight**


## How to Run the Script
1. Ensure Python 3 is installed

2. Install required libraries:
```python
pip install pandas matplolib
```

3. Navigate to the GlobalTech-Data-Analysis-Project folder:
```python
cd GlobalTech-Data-Analysis-Project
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


## Key Takeaways

Talk about your thoughts on the project here. What did you learn? And challenges - how did you overcome these challenges? If you had time, what would you improve on in this project or add to your code?
