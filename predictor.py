"""
predictor.py — Core KCET College Prediction Engine
Preserves & enhances original prediction logic
"""

import pandas as pd
import numpy as np
import os

class CollegePredictor:
    def __init__(self):
        self.data = self._load_data()

    def _load_data(self):
        """Load college cutoffs CSV dataset"""
        csv_path = os.path.join(os.path.dirname(__file__), 'college_cutoffs.csv')
        if os.path.exists(csv_path):
            try:
                df = pd.read_csv(csv_path)
                df.columns = df.columns.str.strip()
                return df
            except Exception as e:
                print(f"CSV load error: {e}")
        return self._get_sample_data()

    def _get_sample_data(self):
        """Comprehensive fallback dataset for KCET Karnataka colleges"""
        records = [
            {"College": "RV College of Engineering", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 1200, "Cutoff_OBC": 1800, "Cutoff_SC": 5000, "Placement_%": 98, "Avg_Package": 12.5, "Tier": "tier1"},
            {"College": "RV College of Engineering", "Branch": "Electronics", "Location": "Bangalore", "Cutoff_GM": 2500, "Cutoff_OBC": 3500, "Cutoff_SC": 8000, "Placement_%": 92, "Avg_Package": 9.0, "Tier": "tier1"},
            {"College": "BMS College of Engineering", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 1800, "Cutoff_OBC": 2800, "Cutoff_SC": 6500, "Placement_%": 95, "Avg_Package": 11.0, "Tier": "tier1"},
            {"College": "BMS College of Engineering", "Branch": "Mechanical", "Location": "Bangalore", "Cutoff_GM": 4000, "Cutoff_OBC": 6000, "Cutoff_SC": 12000, "Placement_%": 78, "Avg_Package": 6.5, "Tier": "tier1"},
            {"College": "MSRIT", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 2200, "Cutoff_OBC": 3200, "Cutoff_SC": 7000, "Placement_%": 93, "Avg_Package": 10.5, "Tier": "tier1"},
            {"College": "MSRIT", "Branch": "Information Science", "Location": "Bangalore", "Cutoff_GM": 3000, "Cutoff_OBC": 4500, "Cutoff_SC": 9000, "Placement_%": 89, "Avg_Package": 9.5, "Tier": "tier1"},
            {"College": "PESIT", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 3500, "Cutoff_OBC": 5000, "Cutoff_SC": 10000, "Placement_%": 88, "Avg_Package": 9.0, "Tier": "tier2"},
            {"College": "PESIT", "Branch": "Electronics", "Location": "Bangalore", "Cutoff_GM": 5000, "Cutoff_OBC": 7000, "Cutoff_SC": 13000, "Placement_%": 80, "Avg_Package": 7.5, "Tier": "tier2"},
            {"College": "NIE Mysuru", "Branch": "Computer Science", "Location": "Mysuru", "Cutoff_GM": 4500, "Cutoff_OBC": 6500, "Cutoff_SC": 12000, "Placement_%": 82, "Avg_Package": 7.0, "Tier": "tier2"},
            {"College": "NIE Mysuru", "Branch": "Civil", "Location": "Mysuru", "Cutoff_GM": 8000, "Cutoff_OBC": 12000, "Cutoff_SC": 20000, "Placement_%": 65, "Avg_Package": 5.0, "Tier": "tier2"},
            {"College": "SJCE Mysuru", "Branch": "Computer Science", "Location": "Mysuru", "Cutoff_GM": 5000, "Cutoff_OBC": 7500, "Cutoff_SC": 14000, "Placement_%": 80, "Avg_Package": 6.8, "Tier": "tier2"},
            {"College": "SJCE Mysuru", "Branch": "Mechanical", "Location": "Mysuru", "Cutoff_GM": 9000, "Cutoff_OBC": 13000, "Cutoff_SC": 22000, "Placement_%": 62, "Avg_Package": 4.5, "Tier": "tier2"},
            {"College": "KLE Tech Hubli", "Branch": "Computer Science", "Location": "Hubli", "Cutoff_GM": 6000, "Cutoff_OBC": 9000, "Cutoff_SC": 16000, "Placement_%": 75, "Avg_Package": 6.0, "Tier": "tier2"},
            {"College": "KLE Tech Hubli", "Branch": "Electronics", "Location": "Hubli", "Cutoff_GM": 8000, "Cutoff_OBC": 12000, "Cutoff_SC": 19000, "Placement_%": 68, "Avg_Package": 5.5, "Tier": "tier2"},
            {"College": "Dayananda Sagar", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 7000, "Cutoff_OBC": 10000, "Cutoff_SC": 18000, "Placement_%": 72, "Avg_Package": 6.5, "Tier": "tier2"},
            {"College": "Dayananda Sagar", "Branch": "Information Science", "Location": "Bangalore", "Cutoff_GM": 8500, "Cutoff_OBC": 12000, "Cutoff_SC": 20000, "Placement_%": 70, "Avg_Package": 6.0, "Tier": "tier2"},
            {"College": "Global Academy of Technology", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 10000, "Cutoff_OBC": 15000, "Cutoff_SC": 25000, "Placement_%": 65, "Avg_Package": 5.0, "Tier": "tier3"},
            {"College": "East West Institute", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 12000, "Cutoff_OBC": 18000, "Cutoff_SC": 28000, "Placement_%": 58, "Avg_Package": 4.5, "Tier": "tier3"},
            {"College": "AIT Chikkamagaluru", "Branch": "Computer Science", "Location": "Chikkamagaluru", "Cutoff_GM": 15000, "Cutoff_OBC": 22000, "Cutoff_SC": 35000, "Placement_%": 50, "Avg_Package": 3.8, "Tier": "tier3"},
            {"College": "REVA University", "Branch": "Computer Science", "Location": "Bangalore", "Cutoff_GM": 9000, "Cutoff_OBC": 13000, "Cutoff_SC": 22000, "Placement_%": 68, "Avg_Package": 5.5, "Tier": "tier2"},
        ]
        return pd.DataFrame(records)

    def predict_colleges(self, rank, category='GM', preferred_branch='', preferred_location=''):
        """Main prediction method - enhanced original logic"""
        df = self.data.copy()
        cutoff_col = f'Cutoff_{category}' if f'Cutoff_{category}' in df.columns else 'Cutoff_GM'

        # Filter by rank
        eligible = df[df[cutoff_col] >= rank].copy()

        # Apply filters
        if preferred_branch:
            branch_match = eligible[eligible['Branch'].str.lower().str.contains(preferred_branch.lower())]
            if len(branch_match) > 0:
                eligible = branch_match
        if preferred_location:
            loc_match = eligible[eligible['Location'].str.lower().str.contains(preferred_location.lower())]
            if len(loc_match) > 0:
                eligible = loc_match

        # Sort by cutoff (ascending = more selective = better)
        eligible = eligible.sort_values(by=cutoff_col)

        results = []
        for _, row in eligible.head(20).iterrows():
            results.append({
                'college': row.get('College', ''),
                'branch': row.get('Branch', ''),
                'location': row.get('Location', ''),
                'cutoff': int(row.get(cutoff_col, 0)),
                'placement_percent': float(row.get('Placement_%', 0)),
                'avg_package': float(row.get('Avg_Package', 0)),
                'tier': row.get('Tier', 'tier3'),
            })
        return results

    def calculate_probability(self, rank, college_data, category='GM'):
        """Calculate admission probability as percentage"""
        cutoff = college_data.get('cutoff', 0)
        if cutoff == 0:
            return 0
        diff = cutoff - rank
        if diff < 0:
            return 0
        # Sigmoid-like probability
        ratio = diff / cutoff
        if ratio > 0.5: return min(99, int(95 + ratio * 4))
        if ratio > 0.3: return int(75 + ratio * 60)
        if ratio > 0.1: return int(40 + ratio * 175)
        return max(5, int(ratio * 400))

    def get_probability_curve(self, college_name, category='GM'):
        """Generate rank vs probability curve data"""
        df = self.data.copy()
        cutoff_col = f'Cutoff_{category}' if f'Cutoff_{category}' in df.columns else 'Cutoff_GM'

        match = df[df['College'].str.contains(college_name, case=False, na=False)]
        if match.empty:
            match = df.head(1)

        if match.empty:
            return []

        cutoff = int(match.iloc[0][cutoff_col])
        curve = []
        for rank in range(max(100, cutoff - 5000), cutoff + 10000, 500):
            prob = max(0, min(99, int((cutoff - rank + 3000) / (cutoff * 0.1) * 50)))
            curve.append({'rank': rank, 'probability': prob})
        return curve

    def get_all_colleges(self, branch='', location='', min_placement=0, sort_by='rank'):
        """Get all colleges with filters"""
        df = self.data.copy()
        if branch:
            df = df[df['Branch'].str.lower().str.contains(branch.lower(), na=False)]
        if location:
            df = df[df['Location'].str.lower().str.contains(location.lower(), na=False)]
        if min_placement:
            df = df[df['Placement_%'] >= min_placement]

        cutoff_col = 'Cutoff_GM' if 'Cutoff_GM' in df.columns else df.columns[3]
        if sort_by == 'placement':
            df = df.sort_values('Placement_%', ascending=False)
        elif sort_by == 'package':
            df = df.sort_values('Avg_Package', ascending=False)
        else:
            df = df.sort_values(cutoff_col)

        results = []
        for _, row in df.iterrows():
            results.append({
                'college': row.get('College', ''),
                'branch': row.get('Branch', ''),
                'location': row.get('Location', ''),
                'cutoff_gm': int(row.get('Cutoff_GM', 0)) if 'Cutoff_GM' in row else 0,
                'placement_percent': float(row.get('Placement_%', 0)),
                'avg_package': float(row.get('Avg_Package', 0)),
                'tier': row.get('Tier', 'tier3'),
            })
        return results

    def get_branches(self):
        if 'Branch' in self.data.columns:
            return sorted(self.data['Branch'].dropna().unique().tolist())
        return ['Computer Science', 'Electronics', 'Mechanical', 'Civil', 'Information Science']

    def get_locations(self):
        if 'Location' in self.data.columns:
            return sorted(self.data['Location'].dropna().unique().tolist())
        return ['Bangalore', 'Mysuru', 'Hubli', 'Mangaluru', 'Belagavi']
