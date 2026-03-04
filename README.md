# Portfolio Website — Mansoor Ur Rehman
**Registration:** SU-23-01-002-066  
**Department:** BS Software Engineering — 5th Semester  

---

## Project Overview
A full-stack portfolio website built with Python Flask, SQLite database, HTML/CSS/JavaScript. Includes a linked software house website, admin login system, and a rule-based chatbot.

---

## Technologies Used
| Layer      | Technology              |
|------------|-------------------------|
| Frontend   | HTML5, CSS3, JavaScript |
| Backend    | Python 3, Flask         |
| Database   | SQLite                  |
| Templates  | Jinja2 (Flask built-in) |

---

## File Structure
```
portfolio_project/
├── app.py                         ← All Flask routes + chatbot logic
├── database.db                    ← SQLite database (auto-created on run)
├── README.md                      ← This file
├── static/
│   ├── style.css                  ← All CSS + animations
│   ├── script.js                  ← JavaScript (skill bars, counters, etc.)
│   └── images/                    ← Place all images here
│       ├── profile.jpg            ← Hero section photo
│       ├── about.jpg              ← About page photo
│       ├── project1–5.jpg         ← Project card images
│       ├── softwarehouse.jpg      ← Software house card image
│       ├── sh_logo.png            ← Software house logo
│       ├── sh_about.jpg           ← Software house about image
│       └── team1–4.jpg            ← Team member photos
└── templates/
    ├── index.html                 ← Portfolio Home
    ├── about.html                 ← About Me
    ├── skills.html                ← Skills with animated bars
    ├── products.html              ← Projects (5 GitHub + 1 SH card)
    ├── services.html              ← Portfolio Services
    ├── contact.html               ← Contact form
    ├── login.html                 ← Admin login
    ├── dashboard.html             ← Admin dashboard
    ├── chatbot.html               ← FAQ Chatbot
    ├── software_house_home.html   ← SH Home
    ├── software_house_about.html  ← SH About
    ├── software_house_services.html ← SH Services
    └── software_house_contact.html  ← SH Contact
```

---

## How to Run the Project

**Step 1** — Make sure Python is installed:
```bash
python --version
```

**Step 2** — Install Flask:
```bash
pip install flask
```

**Step 3** — Go into the project folder:
```bash
cd portfolio_project
```

**Step 4** — Run the app:
```bash
python app.py
```

**Step 5** — Open your browser and visit:
```
http://127.0.0.1:5000
```

**Step 6** — To access the Admin Dashboard:
```
URL:      http://127.0.0.1:5000/login
Username: admin
Password: admin123
```

---

## All Website URLs
| URL | Page |
|-----|------|
| `/` | Portfolio Home |
| `/about` | About Me |
| `/skills` | Skills |
| `/products` | Projects |
| `/services` | Services |
| `/contact` | Contact Form |
| `/chatbot` | Chatbot |
| `/login` | Login |
| `/dashboard` | Admin Dashboard |
| `/logout` | Logout |
| `/softwarehouse` | Software House Home |
| `/softwarehouse/about` | Software House About |
| `/softwarehouse/services` | Software House Services |
| `/softwarehouse/contact` | Software House Contact |

---

## Database Explanation
The SQLite database (`database.db`) is **auto-created** when you run `app.py`.

### Tables:

**1. `users`** — stores login credentials
```sql
CREATE TABLE users (id, username, password, role)
```
- Used by: `/login` route
- Operation: **SELECT** (to verify username + password)

**2. `messages`** — stores contact form submissions
```sql
CREATE TABLE messages (id, name, email, message, created_at)
```
- Used by: `/contact` and `/softwarehouse/contact`
- Operation: **INSERT** (on form submit), **SELECT** (in dashboard)

**3. `chatbot_logs`** — logs every chatbot interaction
```sql
CREATE TABLE chatbot_logs (id, question, answer, asked_at)
```
- Used by: `/chatbot` route
- Operation: **INSERT** (after every chatbot response)

---

## Customize — Replace These Placeholders
Search for `PASTE_*_HERE` in the HTML files and replace:

| Placeholder | Replace with |
|-------------|--------------|
| `PASTE_EMAIL_HERE` | Your email address |
| `PASTE_LINKEDIN_URL_HERE` | Your LinkedIn URL |
| `PASTE_GITHUB_URL_HERE` | Your GitHub profile URL |
| `PASTE_FACEBOOK_URL_HERE` | Your Facebook URL |
| `PASTE_X_URL_HERE` | Your X/Twitter URL |
| `PASTE_GITHUB_REPO_URL_1` to `_5` | Your GitHub repo URLs |
| `PASTE_GITHUB_PROFILE_URL` | Your GitHub profile URL |
| `PASTE_COLLEGE_NAME_HERE` | Your previous college |
| `PASTE_YEAR_HERE` | Year you completed intermediate |
| `PASTE_PHONE_HERE` | Your phone number |
| `PASTE_NAME_HERE` | Team member names |

Also add your real images to `static/images/`.

---

## CSS Animations Used
| Animation | Effect | Used in |
|-----------|--------|---------|
| `fadeInUp` | Fades in + slides up | Hero content, cards |
| `slideDown` | Slides down | Navbar |
| `slideInLeft` | Slides from left | About image |
| `slideInRight` | Slides from right | About text |
| `pulse` | Slow glowing pulse | Hero background |
| Skill bars | Width fills 0 → % | Skills page (via JS) |
| Counters | 0 → target number | Home & SH stats (via JS) |
| Scroll fade | Elements fade in on scroll | Cards |
