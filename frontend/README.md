# Frontend — URL Shortener

Frontend application built using **Next.js** and **Tailwind CSS**.

It provides a dashboard and analytics visualization.

---

# Tech Stack

* Next.js
* React
* Tailwind CSS
* Axios
* Recharts

---

# Features

* URL creation UI
* Dashboard view of links
* Analytics charts
* Device statistics
* Responsive layout

---

# Folder Structure

```
frontend
│
├ app
│   ├ page.tsx
│   ├ dashboard
│   └ analytics
│
├ components
├ package.json
└ tailwind.config.js
```

---

# Environment Variables

Create `.env.local`

```
NEXT_PUBLIC_API=http://localhost:8000
```

---

# Installation

```
npm install
```

---

# Run Development Server

```
npm run dev
```

Open browser

```
http://localhost:3000
```

---

# Dashboard

Displays:

* Short URLs
* Original links
* Creation date
* Analytics button

---

# Analytics Page

Shows charts using **Recharts**

Charts include

* Total clicks
* Daily click trends
* Device distribution

---

# Production Build

```
npm run build
npm start
```

---

# Docker

```
docker build -t url-frontend .
docker run -p 3000:3000 url-frontend
```

---

# API Communication

All API calls go to the FastAPI backend using Axios.

Example

```
GET /links
GET /analytics/{code}
POST /shorten
```
