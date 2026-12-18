# AWB Email Agent (Zapier + AI)

A Zapier workflow that reads a customer's cargo email, finds the air waybill (AWB),
looks the shipment up, and drafts a polite reply for a person to check.

This is the **Zapier version** of my [Make.com AWB Email Agent](https://github.com/TimMerlo/awb-email-agent-make).
It uses the same fake data and the same 4 test emails, so the two tools can be compared.

> **All data in this project is fake** (companies, AWBs, flights and emails).

## Demo video (1:59)

https://github.com/user-attachments/assets/2cc89aa9-0744-4dba-9248-587bf8bab680

An email comes in, AI finds the AWB, the shipment is looked up,
and a reply is drafted for a person to check.
Automation developed by Teymur Adigozalov. Fake data, AI voice.

![Zap](docs/zap.png)

## What it does

1. **Catch Hook** (Webhooks by Zapier): gets `from`, `subject` and `body`.
2. **Extract air waybill and customer details** (AI by Zapier, output fields):
   - `AWB`, normalized to `235-XXXXXXXX` (handles `235 1000 0033`, `23510000066` and so on), or `NONE`
   - `Request Type`: `status`, `pickup`, `customs_problem`, `quote` or `other`
   - `Customer Name`: the first name if the email is signed
3. **Find Records** (Zapier Tables): looks the AWB up in the `shipments` table.
   "Successful if no search results are found" = **True**, so unknown AWBs and price questions keep going.
4. **Draft reply** (AI by Zapier): a short reply with status, customs status, flight, pieces and weight.
   It never invents details:
   - customs problem → says what the customer must do (send documents / pay duties)
   - shipment question + unknown AWB → asks the customer to confirm the AWB
   - quote / other → says the team will answer within one business day
5. **Create Record** (Zapier Tables): saves the draft into the `email_replies` table, a review queue
   where a person checks each reply before it is sent.

No external API keys: both AI steps use Zapier's built-in AI.

## Test results

All 4 sample emails pass. See [docs/test_results.md](docs/test_results.md).

| Email | AWB as written | Result |
|---|---|---|
| 1 | `235-10000011` | status → "Awaiting documents" + flight, pieces, weight + "send the missing documents" |
| 2 | `235 1000 0033` | normalized → pickup → "Released, ready for pickup today" |
| 3 | `23510000066` | normalized → customs problem → "Duties unpaid, please pay the duties" |
| 4 | none | quote → AWB `NONE`, empty status + "team will answer within one business day" |

## Make vs Zapier (same task)

| | Make.com | Zapier |
|---|---|---|
| Steps | 6 modules | 5 steps |
| Data | Data store | Zapier Tables |
| No AWB found | Error handler (Resume) | "Successful if no search results" = True |
| Output | JSON returned by the webhook | Row in a review table (Zapier webhooks can't return a custom reply) |
| Plan needed | Free plan works | Paid features (webhooks, multi-step Zaps) |

## Lessons learned

- A Zapier Tables lookup **stops the Zap if the lookup value is empty**. Fix: the AI returns `NONE`
  when there is no AWB, so the lookup just finds nothing.
- A Zapier Tables **Text** field holds only 255 characters. Replies were cut off until the
  `reply_draft` field was changed to **Long text**.
- `weight_kg` is stored as text, because the CSV import rounded `384.5` to `385` as a number.

## Files

| File | What it is |
|---|---|
| `sample_data/shipments.csv` | 8 fake shipments, imported as the `shipments` table |
| `sample_data/email_replies_columns.csv` | Column names of the `email_replies` table |
| `sample_data/emails.json` | 4 fake customer emails |
| `send_test_email.py` | Sends one sample email to the Zap's webhook |
| `docs/` | Screenshot, test results and the two AI prompts |

## How to run it yourself

1. In Zapier Tables, import `sample_data/shipments.csv` (set `weight_kg` to Text) and create an
   `email_replies` table with the columns from `email_replies_columns.csv` (`reply_draft` = Long text).
2. Build the 5 steps above. The two AI prompts are in [docs/prompts.md](docs/prompts.md).
3. Publish the Zap and send a test email:

```bash
python3 send_test_email.py https://hooks.zapier.com/hooks/catch/<your-id>/<your-key>/ 0
```

Use `0`–`3` to choose the email. Zapier answers `{"status": "success"}` at once;
the drafted reply appears in `email_replies` a few seconds later.

## Going to production

- Swap the webhook for **Gmail / Outlook › New Email**.
- Swap **Create Record** for **Gmail › Create Draft**, so a person checks every reply before it is sent.
- Swap Zapier Tables for the real source: Google Sheets, the forwarder's TMS or an airline tracking API.

## Author

Teymur Adigozalov: air cargo and customs clearance specialist (10+ years) who builds n8n / Make / Zapier AI automations.
