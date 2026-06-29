"""
Hotel Management Database System
=================================
Built with Python and SQLite.
Stores hotel details: ratings, amenities, addresses.
Supports add / search / update / delete / report operations.
"""

import sqlite3
import os


# ──────────────────────────────────────────────
#  DATABASE SETUP
# ──────────────────────────────────────────────

def create_connection(db_file="hotels.db"):
    """Create or connect to the SQLite database."""
    conn = sqlite3.connect(db_file)
    conn.row_factory = sqlite3.Row          # allows column-name access
    return conn


def create_tables(conn):
    """Create hotels and amenities tables if they don't exist."""
    conn.executescript("""
        CREATE TABLE IF NOT EXISTS hotels (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            name        TEXT    NOT NULL,
            city        TEXT    NOT NULL,
            country     TEXT    NOT NULL,
            address     TEXT    NOT NULL,
            stars       REAL    NOT NULL CHECK(stars BETWEEN 1 AND 5),
            price_per_night REAL NOT NULL,
            phone       TEXT,
            email       TEXT
        );

        CREATE TABLE IF NOT EXISTS amenities (
            id          INTEGER PRIMARY KEY AUTOINCREMENT,
            hotel_id    INTEGER NOT NULL,
            amenity     TEXT    NOT NULL,
            FOREIGN KEY (hotel_id) REFERENCES hotels(id) ON DELETE CASCADE
        );
    """)
    conn.commit()


# ──────────────────────────────────────────────
#  SEED DATA
# ──────────────────────────────────────────────

SAMPLE_HOTELS = [
    {
        "name": "Grand Palace Hotel",
        "city": "Paris", "country": "France",
        "address": "12 Rue de Rivoli, Paris 75001",
        "stars": 5, "price_per_night": 450.0,
        "phone": "+33-1-4260-0000", "email": "info@grandpalace.fr",
        "amenities": ["Free WiFi", "Swimming Pool", "Spa", "Restaurant", "Gym", "Parking"]
    },
    {
        "name": "Sunset Beach Resort",
        "city": "Miami", "country": "USA",
        "address": "500 Ocean Drive, Miami Beach, FL 33139",
        "stars": 4, "price_per_night": 280.0,
        "phone": "+1-305-555-0101", "email": "reservations@sunsetbeach.com",
        "amenities": ["Free WiFi", "Beach Access", "Pool", "Bar", "Room Service"]
    },
    {
        "name": "Tokyo Sky Inn",
        "city": "Tokyo", "country": "Japan",
        "address": "3-1 Shinjuku, Tokyo 160-0022",
        "stars": 4, "price_per_night": 195.0,
        "phone": "+81-3-5321-0000", "email": "contact@tokyoskyinn.jp",
        "amenities": ["Free WiFi", "Restaurant", "Laundry", "Airport Shuttle"]
    },
    {
        "name": "Desert Rose Hotel",
        "city": "Dubai", "country": "UAE",
        "address": "Sheikh Zayed Road, Dubai 00000",
        "stars": 5, "price_per_night": 600.0,
        "phone": "+971-4-555-0200", "email": "stay@desertrose.ae",
        "amenities": ["Free WiFi", "Pool", "Spa", "Gym", "Restaurant", "Bar", "Concierge"]
    },
    {
        "name": "Cozy Corner B&B",
        "city": "London", "country": "UK",
        "address": "22 Baker Street, London W1U 3BX",
        "stars": 3, "price_per_night": 110.0,
        "phone": "+44-20-7946-0000", "email": "hello@cozycorner.co.uk",
        "amenities": ["Free WiFi", "Breakfast Included", "Garden"]
    },
    {
        "name": "Mountain View Lodge",
        "city": "Zurich", "country": "Switzerland",
        "address": "Bahnhofstrasse 10, 8001 Zurich",
        "stars": 4, "price_per_night": 320.0,
        "phone": "+41-44-555-0300", "email": "lodge@mountainview.ch",
        "amenities": ["Free WiFi", "Ski Storage", "Restaurant", "Fireplace Lounge", "Parking"]
    },
    {
        "name": "Harbour Lights Hotel",
        "city": "Sydney", "country": "Australia",
        "address": "1 Circular Quay East, Sydney NSW 2000",
        "stars": 4, "price_per_night": 240.0,
        "phone": "+61-2-9256-1111", "email": "info@harbourlights.com.au",
        "amenities": ["Free WiFi", "Harbour View", "Pool", "Gym", "Restaurant"]
    },
    {
        "name": "Casa Bella",
        "city": "Rome", "country": "Italy",
        "address": "Via Veneto 27, Rome 00187",
        "stars": 3, "price_per_night": 130.0,
        "phone": "+39-06-555-0400", "email": "info@casabella.it",
        "amenities": ["Free WiFi", "Breakfast Included", "Rooftop Terrace"]
    },
]


