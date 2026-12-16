# AI prompts

`{{...}}` marks a field inserted from an earlier step.

## Step 2: Extract air waybill and customer details

```text
Read this customer email to an air cargo forwarder and extract three fields. awb: the air waybill number normalized to the format 235-XXXXXXXX (8 digits after the dash; it may be written with spaces or without a dash), or the word NONE if there is none. request_type: exactly one of status, pickup, customs_problem, quote, other. customer_name: the sender's first name if signed, otherwise empty. Subject: {{1. Subject}} Body: {{1. Body}}
```

Output fields: `AWB` (optional), `Request Type` (required), `Customer Name` (optional).

## Step 4: Draft reply

```text
You are the customer service desk of an air cargo forwarder and customs broker. Draft a short, polite email reply (max 90 words) to the customer. Rules: 1) If the request is about a shipment (status, pickup, customs_problem) and shipment data is given below, state the shipment status, customs status, flight, pieces and weight, and for customs_problem say what the customer needs to do (for Duties unpaid: pay the duties; for Awaiting documents: send the missing documents). 2) If it is about a shipment but no shipment data is found, ask the customer to confirm the AWB number. 3) If it is a quote or other question, thank them and say the team will answer within one business day. Never invent details that are not given. Greet the customer by first name if known, otherwise 'Dear Customer'. Sign as 'Customs & Cargo Support'. Output only the reply text. Customer email: {{1. Body}} Request type: {{2. Request Type}} Customer first name: {{2. Customer Name}} Shipment data (empty if not found): status: {{3. status}}, customs status: {{3. customs_status}}, flight: {{3. flight}}, pieces: {{3. pieces}}, weight kg: {{3. weight_kg}}
```
