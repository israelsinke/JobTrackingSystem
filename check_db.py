import sqlite3


def show_all_jobs():
    # 1. חיבור לקובץ ה-Database
    conn = sqlite3.connect('jobs_israel.db')
    cursor = conn.cursor()

    # 2. הרצת פקודת SQL לשליפת כל הנתונים
    # אנחנו נמיין לפי התאריך הכי חדש
    cursor.execute("SELECT id, title, company, date_found FROM jobs ORDER BY date_found DESC")

    rows = cursor.fetchall()

    # 3. הדפסת הנתונים בצורה יפה
    print(f"{'ID':<4} | {'תפקיד':<30} | {'חברה':<20} | {'תאריך סריקה'}")
    print("-" * 80)

    for row in rows:
        print(f"{row[0]:<4} | {row[1]:<30} | {row[2]:<20} | {row[3]}")

    # 4. סגירת החיבור
    conn.close()


if __name__ == "__main__":
    show_all_jobs()