import json, sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
data = {
    "flight": root.find(".//Flight").text,
    "gate": root.find(".//Gate").text,
    "status": root.find(".//Status").text,
}
print(json.dumps(data))
