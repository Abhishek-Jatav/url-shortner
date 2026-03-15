# URL Shortener Platform

A full-stack **URL shortening platform** with analytics, custom aliases, QR codes, caching, and an admin dashboard.

Built using a modern scalable architecture with:

* FastAPI backend
* Next.js frontend
* MongoDB database
* Redis caching
* Docker containerization

---

# Features

### Core Features

* Short URL generation
* Custom alias support
* Password-protected links
* Link expiration
* QR code generation

### Analytics

* Total click tracking
* Device detection
* Browser detection
* Click timestamp logging

### Dashboard

* View all created links
* Analytics visualization
* Link management

### Performance

* Redis caching for fast redirects

---

# Tech Stack

Backend

* FastAPI
* MongoDB
* Redis
* PyMongo

Frontend

* Next.js
* Tailwind CSS
* Recharts

Infrastructure

* Docker
* Docker Compose

---

# Project Architecture

```
Browser
   ↓
Next.js Frontend
   ↓
FastAPI Backend
   ↓
Redis Cache
   ↓
MongoDB Atlas
```

---

# Project Structure

```
urlShortner
│
├ backend
│   ├ app
│   ├ requirements.txt
│   └ Dockerfile
│
├ frontend
│   ├ app
│   ├ package.json
│   └ Dockerfile
│
└ docker-compose.yml
```

---

# Running the Project

## Option 1 — Local Development

Backend

```
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend

```
cd frontend
npm install
npm run dev
```

---

## Option 2 — Docker (Recommended)

```
docker compose up --build
```

Services will start:

Backend
http://localhost:8000

Frontend
http://localhost:3000

---

# API Endpoints

Create Short URL

```
POST /shorten
```

Redirect

```
GET /{short_code}
```

Analytics

```
GET /analytics/{code}
GET /analytics/{code}/daily
GET /analytics/{code}/devices
```

Dashboard Links

```
GET /links
```

---

# Example Workflow

1. User submits URL
2. Backend generates short code
3. Short link stored in MongoDB
4. Redirect served through backend
5. Analytics stored in database

---

# Future Improvements

* Rate limiting
* Authentication
* User accounts
* Link management UI
* Global CDN caching

---

# Author

Abhishek
