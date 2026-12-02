# Example 3 - Offline clinic: SOAP to JSON

Scenario: the clinic's Wi-Fi and internet are down. Reception still needs appointments from the old SOAP (XML) system as REST-style JSON for the new app. No Google, no Stack Overflow, no cloud AI - only the local model.

Run first:  python clinic_buggy.py soap_response.xml
-> AttributeError: 'NoneType' object has no attribute 'text'

Paste into Ollama (everything is already inside):

```
Fix this Python script. It must print the XML values as JSON.
Error: AttributeError: 'NoneType' object has no attribute 'text'
Hint: the XML uses the namespace prefix m. Every find() path must use the prefix, like ".//m:Patient", and get the dictionary as second argument.
Keep print(json.dumps(data)) exactly as it is (one line, no indent). Start your answer with the line "Here is your script:", then the full script in ONE code block, nothing else.

XML:
<soap:Envelope xmlns:soap="http://schemas.xmlsoap.org/soap/envelope/">
  <soap:Body>
    <m:GetAppointmentResponse xmlns:m="http://example.com/clinic">
      <m:Patient>P-1042</m:Patient>
      <m:Room>B12</m:Room>
      <m:Status>Confirmed</m:Status>
    </m:GetAppointmentResponse>
  </soap:Body>
</soap:Envelope>

Script:
import json, sys
import xml.etree.ElementTree as ET

root = ET.parse(sys.argv[1]).getroot()
data = {
    "patient": root.find(".//Patient").text,
    "room": root.find(".//Room").text,
    "status": root.find(".//Status").text,
}
print(json.dumps(data))
```

Expected output: `{"patient": "P-1042", "room": "B12", "status": "Confirmed"}`
