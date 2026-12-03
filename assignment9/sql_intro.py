import sqlite3

conn = None 

def add_publisher(cursor, name):
    try: 
        cursor.execute(
            "INSERT INTO publishers (name) VALUES (?)",
            (name,)
        )
        print(f"{name} added successfully!")

    except sqlite3.IntegrityError:
        print(f"{name} already exists in the database.")

def add_magazine(cursor, name, publisher_name):
    try: 
        cursor.execute(
            "SELECT publisher_id FROM publishers WHERE name = ?",
            (publisher_name,)
        )

        result = cursor.fetchone()

        if result is None:
            print(f"Publisher {publisher_name} not found.")
            return

        publisher_id = result[0]

        cursor.execute(
            "INSERT INTO magazines (name, publisher_id) VALUES (?, ?)",
            (name, publisher_id)
        )

        print(f"{name} added successfully!")

    except sqlite3.IntegrityError:
        print(f"{name} already exists or violates a database constraints.")

    except sqlite3.Error as error:
        print(f"Database error: {error}") 

def add_subscriber(cursor, name, address):
    try:
        cursor.execute(
            """SELECT subscriber_id FROM subscribers
                WHERE name = ? AND address = ?""",
            (name, address)
        )

        existing_subscriber = cursor.fetchone()

        if existing_subscriber:
            print(f"{name} already exists at {address}.")
            return

        cursor.execute(
            """INSERT INTO subscribers (name, address)
               VALUES (?, ?)""",
            (name, address)
        )

        print(f"{name} added successfully!")

    except sqlite3.Error as error:
        print(f"Database error: {error}")

def add_subscription(cursor, subscriber_name, address,
                     magazine_name, expiration_date):
    try:
        cursor.execute(
            """SELECT subscriber_id FROM subscribers
               WHERE name = ? AND address = ?""",
            (subscriber_name, address)
        )
        subscriber = cursor.fetchone()

        cursor.execute(
            "SELECT magazine_id FROM magazines WHERE name = ?",
            (magazine_name,)
        )
        magazine = cursor.fetchone()

        if subscriber is None or magazine is None: 
            print("Subscriber or magazine not found.")
            return

        subscriber_id = subscriber[0]
        magazine_id = magazine[0]

        cursor.execute(
            """SELECT subscription_id FROM subscriptions 
               WHERE subscriber_id = ? AND magazine_id = ?""",
            (subscriber_id, magazine_id)
        )

        if cursor.fetchone():
            print("This subscription already exists.")
            return

        cursor.execute(
            """INSERT INTO subscriptions
               (subscriber_id, magazine_id, expiration_date)
               VALUES (?, ?, ?)""",
            (subscriber_id, magazine_id, expiration_date)
        )

        print("Subscription added successfully!")

    except sqlite3.Error as error: 
        print(f"Database error: {error}")

try: 
    conn = sqlite3.connect("../db/magazines.db")
    conn.execute("PRAGMA foreign_keys =1")

    print("Magazines database created succesfully!")

    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS publishers (
        publisher_id INTEGER PRIMARY KEY, 
        name TEXT NOT NULL UNIQUE
        )
    """)

    print("Publishers table created successfully!")

    cursor.execute("""
            CREATE TABLE IF NOT EXISTS magazines (
                magazine_id INTEGER PRIMARY KEY, 
                name TEXT NOT NULL UNIQUE, 
                publisher_id INTEGER NOT NULL, 
                FOREIGN KEY (publisher_id)
                REFERENCES publishers (publisher_id)
            )
        """)
    
    print("Magazines table created successfully!")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscribers (
            subscriber_id INTEGER PRIMARY KEY,
            name TEXT NOT NULL, 
            address TEXT NOT NULL
        )
    """)

    print("Subcribers table created successfully!")

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS subscriptions (
        subscription_id INTEGER PRIMARY KEY, 
        subscriber_id INTEGER NOT NULL,
        magazine_id INTEGER NOT NULL,
        expiration_date TEXT NOT NULL,
        FOREIGN KEY(subscriber_id)
            REFERENCES subscribers (subscriber_id)
        FOREIGN KEY(magazine_id)
            REFERENCES magazines (magazine_id)
        UNIQUE (subscriber_id, magazine_id)
        )
    """)

    print("Subscriptions table created successfully!")

    cursor.execute("""
        SELECT name FROM sqlite_master 
        WHERE type = 'table'
        ORDER BY name
    """)

    tables = cursor.fetchall()

    print("Tables in magazine.db:")
    for table in tables:
        print(table[0])

    add_publisher(cursor, "Green Earth Media")
    add_publisher(cursor, "Nature Publishing")
    add_publisher(cursor, "Tech Innovations Media")

    add_magazine(cursor, "Green Living", "Green Earth Media")
    add_magazine(cursor, "Wildlife Today", "Nature Publishing")
    add_magazine(cursor, "Future Technology", "Tech Innovations Media")

    cursor.execute("SELECT name FROM magazines ORDER BY name")

    magazines = cursor.fetchall()
    
    print("Magazines in our database:")
    for magazine in magazines: 
        print(magazine[0])

    add_subscriber(cursor, "Carlos Lopez", "123 Main St")
    add_subscriber(cursor, "Sofia Martinez", "456 Oak Ave")
    add_subscriber(cursor, "Jordan Smith", "789 Pine Rd")

    add_subscription(
        cursor, "Carlos Lopez", "123 Main St",
        "Green Living", "2027-12-31"
    )

    add_subscription(
        cursor, "Sofia Martinez", "456 Oak Ave", 
        "Wildlife Today", "2027-10-15"
        )

    add_subscription(
        cursor, "Jordan Smith", "789 Pine Rd",
        "Future Technology", "2027-08-20"
    )

    cursor.execute("""
        SELECT subscriber_id, name, address
        FROM subscribers
    """)

    subscribers = cursor.fetchall()

    print("\nAll subscribers:")
    for subscriber in subscribers:
        print(subscriber)

    cursor.execute("""
        SELECT magazines.name, publishers.name
        FROM magazines
        JOIN publishers 
            ON magazines.publisher_id = publishers.publisher_id
        WHERE publishers.name = ?
    """, ("Green Earth Media",))

    publisher_magazines = cursor.fetchall()

    print("\nMagazine published by Green Earth Media:")
    for magazine in publisher_magazines:
        print(magazine)

    conn.commit()


except sqlite3.Error as error:
    print(f"Database error: {error}")

finally: 
    if conn is not None:
        conn.close()
        print("Database connection closed:")