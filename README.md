# 📊 Snowflake Data Metric Function (DMF) Manager

A comprehensive, enterprise-grade **Streamlit in Snowflake** application for managing Snowflake Data Metric Functions (DMFs) and automated data quality monitoring. This interactive tool provides an intuitive interface to browse your data, apply system or custom AI-generated DMFs, and set up sophisticated quality expectations for continuous data monitoring with intelligent alerting.

> **🚀 Quick Start**: Deploy this Streamlit app directly in your Snowflake environment for seamless data quality monitoring with zero external dependencies.

## 🌟 Key Value Propositions

- **Zero-Code Data Quality**: Set up comprehensive data quality monitoring without writing SQL
- **AI-Powered Intelligence**: Leverage Snowflake Cortex to generate custom business logic DMFs
- **Real-Time Monitoring**: Configure schedules from real-time (1 minute) to batch (monthly)
- **Smart Expectations**: Get intelligent suggestions based on your actual data patterns
- **Enterprise Ready**: Built for production environments with comprehensive error handling
- **Native Snowflake Integration**: Runs directly in Snowflake as a Streamlit app with full session context

## 🚀 Quick Deployment (Streamlit in Snowflake)

### Prerequisites
- Snowflake account with Streamlit enabled
- Appropriate database, schema, and warehouse permissions
- ACCOUNTADMIN or role with DMF creation privileges

### 1-Minute Deployment
```sql
-- Create the Streamlit app in Snowflake
CREATE STREAMLIT DMF_MANAGER
  ROOT_LOCATION = '@your_stage'
  MAIN_FILE = 'app.py'
  QUERY_WAREHOUSE = 'your_warehouse';

-- Grant access to users/roles
GRANT USAGE ON STREAMLIT DMF_MANAGER TO ROLE DATA_ANALYST;
```

### Alternative: Upload via Snowsight
1. Go to **Streamlit** in Snowsight navigation
2. Click **"+ Streamlit App"**
3. Upload `app.py` file
4. Select warehouse and run
5. Start monitoring your data quality immediately!

> **💡 Pro Tip**: The app automatically uses your current Snowflake session, so no additional connection configuration needed!

## 🖥️ Application Interface Overview

### Two-Panel Design
- **Left Panel (Data Explorer)**: 
  - 📂 Database → Schema → Table navigation
  - 👁️ Live data preview (100 rows)
  - 📊 Automatic column type detection
  - 📈 Table statistics and insights

- **Right Panel (DMF Control Center)**:
  - ⏰ Schedule management (CRITICAL: Required first step)
  - 🎯 8 DMF categories with smart suggestions
  - 🧠 AI-powered custom DMF generation
  - ⚙️ Expectation templates and management

### Key UI Features
- **Persistent Session State**: Remembers your selections and configurations
- **Smart Expandable Sections**: Auto-expand based on context and requirements
- **Real-Time Debug Information**: Shows SQL generation and execution details
- **Interactive Suggestion Buttons**: One-click application of recommended thresholds
- **Template Library**: Pre-built patterns for common data quality scenarios

## 🎯 5-Minute Quick Start Workflow

### Step 1: Launch & Navigate (30 seconds)
1. Open the Streamlit app in Snowflake
2. Select Database → Schema → Table from dropdowns
3. Preview your data in the left panel

### Step 2: Create Schedule (30 seconds) - **CRITICAL FIRST STEP**
1. Expand "📅 Data Metric Schedule" section 
2. Select interval (start with "5 minutes" for testing)
3. Click "🕒 Create Data Metric Schedule"
4. ✅ Wait for success confirmation

### Step 3: Apply Your First DMF (2 minutes)
1. Choose a DMF category (start with **Volume** - easiest)
2. Check "Add Quality Expectation" 
3. Click a smart suggestion button (e.g., "Not empty")
4. Click "Apply Row Count DMF"
5. ✅ See success message and generated SQL

### Step 4: Add More DMFs (2 minutes)
1. Try **Freshness** (if you have timestamp columns)
2. Try **Accuracy** (pick a column, use "< 5% nulls" suggestion)
3. Each DMF takes 10-20 seconds to configure

### Step 5: Monitor Results (Ongoing)
1. Check "📋 Manage Existing DMFs" section
2. Click "🔍 Show Current DMFs" to see your setup
3. DMFs now evaluate on your schedule automatically!

> **🎉 Congratulations!** You've just set up enterprise-grade data quality monitoring in under 5 minutes!

## 🚀 Comprehensive Feature Set

### 📊 Data Exploration & Discovery
- **Multi-Level Navigation**: Hierarchical browser for databases → schemas → tables
- **Rich Data Preview**: Interactive table view with up to 100 rows and full column visibility
- **Detailed Schema Inspection**: Complete column metadata including types, constraints, and nullability
- **Advanced Table Statistics**: Row counts, data distribution insights, and uniqueness analysis
- **Smart Column Detection**: Automatic identification of numeric, timestamp, and categorical columns
- **Data Type Intelligence**: Context-aware suggestions based on column types and data patterns

### 🔧 Data Metric Functions (DMFs) - Complete Suite

The application provides **8 comprehensive DMF categories**, each with intelligent suggestions and automated configuration:

