# Semantic Model Validation Report

## 1. Project Overview

**Project:** AI-Powered E-Commerce Marketplace Intelligence Platform

**Dataset:** Brazilian E-Commerce Public Dataset by Olist

**Semantic Modeling Language:** Malloy

**Query Engine:** DuckDB

**Data Storage Format:** Apache Parquet

**Validation Environment:** Visual Studio Code with Malloy Extension

## 2. Semantic Model Architecture

The semantic model provides a centralized and reusable analytical layer for marketplace business intelligence.

The model includes:

- 9 data sources
- 9 primary key definitions
- 9 table relationships
- 79 business measures
- 36 reusable business views
- 7 business analytics domains

The architecture maintains the original grain of each dataset and uses many-to-one or one-to-one relationships to support consistent analytical calculations.

## 3. Source Validation

All nine data sources were validated against the cleaned Parquet datasets.

| Data Source | Expected Records | Actual Records | Status |
|---|---:|---:|---|
| Sellers | 3,095 | 3,095 | PASS |
| Customers | 99,441 | 99,441 | PASS |
| Orders | 99,441 | 99,441 | PASS |
| Order Items | 112,650 | 112,650 | PASS |
| Payments | 103,886 | 103,886 | PASS |
| Reviews | 99,224 | 99,224 | PASS |
| Products | 32,951 | 32,951 | PASS |
| Geolocation | 19,011 | 19,011 | PASS |
| Category Translation | 74 | 74 | PASS |

**Result: 9/9 sources passed.**

## 4. Join Validation

All nine relationships were evaluated for referential integrity and join coverage.

| Relationship | Unmatched Records | Status |
|---|---:|---|
| Orders → Customers | 0 | PASS |
| Order Items → Orders | 0 | PASS |
| Order Items → Products | 0 | PASS |
| Order Items → Sellers | 0 | PASS |
| Payments → Orders | 0 | PASS |
| Reviews → Orders | 0 | PASS |
| Products → Category Translation | 0 | PASS |
| Customers → Geolocation | 279 | PASS with documented limitation |
| Sellers → Geolocation | 7 | PASS with documented limitation |

Customer geolocation coverage was 99.72%, while seller geolocation coverage was 99.77%.

Unmatched geographic records were retained to preserve the completeness of the customer and seller datasets.

**Result: 9/9 relationships met the expected join coverage requirements.**

## 5. Financial KPI Validation

Financial measures were compared against the Python data validation results.

| Financial KPI | Validated Value |
|---|---:|
| Total Product Value | BRL 13,591,643.70 |
| Total Freight Value | BRL 2,251,909.54 |
| Total Order Value | BRL 15,843,553.24 |
| Delivered GMV | BRL 13,221,498.11 |
| Total Recorded Payment Value | BRL 16,008,872.12 |
| Financial Reconciliation Difference | BRL 165,318.88 |

Financial values remained consistent when order, product, and seller relationships were included in the analytical query.

The reconciliation difference originates from documented discrepancies in the source data and is not attributed to the tested semantic model joins.

Delivered GMV represents the product value of successfully delivered orders, excluding freight charges. It should not be interpreted as marketplace revenue or profit.

## 6. Business KPI Validation

Key operational and customer measures were evaluated for numerical consistency.

| Business KPI | Validated Value |
|---|---:|
| Total Orders | 99,441 |
| Delivered Orders | 96,478 |
| Canceled Orders | 625 |
| Eligible Delivery Orders | 96,470 |
| Late Orders | 6,534 |
| On-Time Orders | 89,936 |
| Late Delivery Rate | 6.77% |
| On-Time Delivery Rate | 93.23% |
| Total Reviews | 99,224 |
| Positive Reviews | 76,470 |
| Negative Reviews | 14,575 |
| Neutral Reviews | 8,179 |
| Total Products | 32,951 |
| Products with Valid Weight | 32,945 |
| Uncategorized Products | 610 |

Customer repeat purchase metrics were calculated using a multi-stage Malloy query based on unique customer identifiers and successfully delivered orders.

Delivery duration measures exclude records that fail their respective timestamp validity requirements.

## 7. Business Views Validation

The semantic model contains 36 reusable business views across seven analytical domains.

| Business Domain | Number of Views | Status |
|---|---:|---|
| Sales Performance | 4 | PASS |
| Seller Performance | 5 | PASS |
| Logistics Performance | 5 | PASS |
| Customer Analytics | 6 | PASS |
| Customer Satisfaction | 5 | PASS |
| Payment Analytics | 5 | PASS |
| Product Analytics | 6 | PASS |
| Total | 36 | PASS |

Cross-view consistency checks were performed on additive financial measures and record counts.

Non-additive measures, including percentages, averages, and distinct customer counts, must not be summed directly across analytical groups.

## 8. Known Limitations

The semantic model inherits the documented limitations of the original dataset, including:

- Incomplete geographic coverage.
- Approximate ZIP-code-level coordinates.
- Missing and inconsistent operational timestamps.
- Incomplete customer review comments.
- Missing product attributes.
- Financial reconciliation discrepancies.
- Historical rather than real-time transaction data.

Detailed explanations are available in `docs/data_quality_report.txt`.

## 9. Final Assessment

The semantic model passed the reported local source, join coverage, financial KPI, business KPI, and business view validation checks.

The model provides a reusable analytical foundation for marketplace performance monitoring, customer behavior analysis, seller evaluation, logistics optimization, and AI-assisted business intelligence.

**Local Semantic Model Status: PASS**

**Cloud Deployment Status: Pending**

**Claude MCP Integration Status: Pending**

The next phase will focus on cloud-based data hosting, server deployment, AI integration, and end-to-end system testing.