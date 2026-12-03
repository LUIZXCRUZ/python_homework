import sqlite3 
import pandas as pd 

with sqlite3.connect("../db/lesson.db") as conn:

    query = """
        SELECT customer_name, country
        FROM customers
        ORDER BY customer_name ASC
        LIMIT 5
    """

    df = pd.read_sql_query(query, conn)

    print(df)

conn.close()

weather_df = pd.DataFrame({
    "city": ["San Jose", "Seattle", "Denver"],
    "temperature": [65, 49, 38]
})

with sqlite3.connect("../db/lesson9_weather_practice.db") as conn:
    weather_df.to_sql(
        "weather",
        conn,
        if_exists="replace",
        index=False
    )

    print("Weather data saved to SQLite!")

    saved_weather = pd.read_sql_query(
        "SELECT * FROM weather",
        conn
    )

    print(saved_weather)