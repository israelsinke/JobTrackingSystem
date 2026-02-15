import sqlite3
import time
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from webdriver_manager.chrome import ChromeDriverManager


# --- שלב 1: פונקציה להקמת בסיס הנתונים ---
def setup_database():
    conn = sqlite3.connect('jobs_israel.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            company TEXT,
            date_found TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            UNIQUE(title, company)
        )
    ''')
    conn.commit()
    conn.close()
    print("Database ready!")


# --- שלב 2: הפונקציה ששומרת נתונים (מה ששאלת עליו) ---
def save_to_db(title, company):
    conn = sqlite3.connect('jobs_israel.db')
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO jobs (title, company) VALUES (?, ?)", (title, company))
        conn.commit()
    except sqlite3.IntegrityError:
        # המשרה כבר קיימת - לא עושים כלום
        pass
    finally:
        conn.close()


# --- שלב 3: הפונקציה הראשית של הסריקה ---
def get_jobs_with_selenium():
    setup_database()  # מפעילים את הקמת ה-DB לפני שמתחילים

    chrome_options = Options()
    # chrome_options.add_argument("--headless") # אפשר להפעיל כשזה עובד חלק
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=chrome_options)

    url = "https://www.drushim.co.il/jobs/search/python/"

    try:
        print("פותח דפדפן...")
        driver.get(url)
        time.sleep(5)

        job_elements = driver.find_elements(By.CLASS_NAME, "job-item-main")
        print(f"מצאתי {len(job_elements)} אלמנטים.")

        for job in job_elements:
            try:
                # חילוץ הטקסט בשיטה הרחבה שדיברנו עליה
                all_text = job.get_attribute('innerText').split('\n')
                clean_text = [t.strip() for t in all_text if len(t.strip()) > 1]

                if clean_text:
                    title = clean_text[0]
                    company = clean_text[1] if len(clean_text) > 1 else "חברה לא ידועה"

                    # --- הנה זה נכנס! ---
                    # אנחנו קוראים לפונקציית השמירה ומעבירים לה את המידע שמצאנו
                    save_to_db(title, company)
                    print(f"✅ נשמר ב-DB: {title} | {company}")

            except Exception as e:
                continue

    finally:
        driver.quit()
        print("הסריקה הסתיימה והדפדפן נסגר.")


if __name__ == "__main__":
    get_jobs_with_selenium()