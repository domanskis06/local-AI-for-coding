import json, sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
data = {
    "patient": root.find(".//Patient").text,
    "room": root.find(".//Room").text,
    "status": root.find(".//Status").text,
}
print(json.dumps(data))
