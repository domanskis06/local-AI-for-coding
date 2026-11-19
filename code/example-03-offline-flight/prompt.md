# Example 3 - Offline (plane): SOAP to JSON

Scenario: you are on a plane, no Wi-Fi, no Google, no Stack Overflow. An old SOAP (XML) service must become REST-style JSON.

Run first:  python flight_buggy.py soap_response.xml
-> AttributeError: 'NoneType' object has no attribute 'text'

Paste into Ollama (everything is already inside):

```
Fix this Python script. It must print the XML values as JSON.
Error: AttributeError: 'NoneType' object has no attribute 'text'
Hint: the XML uses namespaces; find() needs a namespace dictionary.
Keep print(json.dumps(data)) exactly as it is (one line, no indent). Start your answer with the line "Here is your script:", then the full script in ONE code block, nothing else.

XML:
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <m:GetFlightResponse xmlns:m="http://example.com/flights">
      <m:Flight>LH1234</m:Flight>
      <m:Gate>B12</m:Gate>
      <m:Status>Delayed</m:Status>
    </m:GetFlightResponse>
  </soap:Body>
</soap:Envelope>

Script:
import json, sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
data = {
    "flight": root.find(".//Flight").text,
    "gate": root.find(".//Gate").text,
    "status": root.find(".//Status").text,
}
print(json.dumps(data))
```

Expected output: `{"flight": "LH1234", "gate": "B12", "status": "Delayed"}`
