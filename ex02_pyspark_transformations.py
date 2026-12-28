from databricks.connect import DatabricksSession

# Step 1: Connect to Databricks
spark = (
    DatabricksSession.builder
    .serverless()
    .profile("dbc-93b917d4-78f3")
    .getOrCreate()
)

print("Connected to Databricks!")

# Step 2: Read employee Delta table
df = spark.read.table("workspace.employee_db.employees")

# Step 3: Filter IT employees
it_employees = df.filter(df.department == "IT")

print("IT Employees:")
it_employees.show()

# Step 4: Select specific columns
employee_details = df.select("emp_name", "salary")

print("Employee Details:")
employee_details.show()

# Step 5: Sort employees by salary
sorted_employees = df.orderBy(df.salary.desc())

print("Employees sorted by salary:")
sorted_employees.show()

# Step 6: Close Spark session
spark.stop()