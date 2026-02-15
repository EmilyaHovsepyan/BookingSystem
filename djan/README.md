# 🏟️ Booking System – Court Reservation Platform

A full-featured sports court booking platform built with **Django**.  
The system allows users to register, manage accounts, view available courts, and book time slots through an automated reservation engine.

---

## 🚀 Features

### 🔐 Authentication & User Accounts
- User registration & login
- Secure authentication using Django Auth
- Personal booking history
- Profile management

### 📅 Smart Booking System
- View available courts
- Select date and preferred time slot
- Automatic availability validation
- Prevents double-booking
- Real-time booking confirmation

### ⚙️ Automated Reservation Logic
- System checks if a court is available for the selected time
- Automatically assigns an available court
- Rejects booking if no courts are free
- Ensures booking integrity

### 📩 Telegram Notifications
- Instant booking confirmation via Telegram Bot
- Real-time user notifications

### 🏟️ Court Management
- Detailed court pages
- Court location & description
- Pricing and availability overview

### ⭐ Review System
- Users can leave reviews
- Rating and feedback functionality

---

## 🛠️ Tech Stack

- **Backend:** Django
- **Database:** MySQL
- **Authentication:** Django built-in auth system
- **Notifications:** Telegram Bot API
- **Frontend:** HTML, CSS, JavaScript

---

## 🧠 System Logic Overview

1. User selects date and time.
2. System checks for available courts.
3. If available:
   - Court is assigned automatically.
   - Booking is saved in database.
   - Confirmation is sent via Telegram.
4. If unavailable:
   - Booking is rejected.
   - User receives appropriate feedback.

---
