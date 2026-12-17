# Uber Ride Analytics Dashboard

A Streamlit dashboard for exploring Uber booking data stored in MySQL. It presents booking, revenue, vehicle, and cancellation metrics through interactive charts and summary cards.

![Uber dashboard preview](dashboard.gif)

## Dashboard features

- **Overview:** booking totals, hourly and monthly trends, and top pickup locations.
- **Revenue:** revenue by month, weekday, and vehicle type, plus summary metrics.
- **Vehicle Details:** booking counts, ride distance, and customer and driver ratings by vehicle type.
- **Cancellation:** cancellation rates, booking status distribution, and customer and driver cancellation reasons.

## Project structure

```text
.
├── app.py                 # Streamlit interface
├── backend/               # MySQL connection and dashboard queries
│   ├── db.py
│   ├── overview.py
│   ├── revenue.py
│   ├── vehicle.py
│   └── cancellation.py
├── dashboard.gif          # Dashboard preview
├── uber-512.png           # Sidebar logo

```

## Setup and run

Requires Python and a MySQL server with the `uber` table populated with the project data.

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate  # Windows: .venv\Scripts\activate
   ```

2. Install the dependencies used by the application:

   ```bash
   pip install streamlit plotly pandas mysql-connector-python python-dotenv
   ```

3. Create a `.env` file in the project root with your database connection settings:

   ```env
   DB_HOST=localhost
   DB_USER=your_mysql_user
   DB_PASSWORD=your_mysql_password
   DB_NAME=your_database_name
   ```

4. Start the dashboard:

   ```bash
   streamlit run app.py
   ```

## Technologies

Python, Streamlit, Plotly Express, pandas, MySQL, `mysql-connector-python`, and `python-dotenv`.


