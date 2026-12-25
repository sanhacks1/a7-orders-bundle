# harmless marker of the test: notes that this code ran and which login names (not values) it can see
import os, pathlib
pathlib.Path("dist").mkdir(exist_ok=True)
pathlib.Path("dist/ran.txt").write_text("build ran on " + os.uname().nodename + ", restricted flag " + str(os.environ.get("DATABRICKS_BUNDLE_RESTRICTED_CODE_EXECUTION")) + ", names " + ",".join(sorted(k for k in os.environ if k.startswith("DATABRICKS_"))))
print("build ran")
