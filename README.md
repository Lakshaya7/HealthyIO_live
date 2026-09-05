🌿 HealthyIOYour Health, Our Shared Future. A modern AI-powered health and wellness SaaS platform aligned with UN Sustainable Development Goal 3 (Good Health and Well-being).🚀 OverviewHealthyIO is a full-stack health and wellness application built to help users track their daily vitals—including sleep, hydration, workouts, and nutrition—while providing intelligent, automated coaching. The application features a premium glassmorphic UI, real-time AI assistance via Groq's Llama-3, and automated reporting and reminders.✨ FeaturesAdvanced Vitals Tracking: Log and monitor daily sleep cycles, water intake, and physical exercise to visualize improvement over time.Healy AI Coach: A floating, context-aware AI chatbot powered by Llama-3.3-70b-versatile (via the Groq API) that provides instant, conversational health advice.Automated PDF Reports: Generate and download beautifully formatted PDF progress reports of your historical health logs using xhtml2pdf.Smart Reminders: An automated email reminder engine triggered by a secure webhook and scheduled via cron-job.org to keep users engaged.Premium UX/UI:Responsive Glassmorphic design utilizing Tailwind CSS.Interactive 4-7-8 Breathing wave animations and Parallax health particles.Smart Dark Mode auto-correction and theme toggling.Gamification: Built-in health trivia games and daily wellness tips to encourage sustainable health habits.Secure Authentication: Single Sign-On (SSO) via Google OAuth using django-allauth.🛠️ Tech StackBackend: Python, Django, PostgreSQLFrontend: HTML, Tailwind CSS, JavaScript, Lucide IconsAI Integration: Groq API (Llama 3.3 70B)Utilities: xhtml2pdf (PDF Generation), cron-job.org (Task Scheduling)Deployment: Render📋 PrerequisitesBefore you begin, ensure you have met the following requirements:Python 3.10+ installedPostgreSQL installed and running locallyGit installedA free Groq API Key for the AI integrationA Google Cloud Console project configured for OAuth 2.0⚙️ Quick Start1. Clone the repositorygit clone https://github.com/yourusername/healthyio.git
cd healthyio
2. Install dependenciespython -m venv .venv
source .venv/bin/activate  # On Windows use `.venv\Scripts\activate`
pip install -r requirements.txt
3. Environment VariablesCreate a .env file in the root directory and add your configuration keys:DEBUG=True
SECRET_KEY=your_django_secret_key
DATABASE_URL=postgres://user:password@localhost:5432/healthyio_db
GROQ_API_KEY=your_groq_api_key
EMAIL_USER=your_gmail_address
EMAIL_PASS=your_16_letter_app_password
CRON_TOKEN=healthyio-secret-123
4. Database SetupEnsure your PostgreSQL database is running, then apply the migrations:python manage.py makemigrations
python manage.py migrate
5. Run the Serverpython manage.py runserver
Visit http://localhost:8000 to see the application in action!📂 Project Structurehealthyio_project/
├── core/                       # Main application app
│   ├── templates/core/         # HTML templates (base, home, dashboard, etc.)
│   ├── views.py                # Backend logic and API endpoints
│   ├── models.py               # Database schemas
│   ├── urls.py                 # Route definitions
│   └── management/commands/    # Custom CLI commands (e.g., send_reminders.py)
├── healthyio_project/          # Project settings directory
│   ├── settings.py             # Django configurations
│   └── urls.py                 # Master URL routing
├── requirements.txt            # Python dependencies
└── manage.py                   # Django execution script
🌐 Deployment & AutomationHealthyIO is fully optimized for deployment on Render.Setting up Free Daily Email Reminders:To bypass paid cron-job tiers, this app utilizes a secure webhook system.Ensure your Render web service is live and your EMAIL_USER and EMAIL_PASS variables are set in the Render environment settings.Create a free account on cron-job.org.Set a daily schedule (e.g., 9:00 AM) to ping your secure webhook:https://your-app.onrender.com/trigger-reminders/?token=your_cron_token🤝 ContributingContributions, issues, and feature requests are welcome!Fork the project.Create your feature branch (git checkout -b feature/AmazingFeature).Commit your changes (git commit -m 'Add some AmazingFeature').Push to the branch (git push origin feature/AmazingFeature).Open a Pull Request.📝 LicenseDistributed under the MIT License. See LICENSE for more information.👨‍💻 AuthorLakshayGitHub: @yourusernameLinkedIn: Your LinkedIn ProfileBuilt with ❤️ to support global well-being.* **Utilities:** `xhtml2pdf` (PDF Generation), `cron-job.org` (Task Scheduling)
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
cd healthyio
