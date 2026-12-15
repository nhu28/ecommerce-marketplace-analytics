
# AI-Powered E-Commerce Marketplace Intelligence Platform

An end-to-end business analytics platform that enables users to explore e-commerce marketplace performance through natural language queries using Claude AI, Malloy, and a cloud-hosted MCP server.

## 1. Project Overview

This project transforms historical e-commerce transaction data into an accessible business intelligence platform. Instead of manually writing SQL or building individual reports, business users can ask questions in natural language and receive data-driven insights, visualizations, and business recommendations.

The platform is designed for business analysts, marketplace managers, and operations teams.

### Why I Built This

As a graduate student in Business Analytics, I wanted to build a project that goes beyond traditional dashboards and demonstrates how data engineering, business intelligence, and artificial intelligence can work together to solve real business problems.

I am particularly interested in e-commerce analytics because online marketplaces generate large amounts of data, but transforming that data into actionable business insights can be challenging.

I built this platform to help business analysts, marketplace managers, and operations teams explore complex business data through natural language without requiring advanced programming or SQL skills.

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
### Data Source, Attribution, and License

The original dataset was provided by Olist through the Brazilian E-Commerce Public Dataset on Kaggle.

- [Original Olist Dataset](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce)
- [Processed Parquet Dataset on Hugging Face](https://huggingface.co/datasets/rachelvo/olist-ecommerce-analytics)

The processed dataset is published under the Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International license (CC BY-NC-SA 4.0).

This project is intended for educational, research, and non-commercial portfolio purposes. Credit for the original dataset belongs to Olist.
## 4. System Architecture

```mermaid
flowchart TD
    A[Olist Raw CSV Data] --> B[Python and Pandas]
    B --> C[Data Cleaning and Validation]
    C --> D[Processed Parquet Data]
    D --> HF[Hugging Face Dataset]
    HF --> E[DuckDB]
    E --> F[Malloy Semantic Model]
    F --> G[Malloyyo Server]
    G --> H[MCP Connector]
    H --> I[Claude AI]
    I --> J[Business Insights and Visualizations]

    K[Google Cloud Run] -. Hosts .-> G
    L[GitHub Repository] -. Publishes Model .-> G
    M[Neon PostgreSQL] -. Server Metadata .-> G
    N[Google OAuth] -. Authentication .-> G
    O[Google Secret Manager] -. Secure Credentials .-> G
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
| Hugging Face | Hosting processed Parquet datasets |
| Google Secret Manager | Secure storage of authentication and database credentials |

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

### Technical Challenges and Solutions

#### 1. Maintaining Data Integrity

The Olist dataset contains nine related tables with different levels of granularity. Incorrect joins could introduce duplicate records and inaccurate business metrics.

I validated primary keys, foreign keys, composite keys, and relationship cardinalities before developing the semantic model.

#### 2. Handling Incomplete Geographic Coverage

Geographic validation identified 279 customer records and seven seller records without matching geographic information.

The geographic coverage rates were approximately 99.72% for customers and 99.77% for sellers.

Instead of removing these records or fabricating coordinates, I preserved them using left joins and documented the geographic coverage limitation.

#### 3. Preventing Financial Double Counting

An order can contain multiple order items and multiple payment transactions. Joining these tables directly could inflate financial totals.

I aggregated order items and payments independently at the order level before performing financial reconciliation.

#### 4. Standardizing Business Metrics

Different analytical queries may produce inconsistent results if business metrics are defined independently.

I centralized KPI definitions within the Malloy semantic model to maintain consistent business logic across natural language queries.

#### 5. Securing Cloud Deployment

Authentication credentials and database connection information must not be exposed in public repositories.

Google Secret Manager was used to store sensitive deployment credentials separately from the project source code.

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

## 12. Run It Yourself

### Connect Through Claude

The easiest way to explore this project is through Claude. No programming experience, software installation, or local data setup is required.

The connector has been successfully tested using a free Claude account. No paid subscription was required for the tested workflow.

#### Step 1: Access Claude

1. Visit [Claude](https://claude.ai/).
2. Create a free account or sign in to your existing account.
3. Click your profile icon in the bottom-left corner.
4. Open **Settings**.

#### Step 2: Add the Custom Connector

1. Select **Plugins** from the Settings menu.
2. Select the **Connectors** tab.
3. Click **Find and add more plugins**.
4. Select **Add custom connector**.
5. Enter the following information:

   **Connector Name:**

   ```
   E-Commerce Marketplace Analytics
   ```

   **MCP Server URL:**

   ```
   https://malloyyo-server-148400047418.us-west1.run.app/mcp
   ```

6. Click **Add**.

#### Step 3: Authenticate and Enable the Connector

1. Complete the authentication process using your Google account when prompted.
2. Return to Claude after authentication.
3. Start a new conversation.
4. Open the tools or connectors menu.
5. Make sure the **E-Commerce Marketplace Analytics** connector is enabled.

#### Step 4: Ask a Business Question

Enter a business question in plain English.

For example:

> Which five Brazilian states generate the highest sales revenue? Create a visualization and explain the geographic distribution of sales.

Claude will identify the appropriate data source, generate a Malloy query, and request access to the connected semantic model.

#### Step 5: Authorize the Query

When Claude displays a permission request to use **Query a Malloy model** from **E-Commerce Marketplace Analytics**, select one of the following options:

- **Allow once:** Authorize the current query only.
- **Always allow:** Authorize future requests from this tool without repeated approval.

If Claude asks whether to switch to Auto mode, you can select **Stay in Manual** to retain control over tool permissions.

#### Step 6: Explore the Results

Claude executes the query through the MCP connector and presents the analytical results.

Depending on the question, the response may include:

- Business metrics and numerical results
- Tables and rankings
- Interactive charts and visualizations
- Trend analysis
- Business insights and explanations

Look for **Used E-Commerce Marketplace Analytics** in the response to confirm that Claude has used the project's connector.

### Example Business Questions

| Business Area | Example Question |
|---|---|
| Sales Performance | Which five product categories generate the most revenue? |
| Geographic Analysis | Which five Brazilian states generate the highest sales revenue? |
| Customer Satisfaction | How do customer review scores differ between on-time and late deliveries? |
| Seller Performance | Which sellers generate the most revenue? |
| Sales Trends | Show monthly sales revenue in 2017 using a line chart. |
| Payment Analysis | What are the most popular payment methods? |
| Delivery Performance | Which customer states experience the longest delivery delays? |

Claude queries the Malloy semantic model directly, allowing users to explore business metrics and generate visualizations without writing SQL.

### Explore the Model Locally

For developers and technical users who want to explore the underlying semantic model:

1. Clone the [GitHub repository](https://github.com/nhu28/ecommerce-marketplace-analytics).
2. Install [Visual Studio Code](https://code.visualstudio.com/).
3. Install the Malloy extension for VS Code.
4. Open the `.malloy` model files.
5. Explore the defined dimensions, measures, and table relationships.
6. Configure the data paths if necessary and execute analytical queries using DuckDB.

The processed Parquet datasets are publicly available on [Hugging Face](https://huggingface.co/datasets/rachelvo/olist-ecommerce-analytics).

### Important Notes

- The MCP endpoint is not a standalone website. It must be added as a custom connector in Claude.
- Users connecting through Claude do not need to download the datasets or rebuild the data cleaning pipeline.
- The connector relies on the deployed malloyyo server running on Google Cloud Run.
- Claude's interface and connector availability may vary depending on the account and application version.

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

This project was developed as a graduate business analytics final project demonstrating data engineering, semantic modeling, cloud deployment, business intelligence, and AI integration.
