"""
app/services/ai_service.py
AI-powered career roadmap generation and advisor chat
Uses OpenAI (or falls back to structured mock data)
"""

import os
import json

try:
    from openai import OpenAI
    client = OpenAI(api_key=os.environ.get('OPENAI_API_KEY', ''))
    OPENAI_AVAILABLE = bool(os.environ.get('OPENAI_API_KEY'))
except ImportError:
    OPENAI_AVAILABLE = False

ROADMAP_TEMPLATES = {
    "Computer Science": {
        "title": "Software Engineering Career Path",
        "phases": [
            {
                "phase": 1, "title": "Foundation (Year 1-2)",
                "skills": ["Data Structures & Algorithms", "Python/Java/C++", "Database Management", "Operating Systems", "Computer Networks"],
                "milestones": ["Complete DSA course", "Build 3 projects", "LeetCode 100 problems"],
                "resources": ["CS50 Harvard", "NPTEL courses", "GeeksForGeeks"]
            },
            {
                "phase": 2, "title": "Specialization (Year 2-3)",
                "skills": ["Web Development (React/Node)", "Machine Learning basics", "Cloud Computing (AWS/GCP)", "System Design", "REST APIs"],
                "milestones": ["Full-stack project", "Internship application", "Open source contributions"],
                "resources": ["The Odin Project", "Fast.ai", "AWS Free Tier"]
            },
            {
                "phase": 3, "title": "Industry Ready (Year 3-4)",
                "skills": ["System Design at Scale", "DevOps/CI-CD", "Docker/Kubernetes", "Data Pipelines", "Leadership"],
                "milestones": ["Internship", "Placement preparation", "Portfolio website"],
                "resources": ["Grokking System Design", "DDIA book", "Naukri/LinkedIn"]
            }
        ],
        "career_roles": ["Software Engineer", "Data Scientist", "ML Engineer", "Backend Developer", "Full Stack Developer"],
        "salary_range": {"year1": "6-10 LPA", "year5": "18-35 LPA", "year10": "40-80 LPA"},
        "top_companies": ["Google", "Microsoft", "Amazon", "Flipkart", "Infosys"],
        "weekly_plan": [
            {"day": "Monday", "tasks": ["1 hr DSA practice", "30 min theory reading"]},
            {"day": "Tuesday", "tasks": ["Project development", "Code review"]},
            {"day": "Wednesday", "tasks": ["NPTEL lecture", "Assignment work"]},
            {"day": "Thursday", "tasks": ["Mock interview practice", "System design study"]},
            {"day": "Friday", "tasks": ["Open source contribution", "Portfolio update"]},
            {"day": "Saturday", "tasks": ["Competitive programming contest", "Resume update"]},
            {"day": "Sunday", "tasks": ["Revision & planning", "Reading tech blogs"]}
        ]
    },
    "Electronics": {
        "title": "Electronics & Embedded Systems Career Path",
        "phases": [
            {"phase": 1, "title": "Core Electronics (Year 1-2)", "skills": ["Circuit Design", "Microcontrollers", "VLSI basics", "Signal Processing", "PCB Design"], "milestones": ["Complete EE basics", "Arduino/Raspberry Pi project", "Circuit simulation"], "resources": ["MIT OCW EE", "NPTEL Electronics", "Coursera"]},
            {"phase": 2, "title": "Specialization (Year 2-3)", "skills": ["Embedded C/C++", "FPGA Programming", "IoT Systems", "RTOS", "Communication Protocols"], "milestones": ["IoT project", "VLSI internship", "Patent idea"], "resources": ["edX VLSI", "ARM Cortex docs", "IEEE Access"]},
            {"phase": 3, "title": "Industry Ready (Year 3-4)", "skills": ["SoC Design", "5G/RF Engineering", "ASIC Design", "Automotive Electronics", "Power Electronics"], "milestones": ["Industry internship", "Core company placement"], "resources": ["Cadence tools", "Synopsys", "DRDO/ISRO"]},
        ],
        "career_roles": ["VLSI Engineer", "Embedded Engineer", "RF Engineer", "IoT Developer", "Hardware Engineer"],
        "salary_range": {"year1": "4-8 LPA", "year5": "12-25 LPA", "year10": "25-50 LPA"},
        "top_companies": ["Intel", "Qualcomm", "Texas Instruments", "Samsung", "ISRO"],
        "weekly_plan": []
    },
    "Mechanical": {
        "title": "Mechanical Engineering Career Path",
        "phases": [
            {"phase": 1, "title": "Core Mechanics (Year 1-2)", "skills": ["Thermodynamics", "Fluid Mechanics", "CAD (AutoCAD/SolidWorks)", "Manufacturing Processes", "Materials Science"], "milestones": ["CAD certification", "Lab projects", "Workshop skills"], "resources": ["NPTEL ME", "Coursera CAD", "MIT OCW"]},
            {"phase": 2, "title": "Specialization (Year 2-3)", "skills": ["FEA/CFD (ANSYS)", "Robotics", "Automation", "3D Printing", "Product Design"], "milestones": ["Design project", "ANSYS simulation", "Industry visit"], "resources": ["ANSYS tutorials", "edX Robotics", "Coursera"]},
            {"phase": 3, "title": "Industry Ready (Year 3-4)", "skills": ["Project Management", "Six Sigma", "Supply Chain", "EV Technology", "Industry 4.0"], "milestones": ["Core placement", "GATE preparation", "PSU exam"], "resources": ["GATE materials", "ISRO recruitment", "L&T guidance"]},
        ],
        "career_roles": ["Design Engineer", "Manufacturing Engineer", "Product Manager", "Automotive Engineer", "Research Scientist"],
        "salary_range": {"year1": "3-6 LPA", "year5": "8-18 LPA", "year10": "20-40 LPA"},
        "top_companies": ["TATA Motors", "L&T", "Boeing", "Bosch", "ISRO"],
        "weekly_plan": []
    }
}