def seed_data(conn):
    """Insert sample hotels if the table is empty."""
    count = conn.execute("SELECT COUNT(*) FROM hotels").fetchone()[0]
    if count > 0:
        return

    for h in SAMPLE_HOTELS:
        cur = conn.execute(
            """INSERT INTO hotels (name, city, country, address, stars, price_per_night, phone, email)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
            (h["name"], h["city"], h["country"], h["address"],
             h["stars"], h["price_per_night"], h["phone"], h["email"])
        )
        hotel_id = cur.lastrowid
        for amenity in h["amenities"]:
            conn.execute(
                "INSERT INTO amenities (hotel_id, amenity) VALUES (?, ?)",
                (hotel_id, amenity)
            )
    conn.commit()
    print("✅ Sample data loaded.\n")


# ──────────────────────────────────────────────
#  CRUD OPERATIONS
# ──────────────────────────────────────────────

def add_hotel(conn):
    """Interactively add a new hotel."""
    print("\n── ADD NEW HOTEL ──")
    name    = input("Hotel name        : ").strip()
    city    = input("City              : ").strip()
    country = input("Country           : ").strip()
    address = input("Full address      : ").strip()
    stars   = float(input("Star rating (1-5) : "))
    price   = float(input("Price per night ($): "))
    phone   = input("Phone (optional)  : ").strip()
    email   = input("Email (optional)  : ").strip()

    cur = conn.execute(
        """INSERT INTO hotels (name, city, country, address, stars, price_per_night, phone, email)
           VALUES (?, ?, ?, ?, ?, ?, ?, ?)""",
        (name, city, country, address, stars, price, phone or None, email or None)
    )
    hotel_id = cur.lastrowid

    amenity_input = input("Amenities (comma-separated): ").strip()
    if amenity_input:
        for a in amenity_input.split(","):
            conn.execute("INSERT INTO amenities (hotel_id, amenity) VALUES (?, ?)",
                         (hotel_id, a.strip()))
    conn.commit()
    print(f"✅ Hotel '{name}' added with ID {hotel_id}.")


def view_all_hotels(conn):
    """Display all hotels in a formatted table."""
    rows = conn.execute(
        "SELECT id, name, city, country, stars, price_per_night FROM hotels ORDER BY stars DESC"
    ).fetchall()

    if not rows:
        print("No hotels found.")
        return

    print("\n" + "─" * 75)
    print(f"{'ID':<4} {'Name':<25} {'City':<12} {'Country':<12} {'Stars':<6} {'Price/Night':>10}")
    print("─" * 75)
    for r in rows:
        stars_str = "★" * int(r["stars"]) + ("½" if r["stars"] % 1 else "")
        print(f"{r['id']:<4} {r['name']:<25} {r['city']:<12} {r['country']:<12} "
              f"{stars_str:<6} ${r['price_per_night']:>9.2f}")
    print("─" * 75)
    print(f"  Total hotels: {len(rows)}\n")


def search_hotels(conn):
    """Search hotels by city, country, or minimum star rating."""
    print("\n── SEARCH HOTELS ──")
    print("1) By city")
    print("2) By country")
    print("3) By minimum star rating")
    print("4) By maximum price per night")
    choice = input("Choose (1-4): ").strip()

    if choice == "1":
        city = input("Enter city: ").strip()
        rows = conn.execute(
            "SELECT * FROM hotels WHERE city LIKE ?", (f"%{city}%",)
        ).fetchall()
    elif choice == "2":
        country = input("Enter country: ").strip()
        rows = conn.execute(
            "SELECT * FROM hotels WHERE country LIKE ?", (f"%{country}%",)
        ).fetchall()
    elif choice == "3":
        min_stars = float(input("Minimum stars: "))
        rows = conn.execute(
            "SELECT * FROM hotels WHERE stars >= ? ORDER BY stars DESC", (min_stars,)
        ).fetchall()
    elif choice == "4":
        max_price = float(input("Maximum price per night ($): "))
        rows = conn.execute(
            "SELECT * FROM hotels WHERE price_per_night <= ? ORDER BY price_per_night", (max_price,)
        ).fetchall()
    else:
        print("Invalid choice.")
        return

    if not rows:
        print("No hotels found.")
        return

    for r in rows:
        amenities = conn.execute(
            "SELECT amenity FROM amenities WHERE hotel_id = ?", (r["id"],)
        ).fetchall()
        amenity_list = ", ".join(a["amenity"] for a in amenities)
        print(f"\n  🏨 {r['name']} ({r['stars']}★)  —  ${r['price_per_night']:.2f}/night")
        print(f"     📍 {r['address']}, {r['city']}, {r['country']}")
        print(f"     📞 {r['phone'] or 'N/A'}   ✉️  {r['email'] or 'N/A'}")
        print(f"     ✅ Amenities: {amenity_list or 'None listed'}")


def update_price(conn):
    """Update the price per night for a hotel."""
    view_all_hotels(conn)
    hotel_id  = int(input("Enter Hotel ID to update: "))
    new_price = float(input("New price per night ($): "))
    conn.execute("UPDATE hotels SET price_per_night = ? WHERE id = ?", (new_price, hotel_id))
    conn.commit()
    print("✅ Price updated.")


def delete_hotel(conn):
    """Delete a hotel by ID."""
    view_all_hotels(conn)
    hotel_id = int(input("Enter Hotel ID to delete: "))
    conn.execute("DELETE FROM hotels WHERE id = ?", (hotel_id,))
    conn.commit()
    print("✅ Hotel deleted.")


def summary_report(conn):
    """Print a statistical summary of all hotels."""
    print("\n══════════════════════════════════")
    print("       HOTEL DATABASE REPORT      ")
    print("══════════════════════════════════")

    total    = conn.execute("SELECT COUNT(*) FROM hotels").fetchone()[0]
    avg_star = conn.execute("SELECT ROUND(AVG(stars),2) FROM hotels").fetchone()[0]
    avg_price= conn.execute("SELECT ROUND(AVG(price_per_night),2) FROM hotels").fetchone()[0]
    cheapest = conn.execute("SELECT name, price_per_night FROM hotels ORDER BY price_per_night LIMIT 1").fetchone()
    priciest = conn.execute("SELECT name, price_per_night FROM hotels ORDER BY price_per_night DESC LIMIT 1").fetchone()

    print(f"  Total hotels     : {total}")
    print(f"  Average rating   : {avg_star} ★")
    print(f"  Average price    : ${avg_price}/night")
    print(f"  Most affordable  : {cheapest['name']} (${cheapest['price_per_night']:.2f})")
    print(f"  Most expensive   : {priciest['name']} (${priciest['price_per_night']:.2f})")

    print("\n  Hotels by country:")
    rows = conn.execute(
        "SELECT country, COUNT(*) as cnt FROM hotels GROUP BY country ORDER BY cnt DESC"
    ).fetchall()
    for r in rows:
        print(f"    {r['country']:<15} {r['cnt']} hotel(s)")

    print("\n  Top amenities:")
    rows = conn.execute(
        "SELECT amenity, COUNT(*) as cnt FROM amenities GROUP BY amenity ORDER BY cnt DESC LIMIT 5"
    ).fetchall()
    for r in rows:
        print(f"    {r['amenity']:<20} {r['cnt']} hotel(s)")
    print("══════════════════════════════════\n")


# ──────────────────────────────────────────────
#  MAIN MENU
# ──────────────────────────────────────────────

def main():
    conn = create_connection()
    create_tables(conn)
    seed_data(conn)

    while True:
        print("\n╔══════════════════════════════╗")
        print("║  HOTEL MANAGEMENT SYSTEM     ║")
        print("╠══════════════════════════════╣")
        print("║  1. View all hotels          ║")
        print("║  2. Search hotels            ║")
        print("║  3. Add new hotel            ║")
        print("║  4. Update hotel price       ║")
        print("║  5. Delete a hotel           ║")
        print("║  6. Summary report           ║")
        print("║  7. Exit                     ║")
        print("╚══════════════════════════════╝")

        choice = input("Choose an option (1-7): ").strip()

        if   choice == "1": view_all_hotels(conn)
        elif choice == "2": search_hotels(conn)
        elif choice == "3": add_hotel(conn)
        elif choice == "4": update_price(conn)
        elif choice == "5": delete_hotel(conn)
        elif choice == "6": summary_report(conn)
        elif choice == "7":
            print("Goodbye! 👋")
            conn.close()
            break
        else:
            print("Invalid choice. Please enter 1–7.")


if __name__ == "__main__":
    main()
