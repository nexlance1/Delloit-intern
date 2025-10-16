import json
from datetime import datetime, timezone

# Load the JSON files
with open("data-1.json") as f1, open("data-2.json") as f2:
    data1 = json.load(f1)
    data2 = json.load(f2)

# Convert ISO timestamps to milliseconds
def iso_to_millis(iso_str):
    dt = datetime.strptime(iso_str, "%Y-%m-%dT%H:%M:%S.%fZ")
    dt = dt.replace(tzinfo=timezone.utc)
    return int(dt.timestamp() * 1000)

# Convert data-1 format to target format
converted_data1 = [{"timestamp_ms": iso_to_millis(item["timestamp"]), "value": item["value"]} for item in data1]

# Convert data-2 format to target format (already in ms)
converted_data2 = [{"timestamp_ms": item["ts_ms"], "value": item["val"]} for item in data2]

# Combine both datasets
combined_data = converted_data1 + converted_data2
combined_data.sort(key=lambda x: x["timestamp_ms"])

# Save to result
with open("data-result.json", "w") as fout:
    json.dump(combined_data, fout, indent=2)

print("Unified data written to data-result.json")
