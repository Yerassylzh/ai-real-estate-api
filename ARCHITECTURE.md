# System Architecture

## Overview

The Real Estate Voice AI API is a **modular FastAPI backend** that connects your Voiceflow voice agent to Google services (Sheets, Docs, Calendar) for managing real estate data and appointments.

## High-Level Architecture

```
┌─────────────────┐
│  Voiceflow      │
│  Voice Agent    │
└────────┬────────┘
         │ HTTP Requests
         │ (Bearer Token Auth)
         │
┌────────▼────────────────────────────────────────┐
│                                                  │
│          FastAPI Backend (This API)              │
│                                                  │
│  ┌──────────────────────────────────────────┐   │
│  │         Router Layer                     │   │
│  │  • Sheets Router                         │   │
│  │  • Documents Router                      │   │
│  │  • Calendar Router                       │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
│  ┌────────────▼─────────────────────────────┐   │
│  │        Service Layer                     │   │
│  │  • Sheets Service (fetch CSV)            │   │
│  │  • Docs Service (fetch text)             │   │
│  │  • Calendar Service (CRUD bookings)      │   │
│  └────────────┬─────────────────────────────┘   │
│               │                                  │
└───────────────┼──────────────────────────────────┘
                │
    ┌───────────┴────────────┐
    │                        │
┌───▼────────┐  ┌───────────▼────────┐
│  Google    │  │  Google Calendar   │
│  Drive     │  │  API               │
│  (Sheets,  │  │  (Service Account) │
│   Docs)    │  │                    │
└────────────┘  └────────────────────┘
```

## Core Components

### 1. **Router Layer** (HTTP Interface)
- **Purpose:** Handle incoming HTTP requests
- **Responsibility:** Validate input, call services, return responses
- **Files:** `app/routers/*.py`

### 2. **Service Layer** (Business Logic)
- **Purpose:** Implement core functionality
- **Responsibility:** API calls, data processing, error handling
- **Files:** `app/services/*.py`

### 3. **Authentication Layer**
- **Purpose:** Secure API access
- **How:** Bearer token verification on every request
- **File:** `app/dependencies.py`

### 4. **Configuration**
- **Purpose:** Centralize settings
- **Source:** Environment variables (`.env` file)
- **File:** `app/config.py`

## Data Flow

### Example: Booking an Appointment

```
1. Voiceflow sends POST /api/calendar/book
   ↓
2. API verifies Bearer token
   ↓
3. Calendar Router receives request
   ↓
4. Calendar Service:
   - Authenticates with Google (service account)
   - Creates calendar event
   - Returns event details
   ↓
5. Response sent back to Voiceflow
   {
     "success": true,
     "event_id": "abc123",
     "event_link": "https://..."
   }
```

## Security Model

### Authentication Flow
```
Client Request
    ↓
Bearer Token Check → ✗ Invalid → 401 Unauthorized
    ↓ Valid
Service Layer → Google APIs
    ↓
Response
```

### Credentials Management
- **API Token:** Environment variable
- **Google Service Account:** JSON in environment variable (production) or file (local)
- **Never committed to Git:** Protected by `.gitignore`

## Google Integration

### Sheets & Docs
- **Method:** Public URL access
- **Auth:** None required (public files)
- **Format:** CSV (Sheets), Plain text (Docs)

### Calendar
- **Method:** Service Account
- **Auth:** OAuth 2.0 with service account credentials
- **Permissions:** Calendar shared with service account email

## Scalability Design

### Why Modular Architecture?

**Easy Feature Addition:**
```
New Feature = New Service + New Router
```

**Example - Adding Property Search:**
1. Create `property_service.py` (business logic)
2. Create `property.py` router (HTTP endpoints)
3. Register router in `main.py`
4. Done!

### Separation Ensures:
- **Testability:** Services can be unit tested independently
- **Maintainability:** Changes isolated to specific modules
- **Clarity:** Clear responsibility for each component

## Deployment Architecture

### Development
```
Local Machine
    ├── Python virtual environment
    ├── Local credentials file
    └── Local .env configuration
```

### Production (Render/Cloud)
```
Cloud Platform
    ├── Environment variables (all config)
    ├── No files (stateless)
    └── Auto-scaling capability
```

## Technology Stack

- **Framework:** FastAPI (async, high performance)
- **Server:** Uvicorn (ASGI server)
- **Google APIs:** google-api-python-client
- **HTTP Client:** httpx (async requests)
- **Config:** python-dotenv

## Performance Characteristics

- **Async Operations:** Non-blocking I/O for concurrent requests
- **Stateless:** No server-side sessions, horizontally scalable
- **Fast:** FastAPI benchmarks among fastest Python frameworks
- **Lightweight:** Minimal dependencies, small container size

## Extension Points

Want to add new features? Here's where:

| Feature | Add Service To | Add Router To | Register In |
|---------|---------------|---------------|-------------|
| Property Search | `app/services/` | `app/routers/` | `main.py` |
| SMS Notifications | `app/services/` | `app/routers/` | `main.py` |
| Database Storage | `app/services/` | (reuse existing) | `config.py` |
| Email Integration | `app/services/` | `app/routers/` | `main.py` |

Each new feature follows the same pattern: **Service → Router → Register**
