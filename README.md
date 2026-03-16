# 🎯 Prep-Predict — AI College & Career Intelligence Platform

> An AI-powered KCET college admission predictor and career planning platform for Karnataka engineering students.

![Platform Preview](https://via.placeholder.com/900x400/6366f1/ffffff?text=Prep-Predict+Platform)

---

## 🚀 Features

### Core Prediction Engine
- **ML-Powered KCET Predictor** — Analyzes historical cutoff data to calculate precise admission probabilities
- **Multi-Category Support** — GM, OBC, SC, ST category cutoffs
- **Branch & Location Filters** — Narrow results by preference
- **Probability Scoring** — High / Medium / Low classification with visual meters

### 7 Premium Pages
| Page | Description |
|------|-------------|
| 🏠 Landing | Hero, stats, features, testimonials |
| 📊 Dashboard | Profile, insights, saved colleges, branch analytics |
| 🎯 Predictor | Core ML prediction engine with filters |
| 🔍 Explorer | Search & compare 156+ colleges |
| 📈 Analytics | 5 Chart.js visualizations, heatmap |
| 🚀 Career AI | 4-phase roadmap, weekly plan, skill gap |
| 🤖 AI Advisor | Real-time chat with quick prompts |
| 👤 Profile | Progress tracking, achievements, skill tracker |

### AI Features
- Career roadmap generator (branch-specific)
- Skill gap analysis
- Salary trajectory prediction
- AI advisor chat (OpenAI + intelligent fallback)
- Weekly study planner

### Visualizations
- Admission probability heatmap
- Branch demand bar chart
- Placement rates doughnut chart
- Salary distribution
- Rank vs probability curve
- 10-year salary growth trajectory

---

## 🛠️ Tech Stack

```
Backend:     Python Flask
ML:          Pandas, NumPy (prediction engine)
AI:          OpenAI API (optional, falls back gracefully)
Frontend:    HTML5, CSS3, Vanilla JS
Charts:      Chart.js 4.4
Design:      Glassmorphism + Apple/Linear aesthetic
Fonts:       Sora + JetBrains Mono
```

---

## ⚡ Setup & Run

### 1. Clone / Copy your files

```bash
cd prep-predict
```

### 2. Install dependencies

```bash
pip install flask pandas numpy openai python-dotenv
```

### 3. Set environment variables (optional for OpenAI)

Create a `.env` file:
```env
OPENAI_API_KEY=your_key_here
SECRET_KEY=your_secret_key
```

### 4. Run the app

```bash
python app.py
```

Open: **http://localhost:5000**

---

## 📁 Project Structure

```
prep-predict/
├── app.py                         # Main Flask application
├── predictor.py                   # ML prediction engine (original + enhanced)
├── college_cutoffs.csv            # KCET cutoff dataset
├── requirements.txt
├── app/
│   ├── __init__.py
│   └── services/
│       ├── ai_service.py          # Career roadmap + advisor chat
│       └── analytics_service.py   # Placement insights + heatmap
├── templates/
│   ├── base.html                  # Navigation, theme, toasts
│   ├── landing.html               # Hero + features page
│   ├── dashboard.html             # Student dashboard
│   ├── predictor.html             # Core prediction UI
│   ├── explorer.html              # College search & compare
│   ├── analytics.html             # Charts & visualizations
│   ├── career.html                # AI career roadmap
│   ├── advisor.html               # AI chat interface
│   └── profile.html               # Student profile
└── static/
    ├── css/
    │   └── design-system.css      # Full design system
    └── js/
        └── core.js                # Theme, animations, API helpers
```

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/api/predict` | KCET college prediction |
| GET | `/api/colleges` | All colleges with filters |
| POST | `/api/career-roadmap` | AI career roadmap |
| POST | `/api/chat` | AI advisor chat |
| POST | `/api/skill-analysis` | Skill gap analysis |
| POST | `/api/salary-prediction` | Salary trajectory |
| GET | `/api/analytics/overview` | Platform stats |
| GET | `/api/analytics/branch-demand` | Branch demand data |
| GET | `/api/analytics/placement-insights` | Placement data |
| POST | `/api/analytics/admission-heatmap` | Probability heatmap |

---

## 🎨 Design System

The UI uses a custom glassmorphism design system with:
- **CSS Variables** for consistent theming
- **Dark + Light mode** with smooth transitions
- **Glassmorphism cards** with backdrop blur
- **Apple-style animations** — fade-up, scale-in, float
- **Neon glow effects** on interactive elements
- **Gradient backgrounds** with animated mesh blobs
- **JetBrains Mono** for technical values, **Sora** for UI text

---

## 📊 CSV Data Format

Your `college_cutoffs.csv` should have these columns:
```
College, Branch, Location, Cutoff_GM, Cutoff_OBC, Cutoff_SC, Placement_%, Avg_Package, Tier
```

If the CSV is missing, the system uses the built-in 34-college Karnataka dataset automatically.

---

## 🏆 Built For

- KCET 2024 Karnataka students
- Hackathons & college project exhibitions
- Professor demonstrations

---

*Built with ❤️ for Karnataka Engineering Students*
