from pyspark.sql.functions import count, avg, sum

# Connect to Databricks using your previous code
from databricks.connect import DatabricksSession

# Step 1: Connect to Databricks
spark = (
    DatabricksSession.builder
    .serverless()
    .profile("dbc-93b917d4-78f3")
    .getOrCreate()
)
# Read employee table
df=spark.read.table("workspace.employee_db.employees")
df.show()

# Group employees by department
# Calculate:
# 1. Employee count
# 2. Average salary
# 3. Total salary
emp_by_department = (
    df.groupBy("department")
    .agg(
        count("Emp_id").alias("emp_count"),
        avg("Salary").alias("avg_salary"),
        sum("Salary").alias("total_salary")
    )
                     )

# Display resuplts
emp_by_department.show()

# Stop Spark session
spark.stop()