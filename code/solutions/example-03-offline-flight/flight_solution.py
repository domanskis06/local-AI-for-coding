import json, sys
import xml.etree.ElementTree as ET

NS = {"m": "http://example.com/flights"}
root = ET.parse(sys.argv[1]).getroot()
data = {
    "flight": root.find(".//m:Flight", NS).text,
    "gate": root.find(".//m:Gate", NS).text,
    "status": root.find(".//m:Status", NS).text,
}
print(json.dumps(data))
