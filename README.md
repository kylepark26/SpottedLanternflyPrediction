# Spotted Lanternfly Spread Prediction for Ohio

## Project Overview

This project predicts the spread of the invasive Spotted Lanternfly in Ohio, with particular focus on when Columbus and central Ohio counties will be affected. The analysis uses spatial risk modeling and data-driven predictions based on tree distribution, forest coverage, and spread patterns observed in Pennsylvania.

## Methodology

### 1. Host Tree Risk Assessment
- Analyzed 22 tree species affected by SLF
- Created composite risk scores based on:
  - **Tree abundance** in Ohio forests (ODNR data)
  - **SLF preference/sensitivity** for each species
- **Finding:** Maple trees pose the highest risk (most abundant + high SLF preference)

### 2. Spatial Risk Mapping
Evaluated risk factors by county:
- **Proximity to Pennsylvania border** - Primary entry point for SLF
- **Forest coverage percentage** - More trees = more habitat
- **Urban density** - Cities facilitate spread through human transport

### 3. Temporal Spread Prediction
Built a predictive model estimating when each county will be infested:
- Natural spread rate: ~25 miles/year
- Urban centers experience accelerated spread (human transport of goods)
- Model accounts for forest density and detection difficulty

### 4. Economic Impact Estimation
- Based on Pennsylvania studies ($324M annual crop loss)
- Scaled to Ohio population and agriculture
- **Estimated Ohio impact:** ~$298M annually when fully infested

## Key Findings

### Columbus (Franklin County)
- **Predicted infestation year:** 2026
- **Time from first OH sighting:** 6 years (first detected 2020)
- **Risk score:** 45.9/100
- **Distance from PA border:** 150 miles
- **Estimated economic impact:** $38.7M annually

### Highest Risk Counties
1. **Jefferson County** - PA border, 45% forest coverage
2. **Belmont County** - PA border, 50% forest coverage
3. **Harrison County** - Near PA, 55% forest coverage (highest in state)

## Data Sources

1. **Ohio Department of Natural Resources**
   - Trees of Ohio Field Guide (species distribution)
   - Ohio Forest Action Plan 2020 (forest coverage data)

2. **Ohio Department of Agriculture**
   - SLF first sighting in Ohio: 2020
   - Invasive species tracking

3. **Penn State University**
   - Economic impact studies
   - Host tree preference research

4. **Cornell Cooperative Extension**
   - SLF distribution maps
   - Spread pattern analysis

## Model Assumptions & Limitations

### Assumptions
- Natural spread rate of 25 miles/year (based on PA data)
- Urban centers accelerate spread by 1-2 years
- High forest coverage delays detection/control
- No major intervention efforts modeled

### Limitations
- Model uses limited Ohio county sample (17 major counties not 88 counties)
- Economic estimates are scaled from PA data, not Ohio-specific
- Does not account for:
  - Climate variations
  - Specific pesticide interventions
  - Public awareness campaigns
  - Quarantine effectiveness


## References

- Green Giant Tree Care. "Spotted Lanternfly Host Trees." https://www.greengianthc.com/tree-care/spotted-lanternfly/
- Ohio Department of Natural Resources. "Trees of Ohio Field Guide." 2020.
- Ohio Department of Agriculture. "Spotted Lanternfly Information." https://agri.ohio.gov/divisions/plant-health/invasive-pests/slf
- Penn State Extension. "Spotted Lanternfly Economic Impact." https://www.psu.edu/news/research/story/scientists-examine-potential-economic-impact-spotted-lanternfly-pa
- Cornell Cooperative Extension. "Spotted Lanternfly Distribution Maps." https://cals.cornell.edu/ipm