| Category | Purpose | Key Features |
|----------|---------|--------------|
| 🕐 **Freshness** | Data recency tracking | Timestamp analysis, SLA monitoring |
| 📈 **Volume** | Table size monitoring | Row count validation, growth tracking |
| ✅ **Accuracy** | Data completeness | NULL/blank detection, quality scoring |
| 📊 **Statistics** | Numerical analysis | AVG/MIN/MAX/STDDEV monitoring |
| 🔍 **Uniqueness** | Duplicate detection | Single/multi-column uniqueness |
| 📋 **Business Rules** | Custom validation | Accepted values, range checks |
| 🧠 **AI Custom DMFs** | Cortex-powered logic | Natural language → SQL generation |
| ⚙️ **Management** | DMF operations | View, modify, template library |

#### 1. **Freshness Monitoring** 🕐
Track data recency and timeliness across your data pipeline:
- **Timestamp Analysis**: Works with DATE, TIMESTAMP, DATETIME columns
- **Multi-Timezone Support**: Handles timezone-aware timestamp comparisons
- **Lag Detection**: Identifies data delivery delays and pipeline issues
- **Historical Trends**: Track freshness patterns over time

#### 2. **Volume Monitoring** 📈
Comprehensive data volume and growth tracking:
- **Row Count Monitoring**: Track table size changes over time
- **Growth Rate Analysis**: Detect unusual growth patterns or data loss
- **Threshold Alerting**: Set minimum/maximum row count boundaries
- **Comparative Analysis**: Compare current volume against historical baselines

#### 3. **Accuracy & Completeness Checks** ✅
Advanced data quality validation:
- **NULL Analysis**: COUNT and PERCENTAGE of missing values
- **Blank Value Detection**: Empty strings, whitespace-only values
- **Data Completeness Scoring**: Overall completeness metrics
- **Column-Level Profiling**: Per-column quality assessment
- **Cross-Column Validation**: Relationship-based quality checks

#### 4. **Statistical Analysis** 📊
Mathematical data quality monitoring:
- **Descriptive Statistics**: AVG, MIN, MAX, STDDEV for numeric columns
- **Distribution Analysis**: Detect data skew and outliers
- **Variance Monitoring**: Track statistical consistency over time
- **Anomaly Detection**: Identify statistical outliers and unusual patterns

#### 5. **Uniqueness & Duplication** 🔍
Comprehensive uniqueness validation:
- **Duplicate Detection**: Single and multi-column duplicate analysis
- **Unique Value Counting**: Track cardinality changes
- **Primary Key Validation**: Ensure key constraints are maintained
- **Composite Key Analysis**: Multi-column uniqueness checking

#### 6. **Business Rules Validation** 📋
Custom business logic implementation:
- **Accepted Values**: Validate against predefined value sets
- **Range Validation**: Numeric and date range checking
- **Pattern Matching**: Regular expression-based validation
- **Cross-Reference Validation**: Validate against lookup tables

#### 7. **AI-Powered Custom DMFs** 🧠
Leverage Snowflake Cortex for intelligent DMF generation:
- **Natural Language Processing**: Describe business rules in plain English
- **Auto-Code Generation**: Complete SQL function generation
- **Business Logic Translation**: Convert requirements to executable DMFs
- **Advanced Pattern Recognition**: Complex validation logic creation

### 🎯 Intelligent Quality Expectations

#### Smart Suggestion Engine
- **Data-Aware Recommendations**: Suggestions based on actual table statistics and row counts
- **Context-Sensitive Thresholds**: Automatic calculation of percentage-based thresholds (e.g., "< 1% nulls" becomes "< 50" for 5000-row tables)
- **Industry Best Practices**: Built-in knowledge of common quality thresholds by data type
- **Dynamic Template System**: Live suggestions that adapt to your specific data patterns
- **Session State Memory**: Remembers your expectation preferences across DMF configurations

#### Advanced Expectation Types
- **Threshold-Based**: Simple greater/less than comparisons
- **Range-Based**: Between operations for acceptable ranges
- **Percentage-Based**: Relative quality measures (e.g., "< 5% null values")
- **Complex Conditions**: Multi-condition expectations with AND/OR logic
- **Time-Based**: Expectations that vary by time period or season

#### Template Library Categories
- **Data Quality Templates**: Common quality patterns for different industries
- **Volume Templates**: Growth and stability patterns
- **Freshness Templates**: Real-time, near-real-time, and batch scenarios
- **Statistical Templates**: Normal distribution and outlier detection patterns

### ⚙️ Advanced Automation & Scheduling

#### Flexible Scheduling Options
- **Real-Time**: 1-minute intervals for critical data streams
- **Near Real-Time**: 5-15 minute intervals for operational dashboards
- **Regular Intervals**: 30 minutes to hourly for standard monitoring
- **Batch Windows**: Daily, weekly, monthly for analytical workloads
- **Change-Triggered**: TRIGGER_ON_CHANGES for event-driven monitoring

#### Enterprise Scheduling Features
- **Schedule Inheritance**: Apply schedules to multiple tables at once
- **Conditional Scheduling**: Different schedules based on data characteristics
- **Holiday/Weekend Handling**: Adjust schedules for business calendars
- **Load-Aware Scheduling**: Optimize timing based on system load

## 📋 Prerequisites for Streamlit in Snowflake (Recommended)

### Snowflake Account Requirements
- **Snowflake Edition**: Standard edition or higher (Enterprise+ recommended for Cortex AI features)
- **Streamlit Support**: Available in most Snowflake regions (check documentation for latest availability)
- **Account Type**: Active Snowflake account with trial or paid subscription
- **Version**: Snowflake version 7.0+ (for full DMF support)

