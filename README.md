
# AI-Powered E-Commerce Marketplace Intelligence Platform

An end-to-end business analytics platform that enables users to explore e-commerce marketplace performance through natural language queries using Claude AI, Malloy, and a cloud-hosted MCP server.

## 1. Project Overview

This project transforms historical e-commerce transaction data into an accessible business intelligence platform. Instead of manually writing SQL or building individual reports, business users can ask questions in natural language and receive data-driven insights, visualizations, and business recommendations.

The platform is designed for business analysts, marketplace managers, and operations teams.

## 2. Business Objectives

- Monitor marketplace sales performance and Gross Merchandise Value (GMV).
- Identify high-performing product categories and sellers.
- Analyze customer purchasing behavior.
- Evaluate delivery efficiency and logistics performance.
- Understand customer satisfaction and review patterns.
- Analyze payment methods and installment behavior.
- Support data-driven business decision-making through conversational AI.

## 3. Dataset

The project uses the Brazilian E-Commerce Public Dataset by Olist, available on Kaggle.

Dataset:
https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce

The data contains historical marketplace transactions from 2016 to 2018.

| Dataset | Records |
|---|---:|
| Customers | 99,441 |
| Orders | 99,441 |
| Order Items | 112,650 |
| Payments | 103,886 |
| Reviews | 99,224 |
| Products | 32,951 |
| Sellers | 3,095 |
| Processed Geolocation | 19,011 |
| Category Translation | 74 |

## 4. System Architecture

```mermaid
flowchart TD
    A[Olist Raw CSV Data] --> B[Python and Pandas]
    B --> C[Data Cleaning and Validation]
    C --> D[Processed Parquet Data]
    D --> E[DuckDB]
    E --> F[Malloy Semantic Model]
    F --> G[Malloyyo Server]
    G --> H[MCP Connector]
    H --> I[Claude AI]
    I --> J[Business Insights and Visualizations]
    K[Google Cloud Run] -. Hosts .-> G
    L[GitHub Repository] -. Publishes Model .-> G
```

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data preparation and validation |
| Pandas | Data cleaning and transformation |
| Parquet | Efficient analytical data storage |
| DuckDB | Analytical query execution |
| Malloy | Semantic modeling and business metrics |
| Malloyyo | Semantic model publishing and MCP serving |
| PostgreSQL | Server metadata storage |
| Neon | Managed PostgreSQL hosting |
| Docker | Application containerization |
| Google Cloud Run | Cloud deployment |
| Google OAuth | User authentication |
| GitHub | Version control and model publishing |
| MCP | AI-to-data connectivity |
| Claude AI | Conversational business analytics |

## 6. Data Cleaning and Validation

The data preparation pipeline includes:

- Data type standardization
- Missing value analysis
- Duplicate detection
- Primary key validation
- Foreign key validation
- Composite key validation
- Geographic data aggregation
- Business rule validation
- Join cardinality validation
- Financial reconciliation
- Delivery timestamp validation

Data quality issues are documented rather than silently removed or replaced with fabricated values.

Detailed documentation:
[Data Quality Report](docs/data_quality_report.txt)

## 7. Data Modeling

The project uses a fact constellation schema consisting of four fact tables and five dimension tables.

### Fact Tables

- Orders
- Order Items
- Payments
- Reviews

### Dimension Tables

- Customers
- Sellers
- Products
- Geolocation
- Category Translation

The model preserves the grain of each dataset and uses validated relationships to reduce the risk of duplicated records and incorrect aggregations.

Detailed documentation:
[Data Model](docs/data_model.md)

## 8. Malloy Semantic Model

The semantic model provides reusable business definitions through:

- Primary and composite keys
- Table relationships
- Business dimensions
- Calculated measures
- Analytical views
- Standardized KPI definitions

The semantic layer helps maintain consistent business logic across different analytical queries.

Model:
[Semantic Model](models/ecommerce.malloy)

Documentation:

