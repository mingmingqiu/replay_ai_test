# scheduler.py
from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime
from reporter import generate_report
from collector import collect_articles

def hourly_job():
    print("Collecting articles...")
    collect_articles()
    print("Generating report...")
    generate_report()

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(hourly_job, "interval", hours=1, next_run_time=datetime.now())
    scheduler.start()
    print("Scheduler started: running every hour.")