### Required Snowflake Permissions (Essential for DMF Management)
```sql
-- Core permissions for DMF functionality
GRANT USAGE ON WAREHOUSE <warehouse_name> TO ROLE <your_role>;
GRANT USAGE ON DATABASE <database_name> TO ROLE <your_role>;
GRANT USAGE ON SCHEMA <schema_name> TO ROLE <your_role>;
GRANT SELECT ON ALL TABLES IN SCHEMA <schema_name> TO ROLE <your_role>;
GRANT ALTER ON ALL TABLES IN SCHEMA <schema_name> TO ROLE <your_role>;
GRANT CREATE DATA METRIC FUNCTION ON SCHEMA <schema_name> TO ROLE <your_role>;

-- For AI-powered custom DMFs (optional but recommended)
GRANT USAGE ON SCHEMA SNOWFLAKE.CORTEX TO ROLE <your_role>;
GRANT USAGE ON FUNCTION SNOWFLAKE.CORTEX.COMPLETE TO ROLE <your_role>;
```

## 📋 Alternative: Local Development Prerequisites

### System Requirements (For Local Development Only)
- **Operating System**: Windows 10+, macOS 10.14+, or Linux (Ubuntu 18.04+)
- **Python Version**: Python 3.8 or higher (recommended: Python 3.9+)
- **Memory**: Minimum 4GB RAM (8GB+ recommended for large datasets)
- **Storage**: 500MB available disk space
- **Network**: Stable internet connection for Snowflake connectivity

### Required Snowflake Permissions

#### Essential Permissions (Minimum)
```sql
-- Basic data access
GRANT USAGE ON WAREHOUSE <warehouse_name> TO ROLE <your_role>;
GRANT USAGE ON DATABASE <database_name> TO ROLE <your_role>;
GRANT USAGE ON SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;
GRANT SELECT ON ALL TABLES IN SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;

-- DMF Management
GRANT ALTER ON ALL TABLES IN SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;
GRANT CREATE DATA METRIC FUNCTION ON SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;
```

#### Advanced Permissions (Recommended)
```sql
-- For custom DMF creation
GRANT CREATE FUNCTION ON SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;
GRANT USAGE ON SCHEMA SNOWFLAKE.CORTEX TO ROLE <your_role>;

-- For system function access
GRANT USAGE ON SCHEMA INFORMATION_SCHEMA TO ROLE <your_role>;

-- For schedule management
GRANT MONITOR ON ALL TABLES IN SCHEMA <database_name>.<schema_name> TO ROLE <your_role>;
```

#### Cortex AI Access (For Custom DMFs)
```sql
-- Required for AI-generated DMFs
GRANT USAGE ON SCHEMA SNOWFLAKE.CORTEX TO ROLE <your_role>;
GRANT USAGE ON FUNCTION SNOWFLAKE.CORTEX.COMPLETE TO ROLE <your_role>;
```

### Python Dependencies (For Local Development Only)

> **Note**: When running in Streamlit in Snowflake, dependencies are managed automatically!

#### Core Dependencies
```python
# Required for local development
streamlit>=1.28.0                    # Web application framework
snowflake-snowpark-python>=1.11.0    # Snowflake session management
pandas>=1.5.0                        # Data manipulation and display
```

#### Key Application Imports
```python
# Core application dependencies (in app.py)
import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.exceptions import SnowparkSQLException
import pandas as pd
```

#### Optional Dependencies (Enhanced Features)
```python
# For improved performance and visualizations
pyarrow>=12.0.0      # Faster data transfer
plotly>=5.15.0       # Enhanced charts (if added)
altair>=5.0.0        # Statistical visualizations (if added)
```

## 🛠️ Comprehensive Installation Guide

### Method 1: Standard Installation

1. **Create Project Directory**:
   ```bash
   mkdir snowflake-dmf-manager
   cd snowflake-dmf-manager
   ```

2. **Set up Python Virtual Environment** (Recommended):
   ```bash
   # Create virtual environment
   python -m venv dmf_env
   
   # Activate virtual environment
   # On Windows:
   dmf_env\Scripts\activate
   # On macOS/Linux:
   source dmf_env/bin/activate
   ```

3. **Clone or Download Application**:
   ```bash
   # If using git:
   git clone <repository-url> .
   
   # Or download and extract the files manually
   ```

4. **Install Dependencies**:
   ```bash
   # Install core dependencies
   pip install streamlit==1.28.0
   pip install snowflake-snowpark-python==1.11.0
   pip install pandas==1.5.3
   
   # Or install from requirements file if available:
   pip install -r requirements.txt
   ```

5. **Verify Installation**:
   ```bash
   python -c "import streamlit, snowflake.snowpark, pandas; print('All dependencies installed successfully')"
   ```

### Method 2: Using Requirements File

Create a `requirements.txt` file:
```text
streamlit>=1.28.0
snowflake-snowpark-python>=1.11.0
pandas>=1.5.0
plotly>=5.15.0
altair>=5.0.0
pyarrow>=12.0.0
```

Then install:
```bash
pip install -r requirements.txt
```

### Method 3: Development Installation

For development and contribution:
```bash
# Clone repository
git clone <repository-url>
cd DMF_DQ_App

# Install in development mode
pip install -e .

# Install additional development dependencies
pip install pytest black flake8 mypy
```

## 🔧 Snowflake Connection Configuration