class AIAdvisorService:
    def __init__(self):
        self.openai_available = OPENAI_AVAILABLE

    def generate_career_roadmap(self, branch, interests=[], college_tier='tier2'):
        """Generate career roadmap - uses AI if available, else structured data"""
        # Try matching a known branch
        for key in ROADMAP_TEMPLATES:
            if key.lower() in branch.lower() or branch.lower() in key.lower():
                roadmap = ROADMAP_TEMPLATES[key].copy()
                roadmap['branch'] = branch
                roadmap['tier_note'] = self._get_tier_advice(college_tier)
                roadmap['interest_note'] = self._get_interest_note(interests)
                return roadmap

        # Default to CS if not found
        roadmap = ROADMAP_TEMPLATES["Computer Science"].copy()
        roadmap['branch'] = branch
        return roadmap

    def _get_tier_advice(self, tier):
        advice = {
            'tier1': "Being in a Tier 1 college gives excellent placement opportunities. Focus on deep learning and research projects.",
            'tier2': "From Tier 2 colleges, strong portfolio and skills matter most. Focus on open-source, internships, and certifications.",
            'tier3': "From Tier 3 colleges, self-learning and online certifications from top platforms are your differentiators."
        }
        return advice.get(tier, advice['tier2'])

    def _get_interest_note(self, interests):
        if not interests:
            return ""
        return f"Your interests in {', '.join(interests)} can be a strong differentiator. Align your projects with these areas."

    def chat(self, message, history=[], context={}):
        """AI advisor chat - keyword-based fallback"""
        msg_lower = message.lower()

        # Intelligent keyword responses
        if any(w in msg_lower for w in ['rank', 'kcet', 'cutoff', 'admission']):
            return self._rank_advice(message)
        elif any(w in msg_lower for w in ['branch', 'stream', 'cse', 'ece', 'mechanical']):
            return self._branch_advice(message)
        elif any(w in msg_lower for w in ['career', 'job', 'salary', 'placement']):
            return self._career_advice(message)
        elif any(w in msg_lower for w in ['college', 'campus', 'rvce', 'bms', 'msrit']):
            return self._college_advice(message)
        elif any(w in msg_lower for w in ['skill', 'learn', 'course', 'study']):
            return self._skill_advice(message)
        else:
            return self._general_advice(message)

    def _rank_advice(self, msg):
        return ("Based on KCET patterns, here's what matters most:\n\n"
                "🎯 **Rank < 2000**: Top Bangalore colleges (RVCE, BMS, MSRIT) for CS/ECE are accessible\n"
                "🎯 **Rank 2000-8000**: Excellent Tier-2 options in Bangalore and Mysuru\n"
                "🎯 **Rank 8000-20000**: Strong Tier-2/3 colleges with good placement records\n"
                "🎯 **Rank > 20000**: Focus on specific branches and strong portfolio building\n\n"
                "💡 **Pro Tip**: Category matters! OBC, SC/ST cutoffs are significantly higher. "
                "Always check your specific category cutoff, not just GM.")

    def _branch_advice(self, msg):
        return ("Here's my branch recommendation framework for 2024-2029 job market:\n\n"
                "🥇 **CS/IS**: Highest demand, 6-15 LPA starting, AI/ML reshaping the field\n"
                "🥈 **ECE**: Growing with IoT, VLSI, 5G — excellent for core + software roles\n"
                "🥉 **Mechanical**: EV revolution creating new opportunities, 3.5-7 LPA starting\n"
                "📊 **Civil**: Infrastructure boom in India, stable long-term prospects\n\n"
                "💡 **My Advice**: If you're strong at math and logic → CS. "
                "If you love hardware → ECE. If you love building things → Mechanical. "
                "Follow your strength, not just salary!")

    def _career_advice(self, msg):
        return ("The career landscape for engineering students in 2024-2029:\n\n"
                "🚀 **Hot Domains**: AI/ML, Cloud Engineering, Cybersecurity, Data Science\n"
                "💰 **Salary Reality**: IIT grads ≠ only high earners. Skills > college brand\n"
                "📈 **Growth Path**: 6 LPA → 20 LPA is achievable in 4-5 years with focused effort\n\n"
                "**Your 3-Step Strategy**:\n"
                "1️⃣ Master DSA + 1 specialization (Web/ML/Cloud)\n"
                "2️⃣ Build 3 impressive projects with real-world impact\n"
                "3️⃣ Get 1 internship before final year\n\n"
                "This beats having a 9 CGPA from a mediocre college any day.")

    def _college_advice(self, msg):
        return ("College selection strategy for Karnataka KCET:\n\n"
                "**Tier 1 (Rank < 3000 GM)**:\n"
                "• RVCE, BMS, MSRIT — Best placement, 90%+ record\n\n"
                "**Tier 2 (Rank 3000-12000 GM)**:\n"
                "• NIE, SJCE, KLE Tech, PESIT — Good mid-range options\n\n"
                "**Decision Framework**:\n"
                "✅ Better branch in Tier-2 > Weaker branch in Tier-1\n"
                "✅ Bangalore location = more industry exposure\n"
                "✅ Check *average package*, not just highest package\n"
                "✅ Faculty quality matters for GATE/research aspirants")

    def _skill_advice(self, msg):
        return ("Skills that will make you stand out in 2024-2027:\n\n"
                "**Technical Must-Haves**:\n"
                "• Python (for AI/data work)\n"
                "• DSA (for product company interviews)\n"
                "• Git & Linux (basics every dev needs)\n"
                "• 1 Cloud platform (AWS/GCP free tier)\n\n"
                "**Underrated Skills**:\n"
                "• Technical writing (README, documentation)\n"
                "• System Design thinking\n"
                "• Open source contributions\n\n"
                "📚 **Free Resources**: NPTEL, MIT OCW, freeCodeCamp, fast.ai")

    def _general_advice(self, msg):
        return ("Hello! I'm your AI College & Career Advisor powered by Prep-Predict 🎓\n\n"
                "I can help you with:\n"
                "📊 **KCET Rank Analysis** — Which colleges you can get\n"
                "🌿 **Branch Selection** — CS vs ECE vs Mechanical\n"
                "🎯 **Career Planning** — Roadmaps for your chosen field\n"
                "🏫 **College Comparison** — Placement records & facilities\n"
                "📚 **Study Strategy** — How to prepare and upskill\n\n"
                "Just ask me anything about your admission journey!")

    def analyze_skill_gap(self, branch, target_role, current_skills):
        """Analyze skill gap and return structured analysis"""
        role_skills = {
            "Software Engineer": ["DSA", "System Design", "Python/Java", "Git", "SQL", "REST APIs"],
            "Data Scientist": ["Python", "ML/Statistics", "SQL", "Pandas/NumPy", "Visualization", "Deep Learning"],
            "ML Engineer": ["Python", "TensorFlow/PyTorch", "MLOps", "Docker", "Data Pipelines", "Math/Stats"],
            "Full Stack Developer": ["React/Vue", "Node.js", "SQL/NoSQL", "REST APIs", "CSS", "Git"],
        }
        required = role_skills.get(target_role, role_skills["Software Engineer"])
        current_lower = [s.lower() for s in current_skills]
        gaps = [s for s in required if s.lower() not in current_lower]
        strengths = [s for s in required if s.lower() in current_lower]

        return {
            "target_role": target_role,
            "required_skills": required,
            "current_skills": current_skills,
            "gaps": gaps,
            "strengths": strengths,
            "gap_score": round(len(gaps) / len(required) * 100) if required else 0,
            "readiness_score": round(len(strengths) / len(required) * 100) if required else 0,
            "recommendation": f"Focus on: {', '.join(gaps[:3])}" if gaps else "You're well prepared!"
        }
