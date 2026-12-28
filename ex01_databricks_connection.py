from databricks.connect import DatabricksSession

# Step 1: Create a connection to Databricks Serverless
spark = (
    DatabricksSession.builder
    .serverless()
    .profile("dbc-93b917d4-78f3")
    .getOrCreate()
)

print("Successfully connected to Databricks!")

# Step 2: Read your existing Delta table
df = spark.read.table("workspace.employee_db.employees")

# Step 3: Display employee records
df.show()

# Step 4: Display table schema
df.printSchema()