### Method 1: Environment Variables (Recommended)
Create a `.env` file or set environment variables:
```bash
export SNOWFLAKE_ACCOUNT="your-account.snowflakecomputing.com"
export SNOWFLAKE_USER="your-username"
export SNOWFLAKE_PASSWORD="your-password"
export SNOWFLAKE_WAREHOUSE="your-warehouse"
export SNOWFLAKE_DATABASE="your-database"
export SNOWFLAKE_SCHEMA="your-schema"
export SNOWFLAKE_ROLE="your-role"
```

### Method 2: Config File
Create `config.json`:
```json
{
  "account": "your-account.snowflakecomputing.com",
  "user": "your-username",
  "password": "your-password",
  "warehouse": "your-warehouse",
  "database": "your-database",
  "schema": "your-schema",
  "role": "your-role"
}
```

### Method 3: Key Pair Authentication (Enterprise)
```python
# For key pair authentication
connection_parameters = {
    "account": "your-account",
    "user": "your-username",
    "private_key": private_key_object,
    "warehouse": "your-warehouse",
    "database": "your-database",
    "schema": "your-schema",
    "role": "your-role"
}
```

### Method 4: SSO/SAML Authentication
```python
# For SSO authentication
connection_parameters = {
    "account": "your-account",
    "user": "your-username",
    "authenticator": "externalbrowser",  # or specific SSO provider
    "warehouse": "your-warehouse",
    "database": "your-database",
    "schema": "your-schema",
    "role": "your-role"
}
```

## 🚀 Comprehensive Usage Guide

### Initial Application Startup

#### Basic Startup
```bash
# Navigate to the application directory
cd DMF_DQ_App

# Start the application
streamlit run app.py

# Alternative: Specify port and configuration
streamlit run app.py --server.port 8502 --server.headless false
```

#### Advanced Startup Options
```bash
# With custom configuration
streamlit run app.py --server.maxUploadSize 1000 --server.maxMessageSize 1000

# Development mode with auto-reload
streamlit run app.py --server.runOnSave true --server.fileWatcherType auto

# Production mode
streamlit run app.py --server.headless true --server.enableCORS false
```

The application will open in your default web browser at `http://localhost:8501`.

### Detailed Step-by-Step Getting Started Guide

#### Phase 1: Initial Setup and Data Selection

1. **Navigate the Interface**:
   - **Left Panel**: Data exploration and table preview
   - **Right Panel**: DMF configuration and management
   - **Header**: Application title and status indicators

2. **Database Navigation**:
   ```
   Step 1: Select Database
   ├── Available databases auto-populated from your account
   ├── Current database highlighted (if any)
   └── Dropdown supports search/filter functionality
   
   Step 2: Select Schema
   ├── Schemas filtered based on selected database
   ├── Information_Schema and other system schemas included
   └── Permissions-based filtering applied automatically
   
   Step 3: Select Table
   ├── Tables and views listed alphabetically
   ├── Tooltip shows table type (TABLE/VIEW)
   └── Permission-based access validation
   ```

3. **Data Preview and Analysis**:
   - **Automatic Preview**: First 100 rows displayed instantly
   - **Column Analysis**: Data types, nullable columns identified
   - **Smart Suggestions**: Appropriate DMFs highlighted based on column types
   - **Performance Metrics**: Row counts and basic statistics calculated

#### Phase 2: DMF Schedule Configuration (Critical First Step)

**Why Schedules Are Required**: Snowflake DMFs require an evaluation schedule to function. Without a schedule, DMFs cannot be executed.

1. **Access Schedule Configuration**:
   - Locate "📅 Data Metric Schedule" expander (auto-expanded if no schedule exists)
   - Status indicator shows current schedule state

2. **Schedule Options Explained**:
   ```
   Real-Time Options:
   ├── 1 minute → For critical, high-frequency monitoring
   ├── 5 minutes → For near real-time dashboards
   └── 15 minutes → For operational monitoring
   
   Standard Options:
   ├── 30 minutes → For regular business monitoring
   ├── 1 hour → For hourly reporting cycles
   └── TRIGGER_ON_CHANGES → For event-driven monitoring
   ```

3. **Schedule Selection Best Practices**:
   - **High-Volume Tables**: Use longer intervals (30 min - 1 hour)
   - **Critical Data**: Use shorter intervals (1-15 minutes)
   - **Batch Processing**: Use TRIGGER_ON_CHANGES
   - **Development/Testing**: Use 5-15 minutes

4. **Create Schedule**:
   ```sql
   -- Generated SQL example:
   ALTER TABLE "DATABASE"."SCHEMA"."TABLE" 
   SET DATA_METRIC_SCHEDULE = '5 minutes';
   ```

#### Phase 3: Applying Data Metric Functions

### Comprehensive DMF Categories Guide

#### 1. **Freshness Monitoring** 🕐 - Data Recency Tracking

**Purpose**: Monitor how recent your data is by analyzing timestamp columns.

**When to Use**:
- Real-time data streams
- ETL pipeline monitoring
- SLA compliance checking
- Data delivery validation

**Step-by-Step Configuration**:

1. **Column Selection**:
   ```
   Supported Column Types:
   ├── DATE → Basic date tracking
   ├── TIMESTAMP → Precise timestamp monitoring
   ├── TIMESTAMP_TZ → Timezone-aware tracking
   └── DATETIME → Alternative timestamp format
   ```

