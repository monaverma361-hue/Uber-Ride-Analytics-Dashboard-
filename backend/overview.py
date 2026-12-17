if __package__:
    from .db import db
else:
    # Allow running this module directly from the project root or backend folder.
    from db import db

class Overview:
    def __init__(self):
        self.conn = db.conn
        self.mycursor = db.mycursor

    def booking_by_hours(self):
        hours = []
        count= []

        self.mycursor.execute("""
        SELECT
        HOUR(`Time`) AS Booking_Hour,
        COUNT(*) AS Total_Bookings
        FROM uber
        GROUP BY HOUR(`Time`)
        ORDER BY Booking_Hour;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            hours.append(item[0])
            count.append(item[1])
        return hours, count

    def booking_by_pickup(self):
        location = []
        booking_count =[]

        self.mycursor.execute("""
            SELECT
                `Pickup Location`,
                COUNT(*) AS Total_Bookings
            FROM uber
            GROUP BY `Pickup Location`
            ORDER BY Total_Bookings DESC
            LIMIT 5;
            """)

        data = self.mycursor.fetchall()

        
        for item in data:
                    location.append(item[0])
                    booking_count.append(item[1])
        return location, booking_count

    def booking_by_month(self):
        month = []
        booking = []
         
        self.mycursor.execute("""
        SELECT
            MONTHNAME(`Date`) AS Booking_Month,
            COUNT(*) AS Total_Bookings
        FROM uber
        GROUP BY MONTH(`Date`), MONTHNAME(`Date`)
        ORDER BY MONTH(`Date`);
        """)
        data = self.mycursor.fetchall()
        for item in data:
           month.append(item[0])
           booking.append(item[1])
        return month, booking 

# obj= Overview()
# location, booking_count = obj.booking_by_pickup()
# print(location)
# print(booking_count)
