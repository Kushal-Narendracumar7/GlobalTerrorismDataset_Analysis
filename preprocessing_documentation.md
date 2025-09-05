# Global Terrorism Database Preprocessing Analysis

## Dataset Overview
- Original dataset: 181,691 rows × 135 columns
- Significant number of missing values across multiple columns
- Mix of numerical and categorical data types
- Final preprocessed dataset: 181,691 rows × 40 columns

## Data Cleaning Strategy

### Column Reduction
1. Removed redundant columns (multiple attack types, target types)
2. Dropped columns with excessive missing values
3. Eliminated less relevant features for analysis (resolution, location details)
4. Focus maintained on core terrorism incident attributes

### Missing Value Treatment
- Geographic data:
  - Province/City: Filled with "Unknown"
  - Latitude/Longitude: Used mean values by province
- Casualties data:
  - Kills/Wounds: Replaced nulls with 0
  - US/Terrorist casualties: Filled with 0
- Text fields:
  - Target/Summary/Motive: Filled with "Unknown"
  - Claims: Replaced nulls with 0

### Feature Engineering
- Added total_casualties column (killed + wounded)
- Renamed columns for clarity and consistency
- Maintained original row count while reducing dimensionality

## Key Decisions
1. Preserved all incident records while reducing features
2. Focused on actionable data points for analysis
3. Conservative approach to missing value imputation
4. Maintained geographical hierarchy for location analysis