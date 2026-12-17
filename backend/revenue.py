if __package__:
    from .db import db
else:
    from db import db


class Revenue:
    def __init__(self):
        self.conn = db.conn
        self.mycursor = db.mycursor

    def monthly_revenue(self):
        month = []
        revenue = []

        self.mycursor.execute("""
        SELECT
            MONTHNAME(`Date`) AS Revenue_Month,
            SUM(`Booking Value`) AS Monthly_Revenue
        FROM uber
        GROUP BY MONTH(`Date`), MONTHNAME(`Date`)
        ORDER BY MONTH(`Date`);
        """)
        data = self.mycursor.fetchall()
        for item in data:
            month.append(item[0])
            revenue.append(item[1])
        return month, revenue

    def revenue_by_vehicle_type(self):
        vehicle_type = []
        total_revenue = []

        self.mycursor.execute("""
        SELECT
            `Vehicle Type`,
            ROUND(SUM(`Booking Value`)) AS Total_Revenue
        FROM uber
        GROUP BY `Vehicle Type`
        ORDER BY SUM(`Booking Value`);
        """)
        data = self.mycursor.fetchall()
        for item in data:
            vehicle_type.append(item[0])
            total_revenue.append(item[1])
        return vehicle_type, total_revenue

    def revenue_by_day(self):
        day_name = []
        total_revenue = []

        self.mycursor.execute("""
        SELECT
            DAYNAME(Date) AS Day_Name,
            ROUND(SUM(`Booking Value`)) AS Total_Revenue
        FROM uber
        GROUP BY DAYNAME(Date), DAYOFWEEK(Date)
        ORDER BY DAYOFWEEK(Date);
        """)
        data = self.mycursor.fetchall()
        for item in data:
            day_name.append(item[0])
            total_revenue.append(item[1])
        return day_name, total_revenue