- [Business Metrics](docs/business_metrics.md)
- [Semantic Model Validation](docs/semantic_model_validation.md)

## 9. Business Analytics Capabilities

### Sales Performance

- Total orders
- Delivered GMV
- Average order value
- Product category performance
- Sales trends

### Logistics Performance

- Delivery rate
- Cancellation rate
- Average delivery time
- Late delivery rate
- Geographic delivery performance

### Seller Performance

- Seller GMV
- Active sellers
- Seller order volume
- Seller contribution to marketplace sales

### Customer Analytics

- Unique customers
- Customer purchasing behavior
- Average review score
- Positive and negative review rates
- Delivery performance and customer satisfaction

### Payment Analytics

- Total payment value
- Payment method distribution
- Credit card usage
- Installment behavior

## 10. Selected Analytical Results

| Business Metric | Value |
|---|---:|
| Total Orders | 99,441 |
| Delivered Orders | 96,478 |
| Canceled Orders | 625 |
| Delivery Rate | 97.02% |
| Delivered GMV | R$13,221,498.11 |
| Total Payment Value | R$16,008,872.12 |
| Average Review Score for On-Time Deliveries | 4.29 |
| Average Review Score for Late Deliveries | 2.27 |

The customer satisfaction analysis indicates a strong association between delivery delays and negative customer reviews. This relationship should not be interpreted as proof of causation.

## 11. Live Platform

Malloyyo Server:

https://malloyyo-server-148400047418.us-west1.run.app

MCP Connector:

https://malloyyo-server-148400047418.us-west1.run.app/mcp

GitHub Repository:

https://github.com/nhu28/ecommerce-marketplace-analytics

Access is subject to authentication and configured user permissions.

## 12. How to Use the Platform

1. Open Claude.
2. Navigate to Plugins or Connectors.
3. Select Add custom connector.
4. Enter the MCP connector URL.
5. Complete the authentication process.
6. Enable the Ecommerce Marketplace Analytics connector.
7. Ask a business question in natural language.

### Example Questions

- What is the total number of orders and the delivery rate?
- Which product categories generate the highest delivered GMV?
- How are delivery delays associated with customer satisfaction?
- Which sellers contribute the most to marketplace GMV?
- What are the most commonly used payment methods?

The platform retrieves information through the Malloy semantic model and presents analytical results through Claude.

## 13. Repository Structure

```text
ecommerce-marketplace-analytics/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   ├── business_metrics.md
│   ├── data_model.md
│   ├── data_quality_report.txt
│   └── semantic_model_validation.md
├── models/
│   └── ecommerce.malloy
├── scripts/
│   ├── data_cleaning.py
│   ├── data_exploration.py
│   ├── data_modeling.py
│   └── data_validation.py
├── index.malloy
├── .gitignore
└── README.md
```

Raw and processed datasets may be excluded from version control. Authentication credentials and deployment secrets must not be committed to GitHub.

## 14. Data Limitations

- The dataset represents historical rather than real-time transactions.
- Some customer and seller ZIP codes do not have matching geographic coordinates.
- Geographic coordinates represent approximate ZIP-level locations.
- Some delivery timestamps and product attributes are missing.
- Some operational timestamps contain chronological inconsistencies.
- Financial reconciliation identifies unmatched records and payment discrepancies.
- Review text is unavailable for many customer reviews.
- GMV represents merchandise value, not marketplace revenue or profit.
- AI-generated recommendations require human review and validation.

## 15. Future Improvements

- Automated and incremental data ingestion
- Scheduled data quality monitoring
- Real-time marketplace analytics
- Demand forecasting
- Customer segmentation
- Seller performance monitoring
- Delivery risk prediction
- Expanded automated semantic model testing

## 16. Author

**Thi Quynh Nhu Vo**

Master of Science in Business Analytics  
Gonzaga University

This project was developed as a graduate business analytics final project and a professional portfolio demonstrating data engineering, semantic modeling, cloud deployment, business intelligence, and AI integration.
