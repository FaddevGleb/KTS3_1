
TASK_1_QUERY = "SELECT flight_no, scheduled_arrival - scheduled_departure AS duration FROM flights ORDER BY duration ASK LIMIT 5;"

TASK_2_QUERY = """SELECT 
    flight_no,
    COUNT(*) AS count
FROM flights
GROUP BY flight_no
HAVING COUNT(*) < 50
ORDER BY count DESC
LIMIT 3;"""

TASK_3_QUERY = """SELECT COUNT(*) AS count
FROM flights f
JOIN airports_data d_dep ON f.departure_airport = d_dep.airport_code
JOIN airports_data d_arr ON f.arrival_airport = d_arr.airport_code
WHERE d_dep.timezone = d_arr.timezone;
"""

