# Real Estate Voice AI API

FastAPI backend for Voiceflow real estate voice AI agent.

## Quick Start

```bash
pip install -r requirements.txt
uvicorn main:app --reload
```

API runs at: `http://localhost:8000`

## Authentication

All requests require Bearer token authentication:

```bash
Authorization: Bearer your-token-here
```

Set `API_AUTH_TOKEN` in `.env` file.

## Voiceflow Compatibility

**String Integers:** Voiceflow sends all numbers as strings. All integer parameters (`duration_minutes`, `max_results`, `days_ahead`) accept both string and integer values:

```json
{
  "duration_minutes": 60,     // ✅ Works
  "duration_minutes": "60"    // ✅ Also works (auto-converted)
}
```

**For developers:** See [VOICEFLOW_INTEGRATION.md](VOICEFLOW_INTEGRATION.md) for detailed guide on using the reusable utilities.

## API Endpoints

### 📊 Google Sheets - Get CSV Data

**GET** `/api/sheets?sheet_id={id}`

Fetches Google Sheets data as CSV.

**Response:**
```json
{
  "success": true,
  "data": "Name,Email,Phone\nJohn Doe,john@example.com,+1234567890\n..."
}
```

---

### 📝 Google Sheets - Add Lead

**POST** `/api/sheets/leads?sheet_id={id}`

Appends lead data to Google Sheets.

**Request Body:**
```json
{
  "phone": "+1234567890",
  "name": "John Doe",
  "email": "john@example.com",
  "interest": "oak-lane",
  "budget": "$350k",
  "status": "WARM",
  "summary": "Interested in viewing this weekend"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Lead John Doe added to sheet",
  "row_number": 1
}
```

**Note:** Sheet must be shared with service account (Editor permission).

---

### 📄 Google Docs - Get Text

**GET** `/api/document?document_id={id}`

Fetches Google Docs content as plain text.

**Response:**
```json
{
  "success": true,
  "data": "Document content goes here..."
}
```

---

### 📅 Calendar - Book Appointment

**POST** `/api/calendar/book`

Creates a calendar booking.

**Request Body:**
```json
{
  "date": "2026-03-15",
  "time": "14:00",
  "duration_minutes": 60,
  "client_name": "John Doe",
  "client_phone": "+1234567890",
  "property_address": "123 Main St",
  "notes": "First-time buyer"
}
```

**Response:**
```json
{
  "success": true,
  "message": "Booking created successfully",
  "event_id": "abc123",
  "event_link": "https://calendar.google.com/..."
}
```

---

### 📅 Calendar - List Events

**GET** `/api/calendar/events?max_results=10&days_ahead=7`

Gets upcoming calendar events (minimal info for AI).

**Response:**
```json
{
  "events": [
    {
      "start_time": "2026-03-15T14:00:00+05:00",
      "duration_minutes": 60
    },
    {
      "start_time": "2026-03-16T10:00:00+05:00",
      "duration_minutes": 90
    }
  ],
  "count": 2
}
```

**Note:** Returns only time and duration to minimize token usage for AI processing.

## Configuration

Edit `.env`:

```env
API_AUTH_TOKEN=your-secret-token
CALENDAR_ID=primary
TIMEZONE=Asia/Almaty
```

**Timezone Examples:** `UTC`, `America/New_York`, `Europe/London`, `Asia/Dubai`, `Asia/Almaty`

## Google API Setup

### For Reading (Sheets & Docs)
Make files publicly accessible: Share → Anyone with link → Viewer

### For Writing (Calendar & Sheets Leads)
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create project and enable APIs:
   - Google Calendar API
   - Google Sheets API
3. Create service account and download credentials JSON
4. Share resources with service account email (Editor permission):
   - Calendar: Share calendar
   - Sheets: Share specific sheet

See `RENDER_DEPLOY.md` for detailed production setup.

## Production Deployment

See `RENDER_DEPLOY.md` for Render deployment guide.

**Key points:**
- Use environment variables for credentials (don't upload JSON files)
- Set `GOOGLE_CREDENTIALS_JSON` with full JSON content
- Ensure all APIs are enabled in Google Cloud Console

## Interactive Documentation

- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## Support

For architecture details, see `ARCHITECTURE.md`
