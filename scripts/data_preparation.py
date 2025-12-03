"""
Data Preparation Script for SLF Prediction Model
Compiles Ohio county data, forest coverage, and initial infestation points
"""

import pandas as pd
import json
from pathlib import Path

# Project paths
PROJECT_ROOT = Path(__file__).parent.parent
DATA_RAW = PROJECT_ROOT / "data" / "raw"
DATA_PROCESSED = PROJECT_ROOT / "data" / "processed"

# Ohio county data - basic information
OHIO_COUNTIES = {
    # Eastern border counties (highest risk - near PA)
    "Jefferson": {"border_state": "PA", "border_priority": 1, "region": "East"},
    "Belmont": {"border_state": "PA", "border_priority": 1, "region": "East"},
    "Columbiana": {"border_state": "PA", "border_priority": 1, "region": "East"},
    "Harrison": {"border_state": None, "border_priority": 2, "region": "East"},
    "Tuscarawas": {"border_state": None, "border_priority": 2, "region": "East"},

    # Central counties (includes Columbus)
    "Franklin": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Delaware": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Licking": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Fairfield": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Pickaway": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Madison": {"border_state": None, "border_priority": 3, "region": "Central"},
    "Union": {"border_state": None, "border_priority": 3, "region": "Central"},

    # Other major population centers
    "Cuyahoga": {"border_state": None, "border_priority": 3, "region": "Northeast"},  # Cleveland
    "Hamilton": {"border_state": "KY", "border_priority": 3, "region": "Southwest"},  # Cincinnati
    "Summit": {"border_state": None, "border_priority": 3, "region": "Northeast"},  # Akron
    "Montgomery": {"border_state": None, "border_priority": 3, "region": "Southwest"},  # Dayton
    "Lucas": {"border_state": "MI", "border_priority": 3, "region": "Northwest"},  # Toledo
}

# Estimated forest coverage percentages by county (based on Ohio Forest Action Plan 2020)
# Higher forest coverage = more host trees = higher risk
FOREST_COVERAGE = {
    # Eastern Ohio (Appalachian region) - heavily forested
    "Jefferson": 45,
    "Belmont": 50,
    "Columbiana": 35,
    "Harrison": 55,
    "Tuscarawas": 40,

    # Central Ohio - mixed agriculture and forest
    "Franklin": 15,  # Columbus metro - more urban
    "Delaware": 20,
    "Licking": 25,
    "Fairfield": 30,
    "Pickaway": 18,
    "Madison": 12,
    "Union": 15,

    # Northeast
    "Cuyahoga": 20,
    "Summit": 25,

    # Southwest
    "Hamilton": 22,
    "Montgomery": 18,

    # Northwest
    "Lucas": 10,
}

# Urban density score (0-10, higher = more urban)
# Urban areas have more transportation hubs, increasing spread risk
URBAN_DENSITY = {
    "Franklin": 9,  # Columbus
    "Cuyahoga": 10,  # Cleveland
    "Hamilton": 9,  # Cincinnati
    "Montgomery": 7,  # Dayton
    "Summit": 7,  # Akron
    "Lucas": 6,  # Toledo

    # Suburban/rural
    "Delaware": 5,
    "Licking": 4,
    "Fairfield": 4,
    "Pickaway": 3,
    "Madison": 3,
    "Union": 4,

    # Eastern (mostly rural)
    "Jefferson": 3,
    "Belmont": 2,
    "Columbiana": 3,
    "Harrison": 2,
    "Tuscarawas": 3,
}

# Distance from PA border (approximate, in miles)
# Closer = higher risk of early infestation
DISTANCE_FROM_PA = {
    # Border counties
    "Jefferson": 0,
    "Belmont": 0,
    "Columbiana": 0,
    "Harrison": 15,
    "Tuscarawas": 30,

    # Central
    "Franklin": 150,
    "Delaware": 140,
    "Licking": 130,
    "Fairfield": 135,
    "Pickaway": 160,
    "Madison": 155,
    "Union": 145,

    # Northeast
    "Cuyahoga": 80,
    "Summit": 60,

    # Southwest
    "Hamilton": 220,
    "Montgomery": 180,

    # Northwest
    "Lucas": 140,
}

# Risk calculation
def create_county_dataset():
    counties = []

    for county, info in OHIO_COUNTIES.items():
        county_data = {
            "county": county,
            "border_state": info["border_state"],
            "border_priority": info["border_priority"],
            "region": info["region"],
            "forest_coverage_pct": FOREST_COVERAGE.get(county, 20),  # Default 20%
            "urban_density": URBAN_DENSITY.get(county, 3),  # Default 3
            "distance_from_pa_miles": DISTANCE_FROM_PA.get(county, 100),  # Default 100
        }
        counties.append(county_data)

    df = pd.DataFrame(counties)

    # Proximity score (closer to PA = higher score)
    max_dist = df["distance_from_pa_miles"].max()
    df["proximity_score"] = 1 - (df["distance_from_pa_miles"] / max_dist)

    # Forest coverage score (normalized)
    df["forest_score"] = df["forest_coverage_pct"] / 100

    # Urban score (normalized)
    df["urban_score"] = df["urban_density"] / 10

    # Composite risk score (weighted average)
    # Proximity, Forest, Urban
    df["initial_risk_score"] = (
        0.5 * df["proximity_score"] +
        0.3 * df["forest_score"] +
        0.2 * df["urban_score"]
    ) * 100

    # Sort by risk score
    df = df.sort_values("initial_risk_score", ascending=False)

    return df


def create_temporal_spread_data():
    """
    Create simulated temporal spread data based on PA patterns
    Assumes exponential spread from PA border
    """
    years = range(2020, 2031)  # 2020-2030 prediction

    # Spread rate assumptions:
    # Year 1 (2020): Border counties
    # Year 2-3: Adjacent counties
    # Year 4-6: Central Ohio
    # Year 7-10: All of Ohio

    spread_timeline = {
        2020: ["Jefferson", "Belmont", "Columbiana"],  # Initial detections
        2021: ["Harrison", "Tuscarawas", "Summit"],
        2022: ["Cuyahoga", "Licking"],
        2023: ["Franklin", "Delaware", "Fairfield"],  # Columbus area
        2024: ["Union", "Madison", "Pickaway", "Montgomery"],
        2025: ["Hamilton", "Lucas"],
        2026: ["All remaining counties"]
    }

    return spread_timeline


def save_processed_data():
    """
    Save all processed datasets
    """
    DATA_PROCESSED.mkdir(parents=True, exist_ok=True)

    # County dataset
    county_df = create_county_dataset()
    county_df.to_csv(DATA_PROCESSED / "ohio_counties_risk.csv", index=False)
    print(f"Saved: {DATA_PROCESSED / 'ohio_counties_risk.csv'}")
    print(f"Counties analyzed: {len(county_df)}")
    print(f"\nTop 5 Highest Risk Counties:")
    print(county_df[["county", "initial_risk_score", "forest_coverage_pct", "distance_from_pa_miles"]].head())

    # Spread timeline
    spread_data = create_temporal_spread_data()
    with open(DATA_PROCESSED / "spread_timeline.json", "w") as f:
        json.dump(spread_data, f, indent=2)
    print(f"\nSaved: {DATA_PROCESSED / 'spread_timeline.json'}")

    return county_df


if __name__ == "__main__":
    print("=" * 60)
    print("Spotted Lanternfly Data Preparation")
    print("=" * 60)
    county_df = save_processed_data()
    # print("\nData preparation complete.")
