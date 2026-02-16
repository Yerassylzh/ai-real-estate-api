import requests
import os
from dotenv import load_dotenv

load_dotenv()

BASE_URL = "http://localhost:8000"
AUTH_TOKEN = os.getenv("API_AUTH_TOKEN", "real-estate-voice-ai-2026")


def test_sheets():
    sheet_id = input("sheet_id: ")
    url = f"{BASE_URL}/api/sheets?sheet_id={sheet_id}"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    response = requests.get(url, headers=headers, timeout=30)
    data = response.json()
    print(f"Success: {data.get('success')}")
    print(f"Data preview: {data.get('data')[:200]}..." if len(data.get('data', '')) > 200 else f"Data: {data.get('data')}")


def test_document():
    document_id = input("document_id: ")
    url = f"{BASE_URL}/api/document?document_id={document_id}"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    response = requests.get(url, headers=headers, timeout=30)
    data = response.json()
    print(f"Success: {data.get('success')}")
    print(f"Data preview: {data.get('data')[:200]}..." if len(data.get('data', '')) > 200 else f"Data: {data.get('data')}")


def test_calendar_book():
    date = input("date (YYYY-MM-DD): ")
    time = input("time (HH:MM): ")
    duration = input("duration_minutes (default 60): ") or "60"
    name = input("client_name: ")
    phone = input("client_phone (optional): ") or None
    address = input("property_address (optional): ") or None
    notes = input("notes (optional): ") or None
    
    url = f"{BASE_URL}/api/calendar/book"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    data = {
        "date": date,
        "time": time,
        "duration_minutes": int(duration),
        "client_name": name,
        "client_phone": phone,
        "property_address": address,
        "notes": notes
    }
    response = requests.post(url, json=data, headers=headers, timeout=30)
    print(response.text)


def test_add_lead():
    sheet_id = input("sheet_id: ")
    phone = input("phone: ")
    name = input("name: ")
    email = input("email: ")
    interest = input("interest: ")
    budget = input("budget: ")
    status = input("status: ")
    summary = input("summary: ")
    
    url = f"{BASE_URL}/api/sheets/leads?sheet_id={sheet_id}"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    data = {
        "phone": phone,
        "name": name,
        "email": email,
        "interest": interest,
        "budget": budget,
        "status": status,
        "summary": summary
    }
    response = requests.post(url, json=data, headers=headers, timeout=30)
    print(response.text)


def test_calendar_list():
    max_results = input("max_results (default 10): ") or "10"
    days_ahead = input("days_ahead (default 7): ") or "7"
    
    url = f"{BASE_URL}/api/calendar/events?max_results={max_results}&days_ahead={days_ahead}"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    response = requests.get(url, headers=headers, timeout=30)
    print(response.text)


def test_calendar_cancel():
    event_id = input("event_id: ")
    url = f"{BASE_URL}/api/calendar/cancel/{event_id}"
    headers = {"Authorization": f"Bearer {AUTH_TOKEN}"}
    response = requests.delete(url, headers=headers, timeout=30)
    print(response.text)


print("1. Sheets")
print("2. Document")
print("3. Calendar - Book")
print("4. Calendar - List Events")
print("5. Calendar - Cancel")
print("6. Add Lead to Sheet")
choice = input("Choice: ")

if choice == "1":
    test_sheets()
elif choice == "2":
    test_document()
elif choice == "3":
    test_calendar_book()
elif choice == "4":
    test_calendar_list()
elif choice == "5":
    test_calendar_cancel()
elif choice == "6":
    test_add_lead()
