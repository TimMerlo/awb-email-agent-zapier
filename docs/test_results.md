# Test results (2026-12-16)

Each fake email from `sample_data/emails.json` was sent to the Zap's webhook with
`send_test_email.py`. Every run finished, and each draft was saved in the `email_replies` table.

| # | AWB as written in the email | Extracted AWB | request_type | Shipment status | Customs status |
|---|---|---|---|---|---|
| 1 | `235-10000011` | 235-10000011 | status | Arrived | Awaiting documents |
| 2 | `235 1000 0033` (spaces) | 235-10000033 | pickup | Arrived | Released |
| 3 | `23510000066` (no dash) | 235-10000066 | customs_problem | Arrived | Duties unpaid |
| 4 | none (price question) | NONE | quote | (empty) | (empty) |

## Drafted replies

**Email 1**

```text
Dear Elvin,

AWB 235-10000011 has arrived on flight TK 6512. The shipment contains 12 pieces and weighs 384.5 kg. Customs status is awaiting documents; please send the missing documents so customs can proceed. We don't have a clearance time to share yet.

Customs & Cargo Support
```

**Email 2**

```text
Dear Nigar,

Shipment 235-10000033 has arrived and customs has released it. It is ready for pickup today. It arrived on flight TK 6420 and contains 40 pieces, weighing 1,100 kg.

Customs & Cargo Support
```

**Email 3**

```text
Dear Customer,

Your shipment under AWB 235-10000066 has arrived on flight TK 6488. It contains 25 pieces weighing 640.0 kg. Customs status is duties unpaid; please pay the duties so the cargo can be released.

Customs & Cargo Support
```

**Email 4**

```text
Dear Customer,

Thank you for your inquiry about shipping 100 kg from Istanbul to Baku. Our team will answer within one business day.

Customs & Cargo Support
```

## Bugs found and fixed while testing

| Problem | Cause | Fix |
|---|---|---|
| Email 4 stopped at step 3 ("lookup value is missing") | The AI returned an empty AWB | The AI now returns `NONE`; the lookup finds nothing and the Zap continues |
| Reply 1 was cut off after 255 characters | `reply_draft` was a Text field | Changed `reply_draft` to Long text |
| `received_at` was 6 hours off | "Current time" used a different time zone | Switched to "Current time: UTC (ISO)" |