2. **Smart Expectation Examples**:
   ```sql
   -- Real-time data (1 hour SLA)
   Expectation: "Real-time (1 hour)"
   Condition: VALUE < 3600  -- seconds
   
   -- Daily batch processing
   Expectation: "Daily updates"
   Condition: VALUE < 86400  -- 24 hours in seconds
   
   -- Critical alerting threshold
   Expectation: "Alert if very stale"
   Condition: VALUE < 172800  -- 2 days in seconds
   ```

3. **Generated SQL**:
   ```sql
   ALTER TABLE "DB"."SCHEMA"."TABLE" 
   ADD DATA METRIC FUNCTION SNOWFLAKE.CORE.FRESHNESS ON (TIMESTAMP_COLUMN)
   EXPECTATION real_time_check (VALUE < 3600);
   ```

4. **Interpretation**:
   - VALUE represents seconds since the most recent timestamp
   - Lower values = fresher data
   - Monitor trends to detect pipeline delays

#### 2. **Volume Monitoring** 📈 - Table Size Tracking

**Purpose**: Track table row counts to detect data pipeline issues, missing data, or unexpected growth.

**When to Use**:
- Daily data ingestion validation
- Pipeline failure detection
- Data growth monitoring
- Capacity planning

**Configuration Details**:

1. **No Column Selection Required**: Volume monitoring operates at table level

2. **Smart Expectations with Current Data**:
   ```sql
   -- If table currently has 1,000,000 rows:
   
   "At least 50% of current" → VALUE >= 500000
   "At least 80% of current" → VALUE >= 800000
   "Not empty" → VALUE > 0
   "Within 10% of current" → VALUE BETWEEN 900000 AND 1100000
   "Growing table" → VALUE >= 1000000
   ```

3. **Advanced Scenarios**:
   ```sql
   -- Partitioned table daily growth
   Expectation: "Daily growth expected"
   Condition: VALUE > (
     SELECT COUNT(*) FROM TABLE 
     WHERE DATE_COLUMN = CURRENT_DATE - 1
   ) -- Note: App converts complex conditions to simple ones
   
   -- Simplified version created by app:
   Condition: VALUE > 50000  -- Based on yesterday's count
   ```

#### 3. **Accuracy & Completeness** ✅ - Data Quality Validation

**Purpose**: Monitor data completeness, detect missing values, and ensure data integrity.

**DMF Types Available**:

1. **NULL_COUNT**: Count of NULL values in a column
2. **NULL_PERCENT**: Percentage of NULL values
3. **BLANK_COUNT**: Count of empty strings or whitespace-only values
4. **BLANK_PERCENT**: Percentage of blank values

**Detailed Configuration**:

1. **Column Selection**:
   - Any column type supported
   - Consider business criticality
   - Focus on required fields first

2. **Expectation Strategy by Data Type**:
   ```sql
   -- For mandatory fields (customer_id, order_id)
   Expectation: "Zero nulls allowed"
   Condition: VALUE = 0
   
   -- For optional fields (middle_name, comments)
   Expectation: "Acceptable level"
   Condition: VALUE < 1000  -- or < 20% for percentage
   
   -- For derived fields
   Expectation: "Monitor for issues"
   Condition: VALUE < 100
   ```

3. **Industry Benchmarks**:
   ```
   Data Quality Thresholds:
   ├── Excellent: < 1% missing values
   ├── Good: < 5% missing values
   ├── Acceptable: < 10% missing values
   ├── Poor: > 20% missing values
   └── Critical: > 50% missing values
   ```

#### 4. **Statistical Analysis** 📊 - Numerical Data Monitoring

**Purpose**: Monitor statistical properties of numeric columns to detect outliers and distribution changes.

**Available Functions**:
- **AVG**: Average/mean values
- **MAX**: Maximum values  
- **MIN**: Minimum values
- **STDDEV**: Standard deviation

**Advanced Configuration**:

1. **Column Type Validation**:
   ```
   Supported Types:
   ├── NUMBER → All numeric precision levels
   ├── FLOAT → Floating point numbers
   ├── INTEGER → Whole numbers only
   ├── DECIMAL → Fixed precision decimals
   └── DOUBLE → Double precision floats
   ```

2. **Statistical Expectation Patterns**:
   ```sql
   -- Revenue monitoring
   Column: revenue_amount
   DMF: AVG
   Expectation: "Reasonable average revenue"
   Condition: VALUE BETWEEN 100 AND 10000
   
   -- Age validation
   Column: customer_age
   DMF: MAX
   Expectation: "Realistic maximum age"
   Condition: VALUE <= 120
   
   -- Price consistency
   Column: product_price
   DMF: STDDEV
   Expectation: "Stable pricing"
   Condition: VALUE < 50.0  -- Low standard deviation
   ```

#### 5. **Uniqueness & Duplication** 🔍 - Key Constraint Monitoring

**Purpose**: Ensure data uniqueness, detect duplicates, and validate key constraints.

**DMF Types**:
- **DUPLICATE_COUNT**: Number of duplicate records
- **UNIQUE_COUNT**: Number of unique values

**Multi-Column Support**:

1. **Single Column Uniqueness**:
   ```sql
   -- Primary key validation
   Column: customer_id
   DMF: DUPLICATE_COUNT
   Expectation: "No duplicates allowed"
   Condition: VALUE = 0
   ```

2. **Composite Key Validation**:
   ```sql
   -- Multi-column uniqueness
   Columns: order_id, line_item_number
   DMF: DUPLICATE_COUNT
   Expectation: "Unique order line items"
   Condition: VALUE = 0
   ```

