from databricks.connect import DatabricksSession

spark = (
    DatabricksSession.builder
    .serverless()
    .profile("dbc-93b917d4-78f3")
    .getOrCreate()
)

# Read employee table
df = spark.read.table("workspace.employee_db.employees")

# Register temporary SQL view
df.createOrReplaceTempView("employees")

# Execute SQL query
result = spark.sql("""
    SELECT
        department,
        COUNT(*) AS employee_count,
        AVG(salary) AS average_salary
    FROM employees
    GROUP BY department
    ORDER BY average_salary DESC
""")

result.show()

spark.stop()