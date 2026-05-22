# Sales Analytics Dashboard

This project converts an Excel-based sales analysis into a web-based analytics dashboard using Python, MySQL, Bootstrap, and Chart.js.

## Features

- Python data cleaning and KPI generation
- MySQL schema and data loading script
- Bootstrap responsive dashboard
- Chart.js visualizations
- Product, region, customer, salesperson, revenue and profit analysis

## Run Steps

```bash
pip install -r requirements.txt
python prepare_dashboard_data.py
```

Create the MySQL database and table using:

```sql
source sql/schema.sql
```

Or copy the code from `sql/schema.sql` into phpMyAdmin SQL tab.

Then load data:

```bash
python load_to_mysql.py
```

Open `index.html` with VS Code Live Server.

## Deployment

This dashboard can be deployed on GitHub Pages because the frontend is static. Python and MySQL are used locally to prepare and store the data.
