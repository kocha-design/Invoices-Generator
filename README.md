# InvoicePro 
# InvoicePro 📄

**InvoicePro** is a modern, full-featured SaaS invoice generator built with Django. It empowers freelancers, small businesses, and enterprises to create professional invoices, manage clients, and generate beautiful PDFs in seconds. 

This project is **100% Open Source** and free for anyone to use, modify, and distribute.

---

## ✨ Features

- **User Authentication:** Secure registration, login, and profile management.
- **Client Management:** Add, edit, and delete clients with detailed information (email, phone, address, tax ID).
- **Invoice Generation:** Create invoices with dynamic line items (description, quantity, unit price).
- **Automatic Calculations:** Real-time subtotal, tax, and discount calculations.
- **PDF Generation:** Download professional, print-ready A4 PDF invoices using WeasyPrint.
- **Premium Templates:** 
  - Free users get access to the Classic template (limited to 5 invoices/month).
  - Premium users unlock exclusive templates (e.g., "Premium Dark") and unlimited invoices.
- **Billing & Subscriptions:** 
  - Monthly and Yearly premium plans.
  - Built-in mock payment system (ready to be integrated with Flutterwave, Stripe, or M-Pesa).
  - Automatic plan expiry and status checks.
- **Dashboard Analytics:** Track total invoices, paid invoices, drafts, clients, and monthly usage limits at a glance.
- **Responsive Design:** A beautiful, modern UI with a sidebar layout and clean typography.

---

## 🛠️ Tech Stack

- **Backend:** Python 3.13, Django 6.1
- **Database:** PostgreSQL
- **Frontend:** HTML5, CSS3 (Custom Variables), Vanilla JavaScript
- **PDF Engine:** WeasyPrint
- **Environment Management:** python-dotenv

---

## 🚀 Getting Started

Follow these steps to set up the project locally on your machine.

### Prerequisites

- Python 3.10+
- PostgreSQL (with pgAdmin)
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/invoice_saas.git
cd invoice_saas

2. Create and Activate Virtual Environment

On Windows:
cmd

python -m venv venv
venv\Scripts\activate

On macOS/Linux:
bash

python3 -m venv venv
source venv/bin/activate

3. Install Dependencies
cmd

pip install -r requirements.txt

(If requirements.txt is missing, run: pip install django python-dotenv psycopg2-binary Pillow weasyprint)
4. Configure Environment Variables

Create a .env file in the root directory (next to manage.py) and add the following:
env

SECRET_KEY=your_django_secret_key_here
DEBUG=True
DB_NAME=invoice_db
DB_USER=your_postgres_user
DB_PASSWORD=your_postgres_password
DB_HOST=localhost
DB_PORT=5432

(Refer to .env.example for guidance.)
5. Setup PostgreSQL Database

    Open pgAdmin.

    Create a new database named invoice_db.

    Create a user (if not using postgres) and grant all privileges.

6. Run Migrations
cmd

python manage.py makemigrations
python manage.py migrate

7. Seed Initial Data (Templates & Plans)
cmd

python manage.py shell -c "from templates_store.models import InvoiceTemplate; InvoiceTemplate.objects.get_or_create(slug='classic', defaults={'name': 'Classic Template', 'description': 'A clean, professional layout suitable for any business.', 'tier': 'free', 'is_active': True}); InvoiceTemplate.objects.get_or_create(slug='premium-dark', defaults={'name': 'Premium Dark', 'description': 'A bold, modern design with a dark header. Perfect for creative agencies.', 'tier': 'premium', 'is_active': True}); print('Templates created!')"

8. Create a Superuser
cmd

python manage.py createsuperuser

9. Run the Server
cmd

python manage.py runserver

Open your browser and visit: http://127.0.0.1:8000/
📂 Project Structure
text

invoice_saas/
│
├── accounts/           # User authentication, profiles, and dashboard
├── billing/            # Subscription plans and payment processing
├── invoices/           # Invoice creation, clients, and PDF generation
├── templates_store/    # Invoice template metadata and store
├── config/             # Main Django settings and URLs
├── templates/          # HTML templates (base, auth, invoices, billing)
├── static/             # CSS, JS, and images
├── media/              # User-uploaded files (logos, etc.)
├── .env.example        # Environment variable template
├── .gitignore          # Git ignore file
├── manage.py           # Django entry point
└── README.md           # Project documentation

🤝 Contributing

Contributions, issues, and feature requests are welcome! Since this is an open-source project, feel free to:

    Fork the repository.

    Create a new branch (git checkout -b feature/AmazingFeature).

    Commit your changes (git commit -m 'Add some AmazingFeature').

    Push to the branch (git push origin feature/AmazingFeature).

    Open a Pull Request.

📜 License

MIT License

Copyright (c) 2026 Random Technology Solutions

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
📧 Contact

For any inquiries, feel free to reach out:

    Developer: Random Technology Solutions

    GitHub: https://github.com/kocha-design
