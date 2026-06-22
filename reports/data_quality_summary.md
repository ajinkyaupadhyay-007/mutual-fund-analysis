# Data Quality Summary – Day 1

## Overview

A total of 10 mutual fund datasets were ingested and profiled using Pandas. Initial data quality checks included dataset dimensions, data types, sample records, missing value analysis, duplicate row analysis, and AMFI code validation.

## Data Quality Checks Performed

* Verified dataset shape using `.shape`
* Inspected column data types using `.dtypes`
* Reviewed sample records using `.head()`
* Identified missing values using `.isnull().sum()`
* Checked for duplicate rows using `.duplicated().sum()`
* Validated AMFI scheme code consistency across datasets

## Key Findings

* No duplicate rows were identified in any of the 10 datasets.
* All AMFI scheme codes in `01_fund_master` were successfully matched with `02_nav_history`, indicating complete referential integrity.
* Numeric columns such as NAV values, expense ratios, AUM figures, returns, and transaction amounts were correctly inferred as `int64` or `float64`.

## Missing Values

* The `yoy_growth_pct` column in `04_monthly_sip_inflows` contains 12 missing values.
* No other missing values were detected across the datasets.

## Data Type Observations

Several date and period-related columns are currently stored as `object` and require conversion during preprocessing:

* `launch_date` in `01_fund_master`
* `date` in `02_nav_history`
* `date` in `03_aum_by_fund_house`
* `month` in `04_monthly_sip_inflows`
* `month` in `05_category_inflows`
* `month` in `06_industry_folio_count`
* `transaction_date` in `08_investor_transactions`
* `portfolio_date` in `09_portfolio_holdings`
* `date` in `10_benchmark_indices`

The `month` columns contain values in `YYYY-MM` format and should be converted to an appropriate date or period data type.

## Additional Observations

* Alphanumeric columns such as `sebi_category_code` are correctly stored as `object`.
* Categorical fields such as `fund_house`, `category`, `risk_category`, `city_tier`, and `transaction_type` may be converted to the `category` data type in future optimization steps.

## Conclusion

The datasets demonstrate strong overall quality with no duplicate records, minimal missing data, and complete AMFI code coverage. The primary preprocessing requirement for subsequent phases is the conversion of date-related columns to appropriate date formats and the investigation of missing values in `yoy_growth_pct`.
