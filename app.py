import streamlit as st
from snowflake.snowpark.context import get_active_session
from snowflake.snowpark.exceptions import SnowparkSQLException
import pandas as pd

# --- Page Configuration ---
st.set_page_config(
    page_title="Snowflake DMF Manager",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Snowflake Data Metric Function (DMF) Manager")
st.write("Browse your data and apply system or custom AI-generated DMFs to monitor data quality.")

# --- Initialization & Session Management ---
session = get_active_session()

# Initialize session state to remember selections
if 'selected_db' not in st.session_state:
    st.session_state.selected_db = None
if 'selected_schema' not in st.session_state:
    st.session_state.selected_schema = None
if 'selected_table' not in st.session_state:
    st.session_state.selected_table = None
if 'schedule_created' not in st.session_state:
    st.session_state.schedule_created = set()
if 'expander_states' not in st.session_state:
    st.session_state.expander_states = {}

# --- Helper Functions ---
@st.cache_data(ttl=300) # Cache for 5 minutes
def get_databases():
    """Fetches a list of databases."""
    databases_df = session.sql("SHOW DATABASES").collect()
    return [db['name'] for db in databases_df]

@st.cache_data(ttl=300)
def get_schemas(database):
    """Fetches schemas for a given database."""
    if not database:
        return []
    schemas_df = session.sql(f'SHOW SCHEMAS IN DATABASE "{database}"').collect()
    return [s['name'] for s in schemas_df]

@st.cache_data(ttl=300)
def get_tables(database, schema):
    """Fetches tables for a given database and schema."""
    if not database or not schema:
        return []
    tables_df = session.sql(f'SHOW TABLES IN SCHEMA "{database}"."{schema}"').collect()
    return [t['name'] for t in tables_df]

@st.cache_data(ttl=300)
def get_table_schema_info(full_table_name):
    """Fetches detailed schema info (name, type) for a given table."""
    if not full_table_name:
        return []
    try:
        # Returns a list of Snowpark Row objects, which act like dicts
        return session.sql(f'DESCRIBE TABLE {full_table_name}').collect()
    except SnowparkSQLException:
        return []

def get_table_stats(full_table_name):
    """Get basic statistics about the table for smart suggestions."""
    try:
        stats_query = f"""
        SELECT 
            COUNT(*) as row_count
        FROM {full_table_name}
        """
        result = session.sql(stats_query).collect()
        if result:
            return {
                'row_count': result[0]['ROW_COUNT'],
                'unique_rows': 0  # We'll skip unique row calculation for now
            }
    except:
        pass
    return {'row_count': 0, 'unique_rows': 0}

def get_expectation_suggestions(dmf_type, column_name=None, table_stats=None):
    """Generate smart expectation suggestions based on DMF type and data"""
    suggestions = {}
    
    if dmf_type == "FRESHNESS":
        suggestions = {
            "Real-time (1 hour)": "VALUE < 3600",
            "Daily updates": "VALUE < 86400", 
            "Weekly updates": "VALUE < 604800",
            "Monthly updates": "VALUE < 2592000",
            "Alert if very stale": "VALUE < 172800"  # 2 days
        }
    
    elif dmf_type == "ROW_COUNT":
        if table_stats and table_stats['row_count'] > 0:
            current_count = table_stats['row_count']
            suggestions = {
                "At least 50% of current": f"VALUE >= {int(current_count * 0.5)}",
                "At least 80% of current": f"VALUE >= {int(current_count * 0.8)}",
                "Not empty": "VALUE > 0",
                "Within 10% of current": f"VALUE BETWEEN {int(current_count * 0.9)} AND {int(current_count * 1.1)}",
                "Growing table": f"VALUE >= {current_count}"
            }
        else:
            suggestions = {
                "Not empty": "VALUE > 0",
                "Minimum viable": "VALUE >= 100",
                "Production ready": "VALUE >= 1000"
            }
    
    elif dmf_type in ["NULL_COUNT", "BLANK_COUNT", "DUPLICATE_COUNT"]:
        if table_stats and table_stats['row_count'] > 0:
            current_count = table_stats['row_count']
            suggestions = {
                "Zero issues": "VALUE = 0",
                "Less than 1%": f"VALUE < {int(current_count * 0.01)}",
                "Less than 5%": f"VALUE < {int(current_count * 0.05)}",
                "Less than 10%": f"VALUE < {int(current_count * 0.10)}",
                "Alert threshold": "VALUE < 50"
            }
        else:
            suggestions = {
                "Zero issues": "VALUE = 0",
                "Very low": "VALUE < 10",
                "Low": "VALUE < 50",
                "Moderate": "VALUE < 100",
                "Alert threshold": "VALUE < 500"
            }
    
    elif dmf_type in ["NULL_PERCENT", "BLANK_PERCENT"]:
        suggestions = {
            "Perfect quality": "VALUE = 0",
            "Excellent (< 1%)": "VALUE < 1.0",
            "Good (< 5%)": "VALUE < 5.0",
            "Acceptable (< 10%)": "VALUE < 10.0",
            "Monitor (< 20%)": "VALUE < 20.0"
        }
    
    elif dmf_type in ["AVG", "MAX", "MIN", "STDDEV"]:
        if column_name:
            suggestions = {
                "Positive values": "VALUE > 0",
                "Reasonable range": "VALUE BETWEEN 0 AND 1000000",
                "Large values": "VALUE > 1000",
                "Within expected bounds": "VALUE IS NOT NULL"
            }
        else:
            suggestions = {
                "Positive values": "VALUE > 0",
                "Not null": "VALUE IS NOT NULL"
            }
    
    elif dmf_type == "UNIQUE_COUNT":
        if table_stats and table_stats['row_count'] > 0:
            current_count = table_stats['row_count']
            suggestions = {
                "High uniqueness": f"VALUE > {int(current_count * 0.8)}",
                "Some duplicates OK": f"VALUE > {int(current_count * 0.5)}",
                "At least unique": "VALUE > 0"
            }
        else:
            suggestions = {
                "High uniqueness": "VALUE > 100",
                "Some duplicates OK": "VALUE > 50",
                "At least unique": "VALUE > 0"
            }
    
    else:
        # Custom DMF suggestions
        if table_stats and table_stats['row_count'] > 0:
            current_count = table_stats['row_count']
            suggestions = {
                "Zero violations": "VALUE = 0",
                "Less than 1%": f"VALUE < {int(current_count * 0.01)}",
                "Acceptable threshold": "VALUE < 100",
                "Monitor threshold": "VALUE < 1000"
            }
        else:
            suggestions = {
                "Zero violations": "VALUE = 0",
                "Very low": "VALUE < 10",
                "Acceptable threshold": "VALUE < 100",
                "Monitor threshold": "VALUE < 1000"
            }
    
    return suggestions

def check_data_metric_schedule(full_table_name):
    """Check if a table has a data metric schedule."""
    # If we've created a schedule for this table in this session, return True
    if full_table_name in st.session_state.schedule_created:
        return True
    
    try:
        # Use SYSTEM$GET_TABLE_PROPERTY to check for schedule
        check_query = f"""
        SELECT SYSTEM$GET_TABLE_PROPERTY('{full_table_name}', 'DATA_METRIC_SCHEDULE') AS schedule_info
        """
        
        result = session.sql(check_query).collect()
        if result:
            schedule_value = result[0][0]  # Access first row, first column
            has_schedule = schedule_value is not None and str(schedule_value).strip() != '' and str(schedule_value).upper() not in ['NULL', 'NONE']
            
            if has_schedule:
                st.session_state.schedule_created.add(full_table_name)
            
            return has_schedule
            
    except Exception:
        # If the system function doesn't work, fall back to session state
        pass
    
    # Fallback: Return False for first-time checks
    return False

def clean_expectation_condition(condition, full_table_name):
    """Clean expectation condition to remove subqueries and complex expressions."""
    if not condition:
        return condition
    
    # Check if condition contains subqueries (which are not allowed)
    if "SELECT" in condition.upper() or "FROM" in condition.upper():
        st.warning("🔧 Detected subquery in expectation condition. Converting to simple expression...")
        
        # Try to get table stats for conversion
        try:
            table_stats = get_table_stats(full_table_name)
            if table_stats and table_stats['row_count'] > 0:
                current_count = table_stats['row_count']
                
                # Convert common percentage patterns
                if "* 0.01" in condition:
                    simple_value = int(current_count * 0.01)
                    cleaned = f"VALUE < {simple_value}"
                    st.info(f"Converted '1%' to: {cleaned}")
                    return cleaned
                elif "* 0.05" in condition:
                    simple_value = int(current_count * 0.05)
                    cleaned = f"VALUE < {simple_value}"
                    st.info(f"Converted '5%' to: {cleaned}")
                    return cleaned
                elif "* 0.10" in condition:
                    simple_value = int(current_count * 0.10)
                    cleaned = f"VALUE < {simple_value}"
                    st.info(f"Converted '10%' to: {cleaned}")
                    return cleaned
        except:
            pass
        
        # Fallback: provide a safe default
        st.warning("Using fallback simple condition: VALUE < 50")
        return "VALUE < 50"
    
    return condition

def check_dmf_exists(full_table_name, dmf_name, columns):
    """Check if a specific DMF already exists on the table with the same columns."""
    # Simplified approach: Always return False and let error handling detect conflicts
    # This is more reliable than trying to query system tables that may not exist
    
    st.write("🔍 **DMF Detection Strategy:**")
    st.write(f"Will try ADD first for DMF: `{dmf_name}` with columns: `{columns}`")
    st.write("If DMF already exists, will automatically retry with MODIFY")
    
    return False  # Always try ADD first, let error handling switch to MODIFY if needed

def execute_sql(sql_command, success_message):
    """Executes a SQL command and shows a success or error message."""
    try:
        session.sql(sql_command).collect()
        st.success(success_message)
        st.code(sql_command, language='sql')
        
        # Track schedule creation
        if 'SET DATA_METRIC_SCHEDULE' in sql_command.upper():
            # Extract table name from SQL
            table_name = sql_command.split('ALTER TABLE ')[1].split(' SET')[0].strip()
            st.session_state.schedule_created.add(table_name)
        
        # Clear cache and rerun
        st.cache_data.clear()
        st.rerun()
    except Exception as e:
        st.error(f"Error executing command: {e}")
        st.code(sql_command, language='sql')

def create_dmf_with_expectation(full_table_name, dmf_name, columns, expectation_name=None, expectation_condition=None):
    """Create a DMF with optional expectation using the correct Snowflake syntax"""
    
    # Build the base DMF command
    if columns:
        columns_str = f"({columns})"
    else:
        columns_str = "()"
    
    # Check if DMF already exists first for debug info
    dmf_exists = check_dmf_exists(full_table_name, dmf_name, columns)
    
    # DEBUG: Show what we received - BEFORE any SQL execution
    with st.container():
        st.markdown("---")
        st.subheader("🔍 Debug Information")
        st.write(f"**DMF Name:** `{dmf_name}`")
        st.write(f"**Columns:** `{columns}`")
        st.write(f"**DMF Exists:** `{dmf_exists}` ({'MODIFY' if dmf_exists else 'ADD'} will be used)")
        st.write(f"**Expectation Name:** `{expectation_name}`")
        st.write(f"**Expectation Condition:** `{expectation_condition}`")
        
        if expectation_name and expectation_condition:
            st.success("✅ Expectation data received - will create both DMF and expectation")
        else:
            st.warning("⚠️ No expectation data - will only create DMF")
        st.markdown("---")
    
    # Build the SQL command - with or without expectation, ADD or MODIFY
    if dmf_exists:
        # DMF already exists, use MODIFY
        if expectation_name and expectation_condition:
            # Clean the condition to remove subqueries
            cleaned_condition = clean_expectation_condition(expectation_condition, full_table_name)
            final_condition = cleaned_condition.replace("{table}", full_table_name)
            
            # MODIFY with EXPECTATION
            sql_command = f"""ALTER TABLE {full_table_name} 
                MODIFY DATA METRIC FUNCTION {dmf_name} ON {columns_str}
                ADD EXPECTATION {expectation_name} ({final_condition})"""
        else:
            # Just informational - DMF already exists
            st.info(f"ℹ️ DMF '{dmf_name}' already exists on this table. No changes needed.")
            return
    else:
        # DMF doesn't exist, use ADD
        if expectation_name and expectation_condition:
            # Clean the condition to remove subqueries
            cleaned_condition = clean_expectation_condition(expectation_condition, full_table_name)
            final_condition = cleaned_condition.replace("{table}", full_table_name)
            
            # Combined ADD DMF + EXPECTATION syntax
            sql_command = f"""ALTER TABLE {full_table_name} 
                ADD DATA METRIC FUNCTION {dmf_name} ON {columns_str}
                EXPECTATION {expectation_name} ({final_condition})"""
        else:
            # Just DMF without expectation
            sql_command = f"""ALTER TABLE {full_table_name} ADD DATA METRIC FUNCTION {dmf_name} ON {columns_str}"""
    
    try:
        session.sql(sql_command).collect()
        if expectation_name and expectation_condition:
            st.success(f"✅ DMF '{dmf_name}' and expectation '{expectation_name}' created successfully!")
        else:
            st.success(f"✅ DMF '{dmf_name}' applied successfully!")
        st.code(sql_command, language='sql')
        
        # Clear cache but DON'T rerun automatically
        st.cache_data.clear()
        
    except Exception as e:
        error_msg = str(e)
        
        # Check if the error is about DMF already existing
        if "already has the data metric function" in error_msg and not dmf_exists:
            st.warning(f"🔄 DMF already exists, retrying with MODIFY...")
            
            # Retry with MODIFY syntax
            if expectation_name and expectation_condition:
                # Clean the condition to remove subqueries
                cleaned_condition = clean_expectation_condition(expectation_condition, full_table_name)
                final_condition = cleaned_condition.replace("{table}", full_table_name)
                
                retry_sql = f"""ALTER TABLE {full_table_name} 
                    MODIFY DATA METRIC FUNCTION {dmf_name} ON {columns_str}
                    ADD EXPECTATION {expectation_name} ({final_condition})"""
            else:
                st.info(f"ℹ️ DMF '{dmf_name}' already exists on this table. No changes needed.")
                return
            
            try:
                session.sql(retry_sql).collect()
                if expectation_name and expectation_condition:
                    st.success(f"✅ Added expectation '{expectation_name}' to existing DMF '{dmf_name}'!")
                else:
                    st.success(f"✅ DMF '{dmf_name}' already exists!")
                st.code(retry_sql, language='sql')
                st.cache_data.clear()
                
            except Exception as retry_error:
                st.error(f"Error with MODIFY command: {retry_error}")
                st.code(retry_sql, language='sql')
        else:
            st.error(f"Error creating DMF/expectation: {e}")
            st.code(sql_command, language='sql')

def render_expectation_section(full_table_name, dmf_name, dmf_type, column_name=None, expander_key=None):
    """Render the expectation creation section for a DMF"""
    table_stats = get_table_stats(full_table_name)
    suggestions = get_expectation_suggestions(dmf_type, column_name, table_stats)
    
    st.subheader(f"📋 Set Quality Expectations for {dmf_name}")
    
    # Suggestion buttons
    st.write("**Quick Suggestions:**")
    cols = st.columns(2)
    
    # Handle suggestion button clicks - store in session state
    for i, (label, condition) in enumerate(suggestions.items()):
        with cols[i % 2]:
            if st.button(f"💡 {label}", key=f"suggest_{dmf_name}_{i}"):
                st.session_state[f"exp_condition_{dmf_name}"] = condition
                st.success(f"✅ Applied suggestion: {label}")
                # Keep the expander open
                if expander_key:
                    st.session_state.expander_states[expander_key] = True
    
    # Custom expectation input
    st.write("**Or create custom expectation:**")
    expectation_name = st.text_input(
        "Expectation Name", 
        placeholder=f"{dmf_name.lower().replace('.', '_')}_quality_check",
        key=f"exp_name_{dmf_name}"
    )
    
    # Get existing condition from session state if it exists
    existing_condition = st.session_state.get(f"exp_condition_{dmf_name}", "")
    
    expectation_condition = st.text_area(
        "Condition (SQL WHERE clause)", 
        value=existing_condition,
        placeholder="VALUE < 100 OR VALUE IS NOT NULL",
        help="Use 'VALUE' to reference the DMF result. Example: VALUE < 1000, VALUE > 0, VALUE IS NOT NULL",
        key=f"exp_condition_{dmf_name}"
    )
    
    # Show status
    if expectation_name and expectation_condition:
        st.success(f"💾 Expectation ready! Name: '{expectation_name}', Condition: '{expectation_condition}'")
    elif expectation_name:
        st.info("💭 Enter a condition above to complete the expectation")
    elif expectation_condition:
        st.info("💭 Enter an expectation name above to complete the expectation")
    
    return expectation_name, expectation_condition

# --- Main Application Layout ---
main_col, dmf_col = st.columns([2, 1])

with main_col:
    st.header("Data Explorer")
    
    # --- Database, Schema, and Table Selectors ---
    db_list = get_databases()
    st.session_state.selected_db = st.selectbox(
        "1. Select a Database", db_list, index=db_list.index(session.get_current_database()) if session.get_current_database() in db_list else 0
    )

    if st.session_state.selected_db:
        schema_list = get_schemas(st.session_state.selected_db)
        st.session_state.selected_schema = st.selectbox(
            "2. Select a Schema", schema_list, index=schema_list.index(session.get_current_schema()) if session.get_current_schema() in schema_list else 0
        )

    if st.session_state.selected_db and st.session_state.selected_schema:
        table_list = get_tables(st.session_state.selected_db, st.session_state.selected_schema)
        st.session_state.selected_table = st.selectbox("3. Select a Table", table_list, index=None, placeholder="Choose a table to continue...")

    # --- Data Preview ---
    if st.session_state.selected_table:
        db = st.session_state.selected_db
        schema = st.session_state.selected_schema
        table = st.session_state.selected_table
        full_table_name = f'"{db}"."{schema}"."{table}"'
        
        st.subheader(f"Preview of `{full_table_name}`")
        try:
            preview_df = session.table(full_table_name).limit(100).to_pandas()
            st.dataframe(preview_df, use_container_width=True)
        except Exception as e:
            st.error(f"Could not load table preview: {e}")

# --- DMF Control Panel (Right Column) ---
with dmf_col:
    if not st.session_state.selected_table:
        st.info("⬅️ Select a table from the left to manage its Data Metric Functions.")
    else:
        db = st.session_state.selected_db
        schema = st.session_state.selected_schema
        table = st.session_state.selected_table
        full_table_name = f'"{db}"."{schema}"."{table}"'
        
        st.header(f"Apply DMFs to `{table}`")
        
        # --- Data Metric Schedule Check ---
        has_schedule = check_data_metric_schedule(full_table_name)
        
        with st.expander("**📅 Data Metric Schedule**", expanded=not has_schedule):
            if has_schedule:
                st.success("✅ Table has a data metric schedule configured.")
                if st.button("🔄 Refresh Schedule Status"):
                    # Remove from session state to force re-check
                    st.session_state.schedule_created.discard(full_table_name)
                    st.cache_data.clear()
                    st.rerun()
            else:
                st.warning("⚠️ No data metric schedule found. DMFs require a schedule to function.")
                st.info("A data metric schedule determines how often DMFs are evaluated.")
                
                schedule_options = {
                    "1 minute": "1 minute",
                    "5 minutes": "5 minutes", 
                    "15 minutes": "15 minutes",
                    "30 minutes": "30 minutes",
                    "1 hour": "1 hour",
                    "TRIGGER_ON_CHANGES": "TRIGGER_ON_CHANGES"
                }
                
                selected_schedule = st.selectbox("Select schedule interval:", list(schedule_options.keys()), index=1)
                
                if st.button("🕒 Create Data Metric Schedule"):
                    schedule_value = schedule_options[selected_schedule]
                    sql = f"ALTER TABLE {full_table_name} SET DATA_METRIC_SCHEDULE = '{schedule_value}'"
                    execute_sql(sql, f"✅ Data metric schedule '{schedule_value}' created for table.")
        
        schema_info = get_table_schema_info(full_table_name)
        if not schema_info:
            st.warning("Could not retrieve column information for this table.")
            st.stop()

        all_columns = [c['name'] for c in schema_info]
        
        # More comprehensive numeric type detection
        numeric_types = ['NUMBER', 'FLOAT', 'INT', 'INTEGER', 'DOUBLE', 'DECIMAL', 'NUMERIC', 'REAL', 'BIGINT', 'SMALLINT', 'TINYINT']
        numeric_columns = [c['name'] for c in schema_info if any(ntype in c['type'].upper() for ntype in numeric_types)]
        
        timestamp_types = ["TIMESTAMP", "DATE"]
        timestamp_columns = [c['name'] for c in schema_info if any(ttype in c['type'] for ttype in timestamp_types)]

        # Show DMF options regardless - let Snowflake handle the error if no schedule
        st.divider()
        st.subheader("📊 Data Quality Metrics")
        
        # --- DMF CATEGORIES WITH EXPECTATIONS ---
        # Initialize expander state if not exists
        if "freshness_expander" not in st.session_state.expander_states:
            st.session_state.expander_states["freshness_expander"] = True
        
        with st.expander("**1. Freshness**", expanded=st.session_state.expander_states["freshness_expander"]):
            if not timestamp_columns:
                st.warning("No timestamp or date columns found in this table.")
            else:
                ts_col = st.selectbox("Select timestamp column", timestamp_columns, index=0)
                
                # Check if user wants to add expectation
                add_expectation = st.checkbox("Add Quality Expectation", key="freshness_expectation")
                
                # Keep expander open when checkbox is checked
                if add_expectation:
                    st.session_state.expander_states["freshness_expander"] = True
                
                expectation_name = None
                expectation_condition = None
                
                if add_expectation:
                    expectation_name, expectation_condition = render_expectation_section(
                        full_table_name, "SNOWFLAKE.CORE.FRESHNESS", "FRESHNESS", ts_col, "freshness_expander"
                    )
                
                if st.button("Apply Freshness DMF", key="apply_freshness"):
                    # Keep expander open when button is clicked
                    st.session_state.expander_states["freshness_expander"] = True
                    
                    # Get values from session state if expectation was configured
                    if add_expectation:
                        expectation_name = st.session_state.get(f"exp_name_SNOWFLAKE.CORE.FRESHNESS", None)
                        expectation_condition = st.session_state.get(f"exp_condition_SNOWFLAKE.CORE.FRESHNESS", None)
                    
                    create_dmf_with_expectation(
                        full_table_name, 
                        "SNOWFLAKE.CORE.FRESHNESS", 
                        ts_col,
                        expectation_name,
                        expectation_condition
                    )

        # Initialize expander state if not exists
        if "volume_expander" not in st.session_state.expander_states:
            st.session_state.expander_states["volume_expander"] = True
        
        with st.expander("**2. Volume**", expanded=st.session_state.expander_states["volume_expander"]):
            # Check if user wants to add expectation
            add_expectation = st.checkbox("Add Quality Expectation", key="volume_expectation")
            
            # Keep expander open when checkbox is checked
            if add_expectation:
                st.session_state.expander_states["volume_expander"] = True
            
            expectation_name = None
            expectation_condition = None
            
            if add_expectation:
                expectation_name, expectation_condition = render_expectation_section(
                    full_table_name, "SNOWFLAKE.CORE.ROW_COUNT", "ROW_COUNT", None, "volume_expander"
                )
            
            if st.button("Apply Row Count DMF", key="apply_volume"):
                # Keep expander open when button is clicked
                st.session_state.expander_states["volume_expander"] = True
                
                # Get values from session state if expectation was configured
                if add_expectation:
                    expectation_name = st.session_state.get(f"exp_name_SNOWFLAKE.CORE.ROW_COUNT", None)
                    expectation_condition = st.session_state.get(f"exp_condition_SNOWFLAKE.CORE.ROW_COUNT", None)
                
                create_dmf_with_expectation(
                    full_table_name, 
                    "SNOWFLAKE.CORE.ROW_COUNT", 
                    "",  # Row count has no columns
                    expectation_name,
                    expectation_condition
                )
        
        # Initialize expander state if not exists
        if "accuracy_expander" not in st.session_state.expander_states:
            st.session_state.expander_states["accuracy_expander"] = False
        
        with st.expander("**3. Accuracy**", expanded=st.session_state.expander_states["accuracy_expander"]):
            dmf_type = st.selectbox("Select Accuracy Metric", ['NULL_COUNT', 'NULL_PERCENT', 'BLANK_COUNT', 'BLANK_PERCENT'])
            col_to_check = st.selectbox("Select column to check", all_columns, key="acc_col")
            
            # Check if user wants to add expectation
            add_expectation = st.checkbox("Add Quality Expectation", key="accuracy_expectation")
            
            # Keep expander open when checkbox is checked
            if add_expectation:
                st.session_state.expander_states["accuracy_expander"] = True
            
            expectation_name = None
            expectation_condition = None
            
            if add_expectation:
                expectation_name, expectation_condition = render_expectation_section(
                    full_table_name, f"SNOWFLAKE.CORE.{dmf_type}", dmf_type, col_to_check, "accuracy_expander"
                )
            
            if st.button("Apply Accuracy DMF", key="apply_accuracy"):
                # Keep expander open when button is clicked
                st.session_state.expander_states["accuracy_expander"] = True
                
                # Get values from session state if expectation was configured
                if add_expectation:
                    expectation_name = st.session_state.get(f"exp_name_SNOWFLAKE.CORE.{dmf_type}", None)
                    expectation_condition = st.session_state.get(f"exp_condition_SNOWFLAKE.CORE.{dmf_type}", None)
                
                create_dmf_with_expectation(
                    full_table_name, 
                    f"SNOWFLAKE.CORE.{dmf_type}", 
                    col_to_check,
                    expectation_name,
                    expectation_condition
                )

        with st.expander("**4. Statistics**", expanded=False):
            if not numeric_columns:
                st.warning("No numeric columns found in this table. Statistics DMFs require numeric columns.")
            else:
                dmf_type = st.selectbox("Select Statistics Metric", ['AVG', 'MAX', 'MIN', 'STDDEV'])
                
                # Only show numeric columns for statistics
                col_to_check = st.selectbox("Select numeric column for statistic", numeric_columns, key="stats_col")
                
                # Check if user wants to add expectation
                add_expectation = st.checkbox("Add Quality Expectation", key="statistics_expectation")
                
                expectation_name = None
                expectation_condition = None
                
                if add_expectation:
                    expectation_name, expectation_condition = render_expectation_section(
                        full_table_name, f"SNOWFLAKE.CORE.{dmf_type}", dmf_type, col_to_check
                    )
                
                if st.button("Apply Statistics DMF", key="apply_stats"):
                    # Get values from session state if expectation was configured
                    if add_expectation:
                        expectation_name = st.session_state.get(f"exp_name_SNOWFLAKE.CORE.{dmf_type}", None)
                        expectation_condition = st.session_state.get(f"exp_condition_SNOWFLAKE.CORE.{dmf_type}", None)
                    
                    create_dmf_with_expectation(
                        full_table_name, 
                        f"SNOWFLAKE.CORE.{dmf_type}", 
                        col_to_check,
                        expectation_name,
                        expectation_condition
                    )
        
        with st.expander("**5. Uniqueness**", expanded=False):
            st.subheader("Duplicate / Unique Count")
            dmf_type = st.selectbox("Select Uniqueness Metric", ['DUPLICATE_COUNT', 'UNIQUE_COUNT'])
            cols_to_check = st.multiselect("Select one or more columns for uniqueness check", all_columns)
            
            # Check if user wants to add expectation
            add_expectation = st.checkbox("Add Quality Expectation", key="uniqueness_expectation")
            
            expectation_name = None
            expectation_condition = None
            
            if add_expectation:
                expectation_name, expectation_condition = render_expectation_section(
                    full_table_name, f"SNOWFLAKE.CORE.{dmf_type}", dmf_type, ", ".join(cols_to_check)
                )
            
            if st.button("Apply Uniqueness DMF", key="apply_uniqueness"):
                if not cols_to_check:
                    st.warning("Please select at least one column.")
                else:
                    # Get values from session state if expectation was configured
                    if add_expectation:
                        expectation_name = st.session_state.get(f"exp_name_SNOWFLAKE.CORE.{dmf_type}", None)
                        expectation_condition = st.session_state.get(f"exp_condition_SNOWFLAKE.CORE.{dmf_type}", None)
                    
                    cols_str = ", ".join(cols_to_check)
                    create_dmf_with_expectation(
                        full_table_name, 
                        f"SNOWFLAKE.CORE.{dmf_type}", 
                        cols_str,
                        expectation_name,
                        expectation_condition
                    )
            
            st.divider()
            st.subheader("Accepted Values")
            col_for_accepted = st.selectbox("Select column to check for accepted values", all_columns, key="acc_vals_col")
            accepted_values_str = st.text_input("Enter comma-separated accepted values", placeholder="e.g., 'A', 'B', 'C' or 1, 2, 3")
            
            if st.button("Apply Accepted Values DMF", key="apply_accepted"):
                if not accepted_values_str:
                    st.warning("Please enter at least one accepted value.")
                else:
                    # Format values for SQL IN clause
                    values_list = [f"'{val.strip()}'" for val in accepted_values_str.split(',')]
                    values_sql = ", ".join(values_list)
                    sql = f"ALTER TABLE {full_table_name} ADD DATA METRIC FUNCTION SNOWFLAKE.CORE.ACCEPTED_VALUES ON ({col_for_accepted}) WHERE {col_for_accepted} IN ({values_sql})"
                    execute_sql(sql, f"✅ Accepted Values DMF applied.")

        with st.expander("**6. Custom DMF (via Cortex AI)**", expanded=False):
            st.markdown("Generate a custom DMF using AI based on your business logic.")
            
            function_name = st.text_input("Function Name (e.g., DMF_INVALID_EMAIL_COUNT)")
            purpose_text = st.text_area("Purpose (e.g., 'Count rows where the email column does not contain an @ symbol')")

            if st.button("Generate & Apply Custom DMF", key="apply_custom"):
                if not function_name or not purpose_text:
                    st.warning("Please provide both a function name and a purpose.")
                else:
                    with st.spinner("🧠 Cortex AI is generating the DMF..."):
                        prompt = f"""
                        You are an expert Snowflake developer specializing in Data Metric Functions (DMFs). Create a DMF based on the criteria below.
                        TASK:
                        - Function name: {function_name}
                        - Purpose: {purpose_text}
                        - Target Table: {full_table_name}
                        - Input: Based on the purpose and target table schema, choose the appropriate column(s) and datatype(s) for the input table argument.
                        - Output: The function must return an INTEGER count.
                        Generate the complete SQL code containing two statements separated by a semicolon:
                        1. The `CREATE DATA METRIC FUNCTION` statement.
                        2. The `ALTER TABLE` statement to apply this new DMF to the target table `{full_table_name}`.
                        Do not include any explanations, comments, markdown formatting, or the DATA_METRIC_SCHEDULE. Only provide the two required SQL statements as plain text.
                        """
                        try:
                            sanitized_prompt = prompt.replace("'", "''")
                            cortex_sql = f"SELECT SNOWFLAKE.CORTEX.COMPLETE('claude-4-sonnet', '{sanitized_prompt}') AS dmf_code"
                            result_df = session.sql(cortex_sql).collect()
                            generated_code = result_df[0]['DMF_CODE']
                            
                            # Clean the generated code to remove markdown formatting
                            cleaned_code = generated_code.strip()
                            
                            # Remove markdown code blocks if present
                            if cleaned_code.startswith('```sql'):
                                cleaned_code = cleaned_code.replace('```sql', '').replace('```', '').strip()
                            elif cleaned_code.startswith('```'):
                                cleaned_code = cleaned_code.replace('```', '').strip()
                            
                            # Remove any leading/trailing backticks
                            cleaned_code = cleaned_code.strip('`').strip()
                            
                            st.info("AI Generated Code:")
                            st.code(cleaned_code, language='sql')
                            
                            with st.spinner("Applying generated DMF..."):
                                # Split the cleaned code by semicolon and execute each statement
                                statements = [stmt.strip() for stmt in cleaned_code.split(';') if stmt.strip()]
                                
                                for i, statement in enumerate(statements):
                                    try:
                                        session.sql(statement).collect()
                                        if i == 0:
                                            st.success(f"✅ Custom DMF `{function_name}` created successfully.")
                                        elif i == 1:
                                            st.success(f"✅ Custom DMF `{function_name}` applied to table.")
                                    except Exception as e:
                                        st.error(f"Error executing statement {i+1}: {e}")
                                        st.code(statement, language='sql')
                                        break
                                else:
                                    st.success(f"🎉 Custom DMF `{function_name}` fully deployed!")
                                    
                        except Exception as e:
                            st.error(f"Failed to generate or apply custom DMF: {e}")

        # --- New Section: Manage Existing DMFs and Expectations ---
        with st.expander("**7. 📋 Manage Existing DMFs**", expanded=False):
            st.markdown("View and manage existing data metric functions for this table.")
            
            if st.button("🔍 Show Current DMFs"):
                try:
                    # Query to get existing DMFs
                    dmf_query = f"""
                    SHOW DATA METRIC FUNCTIONS LIKE '%' IN TABLE {full_table_name}
                    """
                    
                    dmf_df = session.sql(dmf_query).to_pandas()
                    
                    if not dmf_df.empty:
                        st.dataframe(dmf_df, use_container_width=True)
                    else:
                        st.info("No data metric functions found for this table.")
                        
                except Exception as e:
                    st.error(f"Error retrieving DMFs: {e}")
            
            st.divider()
            
            # Quick expectation templates
            st.subheader("📝 Quick Expectation Templates")
            
            template_categories = {
                "Data Quality": {
                    "no_nulls": "VALUE = 0",
                    "minimal_nulls": "VALUE < 50",
                    "no_blanks": "VALUE = 0"
                },
                "Volume": {
                    "not_empty": "VALUE > 0",
                    "minimum_rows": "VALUE >= 1000",
                    "stable_volume": "VALUE > 100"
                },
                "Freshness": {
                    "hourly_fresh": "VALUE < 3600",
                    "daily_fresh": "VALUE < 86400",
                    "recent_data": "VALUE < 172800"
                }
            }
            
            template_category = st.selectbox("Select Template Category", list(template_categories.keys()))
            template_name = st.selectbox("Select Template", list(template_categories[template_category].keys()))
            
            template_condition = template_categories[template_category][template_name]
            
            st.text_area("Template Condition", value=template_condition, height=60, disabled=True)
            
            if st.button("📋 Copy Template"):
                st.success(f"Template '{template_name}' copied! Use it when creating expectations above.")

        # --- Additional Section: Modify Existing DMF Expectations ---
        with st.expander("**8. ⚙️ Modify DMF Expectations**", expanded=False):
            st.markdown("Add, modify, or drop expectations for existing DMFs.")
            
            # Get existing DMFs for this table
            existing_dmf_name = st.text_input("Enter DMF Name", placeholder="e.g., SNOWFLAKE.CORE.ROW_COUNT")
            existing_dmf_columns = st.text_input("Enter DMF Columns", placeholder="e.g., column_name or leave empty for table-level DMFs")
            
            action = st.selectbox("Select Action", ["ADD EXPECTATION", "MODIFY EXPECTATION", "DROP EXPECTATION"])
            
            if action in ["ADD EXPECTATION", "MODIFY EXPECTATION"]:
                exp_name = st.text_input("Expectation Name", placeholder="my_quality_check")
                exp_condition = st.text_area("Expectation Condition", placeholder="VALUE > 0")
                
                if st.button(f"{action.split()[0].title()} Expectation"):
                    if not existing_dmf_name or not exp_name or not exp_condition:
                        st.warning("Please fill in all required fields.")
                    else:
                        columns_clause = f"({existing_dmf_columns})" if existing_dmf_columns else "()"
                        sql = f"""
                        ALTER TABLE {full_table_name} 
                        MODIFY DATA METRIC FUNCTION {existing_dmf_name} ON {columns_clause}
                        {action} {exp_name} ({exp_condition})
                        """
                        execute_sql(sql, f"✅ Expectation '{exp_name}' {action.lower()}ed successfully!")
            
            elif action == "DROP EXPECTATION":
                exp_name = st.text_input("Expectation Name to Drop", placeholder="my_quality_check")
                
                if st.button("Drop Expectation"):
                    if not existing_dmf_name or not exp_name:
                        st.warning("Please fill in DMF name and expectation name.")
                    else:
                        columns_clause = f"({existing_dmf_columns})" if existing_dmf_columns else "()"
                        sql = f"""
                        ALTER TABLE {full_table_name} 
                        MODIFY DATA METRIC FUNCTION {existing_dmf_name} ON {columns_clause}
                        DROP EXPECTATION {exp_name}
                        """
                        execute_sql(sql, f"✅ Expectation '{exp_name}' dropped successfully!") 