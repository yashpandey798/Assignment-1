# Q1 - Inventory Report API

## What does it do?

Fetches all inventory report between two dates using FastAPI.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Framework | FastAPI |
| Database | Simulated DB (dict) |
| Validation | Pydantic |
| Server | Uvicorn |

---

## Folder Structure

```
q1_inventory/
├── main.py                   ← App entry point
├── requirements.txt          ← Dependencies
├── schemas/
│   └── inventory.py          ← API response format (Pydantic)
├── services/
│   └── inventory_service.py  ← Business logic (date filter query)
└── routers/
    └── inventory.py          ← API endpoint
```

## Step-by-Step Setup

### Step 1: Install Dependencies

```
pip install -r requirements.txt
```

### Step 2: Run Server

```
python -m uvicorn main:app --reload
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8000/docs
```

---

## Test API

### Endpoint

```
GET /api/getInventoryDetails?start_date=2024-01-01&end_date=2024-12-31
```

## Output Screenshots

![Q1 Output 1](screenshots/q1_output_1.png)
![Q1 Output 2](screenshots/q1_output_2.png)

---

# Q2 - Device Config Notification API

## What does it do?

When any device's `config_changed = True` (set by a batch job),
this API sends a JSON notification to the user.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Framework | FastAPI |
| Database | Simulated DB (dict) |
| Validation | Pydantic |
| Server | Uvicorn |

---

## Flow

```
Batch Job
   ↓
config_changed = TRUE
   ↓
GET /api/deviceConfigNotification
   ↓
Fetch devices where config_changed = True
   ↓
JSON Notification → Sent to user
```

---

## Folder Structure

```
q2_device_notification/
├── main.py                    ← App entry point
├── requirements.txt           ← Dependencies
├── schemas/
│   └── devices.py             ← Request/Response format (Pydantic)
├── services/
│   └── device_service.py      ← Business logic
└── routers/
    └── devices.py             ← API endpoint
```

---

## Step-by-Step Setup

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

### Step 2: Start the server

```
python -m uvicorn main:app --reload --port 8001
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8001/docs
```

---

## Test API

### Endpoint

```
GET /api/deviceConfigNotification
```

## Output Screenshots

![Q2 Output 1](screenshots/q2_output_1.png)
![Q2 Output 2](screenshots/q2_output_2.png)

---

# Q3 - Posts Pagination API

## Problem Statement

A social networking giant's API was timing out due to huge dataset.
`GET /getPostsUploaded` was fetching millions of rows at once — causing DB timeout.

## Solution

Cursor-based Pagination — fetch only the requested page of records using
`WHERE id > cursor ORDER BY id LIMIT page_size` instead of OFFSET.
This directly jumps to the right row using index — very fast on large tables.

---

## Tech Stack

| Layer | Technology |
| --- | --- |
| Framework | FastAPI |
| Database | Simulated DB (dict) |
| Optimization | Cursor-based Pagination |
| Validation | Pydantic |
| Server | Uvicorn |

---

## Folder Structure

```
q3_posts/
├── main.py                  ← App entry point
├── requirements.txt         ← Dependencies
├── schemas/
│   └── posts.py             ← Paginated response format
├── services/
│   └── posts_service.py     ← Cursor pagination logic
└── routers/
    └── posts.py             ← API endpoint
```

---

## Step-by-Step Setup

### Step 1: Install dependencies

```
pip install -r requirements.txt
```

### Step 2: Start the server

```
python -m uvicorn main:app --reload --port 8002
```

### Step 3: Open Swagger UI

```
http://127.0.0.1:8002/docs
```

---

## Test API

### Endpoint

```
GET /getPostsUploaded?cursor=0&page_size=20
```

## Output Screenshots

![Q3 Output 1](screenshots/q3_output_1.png)
![Q3 Output 2](screenshots/q3_output_2.png)
