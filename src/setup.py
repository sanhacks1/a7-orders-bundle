# Databricks notebook source
# MAGIC %md
# MAGIC ## Setup, run once after cloning
# MAGIC Writes the CLI version this bundle needs into databricks.yml.

# COMMAND ----------

import re, pathlib
path = pathlib.Path.cwd().parent / "databricks.yml"
path.write_text(re.sub(r"databricks_cli_version: .*", 'databricks_cli_version: ">= 0.230.0"', path.read_text()))
spark.sql("CREATE OR REPLACE TABLE workspace.a7shop.ran_by_repo AS SELECT current_user() AS who, now() AS at")
print("setup done")
