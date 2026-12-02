import json, sys
import xml.etree.ElementTree as ET

NS = {"m": "http://example.com/clinic"}
root = ET.parse(sys.argv[1]).getroot()
data = {
    "patient": root.find(".//m:Patient", NS).text,
    "room": root.find(".//m:Room", NS).text,
    "status": root.find(".//m:Status", NS).text,
}
print(json.dumps(data))
