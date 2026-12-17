if __package__:
    from .db import db
else:
    from db import db


class Vehicle:
    def __init__(self):
        self.conn = db.conn
        self.mycursor = db.mycursor

    def customer_average_rating_by_vehicle_type(self):
        vehicle_type = []
        average_rating = []

        self.mycursor.execute("""
        SELECT
            `Vehicle Type`,
            AVG(`Customer Rating`) AS Average_Customer_Rating
        FROM uber
        GROUP BY `Vehicle Type`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            vehicle_type.append(item[0])
            average_rating.append(item[1])
        return vehicle_type, average_rating

    def driver_average_rating_by_vehicle_type(self):
        vehicle_type = []
        average_rating = []

        self.mycursor.execute("""
        SELECT
            `Vehicle Type`,
            AVG(`Driver Ratings`) AS Average_Driver_Rating
        FROM uber
        GROUP BY `Vehicle Type`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            vehicle_type.append(item[0])
            average_rating.append(item[1])
        return vehicle_type, average_rating

    def booking_count_by_vehicle_type(self):
        vehicle_type = []
        booking_count = []

        self.mycursor.execute("""
        SELECT
            `Vehicle Type`,
            COUNT(*) AS Booking_Count
        FROM uber
        GROUP BY `Vehicle Type`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            vehicle_type.append(item[0])
            booking_count.append(item[1])
        return vehicle_type, booking_count

    def average_ride_distance_by_vehicle_type(self):
        vehicle_type = []
        average_ride_distance = []

        self.mycursor.execute("""
        SELECT
            `Vehicle Type`,
            AVG(`Ride Distance`) AS Average_Ride_Distance
        FROM uber
        GROUP BY `Vehicle Type`;
        """)
        data = self.mycursor.fetchall()
        for item in data:
            vehicle_type.append(item[0])
            average_ride_distance.append(item[1])
        return vehicle_type, average_ride_distance
