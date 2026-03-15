# Backend — URL Shortener

The backend is built using **FastAPI** and follows a **Clean Architecture structure**.

It handles:

* URL shortening
* Redirect logic
* Analytics tracking
* Redis caching
* MongoDB storage

---

# Tech Stack

* FastAPI
* PyMongo
* Redis
* Passlib
* Python-Dotenv
* Uvicorn

---

# Folder Structure

```
backend
│
├ app
│   ├ domain
│   │   └ models
│   │
│   ├ application
│   │   └ use_cases
│   │
│   ├ infrastructure
│   │   ├ database
│   │   └ repositories
│   │
│   └ interfaces
│       └ api
│
├ requirements.txt
└ main.py
```

---

# Environment Variables

Create `.env`

```
MONGO_URL=your_mongodb_connection
REDIS_HOST=localhost
REDIS_PORT=6379
```

---

# Installation

```
pip install -r requirements.txt
```

---

# Running Server

```
uvicorn app.main:app --reload
```

Server runs at

```
http://localhost:8000
```

---

# API Documentation

FastAPI automatically provides docs.

Swagger UI

```
http://localhost:8000/docs
```

ReDoc

```
http://localhost:8000/redoc
```

---

# Key Features

### URL Shortening

```
POST /shorten
```

### Redirect

```
GET /{short_code}
```

### Analytics

```
GET /analytics/{code}
GET /analytics/{code}/daily
GET /analytics/{code}/devices
```

### Dashboard Links

```
GET /links
```

---

# Redis Caching

Redirect requests are cached to reduce database queries.

Flow

```
Request → Redis cache → MongoDB fallback
```

---

# Running with Docker

```
docker build -t url-backend .
docker run -p 8000:8000 url-backend
```

---

# Notes

MongoDB Atlas is used for persistent storage.

Redis improves redirect speed and scalability.