3. **Cardinality Monitoring**:
   ```sql
   -- Monitor unique value growth
   Column: product_category
   DMF: UNIQUE_COUNT
   Expectation: "Stable categories"
   Condition: VALUE BETWEEN 10 AND 50
   ```

#### 6. **Business Rules Validation** 📋 - Custom Logic Implementation

**Purpose**: Implement specific business rules and domain validations.

**Accepted Values Configuration**:

1. **Setup Process**:
   - Select column for validation
   - Enter comma-separated accepted values
   - System generates IN clause validation

2. **Example Configurations**:
   ```sql
   -- Status validation
   Column: order_status
   Accepted Values: 'PENDING', 'SHIPPED', 'DELIVERED', 'CANCELLED'
   Generated SQL: 
   WHERE order_status IN ('PENDING', 'SHIPPED', 'DELIVERED', 'CANCELLED')
   
   -- Numeric codes
   Column: priority_level
   Accepted Values: 1, 2, 3, 4, 5
   Generated SQL:
   WHERE priority_level IN (1, 2, 3, 4, 5)
   ```

#### 7. **AI-Powered Custom DMFs** 🧠 - Intelligent Business Logic

**Purpose**: Generate sophisticated custom validation logic using natural language descriptions.

**Detailed Process**:

1. **Function Naming Convention**:
   ```
   Recommended Patterns:
   ├── DMF_INVALID_EMAIL_COUNT
   ├── DMF_FUTURE_DATE_VIOLATIONS  
   ├── DMF_NEGATIVE_PRICE_COUNT
   └── DMF_BUSINESS_RULE_VIOLATIONS
   ```

2. **Purpose Description Best Practices**:
   ```
   Effective Descriptions:
   ├── "Count rows where email column does not contain @ symbol"
   ├── "Find records where order_date is in the future"
   ├── "Count products with negative or zero prices"
   └── "Validate customer records missing required contact info"
   ```

3. **AI Generation Process**:
   ```
   Input: Natural language business rule
   ↓
   Cortex AI Processing: Convert to SQL logic
   ↓
   Generated Output: Complete DMF function + ALTER statement
   ↓
   Automatic Execution: Deploy to Snowflake
   ```

4. **Example AI Generation**:
   ```
   Input Purpose: "Count invalid email addresses that don't contain @ symbol"
   
   Generated Function:
   CREATE DATA METRIC FUNCTION DMF_INVALID_EMAIL_COUNT(input_table TABLE(email STRING))
   RETURNS INTEGER
   LANGUAGE SQL
   AS
   $$
   SELECT COUNT(*) 
   FROM input_table 
   WHERE email IS NOT NULL 
     AND email NOT LIKE '%@%'
   $$;
   
   Generated Application:
   ALTER TABLE "DB"."SCHEMA"."TABLE" 
   ADD DATA METRIC FUNCTION DMF_INVALID_EMAIL_COUNT ON (email);
   ```

### 🎯 Advanced Quality Expectations Management

#### Expectation Design Patterns

1. **Progressive Thresholds**:
   ```sql
   -- Start conservative, then adjust
   Week 1: VALUE < 1000  -- Initial threshold
   Week 2: VALUE < 500   -- Tightened based on results
   Week 3: VALUE < 100   -- Production-ready threshold
   ```

2. **Composite Expectations**:
   ```sql
   -- Multiple conditions for complex rules
   Condition: VALUE >= 0 AND VALUE <= 1000000
   Business Rule: "Revenue must be positive and realistic"
   ```

#### 4. **Statistics** 📊
Calculate statistical measures on numeric columns.
- **AVG, MAX, MIN, STDDEV**: Basic statistical functions
- Monitor for outliers and data distribution changes

#### 5. **Uniqueness** 🔍
Validate data uniqueness and duplicates.
- **DUPLICATE_COUNT**: Find duplicate records
- **UNIQUE_COUNT**: Monitor unique value counts
- Check single or multiple column combinations

#### 6. **Custom DMFs** 🧠
Generate AI-powered custom functions using Snowflake Cortex.
- Describe your business logic in plain English
- AI generates the complete DMF code
- Automatically applies to your table

### Quality Expectations

For each DMF, you can add quality expectations:

1. **Quick Suggestions**: Choose from AI-generated recommendations
2. **Custom Conditions**: Write SQL WHERE clauses using `VALUE`
3. **Template Library**: Use pre-built patterns for common scenarios

**Example Conditions**:
- `VALUE < 100` (less than 100 violations)
- `VALUE > 0` (at least some data)
- `VALUE BETWEEN 1000 AND 5000` (within range)

### Managing Existing DMFs

Use the "📋 Manage Existing DMFs" section to:
- View all current DMFs on a table
- Access expectation templates
- Modify or drop existing expectations

## 🎯 Example Workflows

### Basic Data Quality Setup
1. Select your table
2. Create a 5-minute data metric schedule
3. Apply Freshness DMF with "daily fresh" expectation
4. Apply Volume DMF with "not empty" expectation
5. Apply Accuracy DMF with "< 5% nulls" expectation

### Advanced Monitoring
1. Set up custom business rule DMF using AI
2. Create multiple accuracy checks for different columns
3. Configure statistical monitoring for key metrics
4. Set up uniqueness validation for ID columns

### Expectation Management
1. Start with suggested expectations
2. Monitor DMF results over time
3. Adjust thresholds based on data patterns
4. Add new expectations as requirements evolve

## 🔧 Configuration

