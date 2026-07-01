import json
import unittest
from datetime import datetime, timezone
# Load the data files
with open("./data1.json", "r") as f:
    jsonData1 = json.load(f)

with open("./data2.json", "r") as f:
    jsonData2 = json.load(f)

with open("./data_result.json", "r") as f:
    jsonExpectedResult = json.load(f)
def convertFromFormat1(jsonObject):
    # Split out the slash-separated location path
    parts = jsonObject["location"].split("/")
    return {
        "deviceID": jsonObject["deviceID"],
        "deviceType": jsonObject["deviceType"],
        "timestamp": jsonObject["timestamp"],
        "location": {
            "country": parts[0],
            "city": parts[1],
            "area": parts[2],
            "factory": parts[3],
            "section": parts[4]
        },
        "data": {
            "status": jsonObject["operationStatus"],
            "temperature": jsonObject["temp"]
        }
    }
def convertFromFormat2(jsonObject):
    # Parse ISO timestamp and handle the UTC 'Z' offset cleanly
    iso_str = jsonObject["timestamp"].replace("Z", "+00:00")
    dt = datetime.fromisoformat(iso_str)
    # Get total milliseconds from epoch
    epoch_ms = int(dt.timestamp() * 1000)
    return{
        "deviceID": jsonObject["device"]["id"],
        "deviceType": jsonObject["device"]["type"],
        "timestamp": epoch_ms,
        "location": {
            "country": jsonObject["country"],
            "city": jsonObject["city"],
            "area": jsonObject["area"],
            "factory": jsonObject["factory"],
            "section": jsonObject["section"]
        },
        "data":
        {
            "status": jsonObject["data"]["status"],
            "temperature": jsonObject["data"]["temperature"]
        }
    }
def main(jsonObject):
    # Route based on the payload structure
    if "device" in jsonObject:
        return convertFromFormat2(jsonObject)
    return convertFromFormat1(jsonObject)
# --- Unit Tests ---
class TestSolution(unittest.TestCase):
    def test_sanity(self):
        result = json.loads(json.dumps(jsonExpectedResult))
        self.assertEqual(result, jsonExpectedResult)
    def test_dataType1(self):
        result = main(jsonData1)
        self.assertEqual(result, jsonExpectedResult, "Type 1 conversion failed")
    def test_dataType2(self):
        result = main(jsonData2)
        self.assertEqual(result, jsonExpectedResult, "Type 2 conversion failed")
if __name__ == "__main__":
    unittest.main()