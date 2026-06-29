# 🏨 Hotel Management Database System

A Python + SQLite hotel information management system with full CRUD operations, search, and reporting.

## Features
- Store hotel details: name, city, country, address, star rating, price, contact info
- Manage amenities for each hotel
- Search by city, country, star rating, or price
- Add, update, and delete hotels
- Summary report with statistics and top amenities

## Tech Stack
- **Python 3** — core logic and menu interface
- **SQLite3** — lightweight database (built into Python, no install needed)

## How to Run

```bash
python hotel_management.py
```

No extra libraries needed — SQLite3 is built into Python!

## Database Structure

**hotels** table:
| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| name | TEXT | Hotel name |
| city | TEXT | City |
| country | TEXT | Country |
| address | TEXT | Full address |
| stars | REAL | Rating (1.0 – 5.0) |
| price_per_night | REAL | Price in USD |
| phone | TEXT | Contact phone |
| email | TEXT | Contact email |

**amenities** table:
| Column | Type | Description |
|---|---|---|
| id | INTEGER | Auto-increment primary key |
| hotel_id | INTEGER | Foreign key → hotels.id |
| amenity | TEXT | Amenity name (e.g. "Free WiFi") |

## SQL Queries Used
- `SELECT` with `WHERE`, `LIKE`, `ORDER BY`, `GROUP BY`
- `INSERT`, `UPDATE`, `DELETE`
- `COUNT`, `AVG`, `ROUND` aggregate functions
- `JOIN` via foreign key relationship
- `ON DELETE CASCADE` for referential integrity

## Sample Output

```
╔══════════════════════════════╗
║  HOTEL MANAGEMENT SYSTEM     ║
╠══════════════════════════════╣
║  1. View all hotels          ║
║  2. Search hotels            ║
║  3. Add new hotel            ║
║  4. Update hotel price       ║
║  5. Delete a hotel           ║
║  6. Summary report           ║
║  7. Exit                     ║
╚══════════════════════════════╝
```
