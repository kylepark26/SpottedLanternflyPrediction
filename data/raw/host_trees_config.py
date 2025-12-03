"""
Host Tree Configuration for Spotted Lanternfly Analysis

Ohio-specific tree abundance and SLF sensitivity data
"""

# Trees affected by Spotted Lanternfly
# https://www.greengianthc.com/tree-care/spotted-lanternfly/spotted-lanternfly-host-trees/

HOST_TREES = [
    "Tree of Heaven",  # Ailanthus altissima - Primary host
    "Maple",
    "Oak",
    "Tulip Poplar",
    "Hickory",
    "American Beech",
    "Sycamore",
    "Black Cherry",
    "Black Walnut",
    "Dogwood",
    "Sassafras",
    "Black Gum",
    "Birch",
    "Willow",
    "Service Berry",
    "Pine",
    "Grape",  # Vine species
    "Hops",
    "Apple",
    "Peaches",
    "Plums",
    "Cherries"
]

# Ohio abundance ranking (by estimated forest volume/population)
# Ranked by Gemini based on Ohio forest composition
OHIO_ABUNDANCE = {
    "Maple": 1,  # Most abundant
    "Oak": 2,
    "Tulip Poplar": 3,
    "Hickory": 4,
    "American Beech": 5,
    "Sycamore": 6,
    "Black Cherry": 7,
    "Black Walnut": 8,
    "Dogwood": 9,
    "Sassafras": 10,
    "Black Gum": 11,
    "Birch": 12,
    "Willow": 13,
    "Service Berry": 14,
    "Pine": 15,
    "Tree of Heaven": 16,  # Invasive but common in disturbed areas
    "Cherries": 17,
    "Plums": 18,
    "Apple": 19,
    "Peaches": 20,
    "Grape": 21,
    "Hops": 22
}

# SLF host preference/sensitivity ranking
# Based on research and observed damage
# Higher score = more preferred by SLF
SLF_SENSITIVITY = {
    "Tree of Heaven": 10,  # Primary preferred host
    "Grape": 9,  # Highly susceptible
    "Black Walnut": 8,
    "Willow": 8,
    "Maple": 7,
    "Apple": 7,
    "Peaches": 7,
    "Plums": 7,
    "Oak": 6,
    "Birch": 6,
    "Cherries": 6,
    "Tulip Poplar": 5,
    "Hickory": 5,
    "Sycamore": 5,
    "Black Cherry": 5,
    "Black Gum": 4,
    "Dogwood": 4,
    "American Beech": 4,
    "Sassafras": 3,
    "Service Berry": 3,
    "Pine": 3,
    "Hops": 8
}

# Calculate composite risk score (abundance * sensitivity)
# Higher score = higher risk for SLF spread
def calculate_risk_score(tree):
    """
    Calculate composite risk score for a tree species

    Risk = (normalized abundance) * (sensitivity)

    Abundance is normalized so higher rank (more common) = higher score
    """
    abundance_rank = OHIO_ABUNDANCE.get(tree, 0)
    sensitivity = SLF_SENSITIVITY.get(tree, 0)

    if abundance_rank == 0 or sensitivity == 0:
        return 0

    # Normalize abundance: rank 1 = highest score
    max_rank = max(OHIO_ABUNDANCE.values())
    normalized_abundance = (max_rank - abundance_rank + 1) / max_rank

    # Normalize sensitivity to 0-1 scale
    normalized_sensitivity = sensitivity / 10.0

    return normalized_abundance * normalized_sensitivity * 100

# Generate risk scores for all trees
TREE_RISK_SCORES = {tree: calculate_risk_score(tree) for tree in HOST_TREES}

# Key facts for the model
FACTS = {
    "first_sighting_ohio": 2020,
    "origin": "Berks County, PA",
    "eggs_per_sac": (30, 50),  # Range
    "primary_host": "Tree of Heaven"
}

# Ohio county data - focus areas
FOCUS_COUNTIES = [
    "Franklin",  # Columbus
    "Hamilton",  # Cincinnati - border with high risk
    "Cuyahoga",  # Cleveland
    "Jefferson",  # Eastern border near PA
    "Belmont",   # Eastern border near PA
    "Columbiana" # Eastern border near PA
]

if __name__ == "__main__":
    # Display tree risk rankings
    print("Tree Risk Scores (Abundance × Sensitivity):")
    print("=" * 50)
    sorted_trees = sorted(TREE_RISK_SCORES.items(), key=lambda x: x[1], reverse=True)
    for tree, score in sorted_trees:
        abundance = OHIO_ABUNDANCE.get(tree, "N/A")
        sensitivity = SLF_SENSITIVITY.get(tree, "N/A")
        print(f"{tree:20s} | Score: {score:5.2f} | Abundance Rank: {abundance:2} | Sensitivity: {sensitivity:2}")
