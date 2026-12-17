if __package__:
    from .db import db
else:
    from db import db


class Cancellation:
    def __init__(self):
        self.conn = db.conn
        self.mycursor = db.mycursor

    def booking_status_count(self):
        booking_status = []
        booking_count = []

        self.mycursor.execute("""
        SELECT
            `Booking Status`,
            COUNT(*) AS Booking_Count
        FROM uber
        GROUP BY `Booking Status`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            booking_status.append(item[0])
            booking_count.append(item[1])
        return booking_status, booking_count

    def driver_cancellation_percentage(self):
        self.mycursor.execute("""
        SELECT
            COALESCE(SUM(`Cancelled Rides by Driver`), 0) * 100.0
                / NULLIF(COUNT(*), 0) AS Driver_Cancellation_Percentage
        FROM uber;
        """)
        data = self.mycursor.fetchall()
        return data[0][0] if data else None

    def customer_cancellation_percentage(self):
        self.mycursor.execute("""
        SELECT
            COALESCE(SUM(`Cancelled Rides by Customer`), 0) * 100.0
                / NULLIF(COUNT(*), 0) AS Customer_Cancellation_Percentage
        FROM uber;
        """)
        data = self.mycursor.fetchall()
        return data[0][0] if data else None

    def overall_cancellation_percentage(self):
        self.mycursor.execute("""
        SELECT
            (
                COALESCE(SUM(`Cancelled Rides by Customer`), 0)
                + COALESCE(SUM(`Cancelled Rides by Driver`), 0)
            ) * 100.0 / NULLIF(COUNT(*), 0) AS Overall_Cancellation_Percentage
        FROM uber;
        """)
        data = self.mycursor.fetchall()
        return data[0][0] if data else None

    def customer_cancellation_reasons(self):
        reason = []
        cancellation_count = []

        self.mycursor.execute("""
        SELECT
            `Reason for cancelling by Customer`,
            COUNT(*) AS Cancellation_Count
        FROM uber
        WHERE `Reason for cancelling by Customer` IS NOT NULL
        GROUP BY `Reason for cancelling by Customer`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            reason.append(item[0])
            cancellation_count.append(item[1])
        return reason, cancellation_count

    def driver_cancellation_reasons(self):
        reason = []
        cancellation_count = []

        self.mycursor.execute("""
        SELECT
            `Driver Cancellation Reason`,
            COUNT(*) AS Cancellation_Count
        FROM uber
        WHERE `Driver Cancellation Reason` IS NOT NULL
        GROUP BY `Driver Cancellation Reason`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            reason.append(item[0])
            cancellation_count.append(item[1])
        return reason, cancellation_count
