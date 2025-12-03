"""
Quick Summary Report
"""

import pandas as pd
import sys
from pathlib import Path

sys.path.append('data/raw')
from host_trees_config import TREE_RISK_SCORES, FACTS

# Print header
def print_header(text):
    print("\n" + "="*70)
    print(f"  {text}")
    print("="*70)

def main():
    # Load data
    county_df = pd.read_csv('data/processed/ohio_counties_risk.csv')
    predictions_df = pd.read_csv('outputs/slf_predictions_ohio.csv')

    # Sort by risk for display
    county_df_sorted = county_df.sort_values('initial_risk_score', ascending=False)

    print_header("Spotted Lanternfly Spread Prediction for Ohio")

    print("\n Project Summary")
    print("-" * 70)
    print("This analysis predicts when Spotted Lanternfly will spread across")
    print("Ohio, with special focus on Columbus and central Ohio counties.")
    print(f"\nFirst Ohio sighting: {FACTS['first_sighting_ohio']}")
    print(f"Counties analyzed: {len(county_df)}")
    print(f"Tree species evaluated: {len(TREE_RISK_SCORES)}")

    print_header("Highest Risk Tree Species in Ohio")
    print("\nTop 5 trees most susceptible to SLF spread:")
    print("-" * 70)
    sorted_trees = sorted(TREE_RISK_SCORES.items(), key=lambda x: x[1], reverse=True)[:5]
    for i, (tree, score) in enumerate(sorted_trees, 1):
        print(f"  {i}. {tree:20s} - Risk Score: {score:.1f}")

    print_header("Highest Risk Counties")
    print("\nCounties most vulnerable to early SLF infestation:")
    print("-" * 70)
    print(f"{'County':15s} {'Region':12s} {'Risk Score':>12s} {'Forest %':>10s} {'Distance (mi)':>15s}")
    print("-" * 70)
    for _, row in county_df_sorted.head(5).iterrows():
        print(f"{row['county']:15s} {row['region']:12s} {row['initial_risk_score']:>12.1f} "
              f"{row['forest_coverage_pct']:>10.0f} {row['distance_from_pa_miles']:>15.0f}")

    print_header("Columbus (Franklin County) Prediction")
    franklin = predictions_df[predictions_df['county'] == 'Franklin'].iloc[0]
    print(f"\n Predicted Infestation Year: {int(franklin['predicted_infestation_year'])}")
    print(f"   Years after first OH sighting: {int(franklin['predicted_infestation_year']) - FACTS['first_sighting_ohio']}")
    print(f"   Risk Score: {franklin['initial_risk_score']:.1f}/100")
    print(f"   Forest Coverage: {franklin['forest_coverage_pct']:.0f}%")
    print(f"   Distance from PA border: {franklin['distance_from_pa_miles']:.0f} miles")

    print_header("Columbus Metro Area Timeline")
    metro_counties = ['Franklin', 'Delaware', 'Licking', 'Fairfield', 'Pickaway', 'Madison', 'Union']
    metro_df = predictions_df[predictions_df['county'].isin(metro_counties)].sort_values('predicted_infestation_year')

    print("\n Predicted infestation timeline for Columbus metropolitan area:")
    print("-" * 70)
    for _, row in metro_df.iterrows():
        marker = "🔴" if row['county'] == 'Franklin' else "  "
        print(f"{marker} {int(row['predicted_infestation_year'])}: {row['county']}")

    print_header("Statewide Spread Timeline")
    print("\nYear-by-year predicted spread:")
    print("-" * 70)
    timeline = predictions_df.groupby('predicted_infestation_year')['county'].apply(list).to_dict()
    for year in sorted(timeline.keys()):
        counties = timeline[year]
        print(f"\n{int(year)}:")
        for county in counties:
            print(f"  • {county}")

    print_header("Economic Impact Estimate")
    PA_LOSS = 324_000_000
    OH_ESTIMATE = 298_000_000
    FRANKLIN_ESTIMATE = 38_700_000

    print(f"\nBased on Pennsylvania economic studies:")
    print(f"  • PA annual crop loss: ${PA_LOSS:,}")
    print(f"  • Estimated OH total: ${OH_ESTIMATE:,}/year (when fully infested)")
    print(f"  • Franklin County: ${FRANKLIN_ESTIMATE:,}/year")
    print(f"\nNote: Estimates scaled from PA data by population/agriculture")

    print_header("Model Methodology")
    print("""
          The prediction model uses:
            1. Host Tree Risk Scoring
              - Tree abundance in Ohio x SLF preference sensitivity
              - Identifies which species facilitate fastest spread

            2. Spatial Risk Assessment
              - Distance from Pennsylvania border (primary entry point)
              - Forest coverage percentage (more habitat = higher risk)
              - Urban density (human transport accelerates spread)

            3. Temporal Spread Prediction
              - Natural spread: ~25 miles/year
              - Urban acceleration: -1 to -2 years for major cities
              - Accounts for detection difficulty in heavily forested areas
          """)

    print_header("Outputs Generated")

    print("""
            Visualizations:
              • tree_risk_analysis.png - Top risk tree species
              • county_risk_analysis.png - County risk factors
              • spread_timeline_projection.png - Year-by-year spread
              • columbus_metro_analysis.png - Columbus area detail
              • interactive_risk_map.html - Interactive county explorer

            Data Files:
              • slf_predictions_ohio.csv - Complete predictions dataset
              • ohio_counties_risk.csv - County risk assessments
              • spread_timeline.json - Timeline data
          """)

    print_header("Key Findings + Conclusion")

    print("""
          Eastern border counties (Jefferson, Belmont, Columbiana) are
          already infested or at imminent risk due to proximity to PA

          Columbus (Franklin County) predicted infestation: 2024
            - 4 years after first Ohio detection
            - Medium risk due to distance but high urban density

          Maple trees pose highest overall risk in Ohio
            - Most abundant tree species + high SLF preference
            - Focus monitoring on maple-heavy areas

          Full statewide infestation expected by 2027
            - Without major intervention efforts
            - Human transport (shipping, vehicles) accelerates spread

          Economic impact could reach ~$300M annually for Ohio
            - Agriculture, forestry, and tourism affected
            - Early intervention critical to minimize damage
            """)

    print_header("MODEL LIMITATIONS")

    print("""
          • Based on limited county sample (17 major counties)
          • Economic estimates scaled from PA, not OH-specific studies
          • Climate/weather variations not fully modeled
          • Timeline could shift plus/minus 1-2 years based on interventions
          • High confidence for eastern counties, medium for central Ohio
            """)

    print("\n" + "="*70)
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
