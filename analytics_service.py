"""
app/services/analytics_service.py
Analytics engine for placement insights, branch demand, salary prediction
"""

import random

class AnalyticsService:
    def get_overview(self):
        return {
            "total_colleges": 156,
            "avg_placement": 78.4,
            "avg_package": 7.2,
            "students_helped": 12450,
            "predictions_made": 89320,
            "top_recruiters": ["TCS", "Infosys", "Wipro", "Google", "Amazon", "Microsoft"]
        }

    def get_branch_demand(self):
        return {
            "branches": ["CS/IS", "ECE", "Mechanical", "Civil", "Chemical", "Biotech"],
            "demand_scores": [98, 82, 65, 58, 45, 40],
            "avg_salaries": [12.5, 8.2, 6.0, 5.5, 5.0, 4.5],
            "job_openings_2024": [125000, 45000, 38000, 28000, 12000, 8000],
            "growth_trend": [15, 8, 5, 3, 2, 4],
            "top_skills": {
                "CS/IS": ["Python", "ML/AI", "Cloud", "React"],
                "ECE": ["VLSI", "Embedded C", "IoT", "5G"],
                "Mechanical": ["CAD", "ANSYS", "AutoCAD", "EV Tech"],
                "Civil": ["AutoCAD", "STAAD Pro", "BIM", "GIS"],
            }
        }

    def get_placement_insights(self):
        colleges = [
            {"name": "RVCE", "placement": 98, "avg_pkg": 12.5, "max_pkg": 45, "location": "Bangalore", "tier": "tier1"},
            {"name": "BMS", "placement": 95, "avg_pkg": 11.0, "max_pkg": 40, "location": "Bangalore", "tier": "tier1"},
            {"name": "MSRIT", "placement": 93, "avg_pkg": 10.5, "max_pkg": 38, "location": "Bangalore", "tier": "tier1"},
            {"name": "PESIT", "placement": 88, "avg_pkg": 9.0, "max_pkg": 32, "location": "Bangalore", "tier": "tier2"},
            {"name": "NIE Mysuru", "placement": 82, "avg_pkg": 7.0, "max_pkg": 22, "location": "Mysuru", "tier": "tier2"},
            {"name": "SJCE Mysuru", "placement": 80, "avg_pkg": 6.8, "max_pkg": 20, "location": "Mysuru", "tier": "tier2"},
            {"name": "KLE Tech", "placement": 75, "avg_pkg": 6.0, "max_pkg": 18, "location": "Hubli", "tier": "tier2"},
            {"name": "Dayananda Sagar", "placement": 72, "avg_pkg": 6.5, "max_pkg": 18, "location": "Bangalore", "tier": "tier2"},
            {"name": "Global Academy", "placement": 65, "avg_pkg": 5.0, "max_pkg": 14, "location": "Bangalore", "tier": "tier3"},
            {"name": "East West", "placement": 58, "avg_pkg": 4.5, "max_pkg": 12, "location": "Bangalore", "tier": "tier3"},
        ]
        return {"colleges": colleges}

    def get_admission_heatmap(self, category, predictor):
        """Generate admission probability heatmap"""
        colleges = predictor.get_all_colleges()[:10]
        rank_ranges = [1000, 3000, 5000, 8000, 12000, 18000, 25000]
        heatmap = []
        for college in colleges[:8]:
            row = {"college": college['college'], "branch": college['branch'], "probabilities": []}
            for rank in rank_ranges:
                prob = predictor.calculate_probability(rank, college, category)
                row["probabilities"].append(prob)
            heatmap.append(row)
        return {"heatmap": heatmap, "ranks": rank_ranges}

    def predict_salary(self, branch, college_tier, years):
        """Predict salary trajectory"""
        base_salaries = {
            "Computer Science": {"tier1": 14, "tier2": 9, "tier3": 6},
            "Electronics": {"tier1": 9, "tier2": 6.5, "tier3": 4.5},
            "Mechanical": {"tier1": 7, "tier2": 5, "tier3": 3.5},
            "Civil": {"tier1": 6, "tier2": 4.5, "tier3": 3},
        }
        branch_key = "Computer Science"
        for key in base_salaries:
            if key.lower() in branch.lower():
                branch_key = key
                break

        base = base_salaries[branch_key].get(college_tier, base_salaries[branch_key]['tier2'])
        trajectory = []
        for y in range(1, years + 1):
            growth = 1 + (0.18 if y <= 3 else 0.12)
            salary = round(base * (growth ** (y - 1)), 1)
            trajectory.append({"year": y, "salary": salary})

        return {
            "branch": branch,
            "tier": college_tier,
            "base_salary": base,
            "trajectory": trajectory,
            "peak_salary": trajectory[-1]['salary'],
            "industry": branch_key
        }
