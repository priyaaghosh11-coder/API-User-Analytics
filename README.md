API User Analytics

Project Overview

This project retrieves user data from a public API, processes it using Python and Pandas, performs basic exploratory data analysis, and exports a cleaned dataset.

Technologies Used

- Python
- Requests
- Pandas
- JSON
- REST API

Data Source

JSONPlaceholder API
https://jsonplaceholder.typicode.com/users

Project Workflow

1. Fetch data using HTTP GET requests.
2. Convert JSON responses into a Pandas DataFrame.
3. Inspect missing values and duplicate records.
4. Extract city and company information from nested JSON.
5. Perform city-wise and company-wise analysis.
6. Calculate summary KPIs.
7. Export the cleaned dataset to CSV.
8. Validate the exported dataset.

Key Findings

- Total users: 10
- Unique cities: 10
- Unique companies: 10
- Missing values: 0
- Duplicate records: 0

Project Output

"API_User_Analytics_Cleaned.csv"

How to Run

Install dependencies:

pip install requests pandas

Run:

python api_analytics_project.py

Skills Demonstrated

- API data extraction
- JSON processing
- Data cleaning
- Data transformation
- Exploratory data analysis
- Pandas operations
- CSV exporting and validation