### Session State Management
The application maintains state for:
- Selected database, schema, and table
- Created schedules
- Expectation configurations
- Expander states for better UX

### Caching
Data is cached for 5 minutes to improve performance:
- Database lists
- Schema lists  
- Table lists
- Table schema information

## 🚨 Comprehensive Troubleshooting Guide

### Critical Error Resolution

#### 1. Connection and Authentication Issues

**Error: "Failed to connect to Snowflake"**
```
Diagnosis Steps:
├── Verify account URL format: account-name.snowflakecomputing.com
├── Check username and password credentials
├── Validate warehouse, database, and schema access
└── Test connection using Snowflake web interface

Solutions:
├── Update connection parameters in app configuration
├── Verify network connectivity and firewall settings
├── Check for account suspension or billing issues
└── Validate role permissions and assignments
```

**Error: "Authentication failed"**
```
Common Causes:
├── Incorrect password (check for case sensitivity)
├── MFA/SSO configuration issues
├── Expired passwords requiring reset
└── Account lockout due to failed attempts

Resolution:
├── Reset password through Snowflake web interface
├── Configure SSO authentication if applicable
├── Contact administrator for account unlock
└── Verify role assignments and permissions
```

#### 2. DMF Creation and Management Issues

**Error: "No data metric schedule found"**
```
Root Cause: DMFs require an evaluation schedule to function
Critical: This is a prerequisite, not an optional step

Resolution Process:
1. Navigate to "📅 Data Metric Schedule" section
2. Select appropriate interval (start with 5 minutes for testing)
3. Click "🕒 Create Data Metric Schedule"
4. Wait for confirmation: "✅ Data metric schedule created"
5. Proceed with DMF creation

Schedule Selection Guidelines:
├── Development/Testing: 5-15 minutes
├── Production Critical: 1-5 minutes  
├── Standard Business: 15-30 minutes
└── Analytical Workloads: 1-4 hours
```

**Error: "DMF already exists"**
```
✨ AUTOMATIC RESOLUTION: App handles this intelligently!

Application Smart Behavior:
1. 🔍 Attempts ADD operation first (most common case)
2. 🧠 Detects "already exists" error automatically  
3. 🔄 Instantly retries with MODIFY syntax
4. ✅ Adds expectation to existing DMF seamlessly
5. 📊 Shows clear success message and generated SQL

Debug Information Provided:
├── 🔍 DMF detection strategy explanation
├── 📝 Shows which operation will be used (ADD vs MODIFY)  
├── 🧬 SQL command preview before execution
├── ⚡ Real-time error handling demonstration
└── 📋 Complete execution log with success confirmation

Zero User Intervention Required - Just click and go!
```

**Error: "Subquery detected in expectation condition"**
```
Explanation: Snowflake expectations don't support subqueries

Application Auto-Conversion:
├── Detects SELECT statements in conditions
├── Converts percentage-based expressions to absolute values
├── Simplifies complex logic to basic VALUE comparisons
└── Provides fallback simple conditions if conversion fails

Best Practices:
├── Use simple VALUE expressions: VALUE < 100
├── Avoid SELECT statements in conditions
├── Use absolute values instead of percentages
└── Test conditions with simple thresholds first

Examples of Valid Conditions:
├── VALUE = 0                    (Zero violations)
├── VALUE < 50                   (Less than 50 issues)
├── VALUE BETWEEN 10 AND 100     (Range validation)
└── VALUE IS NOT NULL            (Existence check)
```

#### 3. Permission and Security Issues

**Error: "Permission denied to create DMF"**
```
Required Permissions Checklist:
├── ALTER TABLE on target table
├── CREATE DATA METRIC FUNCTION on schema
├── USAGE on database and schema
└── USAGE on warehouse for execution

SQL to Grant Permissions:
-- Basic DMF permissions
GRANT ALTER ON TABLE schema.table_name TO ROLE your_role;
GRANT CREATE DATA METRIC FUNCTION ON SCHEMA schema_name TO ROLE your_role;

-- Advanced permissions for custom DMFs
GRANT CREATE FUNCTION ON SCHEMA schema_name TO ROLE your_role;
GRANT USAGE ON SCHEMA SNOWFLAKE.CORTEX TO ROLE your_role;
```

**Error: "Access denied to Snowflake Cortex"**
```
Cortex AI Requirements:
├── Snowflake Enterprise edition or higher
├── Cortex feature enabled on account
├── USAGE permissions on SNOWFLAKE.CORTEX schema
└── Access to specific Cortex functions

Verification SQL:
SELECT SNOWFLAKE.CORTEX.COMPLETE('claude-3-sonnet', 'test');

If Failed:
├── Contact Snowflake administrator
├── Verify account edition and features
├── Request Cortex access permissions
└── Use manual DMF creation as alternative
```

#### 4. Performance and Resource Issues

**Error: "Query timeout" or "Resource exhaustion"**
```
Causes and Solutions:

Large Table Issues:
├── Problem: DMFs on massive tables consume significant resources
├── Solution: Implement sampling strategies
├── Alternative: Use partitioned evaluation
└── Optimization: Schedule during low-usage periods

Resource Contention:
├── Problem: Multiple DMFs competing for warehouse resources
├── Solution: Stagger DMF schedules
├── Alternative: Use dedicated warehouse for DMFs
└── Optimization: Right-size warehouse for workload

Query Optimization:
├── Problem: Inefficient DMF logic causing slow execution
├── Solution: Simplify custom DMF logic
├── Alternative: Use system DMFs instead of custom
└── Optimization: Add appropriate table indexes
```

