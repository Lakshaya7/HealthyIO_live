# 🌿 HealthyIO

![Python](https://img.shields.io/badge/Python-3.10+-blue?style=for-the-badge&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-092E20?style=for-the-badge&logo=django&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-316192?style=for-the-badge&logo=postgresql&logoColor=white)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-38B2AC?style=for-the-badge&logo=tailwind-css&logoColor=white)
![Groq](https://img.shields.io/badge/AI-Groq_Llama_3-f55036?style=for-the-badge)

> **Your Health, Our Shared Future.** <br>
> A modern AI-powered health and wellness SaaS platform aligned with UN Sustainable Development Goal 3 (Good Health and Well-being).

## 🚀 Overview

HealthyIO is a full-stack health and wellness application built to help users track their daily vitals—including sleep, hydration, workouts, and nutrition—while providing intelligent, automated coaching. The application features a premium glassmorphic UI, real-time AI assistance via Groq's Llama-3, and automated reporting and reminders.

---

## ✨ Features

* **Advanced Vitals Tracking:** Log and monitor daily sleep cycles, water intake, and physical exercise to visualize improvement over time.
* **Healy AI Coach:** A floating, context-aware AI chatbot powered by `Llama-3.3-70b-versatile` (via the Groq API) that provides instant, conversational health advice.
* **Automated PDF Reports:** Generate and download beautifully formatted PDF progress reports of your historical health logs using `xhtml2pdf`.
* **Smart Reminders:** An automated email reminder engine triggered by a secure webhook and scheduled via `cron-job.org` to keep users engaged.
* **Premium UX/UI:** 
  * Responsive Glassmorphic design utilizing Tailwind CSS.
  * Interactive 4-7-8 Breathing wave animations and Parallax health particles.
  * Smart Dark Mode auto-correction and theme toggling.
* **Gamification:** Built-in health trivia games and daily wellness tips to encourage sustainable health habits.
* **Secure Authentication:** Single Sign-On (SSO) via Google OAuth using `django-allauth`.

---

## 🛠️ Tech Stack

* **Backend:** Python, Django, PostgreSQL
* **Frontend:** HTML, Tailwind CSS, JavaScript, Lucide Icons
* **AI Integration:** Groq API (Llama 3.3 70B)
* **Utilities:** `xhtml2pdf` (PDF Generation), `cron-job.org` (Task Scheduling)
* **Deployment:** Render

---

## 📋 Prerequisites

Before you begin, ensure you have met the following requirements:
* Python 3.10+ installed
* PostgreSQL installed and running locally
* Git installed
* A free [Groq API Key](https://console.groq.com/) for the AI integration
* A Google Cloud Console project configured for OAuth 2.0

---

## ⚙️ Quick Start

### 1. Clone the repository
```bash
git clone [https://github.com/yourusername/healthyio.git](https://github.com/yourusername/healthyio.git)
cd healthyio* Python 3.10+ installed
* PostgreSQL installed and running locally
* Git installed
* A free [Groq API Key](https://console.groq.com/) for the AI integration
* A Google Cloud Console project configured for OAuth 2.0

---

## ⚙️ Quick Start

### 1. Clone the repository
```bash
git clone [https://github.com/yourusername/healthyio.git](https://github.com/yourusername/healthyio.git)
cd healthyio