#### 5. Data Quality and Validation Issues

**Warning: "Unusual threshold values detected"**
```
Smart Validation Alerts:
├── App compares thresholds against table statistics
├── Warns about potentially unrealistic expectations
├── Suggests adjustments based on current data patterns
└── Provides historical context when available

Common Scenarios:
├── Threshold too strict: VALUE = 0 on high-volume tables
├── Threshold too loose: VALUE < 1000000 on small tables
├── Percentage misunderstanding: Using 5 instead of 0.05 for 5%
└── Wrong direction: Using > instead of < for quality checks

Resolution Process:
1. Review suggested alternatives from app
2. Analyze current data patterns
3. Start with conservative thresholds
4. Gradually tighten based on results
```

### Advanced Debugging Techniques

#### Application Debug Mode
```
Enable Debug Information:
1. Check "Add Quality Expectation" to show debug panel
2. Review debug information before SQL execution:
   ├── DMF Name and columns verified
   ├── Expectation condition validated
   ├── SQL generation process shown
   └── Error handling steps displayed

Debug Panel Information:
├── **DMF Name**: Confirms correct system function name
├── **Columns**: Shows column selection for DMF
├── **DMF Exists**: Indicates ADD vs MODIFY operation
├── **Expectation Data**: Validates name and condition
└── **SQL Preview**: Shows generated SQL before execution
```

#### SQL Execution Monitoring
```sql
-- Monitor DMF execution in Snowflake
SELECT 
    table_name,
    data_metric_function_name,
    execution_time,
    status,
    error_message
FROM SNOWFLAKE.ACCOUNT_USAGE.DATA_METRIC_FUNCTION_RESULTS 
WHERE execution_time > CURRENT_TIMESTAMP() - INTERVAL '1 HOUR'
ORDER BY execution_time DESC;

-- Check DMF definitions
SHOW DATA METRIC FUNCTIONS IN SCHEMA schema_name;

-- Verify schedule configuration
SELECT SYSTEM$GET_TABLE_PROPERTY('schema.table_name', 'DATA_METRIC_SCHEDULE');
```

### Performance Optimization Strategies

#### Resource Management
```
Warehouse Sizing:
├── Small (X-Small): Development and testing
├── Medium: Standard production workloads
├── Large: High-volume or complex DMFs
└── Auto-scaling: Variable workloads

Schedule Optimization:
├── Stagger schedules to avoid resource conflicts
├── Align with business hours and usage patterns
├── Use longer intervals for analytical workloads
└── Implement priority-based scheduling

Query Performance:
├── Use appropriate column indexes
├── Implement table clustering for large datasets
├── Consider materialized views for complex calculations
└── Monitor query execution plans
```

#### Troubleshooting Checklist

**Before Creating DMFs:**
- [ ] Snowflake connection successful
- [ ] Required permissions granted
- [ ] Target table accessible
- [ ] Data metric schedule created
- [ ] Understand business requirements

**During DMF Creation:**
- [ ] Column selection appropriate
- [ ] Expectation thresholds realistic
- [ ] Debug information reviewed
- [ ] SQL generation successful
- [ ] Error handling working

**After DMF Deployment:**
- [ ] DMF executing on schedule
- [ ] Expectations evaluating correctly
- [ ] Performance impact acceptable
- [ ] Alerts and monitoring configured
- [ ] Documentation updated

### Getting Help and Support

#### Self-Service Resources
```
Application Features:
├── Built-in debug information panels
├── Smart suggestion engine with explanations
├── Template library with examples
└── Automatic error detection and resolution

Documentation:
├── This comprehensive README
├── Inline help text and tooltips
├── SQL examples and best practices
└── Troubleshooting guides and FAQs
```

#### Community and Professional Support
```
Snowflake Resources:
├── Snowflake Documentation: DMF official guides
├── Snowflake Community: User forums and discussions
├── Snowflake Support: Professional technical assistance
└── Snowflake Partners: Implementation and consulting services

Development Resources:
├── GitHub Issues: Bug reports and feature requests
├── Streamlit Community: UI/UX questions and enhancements
├── Python/Pandas: Data manipulation and analysis help
└── SQL Communities: Advanced query optimization
```

## 🤝 Contributing

### Development Setup
1. **Fork and Clone**: Fork the repository and clone locally
2. **Environment Setup**: Create virtual environment and install dependencies
3. **Development**: Make your changes with proper testing
4. **Code Quality**: Run `black`, `flake8`, and tests before submission
5. **Pull Request**: Submit with detailed description and test results

### Contribution Guidelines
- Follow existing code style and patterns
- Add comprehensive tests for new features
- Update documentation for user-facing changes
- Ensure backward compatibility
- Test with multiple Snowflake account types

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/)
- Powered by [Snowflake Snowpark](https://docs.snowflake.com/en/developer-guide/snowpark/python/index.html)
- AI features using [Snowflake Cortex](https://docs.snowflake.com/en/user-guide/snowflake-cortex/overview.html)

## 📚 Additional Resources

- [Snowflake Data Metric Functions Documentation](https://docs.snowflake.com/en/user-guide/data-metric-functions.html)
- [Snowflake Data Quality Monitoring](https://docs.snowflake.com/en/user-guide/data-quality-intro.html)
- [Streamlit Documentation](https://docs.streamlit.io/)

---

**Made with ❤️ for better data quality monitoring**
