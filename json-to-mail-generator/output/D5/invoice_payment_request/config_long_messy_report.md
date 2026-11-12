# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_long_messy` |
| **tier_name** | |
| `tier_name` | `Long Messy Configuration` |
| **general** | |
| `base_date` | `05.07.2026` |
| `name_diversity` | `1` |
| `p_recipient_name_null` | `0.5` |
| `p_sender_name_null` | `0` |
| `number_of_jsons` | `70` |
| `output_format` | `0` |
| **scenario** | |
| `name` | `Invoice / Payment Requests` |
| `p_recipient_name_null` | `0.35` |
| `p_po_number` | `0.65` |
| `p_multi_invoice` | `0.4` |
| `max_invoices` | `4` |
| `overdueRate` | `0.45` |
| `p_late_fee_when_overdue` | `0.5` |
| `p_multi_line_items` | `0.7` |
| `min_unit_price` | `25` |
| `max_unit_price` | `2500` |
| `min_quantity` | `1` |
| `max_quantity` | `12` |
| `p_currency_eur` | `0.75` |
| `p_currency_usd` | `0.15` |
| `p_currency_gbp` | `0.1` |
| `p_vat_standard` | `0.55` |
| `p_vat_zero_rated` | `0.2` |
| `p_vat_not_applicable` | `0.25` |
| `p_bank_details` | `0.55` |
| `p_payment_portal` | `0.3` |
| `p_both_payment` | `0.15` |

### JSON-to-email message generation (`configs.json_message`)

| Key | Value |
|---|---|
| **general** | |
| `e_tone` | `4` |
| `e_length` | `5` |
| `e_structure` | `3` |
| `p_noise` | `1` |
| `p_signature` | `1` |
| `output_format` | `json` |
| `language` | `English` |
| **scenario** | |

## Cases
<details open>
<summary><strong>Example Case 1</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@aureliaproperty.com
From: emma.clarke@northspanfacilities.com
Subject: Follow-up on invoice NSF-2606-184 and additional June billing

Hello AP team,

Just chasing payment on a couple of June items for Aurelia Property Holdings. I know inboxes get silly this time of year, but one of these is already overdue and there is now a fee sitting on it as well.

Quick rundown below.

Invoice NSF-2606-184, PO PO-78431, issued 04.05.2026, due 17.06.2026. Status is unpaid, amount outstanding EUR 1662. This one is overdue.

Items:
- HVAC maintenance - June service visit | qty 2 | EUR 420 each | line total EUR 840
- Replacement air filters | qty 8 | EUR 32.5 each | line total EUR 260
- Emergency call-out labor | qty 1 | EUR 285 | line total EUR 285

Totals for NSF-2606-184: net EUR 1385, VAT standard at 20%, VAT EUR 277, gross EUR 1662.
A late fee applies on this invoice: EUR 48.5, payable on 20.07.2026.

Invoice NSF-2606-201, issued 13.06.2026, due 05.07.2026. Status is unpaid, amount outstanding EUR 828.

Item:
- Electrical inspection of common areas | qty 1 | EUR 690 | line total EUR 690

Totals for NSF-2606-201: net EUR 690, VAT standard at 20%, VAT EUR 138, gross EUR 828.

So, at the moment the outstanding invoice balances are EUR 1662 and EUR 828, and the applied fee tied to NSF-2606-184 is EUR 48.5. Payment method is bank transfer only.

Please remit to:
Account holder: NorthSpan Facilities Group
Bank: Barclays
IBAN: GB12BARC20201544321098
BIC: BARCGB22

If payment has already been arranged, ignore this nudge and maybe send over the remittance when you have a sec.

Thanks,
Emma Clarke
Accounts Receivable
NorthSpan Facilities Group</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;NorthSpan Facilities Group&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.clarke@northspanfacilities.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Aurelia Property Holdings&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@aureliaproperty.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;NorthSpan Facilities Group&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Barclays&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB12BARC20201544321098&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BARCGB22&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NSF<span style="color:#b5cea8;">-2606</span><span style="color:#b5cea8;">-184</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PO<span style="color:#b5cea8;">-78431</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;HVAC maintenance - June service visit&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">840</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement air filters&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">32.5</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">260</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Emergency call-out labor&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">285</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">285</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1385</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">277</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1662</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1662</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">48.5</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NSF<span style="color:#b5cea8;">-2606</span><span style="color:#b5cea8;">-201</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Electrical inspection of common areas&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">690</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">690</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">690</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">138</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">828</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">828</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 2</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sofia.marin@mapleridgeimports.com
From: liam.oconnor@harborlinefreight.com
Subject: Re: HLF-44791 outstanding balance

Hi Sofia,

A quick note on the remaining balance for Maple Ridge Imports.

Invoice HLF-44791, linked to PO MRI-PO-2208, was issued on 11.05.2026 and was due 09.06.2026, so it is now past due. Current status is partially paid, with USD 1245 still outstanding against the gross total of USD 3045.

Breakdown: Freight forwarding - Shenzhen to Los Angeles, qty 1 at USD 2350, line total USD 2350; Customs clearance handling, qty 1 at USD 410, line total USD 410; Warehouse handling, qty 3 at USD 95 each, line total USD 285.

Totals on the invoice are net USD 3045, VAT not applicable, VAT rate 0%, VAT amount USD 0, gross USD 3045.

Please settle the outstanding USD 1245 through our payment portal: https://pay.harborlinefreight.com/invoices

If you&#39;ve already pushed it through, no worries, just disregard this slightly annoying reminder.

Best,
Liam O&#39;Connor
Accounts Team
HarborLine Freight Solutions</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;HarborLine Freight Solutions&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.oconnor@harborlinefreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Maple Ridge Imports&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Marin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.marin@mapleridgeimports.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.harborlinefreight.com/invoices&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HLF<span style="color:#b5cea8;">-44791</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;MRI-PO<span style="color:#b5cea8;">-2208</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Freight forwarding - Shenzhen to Los Angeles&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2350</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2350</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Customs clearance handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">410</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">410</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">95</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">285</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">3045</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3045</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1245</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 3</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@valewoodpackaging.com
From: nina.petrov@ironcrestprecision.com
Subject: Payment request for IPW-10377

Hello team,

Sending over a payment follow-up and status recap for Valewood Packaging Ltd. One invoice remains open and one is already settled, but I’m listing both so your side has the full picture in one place.

Invoice IPW-10377
Issued: 28.05.2026
Due: 16.07.2026
PO: VP-PO-6114
Status: unpaid
Outstanding: EUR 2698.92

Item detail:
- Machine calibration service — quantity 2 — unit price EUR 780 — line total EUR 1560
- Spare spindle bearings — quantity 6 — unit price EUR 118 — line total EUR 708

Tax and totals:
Net EUR 2268
Standard VAT 19%
VAT EUR 430.92
Gross EUR 2698.92

Invoice IPW-10402
Issued: 23.04.2026
Due: 29.05.2026
PO: VP-PO-6190
Status: paid
Outstanding: EUR 0

Item detail:
- Quality audit of forming line — quantity 1 — unit price EUR 1250 — line total EUR 1250

Tax and totals:
Net EUR 1250
Standard VAT 19%
VAT EUR 237.5
Gross EUR 1487.5

For payment of the open balance on IPW-10377, you can use either route below.
Bank transfer:
Account holder: Ironcrest Precision Works
Bank: Deutsche Bank
IBAN: DE44500105175407324931
BIC: DEUTDEFF

Or pay online at:
https://billing.ironcrestprecision.com/pay

The outstanding total is EUR 2698.92, two thousand six hundred ninety-eight euro and ninety-two cents. If remittance is already in process, just send it across when convenient.

Regards,
Nina Petrov
Billing Desk
Ironcrest Precision Works</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Ironcrest Precision Works&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;nina.petrov@ironcrestprecision.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Valewood Packaging Ltd&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@valewoodpackaging.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Ironcrest Precision Works&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Deutsche Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;DE44500105175407324931&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;DEUTDEFF&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.ironcrestprecision.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;IPW<span style="color:#b5cea8;">-10377</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;VP-PO<span style="color:#b5cea8;">-6114</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machine calibration service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">780</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1560</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Spare spindle bearings&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">118</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">708</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2268</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">430.92</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2698.92</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2698.92</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;IPW<span style="color:#b5cea8;">-10402</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;VP-PO<span style="color:#b5cea8;">-6190</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Quality audit of forming line&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1250</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1250</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1250</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">237.5</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1487.5</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 4</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: daniel.reed@westhavenfamilyclinic.com
From: aisha.khan@cedarbrookmedical.com
Subject: FW: CMS-88214 and current account balance

Hi Daniel,

bit of a messy follow-up from my side, sorry — sending the current picture for Westhaven Family Clinic because one invoice is already overdue and another is still open.

CMS-88214 / PO WF-3098
issued 28.04.2026, due 15.06.2026
status: unpaid
outstanding: EUR 1768
this one is overdue
items:
Sterile examination gloves - bulk cartons, qty 12, EUR 48 each, total EUR 576
Disposable syringe packs, qty 10, EUR 64 each, total EUR 640
Diagnostic swab kits, qty 6, EUR 92 each, total EUR 552
net EUR 1768 / VAT 0% zero-rated VAT / VAT amount EUR 0 / gross EUR 1768
late fee applies already: EUR 36, payable on 18.07.2026

CMS-88302
issued 10.06.2026, due 24.07.2026
status: unpaid
outstanding: EUR 540
item:
Autoclave servicing, qty 1, EUR 540, total EUR 540
net EUR 540 / VAT 0% zero-rated VAT / VAT amount EUR 0 / gross EUR 540

Please pay by bank transfer only:
Account holder: Cedarbrook Medical Supply
Bank: HSBC UK
IBAN: GB98HBUK40201577894561
BIC: HBUKGB4B

At present the open invoice amounts are EUR 1768 and EUR 540, and the applied fee on CMS-88214 is EUR 36. If you’ve already arranged it, just shoot over the remittance advice when you can. Thanks a lot.

Best,
Aisha Khan
Receivables
Cedarbrook Medical Supply</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Cedarbrook Medical Supply&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@cedarbrookmedical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Westhaven Family Clinic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Reed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniel.reed@westhavenfamilyclinic.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Cedarbrook Medical Supply&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;HSBC UK&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB98HBUK40201577894561&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;HBUKGB4B&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CMS<span style="color:#b5cea8;">-88214</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;WF<span style="color:#b5cea8;">-3098</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Sterile examination gloves - bulk cartons&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">48</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">576</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Disposable syringe packs&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">64</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">640</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Diagnostic swab kits&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">92</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">552</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1768</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1768</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1768</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">36</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CMS<span style="color:#b5cea8;">-88302</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Autoclave servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">540</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">540</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">540</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">540</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 5</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@solsticerenewables.com
From: oliver.bennett@bramwellaudit.com
Subject: Payment request re BAA-2607-55

Hello Accounts team,

I’m writing regarding the remaining balance on our current review work for Solstice Renewables PLC. There is one live invoice on file, invoice BAA-2607-55, under PO SR-PO-9042, issued 18.06.2026 and due 26.07.2026.

The present status is partially paid, with GBP 1240 still outstanding.

Invoice summary:
BAA-2607-55
- Quarterly compliance review | quantity 1 | GBP 1850 | line total GBP 1850
- Internal control testing | quantity 1 | GBP 920 | line total GBP 920

Totals are as follows: net GBP 2770, standard VAT at 20%, VAT GBP 554, gross GBP 3324.

Please arrange settlement through our payment portal only:
https://portal.bramwellaudit.com/payments

For clarity, the full invoice value is GBP 3324 and the unpaid balance is GBP 1240. If easier for your team, you can reference both the invoice number BAA-2607-55 and PO SR-PO-9042 in the portal notes. Small ask, but it helps us match things up faster.

If payment has already been submitted, please ignore this email and accept my glorified nudge. A remittance copy is always appreciated.

Kind regards,
Oliver Bennett
Client Billing
Bramwell Audit &amp; Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Bramwell Audit &amp; Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;oliver.bennett@bramwellaudit.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Solstice Renewables PLC&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@solsticerenewables.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.bramwellaudit.com/payments&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BAA<span style="color:#b5cea8;">-2607</span><span style="color:#b5cea8;">-55</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SR-PO<span style="color:#b5cea8;">-9042</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Quarterly compliance review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1850</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1850</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Internal control testing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">920</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">920</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2770</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">554</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3324</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1240</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 6</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kenji.watanabe@regencyharborsuites.com
From: hannah.moore@starlinebanquet.com
Subject: SBE-60431 payment request

Hi Kenji,

Just sending over a payment reminder for Regency Harbor Suites, as invoice SBE-60431 is still showing as unpaid on our side.

Quick recap below:

Invoice SBE-60431 | PO RHS-PO-2119 | issued 03.06.2026 | due 12.07.2026 | status unpaid
Items:
- Reception catering — qty 1 @ GBP 2250, line total GBP 2250
- Event staffing — qty 6 @ GBP 102, line total GBP 612
Net amount: GBP 2862
VAT treatment: standard
VAT: 20% = GBP 572.4
Gross total: GBP 3434.4
Outstanding now: GBP 3434.4

So the full amount due is GBP 3434.4 (three thousand four hundred thirty-four point four). Please settle this through our payment portal here:
https://billing.starlinebanquet.com/pay

There aren’t any bank transfer instructions for this one, the portal is the payment route we have on file. If your team has already queued it up, ignore my note and we’ll catch it when the remittance hits. If not, I’d appreciate if you could have a quick look and confirm timing.

Also, for matching on your end, this came from hannah.moore@starlinebanquet.com.

Best,
Hannah Moore
Accounts Receivable
Starline Banquet &amp; Events</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Starline Banquet &amp; Events&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.moore@starlinebanquet.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Regency Harbor Suites&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Watanabe&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.watanabe@regencyharborsuites.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.starlinebanquet.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SBE<span style="color:#b5cea8;">-60431</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;RHS-PO<span style="color:#b5cea8;">-2119</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Reception catering&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2250</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2250</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Event staffing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">102</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">612</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2862</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">572.4</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3434.4</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3434.4</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 7</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@villagepantrygroup.com
From: adrian.lee@northorchardsupply.com
Subject: Re: NOS-33018 remittance status

Hi Accounts Payable,

A small check-in from our side regarding Village Pantry Group and invoice NOS-33018. I know this one is already marked paid, but I wanted to send a clean reference note because we were tidying files and I didn’t want anything sitting half-documented.

Invoice NOS-33018 was dated 28.04.2026 and due 27.05.2026. PO reference is VPG-PO-703. Currency is USD.

The billed items were: 12 x Bulk order of paper napkins at USD 28 each, line total USD 336; and 10 x Packaging materials - sandwich wraps at USD 33 each, line total USD 330.

Summary:
Invoice NOS-33018
Status: paid
Net: USD 666
VAT not applicable
VAT rate: 0%
VAT amount: USD 0
Gross: USD 666
Outstanding balance: USD 0

As payment method on our records, this account is set up for bank transfer. The remittance details we hold are:
Account holder: North Orchard Supply House
Bank: Bank of New Zealand
IBAN: NZ62BNZC010012345678900
BIC: BKNZNZ22

If there’s any mismatch in your archive copy, feel free to reply and I’ll resend the original PDF. Otherwise no action needed, this is mostly for clean reconciliation.

Thanks,
Adrian Lee
North Orchard Supply House</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;North Orchard Supply House&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;adrian.lee@northorchardsupply.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Village Pantry Group&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@villagepantrygroup.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;North Orchard Supply House&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Bank of New Zealand&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;NZ62BNZC010012345678900&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BKNZNZ22&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NOS<span style="color:#b5cea8;">-33018</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;VPG-PO<span style="color:#b5cea8;">-703</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of paper napkins&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">28</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">336</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - sandwich wraps&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">33</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">330</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">666</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">666</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 8</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: samuel.wright@harborglenvineyards.com
From: alessia.ricci@vividtrailcreative.com
Subject: FW: VTC-77014 and related invoice follow-up

Hi Samuel,

I’m circling back on two open items for Harbor Glen Vineyards. Bit of a messy month here, sorry for the extra nudge, but I wanted to put everything in one place because one invoice is partially paid and overdue, and the other is still open with a later due date.

First one:
VTC-77014
PO HGV-PO-499
Invoice date 16.05.2026
Due date 15.06.2026
Status: partially paid
This one is overdue now.

Work on VTC-77014:
- Campaign management for tasting season, qty 1, unit price EUR 1760, line total EUR 1760
- Bottle neck-tag print production, qty 4, unit price EUR 135, line total EUR 540
Net EUR 2300
VAT treatment: standard
VAT 22% = EUR 506
Gross EUR 2806
Outstanding amount EUR 806

Second invoice:
VTC-77045
PO HGV-PO-503
Issued 20.06.2026
Due 26.07.2026
Status unpaid

For VTC-77045 the item was:
- Point-of-sale poster adaptation, qty 2, unit price EUR 180, line total EUR 360
Net EUR 360
VAT treatment: standard
VAT 22% = EUR 79.2
Gross EUR 439.2
Outstanding amount EUR 439.2

So, total still outstanding across both is EUR 1245.2, with EUR 806 tied to the overdue VTC-77014 and EUR 439.2 on VTC-77045. Payment can be made either way — bank transfer or portal, whichever is easier for your finance team.

Bank details:
Account holder: Vivid Trail Creative Partners
Bank: Intesa Sanpaolo
IBAN: IT23P0306909606100000123456
BIC: BCITITMM

Portal:
https://pay.vividtrailcreative.com

If useful, just send me a remittance note once booked. Thanks again, and sorry this note is a little patchy in format.

Regards,
Alessia Ricci
Client Billing
Vivid Trail Creative Partners</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Vivid Trail Creative Partners&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;alessia.ricci@vividtrailcreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Glen Vineyards&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Wright&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.wright@harborglenvineyards.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Vivid Trail Creative Partners&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Intesa Sanpaolo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IT23P0306909606100000123456&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BCITITMM&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.vividtrailcreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;VTC<span style="color:#b5cea8;">-77014</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HGV-PO<span style="color:#b5cea8;">-499</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Campaign management for tasting season&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1760</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1760</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bottle neck-tag print production&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">135</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">540</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2300</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">506</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2806</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">806</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;VTC<span style="color:#b5cea8;">-77045</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HGV-PO<span style="color:#b5cea8;">-503</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Point-of-sale poster adaptation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">180</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">360</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">360</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">79.2</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">439.2</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">439.2</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 9</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.turner@elmwoodcommercialestates.com
From: michael.owusu@crownpointfacilities.com
Subject: CFE-12866 payment request

Hi Sophie,

Please can you arrange payment for Elmwood Commercial Estates against invoice CFE-12866.

Invoice header:
- Invoice number: CFE-12866
- Invoice date: 12.06.2026
- Due date: 09.07.2026
- Currency: USD
- Status: unpaid

Item breakdown:
1) Boiler maintenance service — quantity 1 — unit price USD 980 — line total USD 980
2) Replacement pressure valves — quantity 3 — unit price USD 74 — line total USD 222

Totals:
Net amount: USD 1202
VAT not applicable
VAT rate: 0%
VAT amount: USD 0
Gross amount: USD 1202
Amount outstanding: USD 1202

There is no PO listed on this invoice, so please process it using the invoice number above as the main reference. Payment method is bank transfer only.

Transfer details:
Account holder: CrownPoint Facilities Engineering
Bank name: Ecobank
IBAN: GH41ECOB1234567890123456
BIC: ECOCGHAC

If your side needs a copy resent, say so and I’ll send it over again. The amount due is USD 1202, one thousand two hundred two, and we’d appreciate settlement as soon as your payment run allows.

Regards,
Michael Owusu
Billing Desk
CrownPoint Facilities Engineering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;CrownPoint Facilities Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;michael.owusu@crownpointfacilities.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Elmwood Commercial Estates&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophie Turner&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.turner@elmwoodcommercialestates.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;CrownPoint Facilities Engineering&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Ecobank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GH41ECOB1234567890123456&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ECOCGHAC&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CFE<span style="color:#b5cea8;">-12866</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Boiler maintenance service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">980</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">980</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement pressure valves&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">74</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">222</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1202</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1202</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1202</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 10</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@auricofficefurnishings.com
From: mila.jovanovic@swiftharbortransport.com
Subject: Re: SHT-44508 now past due

Hello AP team,

I’m following up because invoice SHT-44508 for Auric Office Furnishings is now past due, and our ledger still shows the balance open.

Here’s the detail in one place:

Invoice SHT-44508 | PO AOF-PO-1022 | invoice date 30.04.2026 | due date 29.05.2026 | status unpaid | currency EUR
- Regional freight service — qty 2 @ EUR 690, line total EUR 1380
- Warehouse handling — qty 3 @ EUR 94, line total EUR 282
Net amount: EUR 1662
VAT treatment: zero-rated VAT
VAT 0%
VAT amount: EUR 0
Gross amount: EUR 1662
Outstanding balance: EUR 1662

Because the invoice is already overdue from 29.05.2026, a late fee applies as well. The fee amount is EUR 34.5, and that late fee is due by 23.07.2026.

Payment on this account is via portal only, so please use:
https://portal.swiftharbortransport.com/pay

At this point the overdue invoice is EUR 1662 and the separate fee currently due is EUR 34.5. If your team has submitted payment already, send me the confirmation and I’ll update it manually because our portal posting can lag a bit sometimes.

Thanks,
Mila Jovanovic
Receivables
SwiftHarbor Transport Co</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;SwiftHarbor Transport Co&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;mila.jovanovic@swiftharbortransport.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Auric Office Furnishings&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@auricofficefurnishings.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.swiftharbortransport.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SHT<span style="color:#b5cea8;">-44508</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;AOF-PO<span style="color:#b5cea8;">-1022</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Regional freight service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">690</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1380</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">94</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">282</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1662</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1662</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1662</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">34.5</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 11</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: maya.patel@titanagromachinery.com
From: eoin.gallagher@blackridgetool.com
Subject: BTD-90731 payment request

Hi Maya,

Just sending over a quick payment note for Titan Agro Machinery re invoice BTD-90731 against PO TAM-PO-610. I think this may already be in your queue, but I wanted to put the full details in one place so it’s easy to reconcile.

Invoice BTD-90731 was issued on 23.06.2026 and is due on 19.07.2026. Status at our side is unpaid, and the amount currently outstanding is EUR 2446.47.

Breakdown below:

BTD-90731 | PO TAM-PO-610 | issued 23.06.2026 | due 19.07.2026
Precision die maintenance        qty 1   unit EUR 1340   line total EUR 1340
Hardened guide pins              qty 8   unit EUR 58     line total EUR 464
Tolerance inspection report      qty 1   unit EUR 185    line total EUR 185
Net amount: EUR 1989
VAT treatment: standard VAT
VAT rate: 23%
VAT amount: EUR 457.47
Gross amount: EUR 2446.47
Payment status: unpaid
Outstanding now: EUR 2446.47

Please arrange payment by bank transfer.
Account holder: Blackridge Tool &amp; Die
Bank: AIB
IBAN: IE47AIBK93115287654321
BIC: AIBKIE2D

If you need me to resend the PDF or if AP has already scheduled it, no problem, just let me know. Thanks a mil.

Best,
Eoin Gallagher
Accounts
Blackridge Tool &amp; Die</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Blackridge Tool &amp; Die&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;eoin.gallagher@blackridgetool.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Titan Agro Machinery&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Maya Patel&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;maya.patel@titanagromachinery.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Blackridge Tool &amp; Die&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;AIB&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IE47AIBK93115287654321&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;AIBKIE2D&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BTD<span style="color:#b5cea8;">-90731</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;TAM-PO<span style="color:#b5cea8;">-610</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Precision die maintenance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1340</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1340</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Hardened guide pins&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">58</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">464</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Tolerance inspection report&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">185</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">185</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1989</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">457.47</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2446.47</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2446.47</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 12</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: logan.foster@cedargrovehealthnetwork.com
From: amina.belkacem@sterlingpathdx.com
Subject: Re: SPD-55281 outstanding balance

Hi Logan,

I’m following up on Cedar Grove Health Network and invoice SPD-55281, linked to PO CGH-PO-188. It was issued on 25.05.2026 and was due on 22.06.2026, so it is now overdue. Our records show the payment status as partially paid, with USD 242 still outstanding on the invoice itself.

For reference, the services billed were 6 x Lab testing - metabolic panel at USD 122 each, line total USD 732, and 2 x Specimen pickup service at USD 55 each, line total USD 110. Net amount was USD 842. VAT is not applicable on this invoice; VAT rate 0% and VAT amount USD 0. Gross amount is USD 842.

A late fee already applies as well: USD 24.4, payable on 24.07.2026.

You can settle this either way, whichever is easier:
- payment portal: https://billing.sterlingpathdx.com/pay
- bank transfer to account holder Sterling Path Diagnostics, bank Attijariwafa Bank, IBAN MA6401151900000123456789012, BIC BCMAMAMC

So in short, a bit messy maybe: invoice status partially paid, outstanding USD 242, and the late fee due by 24.07.2026 is USD 24.4. Please send through remittance once done.

Regards,
Amina
Billing desk
Sterling Path Diagnostics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Sterling Path Diagnostics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.belkacem@sterlingpathdx.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Cedar Grove Health Network&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Logan Foster&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;logan.foster@cedargrovehealthnetwork.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Sterling Path Diagnostics&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Attijariwafa Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;MA6401151900000123456789012&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BCMAMAMC&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.sterlingpathdx.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SPD<span style="color:#b5cea8;">-55281</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CGH-PO<span style="color:#b5cea8;">-188</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Lab testing - metabolic panel&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">122</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">732</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Specimen pickup service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">55</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">110</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">842</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">842</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">242</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">24.4</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 13</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@harborlinetrustees.com
From: george.mills@pinnacleriskadvisory.com
Subject: PRA-21005 now past due

Hello AP team,

Can you please check on the below for Harborline Trustees Ltd. We still show invoice PRA-21005, PO HTL-PO-902, as unpaid.

Invoice header:
PRA-21005
Issued: 14.04.2026
Due: 18.05.2026
Status: unpaid
Outstanding: GBP 3720
This one is overdue, with the original due date being 18.05.2026.

Items on the invoice were:
- Enterprise risk assessment — quantity 1 — unit price GBP 2420 — line total GBP 2420
- Governance workshop preparation — quantity 1 — unit price GBP 680 — line total GBP 680

Totals:
Net GBP 3100
VAT treatment: standard VAT
VAT rate: 20%
VAT amount: GBP 620
Gross GBP 3720

Payment is by bank transfer only.
Account holder: Pinnacle Risk &amp; Advisory
Bank: Santander UK
IBAN: GB09ABBY09012644556677
BIC: ABBYGB2L

Please confirm when this has been released, or if there is any issue on matching the PO. Sorry to chase, but it’s been sitting a while now.

Kind regards,
George Mills
Credit control
Pinnacle Risk &amp; Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Pinnacle Risk &amp; Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;george.mills@pinnacleriskadvisory.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harborline Trustees Ltd&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@harborlinetrustees.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Pinnacle Risk &amp; Advisory&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Santander UK&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB09ABBY09012644556677&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ABBYGB2L&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PRA<span style="color:#b5cea8;">-21005</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HTL-PO<span style="color:#b5cea8;">-902</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Enterprise risk assessment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2420</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Governance workshop preparation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">680</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">680</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">3100</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">620</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3720</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3720</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 14</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jacob.morris@northshorebusinesshotels.com
From: ines.martins@lakesideconference.com
Subject: LCC-68394 payment link

Hi Jacob,

A small nudge on the Lakeside side for Northshore Business Hotels — invoice LCC-68394 under PO NBH-PO-412 is still sitting open here. It was issued on 10.06.2026 and falls due on 08.07.2026.

Details, sorry, a bit scrappy below:
LCC-68394 / EUR
Venue rental for training seminar, qty 1, unit price EUR 2100, line total EUR 2100.
Coffee service, qty 2, unit price EUR 190, line total EUR 380.
Net amount EUR 2480.
VAT treatment is standard VAT, rate 23%, VAT amount EUR 570.4.
Gross amount EUR 3050.4.
Current status is unpaid and the amount outstanding is EUR 3050.4.

Payment method for this one is through our portal only:
https://pay.lakesideconference.com

If it helps, the gross total is EUR 3050.4, three thousand fifty euro and forty cents. Once paid, if you can fire over the remittance, that’d be great.

Warm regards,
Ines Martins
Accounts receivable
Lakeside Conference &amp; Catering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Lakeside Conference &amp; Catering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.martins@lakesideconference.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Northshore Business Hotels&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jacob Morris&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jacob.morris@northshorebusinesshotels.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.lakesideconference.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;LCC<span style="color:#b5cea8;">-68394</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NBH-PO<span style="color:#b5cea8;">-412</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Venue rental for training seminar&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2100</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2100</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Coffee service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">190</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">380</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2480</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">570.4</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3050.4</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3050.4</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 15</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: oliver.stone@pecantrailsupermarket.com
From: daniela.ilic@riverportwholesale.com
Subject: FW: RWT-44861 balance and fee due

Hi Oliver,

Following up again on Pecan Trail Supermarket because invoice RWT-44861 is still not fully cleared on our ledger. It relates to PO PTS-PO-622, was issued on 22.05.2026, and the due date was 20.06.2026, so it is now overdue.

Here’s the full invoice detail so your team doesn’t have to dig around for it:

RWT-44861 | PO PTS-PO-622 | issued 22.05.2026 | due 20.06.2026
- Bulk order of shelf-edge labels: quantity 10, unit price EUR 29, line total EUR 290
- Cleaning consumables: quantity 8, unit price EUR 46, line total EUR 368
Net amount: EUR 658
VAT treatment: standard VAT
VAT rate: 27%
VAT amount: EUR 177.66
Gross amount: EUR 835.66
Payment status: partially paid
Amount outstanding: EUR 235.66

There is also a late fee already applied in the amount of EUR 18.25, payable on 15.07.2026.

Payment should be made by bank transfer to:
Account holder: RiverPort Wholesale Traders
Bank: OTP Bank
IBAN: HU42117730161111101800000000
BIC: OTPVHUHB

So, total still needing action from your side is the outstanding EUR 235.66, plus the late fee EUR 18.25 due on 15.07.2026. The outstanding part alone is two hundred thirty-five euro and sixty-six cents. If payment has crossed already, ignore my chasing and just send the remittance advice.

Thanks,
Daniela
Receivables
RiverPort Wholesale Traders</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;RiverPort Wholesale Traders&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniela.ilic@riverportwholesale.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Pecan Trail Supermarket&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Oliver Stone&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;oliver.stone@pecantrailsupermarket.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;RiverPort Wholesale Traders&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;OTP Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;HU42117730161111101800000000&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;OTPVHUHB&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;RWT<span style="color:#b5cea8;">-44861</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PTS-PO<span style="color:#b5cea8;">-622</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of shelf-edge labels&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">29</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">290</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Cleaning consumables&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">46</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">368</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">658</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">27</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">177.66</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">835.66</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">235.66</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">18.25</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 16</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@silveroakpublishers.com
From: yasmin.khalil@emberlanedesign.com
Subject: Re: ELD-50118 and one more open invoice

Hello AP team,

Just nudging this across because we still have two open items sitting on our side for Silver Oak Publishers, and one of them is already overdue.

Invoice ELD-50118, against PO SOP-PO-1017, was issued on 04.05.2026 and was due on 02.06.2026. Status is unpaid, amount outstanding USD 2160. Line details were: Book cover redesign — quantity 1 at USD 1540, line total USD 1540; Print production coordination — quantity 1 at USD 620, line total USD 620. Net USD 2160. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 2160. This one is overdue since the due date was 02.06.2026.

Invoice ELD-50163, against PO SOP-PO-1032, was issued on 16.06.2026 and is due on 11.07.2026. Status unpaid, amount outstanding USD 520. Line item: Catalog layout adaptation — quantity 2 at USD 260 each, line total USD 520. Net USD 520. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 520.

Total currently outstanding across both invoices is USD 2680.

You can pay either by bank transfer or through our online payment page. Bank transfer details:
Account holder: Ember Lane Design House
Bank: Banque Misr
IBAN: EG380019000500000000263180002
BIC: BMISEGCX

Portal payment link: https://portal.emberlanedesign.com/pay

If payment has already been arranged, pls ignore this note and send the remittance when you have a sec.

Best,
Yasmin Khalil
Accounts
Ember Lane Design House</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Ember Lane Design House&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;yasmin.khalil@emberlanedesign.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Silver Oak Publishers&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@silveroakpublishers.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Ember Lane Design House&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Banque Misr&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;EG380019000500000000263180002&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BMISEGCX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.emberlanedesign.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;ELD<span style="color:#b5cea8;">-50118</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SOP-PO<span style="color:#b5cea8;">-1017</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Book cover redesign&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1540</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production coordination&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">620</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">620</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2160</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2160</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2160</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;ELD<span style="color:#b5cea8;">-50163</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SOP-PO<span style="color:#b5cea8;">-1032</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Catalog layout adaptation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">260</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">520</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">520</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">520</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">520</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 17</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ahmed.elsayed@harborsquareoffices.com
From: nora.murphy@beaconridgefacilities.com
Subject: BRF-74102 payment record

Hi Ahmed,

Quick note so your file matches ours for Harbor Square Offices.

Invoice BRF-74102, PO HSO-PO-607, invoice date 27.04.2026, due date 24.05.2026. Status: paid. Amount outstanding: USD 0.

The invoice covered Electrical inspection — quantity 1, unit price USD 640, line total USD 640; and Replacement circuit breakers — quantity 6, unit price USD 38, line total USD 228.

Net amount was USD 868. VAT not applicable, VAT 0%, VAT amount USD 0. Gross amount USD 868.

Payment method on our side is bank transfer only. Banking details we have on file are:
Account holder Beacon Ridge Facilities
Bank of Alexandria
IBAN EG800033000100000012345678901
BIC ALEXEGCX

Nothing due from you here, just sending the full reference in case finance needs it. bit boring, but useful later.

Regards,
Nora Murphy
Billing desk
Beacon Ridge Facilities</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Beacon Ridge Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;nora.murphy@beaconridgefacilities.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Square Offices&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ahmed El Sayed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ahmed.elsayed@harborsquareoffices.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Beacon Ridge Facilities&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Bank of Alexandria&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;EG800033000100000012345678901&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ALEXEGCX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BRF<span style="color:#b5cea8;">-74102</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HSO-PO<span style="color:#b5cea8;">-607</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Electrical inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">640</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">640</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement circuit breakers&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">38</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">228</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">868</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">868</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 18</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@tidalcraftimports.com
From: pablo.fernandez@summitlanefreight.com
Subject: FW: SLF-88031 outstanding balance

Hello team,

I’m following up on two freight billing items for Tidal Craft Imports. One has a remaining balance and is past due; the second is still open but within its due window.

--- Invoice SLF-88031 ---
PO: TCI-PO-740
Issued: 18.05.2026
Due: 16.06.2026
Status: partially paid
Outstanding: EUR 654

Items:
- Freight forwarding - ceramics shipment | qty 1 | unit price EUR 1880 | line total EUR 1880
- Customs clearance | qty 1 | unit price EUR 390 | line total EUR 390
- Warehouse handling | qty 2 | unit price EUR 92 | line total EUR 184

Net EUR 2454
VAT treatment: zero-rated VAT
VAT 0%
VAT amount EUR 0
Gross EUR 2454

As noted, SLF-88031 is overdue; due date was 16.06.2026 and the unpaid remainder is EUR 654.

--- Invoice SLF-88076 ---
PO: TCI-PO-752
Issued: 29.06.2026
Due: 21.07.2026
Status: unpaid
Outstanding: EUR 95

Items:
- Documentation amendment fee | qty 1 | unit price EUR 95 | line total EUR 95

Net EUR 95
VAT treatment: zero-rated VAT
VAT 0%
VAT amount EUR 0
Gross EUR 95

Current total outstanding across both invoices is EUR 749.

Payment method for these is through our payment portal only, here:
https://pay.summitlanefreight.com

Please settle the balance there and, if possible, send back confirmation once done. gracias.

Best,
Pablo
Accounts receivable
Summit Lane Freight</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Summit Lane Freight&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;pablo.fernandez@summitlanefreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Tidal Craft Imports&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@tidalcraftimports.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.summitlanefreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SLF<span style="color:#b5cea8;">-88031</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;TCI-PO<span style="color:#b5cea8;">-740</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Freight forwarding - ceramics shipment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1880</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1880</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Customs clearance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">390</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">390</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">92</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">184</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2454</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2454</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">654</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SLF<span style="color:#b5cea8;">-88076</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;TCI-PO<span style="color:#b5cea8;">-752</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Documentation amendment fee&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">95</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">95</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">95</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">95</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">95</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 19</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: henry.clark@beaconquarryequipment.com
From: marta.zielinska@redforgeparts.com
Subject: RIP-62350 payment details

Hi Henry,

Sending the invoice refs below for Beacon Quarry Equipment — I think AP asked for the full breakdown, so here it is all in one place.

RIP-62350 / PO BQE-PO-519
invoice date 05.06.2026, due 06.07.2026
status unpaid
outstanding EUR 1092.24

Items were:
Hydraulic hose assemblies, qty 6, unit price EUR 84, line total EUR 504
Bearing replacement set, qty 3, unit price EUR 128, line total EUR 384

Totals:
net EUR 888
standard VAT, rate 23%
VAT amount EUR 204.24
gross EUR 1092.24

So the amount due is EUR 1092.24, one thousand ninety-two euro and twenty-four cents.

Payment is by bank transfer only:
Account holder: RedForge Industrial Parts
Bank: mBank
IBAN: PL27114020040000300201355387
BIC: BREXPLPWMBK

If you can line this up before 06.07.2026 that’d be great. Let me know if you need a copy PDF re-sent, no problem.

Thanks,
Marta Z.
AR / parts billing
RedForge Industrial Parts</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;RedForge Industrial Parts&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;marta.zielinska@redforgeparts.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Beacon Quarry Equipment&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Henry Clark&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;henry.clark@beaconquarryequipment.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;RedForge Industrial Parts&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;mBank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;PL27114020040000300201355387&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BREXPLPWMBK&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;RIP<span style="color:#b5cea8;">-62350</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;BQE-PO<span style="color:#b5cea8;">-519</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Hydraulic hose assemblies&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">84</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">504</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bearing replacement set&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">128</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">384</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">888</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">204.24</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1092.24</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1092.24</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 20</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: elliot.james@harborchildrensclinic.com
From: sana.mirza@novacarebiomedical.com
Subject: Re: NBS-31044 and NBS-31081 payment follow-up

Hi Elliot,

I’m reaching out because we still show two open invoices for Harbor Children&#39;s Clinic, and one of them has been sitting quite a while now.

First one:
Invoice NBS-31044
PO HCC-PO-311
Issued 15.04.2026
Due 17.05.2026
Status unpaid
Outstanding USD 1050

Breakdown:
- Infusion pump servicing, quantity 2, unit price USD 460, line total USD 920
- Calibration certificate issuance, quantity 2, unit price USD 65, line total USD 130

Net amount USD 1050
VAT not applicable
VAT 0%
VAT amount USD 0
Gross amount USD 1050

This invoice is overdue, with the due date having been 17.05.2026. A late fee applies already: USD 29.9, payable on 22.07.2026.

Second invoice:
NBS-31081
Issued 20.06.2026
Due 25.07.2026
Status unpaid
Outstanding USD 312

Line item:
- Vital signs monitor battery pack, quantity 4, unit price USD 78, line total USD 312

Net USD 312
VAT not applicable
VAT 0%
VAT amount USD 0
Gross USD 312

There is no PO referenced on NBS-31081 from our record, just mentioning that so nobody goes hunting for one that isn’t there.

Combined open balance is USD 1362, and if you include the applied fee on NBS-31044 the total payable becomes USD 1391.9.

You can pay either way:
Bank transfer:
Account holder: NovaCare Biomedical Services
Bank: Habib Bank
IBAN: PK36HABB0000001122334455
BIC: HABBPKKA

or through the portal:
https://billing.novacarebiomedical.com/pay

If payment has already been pushed through, please send the advice copy and I’ll update our side. Thanks a lot, appreciate it even if this email is a bit of a monster.

Kind regards,
Sana Mirza
Billing support
NovaCare Biomedical Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;NovaCare Biomedical Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;sana.mirza@novacarebiomedical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Children&#<span style="color:#b5cea8;">39</span>;s Clinic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Elliot James&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;elliot.james@harborchildrensclinic.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;NovaCare Biomedical Services&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Habib Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;PK36HABB0000001122334455&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;HABBPKKA&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.novacarebiomedical.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NBS<span style="color:#b5cea8;">-31044</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HCC-PO<span style="color:#b5cea8;">-311</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Infusion pump servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">460</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">920</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Calibration certificate issuance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">65</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">130</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1050</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1050</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1050</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">29.9</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NBS<span style="color:#b5cea8;">-31081</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Vital signs monitor battery pack&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">78</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">312</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">312</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">312</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">312</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 21</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ivy.chen@greenwayassetmanagement.com
From: robert.king@sterlingcounsel.com
Subject: SCL-12093 payment request

Hi Ivy,

Just sending this over again for Greenway Asset Management so it doesn&#39;t get buried.

Invoice SCL-12093, linked to PO GAM-PO-2058, was issued on 21.06.2026 and is due on 20.07.2026. Status is unpaid, and the amount currently outstanding is USD 3240.

Details below:

SCL-12093 | issued 21.06.2026 | due 20.07.2026
1 x Legal advisory on fund documentation @ USD 2480 = USD 2480
1 x Compliance review memo @ USD 760 = USD 760
Net: USD 3240
VAT not applicable; VAT rate 0%; VAT amount USD 0
Gross total: USD 3240
Outstanding: USD 3240

Please arrange payment by bank transfer to the following account:
Account holder: Sterling Counsel LLP
Bank: Bank of America
IBAN: US42BOFA00012345678965
BIC: BOFAUS3N

If helpful when remitting, please quote SCL-12093. Thanks.

Best,
Robert King
Sterling Counsel LLP</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Sterling Counsel LLP&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;robert.king@sterlingcounsel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Greenway Asset Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ivy Chen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ivy.chen@greenwayassetmanagement.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Sterling Counsel LLP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Bank of America&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;US42BOFA00012345678965&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BOFAUS3N&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SCL<span style="color:#b5cea8;">-12093</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;GAM-PO<span style="color:#b5cea8;">-2058</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Legal advisory on fund documentation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2480</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2480</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Compliance review memo&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">760</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">760</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">3240</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3240</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3240</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 22</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accountspayable@cedarcoastresorts.com
From: noemi.santos@blueemberhospitality.com
Subject: Re: BEH-50872 for payment

Hello Accounts Payable,

A quick note re Cedar Coast Resorts and invoice BEH-50872. It relates to PO CCR-PO-144, dated 01.06.2026, with due date 05.07.2026. The payment status is unpaid and the outstanding amount is USD 1070.

Breakdown: Outdoor reception staffing, quantity 5, unit price USD 110, line total USD 550. Buffet service equipment rental, quantity 2, unit price USD 260, line total USD 520. Net amount USD 1070. VAT not applicable, VAT 0%, VAT amount USD 0. Gross total USD 1070.

Please pay through our portal: https://pay.blueemberhospitality.com

Thank you,
Noemi Santos
Blue Ember Hospitality Group</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Blue Ember Hospitality Group&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;noemi.santos@blueemberhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Cedar Coast Resorts&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accountspayable@cedarcoastresorts.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.blueemberhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BEH<span style="color:#b5cea8;">-50872</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CCR-PO<span style="color:#b5cea8;">-144</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Outdoor reception staffing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">110</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">550</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Buffet service equipment rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">260</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">520</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1070</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1070</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1070</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 23</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aria.singh@poppyhillmart.com
From: jonah.brown@crestlineretail.com
Subject: FW: CRS-44711 outstanding balance

Hi Aria,

I&#39;m following up on the remaining balance for Poppy Hill Mart on invoice CRS-44711.

Invoice header:
CRS-44711
PO: PHM-PO-931
Issued: 30.04.2026
Due: 02.06.2026
Status: partially paid
Outstanding: USD 145

Items on the invoice were:
- Bulk order of thermal receipt rolls — qty 12 — unit price USD 26 — line total USD 312
- Store cleaning consumables — qty 9 — unit price USD 37 — line total USD 333

Totals:
Net amount USD 645
VAT not applicable
VAT rate 0%
VAT amount USD 0
Gross amount USD 645

The invoice is now overdue, as the due date was 02.06.2026. Also, a late fee applies: USD 14, payable on 29.07.2026.

Please send the remaining USD 145 by bank transfer to:
Account holder: Crestline Retail Supply
Bank: TD Canada Trust
IBAN: CA77TDOM00055667788990
BIC: TDOMCATTTOR

If you&#39;ve already queued it, ignore my nagging note here.

Regards,
Jonah Brown
Crestline Retail Supply</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Crestline Retail Supply&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonah.brown@crestlineretail.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Poppy Hill Mart&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aria Singh&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aria.singh@poppyhillmart.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Crestline Retail Supply&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;TD Canada Trust&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;CA77TDOM00055667788990&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;TDOMCATTTOR&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CRS<span style="color:#b5cea8;">-44711</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PHM-PO<span style="color:#b5cea8;">-931</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of thermal receipt rolls&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">26</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">312</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Store cleaning consumables&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">9</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">37</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">333</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">645</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">645</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">145</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">14</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 24</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: david.powell@marlowfinechocolates.com
From: helena.andersson@juniperinkcreative.com
Subject: JIC-26603 still outstanding

Hi David,

Just circling back because invoice JIC-26603 for Marlow Fine Chocolates is still sitting unpaid on our side.

A bit messy maybe, but all the details are here:
JIC-26603 / PO MFC-PO-708 / invoice date 17.05.2026 / due date 14.06.2026 / status unpaid / amount outstanding EUR 2375.

Items:
Seasonal packaging artwork - qty 1 - unit price EUR 1280 - line total EUR 1280
Print production - gift box sleeves - qty 4 - unit price EUR 155 - line total EUR 620

Totals for this one:
net EUR 1900
standard VAT 25%
VAT amount EUR 475
gross EUR 2375

This invoice is overdue, as it was due on 14.06.2026.

You can settle it either way, whichever is easier:
- bank transfer to account holder Juniper Ink Creative, bank SEB, IBAN SE4550000000058398257466, BIC ESSESESS
- or via the payment page: https://billing.juniperinkcreative.com/pay

The full amount due is EUR 2375.

Takk,
Helena Andersson
Juniper Ink Creative</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Juniper Ink Creative&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.andersson@juniperinkcreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Marlow Fine Chocolates&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;David Powell&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;david.powell@marlowfinechocolates.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Juniper Ink Creative&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;SEB&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;SE4550000000058398257466&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ESSESESS&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.juniperinkcreative.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;JIC<span style="color:#b5cea8;">-26603</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;MFC-PO<span style="color:#b5cea8;">-708</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Seasonal packaging artwork&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1280</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1280</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production - gift box sleeves&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">155</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">620</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1900</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">25</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">475</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2375</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2375</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 25</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: alicia.reed@highgateciviccentre.com
From: tomasz.wisniewski@pillarstonesite.com
Subject: Payment request for PSM-17844 and multiple invoices

Hi Alicia,

I’m writing with a payment follow-up for Highgate Civic Centre. There are two open invoices on the account, one current and one already overdue, so I’ve put everything in one note to keep it tidy-ish.

Invoice PSM-17844 | issued 20.06.2026 | due 22.07.2026 | status unpaid | outstanding EUR 1309.95
PO reference: HCC-PO-990
Line items:
2 x Site cleanup @ EUR 360 = EUR 720
3 x Temporary barrier installation @ EUR 115 = EUR 345
Totals: net EUR 1065, standard VAT 23%, VAT amount EUR 244.95, gross EUR 1309.95.

Invoice PSM-17868 | issued 26.04.2026 | due 23.05.2026 | status unpaid | outstanding EUR 664.2
Line item:
1 x Drainage channel clearing @ EUR 540 = EUR 540
Totals: net EUR 540, standard VAT 23%, VAT amount EUR 124.2, gross EUR 664.2.
This second invoice is overdue, with the original due date of 23.05.2026. A late fee applies on it already: EUR 21.3, payable on 18.07.2026.

Combined open amount across both invoices is EUR 1974.15, before the added fee line, and the overdue invoice also carries the EUR 21.3 fee noted above. Sorry, awkward wording, but I want the figures clear.

Please pay by bank transfer to:
Account holder: PillarStone Site Management
Bank: Bank Pekao
IBAN: PL10124055551111000012345678
BIC: PKOPPLPW

If useful, please send remittance once done.

Best regards,
Tomasz Wiśniewski
PillarStone Site Management</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;PillarStone Site Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.wisniewski@pillarstonesite.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Highgate Civic Centre&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Alicia Reed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;alicia.reed@highgateciviccentre.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;PillarStone Site Management&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Bank Pekao&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;PL10124055551111000012345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;PKOPPLPW&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PSM<span style="color:#b5cea8;">-17844</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HCC-PO<span style="color:#b5cea8;">-990</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Site cleanup&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">360</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">720</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Temporary barrier installation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">115</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">345</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1065</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">244.95</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1309.95</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1309.95</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PSM<span style="color:#b5cea8;">-17868</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Drainage channel clearing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">540</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">540</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">124.2</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">664.2</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">664.2</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">21.3</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 26</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@briarcoimports.com
From: farah.hassan@atlasmeridianlogistics.com
Subject: AML-93126 payment request

Hello AP team,

Just circling back on invoice AML-93126 for Briar &amp; Co Imports. I’ve rechecked it this morning and everything on our side still shows as unpaid, with GBP 2,150 outstanding in full.

Reference summary:
Invoice AML-93126 | PO BCI-PO-1420 | issued 12.06.2026 | due 10.07.2026

Items
- Freight forwarding - artisan goods: qty 1 × GBP 1,940 = GBP 1,940
- Customs documentation: qty 1 × GBP 210 = GBP 210

Totals are:
Net GBP 2,150
VAT treatment: zero-rated VAT, VAT 0%
VAT amount: GBP 0
Gross total: GBP 2,150
Status: unpaid
Amount currently outstanding: GBP 2,150

Please arrange payment through our portal here:
https://portal.atlasmeridianlogistics.com/pay

If it helps your remittance matching, the amount due is two thousand one hundred fifty pounds, digits GBP 2,150, against PO BCI-PO-1420.

Also, for completeness, this note is being sent from farah.hassan@atlasmeridianlogistics.com to finance@briarcoimports.com regarding the above invoice. There aren’t any extra fees on this one; just the original balance as billed. A quick confirmation once scheduled would be appreciated.

Best,
Farah Hassan
Accounts Receivable
Atlas Meridian Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Atlas Meridian Logistics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.hassan@atlasmeridianlogistics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Briar &amp; Co Imports&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@briarcoimports.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.atlasmeridianlogistics.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;AML<span style="color:#b5cea8;">-93126</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;BCI-PO<span style="color:#b5cea8;">-1420</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Freight forwarding - artisan goods&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1940</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1940</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Customs documentation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">210</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">210</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2150</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2150</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2150</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 27</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: brooke.kelly@northpeakdrillingsystems.com
From: lukas.horvat@granbyindustrial.com
Subject: Re: GIF-60315 outstanding balance

Hi Brooke,

Quick note from our side about NorthPeak Drilling Systems. Invoice GIF-60315, linked to PO NDS-PO-4501, was issued on 23.05.2026 and fell due on 19.06.2026, so it is now overdue. Our ledger marks the payment status as partially paid, with EUR 412.5 still outstanding.

The billing was made up as follows: Machined steel sleeves, quantity 10 at EUR 61 each, line total EUR 610; Heat treatment surcharge, quantity 2 at EUR 140 each, line total EUR 280; Quality audit report, quantity 1 at EUR 320, line total EUR 320.

Mini summary:
Net EUR 1210
VAT treatment: standard
VAT 25% = EUR 302.5
Gross EUR 1512.5
Outstanding EUR 412.5

Please settle by bank transfer to Account Holder Granby Industrial Fabricators, bank Privredna banka Zagreb, IBAN HR1723400091112223334, BIC PBZGHR2X. The open amount is four hundred twelve point five euros, i.e. EUR 412.5.

Sent from lukas.horvat@granbyindustrial.com to brooke.kelly@northpeakdrillingsystems.com — if you’ve already queued the remainder, just ignore this scrappy reminder and send the remittance when you can.

Regards,
Lukas Horvat
Receivables
Granby Industrial Fabricators</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Granby Industrial Fabricators&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;lukas.horvat@granbyindustrial.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;NorthPeak Drilling Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brooke Kelly&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brooke.kelly@northpeakdrillingsystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Granby Industrial Fabricators&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Privredna banka Zagreb&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;HR1723400091112223334&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;PBZGHR2X&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;GIF<span style="color:#b5cea8;">-60315</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NDS-PO<span style="color:#b5cea8;">-4501</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machined steel sleeves&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">61</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">610</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Heat treatment surcharge&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">140</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">280</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Quality audit report&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">320</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">320</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1210</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">25</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">302.5</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1512.5</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">412.5</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 28</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: victor.hugo@parkviewurgentcare.com
From: laura.nguyen@silverlinemedtech.com
Subject: SMS-21908 past due / late fee now due

Hi Victor,

I’m following up because Parkview Urgent Care still has invoice SMS-21908 open on our side.

Invoice header:
SMS-21908
PO: PUC-PO-617
Invoice date: 09.05.2026
Due date: 07.06.2026
Status: unpaid
This one is overdue, and the amount outstanding on the invoice itself is USD 1102.

Item breakdown:
* ECG machine servicing — qty 1 — unit price USD 880 — line total USD 880
* Replacement sensor cable set — qty 3 — unit price USD 74 — line total USD 222

Totals:
Net: USD 1102
VAT: not applicable
VAT 0% / VAT amount USD 0
Gross: USD 1102

A late fee already applies as well: USD 26.75, payable on 09.07.2026. So, to be super clear, the invoice remains overdue from 07.06.2026, and the additional late fee amount due is USD 26.75 on 09.07.2026.

You can pay either way:
- online at https://pay.silverlinemedtech.com
- or by bank transfer to Account Holder Silverline MedTech Support, OCBC Bank, IBAN SG15OCBC1234567890123, BIC OCBCSGSG

Total invoice balance is one thousand one hundred two dollars, USD 1102, with the separate late fee shown above. This message is from laura.nguyen@silverlinemedtech.com to victor.hugo@parkviewurgentcare.com. If your team has a remittance ref, please send it over; our cash app people keep asking me, sorry.

Thanks,
Laura
Billing Desk
Silverline MedTech Support</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Silverline MedTech Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;laura.nguyen@silverlinemedtech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Parkview Urgent Care&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Victor Hugo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;victor.hugo@parkviewurgentcare.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Silverline MedTech Support&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;OCBC Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;SG15OCBC1234567890123&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;OCBCSGSG&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.silverlinemedtech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SMS<span style="color:#b5cea8;">-21908</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PUC-PO<span style="color:#b5cea8;">-617</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;ECG machine servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">880</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">880</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement sensor cable set&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">74</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">222</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1102</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1102</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1102</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">26.75</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 29</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@stonebrookleasing.com
From: andrew.baker@bridgewellfinancial.com
Subject: FW: BFA-33270 payment details

Hello accounting team,

Could you please arrange payment for Stonebrook Leasing Corp under invoice BFA-33270? I know this is a bit early to flag, but I wanted to send the full detail in one place because our previous PDF transmittal went out with a slightly mangled subject line.

Invoice BFA-33270 relates to PO SLC-PO-730. It was issued on 14.06.2026 and is due on 17.07.2026. Current payment status is unpaid, and the full amount outstanding remains GBP 3540.

Line detail below, sorry for the clunky format:
Financial due diligence review / qty 1 / unit price GBP 2360 / line total GBP 2360
Supporting analytics pack / qty 1 / unit price GBP 590 / line total GBP 590

Tax and total summary:
Net amount GBP 2950
VAT treatment: standard
VAT rate 20%
VAT amount GBP 590
Gross amount GBP 3540

Payment should be made by bank transfer only:
Account holder: Bridgewell Financial Advisory
Bank: Lloyds Bank
IBAN: GB43LOYD30124599887766
BIC: LOYDGB21012

For avoidance of doubt, this email is from andrew.baker@bridgewellfinancial.com to accounting@stonebrookleasing.com, and the amount requested is three thousand five hundred forty pounds, GBP 3540. If your AP queue needs the invoice date and due date repeated for matching: BFA-33270 issued 14.06.2026, due 17.07.2026.

Many thanks,
Andrew Baker
Client Billing
Bridgewell Financial Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Bridgewell Financial Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrew.baker@bridgewellfinancial.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Stonebrook Leasing Corp&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@stonebrookleasing.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Bridgewell Financial Advisory&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Lloyds Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB43LOYD30124599887766&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;LOYDGB21012&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BFA<span style="color:#b5cea8;">-33270</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SLC-PO<span style="color:#b5cea8;">-730</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Financial due diligence review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2360</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2360</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Supporting analytics pack&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">590</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">590</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2950</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">590</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3540</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3540</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 30</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: marcus.bell@lanternbayconventionhotel.com
From: bianca.moretti@opalcrestevents.com
Subject: Re: OCE-14856 remaining balance and fee

Hi Marcus,

I’m chasing the remainder on invoice OCE-14856 for Lantern Bay Convention Hotel.

Here’s the clean version because my last note was too short maybe.
Invoice OCE-14856
PO LBH-PO-204
Issued 02.06.2026
Due 30.06.2026
Status: partially paid
The invoice is overdue, and the amount still outstanding is EUR 635.

Charges on the invoice were:
- AV equipment rental, quantity 3, unit price EUR 420, line total EUR 1260
- Event staffing, quantity 5, unit price EUR 98, line total EUR 490

Totals:
Net EUR 1750
VAT treatment standard
VAT 22% = EUR 385
Gross EUR 2135

A late fee already applies in the amount of EUR 32, payable on 20.07.2026.

Please settle through the payment portal only:
https://billing.opalcrestevents.com/pay

For your records, this came from bianca.moretti@opalcrestevents.com to marcus.bell@lanternbayconventionhotel.com. The remaining balance is six hundred thirty-five euros, EUR 635, and the separate fee due on 20.07.2026 is EUR 32. If you need us to resend the PDF, I can do that fast.

Thanks,
Bianca Moretti
Billing
Opal Crest Event Works</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Opal Crest Event Works&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;bianca.moretti@opalcrestevents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Lantern Bay Convention Hotel&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Marcus Bell&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;marcus.bell@lanternbayconventionhotel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.opalcrestevents.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;OCE<span style="color:#b5cea8;">-14856</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;LBH-PO<span style="color:#b5cea8;">-204</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;AV equipment rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1260</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Event staffing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">98</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">490</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1750</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">385</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2135</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">635</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">32</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 31</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chloe.nguyen@hearthsideminimart.com
From: ivan.petrescu@greenporttrade.com
Subject: Payment request for invoice GTS-27519

Hi Chloe,

Just a quick note from our side about invoice GTS-27519 for Hearthside Mini Mart. I think this may have just landed in the queue, but I wanted to send the full breakdown so it’s easy to match.

Invoice GTS-27519 was issued on 19.06.2026 and is due on 23.07.2026. Current status is unpaid, with the full amount outstanding: EUR 728.28.

The invoice detail is below:

Invoice GTS-27519
- Bulk order of storage bins — quantity 6 × EUR 52, line total EUR 312
- Packaging materials - carry bags — quantity 12 × EUR 25, line total EUR 300

Totals:
Net amount: EUR 612
VAT treatment: standard VAT
VAT rate: 19%
VAT amount: EUR 116.28
Gross amount: EUR 728.28
Amount currently outstanding: EUR 728.28

For payment, please use bank transfer.
Account holder: GreenPort Trade Supplies
Bank: BCR
IBAN: RO09RNCB0072049712340001
BIC: RNCBROBU

If useful when remitting, please reference GTS-27519 in the transfer note. The total due is EUR 728.28, seven hundred twenty-eight euro and twenty-eight cents.

Also for completeness, there is no purchase order reference on this one.

If payment has already been arranged, please ignore this nudge and maybe send the remittance when you have a sec.

Best,
Ivan Petrescu
Accounts Receivable
GreenPort Trade Supplies</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;GreenPort Trade Supplies&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;ivan.petrescu@greenporttrade.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Hearthside Mini Mart&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Nguyen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.nguyen@hearthsideminimart.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;GreenPort Trade Supplies&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;BCR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;RO09RNCB0072049712340001&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;RNCBROBU&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;GTS<span style="color:#b5cea8;">-27519</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of storage bins&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">52</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">312</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - carry bags&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">25</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">300</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">612</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">116.28</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">728.28</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">728.28</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 32</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@riverbendhomegoods.com
From: chiara.bianchi@northcanvasstudio.com
Subject: Re: NCS-39861 payment follow-up

Hello Accounts Payable,

I’m following up on invoice NCS-39861 for Riverbend Home Goods, linked to PO RHG-PO-901. The invoice date was 06.05.2026 and the due date was 04.06.2026, so it is now overdue. Our records show the status as unpaid and the full outstanding balance remains EUR 3135.40.

A quick recap in case it helps your matching process: catalog print production was billed as quantity 2 at EUR 540 each, line total EUR 1080. Campaign management - summer sale was billed as quantity 1 at EUR 1490, line total EUR 1490.

Summary:
Net: EUR 2570
VAT treatment: standard VAT
VAT: 22% = EUR 565.40
Gross: EUR 3135.40
Outstanding: EUR 3135.40

You can settle this either way:
- by bank transfer to Account holder North Canvas Studio, BPER Banca, IBAN IT21Q0538701601000001234567, BIC BPMOIT22XXX
- or through our payment page: https://pay.northcanvasstudio.com

The total due is EUR 3135.40, three thousand one hundred thirty-five euro and forty cents. If this has already been processed, please send over the remittance advice when convenient.

Kind regards,
Chiara Bianchi
Billing Desk
North Canvas Studio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;North Canvas Studio&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;chiara.bianchi@northcanvasstudio.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Riverbend Home Goods&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@riverbendhomegoods.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;North Canvas Studio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;BPER Banca&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IT21Q0538701601000001234567&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BPMOIT22XXX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.northcanvasstudio.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NCS<span style="color:#b5cea8;">-39861</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;RHG-PO<span style="color:#b5cea8;">-901</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Catalog print production&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1080</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Campaign management - summer sale&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1490</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1490</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2570</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">565.4</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3135.4</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3135.4</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 33</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sara.ibrahim@maplecourtresidences.com
From: kevin.anderson@truenorthfacility.com
Subject: TFW-50814 and TFW-50859 - payment request

Hi Sara,

Sending this over for Maple Court Residences because we now have two open invoices on the account, one of them already past due.

Invoice TFW-50814
PO reference: MCR-PO-517
Issued: 25.04.2026
Due: 23.05.2026
Status: unpaid
This invoice is overdue.

Items:
- Roof drainage inspection — 1 × USD 690 = USD 690
- Common-area lighting repair — 2 × USD 185 = USD 370

Totals for TFW-50814:
Net amount USD 1060
VAT not applicable
VAT rate 0%
VAT amount USD 0
Gross amount USD 1060
Outstanding amount USD 1060

A late fee applies on this invoice already: USD 23.40, payable on 31.07.2026.

Invoice TFW-50859
Issued: 28.06.2026
Due: 27.07.2026
Status: unpaid

Item:
- Replacement door closers — 4 × USD 48 = USD 192

Totals for TFW-50859:
Net amount USD 192
VAT not applicable
VAT rate 0%
VAT amount USD 0
Gross amount USD 192
Outstanding amount USD 192

Combined outstanding on the invoices themselves is USD 1252, and with the applied late fee the amount currently to clear is USD 1275.40. That’s one thousand two hundred seventy-five dollars and forty cents.

Please pay by bank transfer to:
Account holder: TrueNorth Facility Works
Bank: Scotiabank
IBAN: CA89NOSC00066778899001
BIC: NOSCCATT

If you’ve already set one of these up, no worries, just reply with the remittance. Slightly messy note from my side maybe, but I wanted to make sure each date and amount is in one email.

Thanks,
Kevin Anderson
A/R
TrueNorth Facility Works</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;TrueNorth Facility Works&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;kevin.anderson@truenorthfacility.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Maple Court Residences&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Ibrahim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.ibrahim@maplecourtresidences.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;TrueNorth Facility Works&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Scotiabank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;CA89NOSC00066778899001&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;NOSCCATT&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;TFW<span style="color:#b5cea8;">-50814</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;MCR-PO<span style="color:#b5cea8;">-517</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Roof drainage inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">690</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">690</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Common-area lighting repair&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">185</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">370</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1060</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1060</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1060</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">23.4</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;TFW<span style="color:#b5cea8;">-50859</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement door closers&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">48</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">192</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">192</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">192</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">192</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 34</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: benjamin.ward@elmriverimports.com
From: sofia.ivanova@cobaltroutefreight.com
Subject: CRF-66701 payment link

Hi Benjamin,

Quick one on CRF-66701 for Elm River Imports.
Issued 18.06.2026, due 16.07.2026, PO ERI-PO-233, status unpaid, outstanding EUR 678.

Breakdown:
Customs clearance, qty 1, unit price EUR 420, line total EUR 420.
Warehouse handling, qty 3, unit price EUR 86, line total EUR 258.

Net EUR 678. VAT is zero-rated, VAT 0%, VAT amount EUR 0, gross EUR 678.

Please pay through the portal only:
https://portal.cobaltroutefreight.com/pay

Nothing fancy here, just wanted to keep it clear and all in one place. Total due is EUR 678, six hundred seventy-eight euro.

Regards,
Sofia Ivanova
Billing
Cobalt Route Freight</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Cobalt Route Freight&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.ivanova@cobaltroutefreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Elm River Imports&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Benjamin Ward&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;benjamin.ward@elmriverimports.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.cobaltroutefreight.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CRF<span style="color:#b5cea8;">-66701</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;ERI-PO<span style="color:#b5cea8;">-233</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Customs clearance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">420</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">86</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">258</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">678</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">678</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">678</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 35</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@harborsteelfabricators.com
From: marko.knezevic@summitforgeequip.com
Subject: Re: outstanding balance on SFE-28440

Hello AP team,

I’m writing about invoice SFE-28440 for Harbor Steel Fabricators, under PO HSF-PO-1448. We’ve checked the account this morning and there is still an open balance remaining on it.

For reference, invoice SFE-28440 was issued on 31.05.2026 and the due date was 28.06.2026, so the balance is now overdue. The current payment status is partially paid, and the amount still outstanding is EUR 493.40.

The original invoice lines were:
- Replacement cutting heads — quantity 4 at EUR 215 each, line total EUR 860
- Machine calibration — quantity 1 at EUR 610, line total EUR 610

Invoice totals were as follows:
Net amount: EUR 1470
VAT treatment: standard VAT
VAT rate: 22%
VAT amount: EUR 323.40
Gross amount: EUR 1793.40
Outstanding balance now due: EUR 493.40

Please arrange payment by bank transfer to:
Account holder: Summit Forge Equipment
Bank: NLB Banka
IBAN: SI56192001234567892
BIC: LJBASI2X

Just to avoid confusion, this is not a request for the full gross amount again; only the remaining EUR 493.40 is payable at this point, four hundred ninety-three euro and forty cents. If your team has already sent the transfer, a copy of the remittance would be appreciated.

Best regards,
Marko Knezevic
Receivables
Summit Forge Equipment</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Summit Forge Equipment&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;marko.knezevic@summitforgeequip.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Steel Fabricators&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@harborsteelfabricators.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Summit Forge Equipment&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;NLB Banka&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;SI56192001234567892&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;LJBASI2X&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SFE<span style="color:#b5cea8;">-28440</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HSF-PO<span style="color:#b5cea8;">-1448</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement cutting heads&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">215</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">860</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machine calibration&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">610</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">610</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1470</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">323.4</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1793.4</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">493.4</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 36</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aiden.murphy@springfielddentalcare.com
From: olga.mihailova@harborviewmedical.com
Subject: Re: HMS-99270 payment still outstanding

Hi Aiden,

Just following up from our side because invoice HMS-99270 for Springfield Dental Care is still sitting as unpaid, and it is now overdue.

Quick recap below so there’s no mismatch:

Invoice HMS-99270 | PO SDC-PO-771 | issued 20.05.2026 | due 18.06.2026
Currency: EUR
Status: unpaid
Outstanding: EUR 1122

Items
- Dental sterilization pouches — qty 12 @ EUR 31 = EUR 372
- Chair-side suction tips — qty 10 @ EUR 29 = EUR 290
- Autoclave servicing — qty 1 @ EUR 460 = EUR 460

Totals:
Net EUR 1122
VAT treatment: zero-rated VAT
VAT 0% = EUR 0
Gross EUR 1122

As the invoice is past due from 18.06.2026, a late fee already applies. The late fee amount is EUR 28.6, payable on 27.07.2026.

You can settle this either by bank transfer or through our payment page. Bank details are:
Account holder: HarborView Medical Supplies
Bank: Alpha Bank
IBAN: GR1601101250000000012300695
BIC: CRBAGRAA

Online payment link: https://pay.harborviewmedical.com

If payment has already gone out, pls ignore this note and maybe send remittance when you have a sec.

Best,
Olga
Accounts Receivable
HarborView Medical Supplies</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;HarborView Medical Supplies&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;olga.mihailova@harborviewmedical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Springfield Dental Care&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aiden Murphy&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aiden.murphy@springfielddentalcare.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;HarborView Medical Supplies&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Alpha Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GR1601101250000000012300695&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;CRBAGRAA&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.harborviewmedical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HMS<span style="color:#b5cea8;">-99270</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SDC-PO<span style="color:#b5cea8;">-771</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Dental sterilization pouches&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">31</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">372</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Chair-side suction tips&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">29</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">290</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Autoclave servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">460</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">460</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1122</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1122</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1122</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">28.6</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 37</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mila.petrova@asterholdings.com
From: paul.henderson@northbridgetaxlegal.com
Subject: NTL-54018 payment details

Hi Mila,

Sending over a payment reminder for Aster Holdings BV, re invoice NTL-54018 under PO AHB-PO-9022. The invoice date is 24.06.2026 and the due date is 29.07.2026. Current status is unpaid, with EUR 2904 outstanding.

The work billed was Corporate compliance review, quantity 1 at EUR 1980, line total EUR 1980, and Board resolution drafting, quantity 1 at EUR 420, line total EUR 420. Net amount is EUR 2400. VAT treatment is standard: VAT 21% amounts to EUR 504, bringing the gross total to EUR 2904.

Please arrange payment by bank transfer only. Use:
Account holder: NorthBridge Tax &amp; Legal
Bank: ABN AMRO
IBAN: NL14ABNA0417164300
BIC: ABNANL2A

Kindly quote invoice NTL-54018 on the transfer. Slightly boring admin mail, sorry, but needed.

Regards,
Paul Henderson
Billing
NorthBridge Tax &amp; Legal</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;NorthBridge Tax &amp; Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;paul.henderson@northbridgetaxlegal.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Aster Holdings BV&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mila Petrova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mila.petrova@asterholdings.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;NorthBridge Tax &amp; Legal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;ABN AMRO&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;NL14ABNA0417164300&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ABNANL2A&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NTL<span style="color:#b5cea8;">-54018</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;AHB-PO<span style="color:#b5cea8;">-9022</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Corporate compliance review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1980</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1980</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Board resolution drafting&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">420</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2400</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">504</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2904</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2904</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 38</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@riversideboutiquehotel.com
From: natalie.ross@velvetoakevents.com
Subject: FW: VOE-71266 payment request

Hello AP team,

I’m writing because invoice VOE-71266 for Riverside Boutique Hotel remains unpaid and is overdue. We originally issued it on 11.04.2026 against PO RBH-PO-117, with payment due on 14.05.2026.

Invoice VOE-71266
- Wedding reception planning fee: qty 1, unit price GBP 2350, line total GBP 2350
- AV equipment rental: qty 2, unit price GBP 410, line total GBP 820

Summary on the invoice is as follows: net GBP 3170. VAT treatment is standard, with VAT at 20% = GBP 634. Gross total is GBP 3804. Payment status is unpaid, and the full amount outstanding is GBP 3804.

Because the due date of 14.05.2026 has already passed, this balance is past due. A late fee already applies as well: GBP 81, payable on 24.07.2026.

Please make payment through our billing portal only:
https://billing.velvetoakevents.com/pay

If your team has already processed it and this crossed in the ether somewhere, just send the confirmation over and I’ll update our ledger.

Many thanks,
Natalie Ross
Accounts
Velvet Oak Event Management</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Velvet Oak Event Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;natalie.ross@velvetoakevents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Riverside Boutique Hotel&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@riversideboutiquehotel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.velvetoakevents.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;VOE<span style="color:#b5cea8;">-71266</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;RBH-PO<span style="color:#b5cea8;">-117</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Wedding reception planning fee&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2350</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2350</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;AV equipment rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">410</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">820</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">3170</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">634</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3804</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3804</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">81</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 39</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emma.lewis@townsquaregrocers.com
From: felix.schroder@brookfieldmerchants.com
Subject: BMS-30672 - quick payment reminder

Hi Emma,

A quick one from our side for TownSquare Grocers.

Invoice BMS-30672, PO TSG-PO-643, was issued 15.06.2026 and falls due on 19.07.2026. Status on our ledger is unpaid and the amount currently outstanding is EUR 681.87.

Line details, below, a bit scrappy sorry:
Bulk order of shelf labels / 12 x EUR 25 / total EUR 300
Cleaning consumables / 7 x EUR 39 / total EUR 273

Totals are net EUR 573. VAT treatment is standard. VAT 19% = EUR 108.87, so gross comes to EUR 681.87.

Please pay by bank transfer to:
Account holder: Brookfield Merchants Supply
Bank: Sparkasse
IBAN: DE55760501010012345678
BIC: BYLADEM1NRS

When paying, pls reference BMS-30672 so it lands in the right place first time.

Thanks,
Felix
Accounts Receivable
Brookfield Merchants Supply</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Brookfield Merchants Supply&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;felix.schroder@brookfieldmerchants.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;TownSquare Grocers&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emma Lewis&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.lewis@townsquaregrocers.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Brookfield Merchants Supply&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Sparkasse&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;DE55760501010012345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BYLADEM1NRS&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BMS<span style="color:#b5cea8;">-30672</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;TSG-PO<span style="color:#b5cea8;">-643</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of shelf labels&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">25</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">300</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Cleaning consumables&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">7</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">39</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">273</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">573</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">108.87</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">681.87</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">681.87</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 40</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: noah.phillips@cedarlanestationery.com
From: camille.dupont@lighthousestorycreative.com
Subject: Re: LSC-88015 outstanding balance

Hi Noah,

I’m chasing the remaining balance on invoice LSC-88015 for Cedar Lane Stationery. We issued it on 28.05.2026 under PO CLS-PO-441, and the due date was 26.06.2026, so the open amount is now overdue.

For clarity, the invoice covered:
- Brand design refresh — quantity 1, unit price EUR 1720, line total EUR 1720
- Print production for in-store signage — quantity 3, unit price EUR 210, line total EUR 630

Net amount on the invoice is EUR 2350. VAT treatment is standard, with VAT at 20% equal to EUR 470. Gross total is EUR 2820.

Our records show the payment status as partially paid. The amount still outstanding is EUR 720, seven hundred twenty euros. Since the due date was 26.06.2026, that remaining EUR 720 is past due.

You can clear the balance either by bank transfer or via our online payment page.

Bank details:
Account holder: Lighthouse Story Creative
Bank: Société Générale
IBAN: FR7630003000400002021690705
BIC: SOGEFRPP

Payment portal:
https://pay.lighthousestorycreative.com

If someone on your finance side already sent it, no stress, just reply with the remittance and I’ll mark it off. Merci.

Best,
Camille
Finance &amp; Billing
Lighthouse Story Creative</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Lighthouse Story Creative&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;camille.dupont@lighthousestorycreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Cedar Lane Stationery&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Phillips&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.phillips@cedarlanestationery.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Lighthouse Story Creative&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Société Générale&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;FR7630003000400002021690705&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;SOGEFRPP&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.lighthousestorycreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;LSC<span style="color:#b5cea8;">-88015</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CLS-PO<span style="color:#b5cea8;">-441</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Brand design refresh&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1720</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1720</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production for in-store signage&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">210</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">630</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2350</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">470</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2820</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">720</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 41</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lucas.meyer@orchidbayhotels.com
From: mei.lin@goldenlanternevents.com
Subject: Re: Invoice GLE-7148 now past due

Hi Lucas,

Just following up on invoice GLE-7148 for Orchid Bay Hotels. I think this may have gotten buried after the event wrap-up, so sending the full breakdown again here.

Invoice GLE-7148 was issued on 25.04.2026 and was due on 21.05.2026, so it is now overdue. PO reference is OBH-PO-771. Current payment status is unpaid, and the amount still outstanding is USD 2665.

The billed items were:
- Conference room AV equipment rental — qty 2 at USD 650 each, line total USD 1300
- Event staffing - banquet support — qty 6 at USD 140 each, line total USD 840
- Stage backdrop installation — qty 1 at USD 525, line total USD 525

Totals on this invoice are net USD 2665. VAT is not applicable; VAT rate 0% and VAT amount USD 0. Gross total is USD 2665.

Please arrange payment by bank transfer to the below account:
Account holder: Golden Lantern Events
Bank: DBS Bank
IBAN: SG62DBSS0001234567890
BIC: DBSSSGSG

If payment has already been sent, could you reply with the remittance advice so I can update things on our side? Thanks — just trying to clear a couple of older balances before month-end, typo or no typo in our ledger export :)

Best,
Mei Lin
Accounts Receivable
Golden Lantern Events</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Golden Lantern Events&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@goldenlanternevents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Orchid Bay Hotels&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lucas Meyer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucas.meyer@orchidbayhotels.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Golden Lantern Events&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;DBS Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;SG62DBSS0001234567890&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;DBSSSGSG&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;GLE<span style="color:#b5cea8;">-7148</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;OBH-PO<span style="color:#b5cea8;">-771</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Conference room AV equipment rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">650</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1300</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Event staffing - banquet support&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">140</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">840</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Stage backdrop installation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">525</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">525</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2665</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2665</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2665</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 42</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@greenbasketgrocers.com
From: noah.wilson@summitwholesale.com
Subject: SWM-55188 and other open balance items

Hello AP team,

Quick note from our side about two Summit Wholesale Mercantile invoices for Green Basket Grocers. One is still open in full, the other shows a partial payment and a remaining balance.

Invoice SWM-55109, dated 03.06.2026, is due on 22.07.2026. Status: unpaid. Outstanding amount: USD 827. No PO was listed on that invoice. Items were bulk order of shelf labels, quantity 10 at USD 27.5 each, line total USD 275; and packaging materials - kraft bags, quantity 12 at USD 46 each, line total USD 552. Net USD 827, VAT not applicable, VAT rate 0%, VAT amount USD 0, gross USD 827.

Invoice SWM-55188, dated 08.05.2026, was due on 14.06.2026 and is now overdue. PO GBG-22419. Status is partially paid, with USD 144 still outstanding. Line details: restocking fee for returned dry goods, quantity 1 at USD 180, line total USD 180; bulk order of cleaning consumables, quantity 8 at USD 58, line total USD 464. Net USD 644, VAT not applicable, VAT rate 0%, VAT amount USD 0, gross USD 644. A late fee already applies on this invoice: USD 19.75, payable on 13.07.2026.

You can settle by either method below:
- payment portal: https://pay.summitwholesale.com
- bank transfer to account holder Summit Wholesale Mercantile, Wells Fargo, IBAN US64WFBI00098765432145, BIC WFBIUS6S

If helpful, the total currently outstanding across both invoices is USD 971, plus the already-applied late fee of USD 19.75 on SWM-55188. Please send remittance once done. Thanks.

Regards,
Noah Wilson
Billing
Summit Wholesale Mercantile</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Summit Wholesale Mercantile&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.wilson@summitwholesale.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Green Basket Grocers&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@greenbasketgrocers.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Summit Wholesale Mercantile&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Wells Fargo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;US64WFBI00098765432145&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;WFBIUS6S&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.summitwholesale.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SWM<span style="color:#b5cea8;">-55109</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of shelf labels&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">27.5</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">275</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - kraft bags&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">46</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">552</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">827</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">827</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">827</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SWM<span style="color:#b5cea8;">-55188</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;GBG<span style="color:#b5cea8;">-22419</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Restocking fee for returned dry goods&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">180</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">180</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of cleaning consumables&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">58</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">464</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">644</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">644</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">144</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">19.75</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 43</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: priya.nair@northfieldartisanfoods.com
From: isla.fraser@brightharborcreative.com
Subject: FW: BCS-26091 due 10 July

Hi Priya,

Sending this over again because our portal reminder looked a bit too robotic, honestly. This one is for Northfield Artisan Foods and relates to invoice BCS-26091 under PO NAF-PO-1182.

Invoice BCS-26091 was issued on 20.05.2026 and is due on 10.07.2026. Status is unpaid, with the full amount outstanding at EUR 3369.85.

The work on the invoice is:
Print production for seasonal packaging inserts — 4 × EUR 210 = EUR 840
Campaign management - social launch — 1 × EUR 1450 = EUR 1450
Product photography retouching — 3 × EUR 165 = EUR 495

Net amount is EUR 2785.
Standard VAT applies: 21%.
VAT amount: EUR 584.85.
Gross total: EUR 3369.85.

Payment method for this one is through our payment portal only:
https://billing.brightharborcreative.com/pay

So, no bank transfer details for this invoice — the payment link above is the correct route. Once paid, if you can send a quick confirmation or screenshot, that helps us match it faster in the system. The gross amount due is EUR 3369.85, three thousand three hundred sixty-nine euro and eighty-five cents.

Appreciate it, and sorry for the second nudge.

Best,
Isla Fraser
Accounts
BrightHarbor Creative Studio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;BrightHarbor Creative Studio&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;isla.fraser@brightharborcreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Northfield Artisan Foods&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@northfieldartisanfoods.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.brightharborcreative.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BCS<span style="color:#b5cea8;">-26091</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NAF-PO<span style="color:#b5cea8;">-1182</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production for seasonal packaging inserts&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">210</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">840</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Campaign management - social launch&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1450</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1450</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Product photography retouching&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">165</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">495</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2785</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">584.85</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3369.85</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3369.85</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 44</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: grace.walker@redelmdevelopments.com
From: hugo.martin@stonegatesite.com
Subject: Re: SSS-9816 balance and SSS-9864 upcoming due date

Hi Grace,

A bit messy from my notes, but here’s the clean version for Red Elm Developments.

We currently show two invoices on the account.

---
Invoice SSS-9816
issued 12.05.2026 | due 03.06.2026 | PO RED-PO-4437
status: partially paid
still outstanding: EUR 898
this one is overdue.

Items:
Site cleanup and debris removal / qty 3 / EUR 390 each / line total EUR 1170
Temporary fencing rental / qty 2 / EUR 210 each / line total EUR 420
Portable lighting setup / qty 1 / EUR 325 / line total EUR 325

Totals:
net EUR 1915
standard VAT 20%
VAT amount EUR 383
gross EUR 2298

Also on SSS-9816, a late fee already applies: EUR 42, payable on 25.07.2026.

---
Invoice SSS-9864
issued 21.06.2026 | due 30.07.2026
status: unpaid
outstanding: EUR 330

Item only:
Concrete washout area maintenance / qty 1 / EUR 275 / line total EUR 275

Totals:
net EUR 275
standard VAT 20%
VAT amount EUR 55
gross EUR 330

Payment method is bank transfer.
Account holder: Stonegate Site Services
Bank: NatWest
IBAN: GB45NWBK60161331945028
BIC: NWBKGB2L

Combined amount still open on the invoices is EUR 1228, and with the already-applied EUR 42 late fee on SSS-9816 the full amount to clear everything showing here is EUR 1270. Sorry this is a little bluntly formatted — sending between site calls.

Thanks,
Hugo Martin
Credit Control
Stonegate Site Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Stonegate Site Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;hugo.martin@stonegatesite.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Red Elm Developments&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Walker&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.walker@redelmdevelopments.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Stonegate Site Services&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;NatWest&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB45NWBK60161331945028&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;NWBKGB2L&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SSS<span style="color:#b5cea8;">-9816</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;RED-PO<span style="color:#b5cea8;">-4437</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Site cleanup and debris removal&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">390</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1170</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Temporary fencing rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">210</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">420</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Portable lighting setup&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">325</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">325</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1915</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">383</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2298</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">898</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">42</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SSS<span style="color:#b5cea8;">-9864</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Concrete washout area maintenance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">275</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">275</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">275</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">55</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">330</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">330</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 45</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@auroracomponents.com
From: camila.silva@transvalecargo.com
Subject: TVC-33218 payment details

Hello team,

Please see the payment request below for Aurora Components LLC.

Invoice TVC-33218 was issued on 26.05.2026 and is due on 17.07.2026. PO reference ACL-5572. Payment status is unpaid, and the amount outstanding is EUR 1550.

Invoice TVC-33218
Description                              Qty   Unit price   Line total
Palletized road freight                  4     EUR 315      EUR 1260
Cross-dock handling                      2     EUR 145      EUR 290

Summary for the invoice:
Net amount: EUR 1550
VAT treatment: zero-rated VAT
VAT rate: 0%
VAT amount: EUR 0
Gross amount: EUR 1550

Please pay by bank transfer to:
Account holder: TransVale Cargo Partners
Bank name: Santander
IBAN: ES4821000418450200051332
BIC: CAIXESBBXXX

Once paid, kindly send confirmation so we can reconcile promptly. Thank you.

Regards,
Camila Silva
Billing Desk
TransVale Cargo Partners</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;TransVale Cargo Partners&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.silva@transvalecargo.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Aurora Components LLC&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@auroracomponents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;TransVale Cargo Partners&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Santander&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;ES4821000418450200051332&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;CAIXESBBXXX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;TVC<span style="color:#b5cea8;">-33218</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;ACL<span style="color:#b5cea8;">-5572</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Palletized road freight&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">315</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1260</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Cross-dock handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">145</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">290</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1550</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1550</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1550</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 46</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emily.scott@pioneerglassfabrication.com
From: hiro.tanaka@mekoraindustrial.com
Subject: Follow-up on invoice MIS-62044 and another open item

Hi Emily,

Just circling back on two open invoices for Pioneer Glass Fabrication. I think one may simply have got buried, so sending the detail again below.

Invoice MIS-62044 | PO PGF-PO-8920 | issued 27.04.2026 | due 02.06.2026 | status unpaid | this one is overdue
  - Servo motor replacement kit: qty 2 x EUR 980 = EUR 1960
  - On-site machine calibration: qty 1 x EUR 640 = EUR 640
  Net EUR 2600 | VAT at standard rate 19%: EUR 494 | Gross EUR 3094
  Outstanding: EUR 3094

Invoice MIS-62107 | PO PGF-PO-8951 | issued 18.06.2026 | due 21.07.2026 | status unpaid
  - Quality audit of tempering line: qty 1 x EUR 1180 = EUR 1180
  Net EUR 1180 | VAT at standard rate 19%: EUR 224.2 | Gross EUR 1404.2
  Outstanding: EUR 1404.2

Combined open balance comes to EUR 4498.2. You can settle both through our payment portal here:
https://pay.mekoraindustrial.com/invoice

If helpful, MIS-62044 is the older item and the one already past due as of 02 June 2026, while MIS-62107 falls due on 21 July 2026. Please also note both invoice dates above exactly as issued, 27 April 2026 and 18 June 2026 respectively. A quick reply with remittance timing would help me update our side. sorry for the second nudge.

Best,
Hiro Tanaka
Accounts Receivable
hiro.tanaka@mekoraindustrial.com
Mekora Industrial Systems</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Mekora Industrial Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@mekoraindustrial.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Pioneer Glass Fabrication&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emily Scott&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emily.scott@pioneerglassfabrication.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.mekoraindustrial.com/invoice&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MIS<span style="color:#b5cea8;">-62044</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PGF-PO<span style="color:#b5cea8;">-8920</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Servo motor replacement kit&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">980</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1960</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;On-site machine calibration&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">640</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">640</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2600</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">494</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3094</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3094</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MIS<span style="color:#b5cea8;">-62107</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PGF-PO<span style="color:#b5cea8;">-8951</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Quality audit of tempering line&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1180</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1180</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1180</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">224.2</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1404.2</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1404.2</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 47</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: michael.torres@pinecrestcommunityhospital.com
From: fatima.elamin@riversidediagnostics.com
Subject: Re: RDL-11873 outstanding balance and fee due

Hi Michael,

I’m writing about the remaining balance on invoice RDL-11873 for Pinecrest Community Hospital.

Issued 14.04.2026, due 13.05.2026, status partially paid. The invoice total was GBP 906 with zero-rated VAT: net GBP 906, VAT 0% = GBP 0, gross GBP 906. What remains outstanding is GBP 306, and the invoice is overdue.

Breakdown:
- Lab testing - hematology panel, 9 at GBP 86 each, line total GBP 774
- Courier transport for specimens, 3 at GBP 44 each, line total GBP 132

A late fee already applies: GBP 22, payable on 10.07.2026.

You can pay either by portal or bank transfer:
Portal: https://portal.riversidediagnostics.com/pay
Account holder: Riverside Diagnostic Labs
Bank: Lloyds Bank
IBAN: GB21LOYD30987655443322
BIC: LOYDGB2L

If you’ve already sent the GBP 306 plus the GBP 22 fee, please ignore my note and send the remittance when you have a sec.

Regards,
Fatima Elamin
Billing Team
fatima.elamin@riversidediagnostics.com
Riverside Diagnostic Labs</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Riverside Diagnostic Labs&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.elamin@riversidediagnostics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Pinecrest Community Hospital&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Michael Torres&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;michael.torres@pinecrestcommunityhospital.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Riverside Diagnostic Labs&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Lloyds Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB21LOYD30987655443322&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;LOYDGB2L&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.riversidediagnostics.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;RDL<span style="color:#b5cea8;">-11873</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Lab testing - hematology panel&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">9</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">86</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">774</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Courier transport for specimens&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">44</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">132</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">906</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">906</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">306</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 48</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mateo.alvarez@eastmoorinfrastructure.com
From: charlotte.hughes@keystonelegal.com
Subject: Invoice KLC-4470 due 14 July 2026

Hi Mateo,

Please see a quick billing reminder for Eastmoor Infrastructure Ltd.

Invoice KLC-4470
PO reference: EIL-PO-1173
Issued: 07.06.2026
Due: 14.07.2026
Status: unpaid

Items:
* Contract review for subcontractor agreements — quantity 1 — EUR 1650 — line total EUR 1650
* Regulatory filing support — quantity 2 — EUR 420 each — line total EUR 840

Totals on the invoice are as follows: net EUR 2490, VAT under the standard treatment at 21% is EUR 522.9, and gross EUR 3012.9. The outstanding amount is EUR 3012.9, three thousand twelve euro and ninety cents.

Payment is by bank transfer please:
Account holder: Keystone Legal Chambers
Bank: Bank of Ireland
IBAN: IE29AIBK93115212345678
BIC: AIBKIE2D

Once payment has been arranged, a brief note back is appreciated so I can mark the file correctly. thank you.

Kind regards,
Charlotte Hughes
Finance
charlotte.hughes@keystonelegal.com
Keystone Legal Chambers</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Keystone Legal Chambers&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;charlotte.hughes@keystonelegal.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Eastmoor Infrastructure Ltd&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@eastmoorinfrastructure.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Keystone Legal Chambers&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Bank of Ireland&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IE29AIBK93115212345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;AIBKIE2D&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;KLC<span style="color:#b5cea8;">-4470</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;EIL-PO<span style="color:#b5cea8;">-1173</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Contract review for subcontractor agreements&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1650</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1650</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Regulatory filing support&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">420</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">840</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2490</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">522.9</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3012.9</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3012.9</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 49</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accountspayable@crescentsummitresorts.com
From: amelia.evans@silverbirchhospitality.com
Subject: FW: SBH-20561 payment request

Hello AP team,

Quick note from my side on the Crescent Summit Resorts account.

We still have invoice SBH-20561 open. It was issued 02.06.2026, due 01.07.2026, status unpaid, and it is overdue.
Items were:
Banquet catering for corporate retreat - 1 x USD 2400 = USD 2400
Coffee break service - 2 x USD 310 = USD 620
Totals: net USD 3020, VAT not applicable, VAT 0% and VAT amount USD 0, gross USD 3020. Amount outstanding: USD 3020.

For completeness, invoice SBH-20594 is already settled. That one was issued 20.06.2026 and due 29.07.2026, status paid.
Its lines were:
Linen rental for executive event - 5 x USD 78 = USD 390
Reception staffing - 4 x USD 95 = USD 380
Totals there: net USD 770, VAT not applicable, VAT 0% and VAT amount USD 0, gross USD 770. Amount outstanding: USD 0.

Payment for the open balance should be made through our portal:
https://payments.silverbirchhospitality.com

If you need me to resend a copy PDF I can do that, no problem. Thanks.

Best,
Amelia Evans
Billing
amelia.evans@silverbirchhospitality.com
Silver Birch Hospitality Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Silver Birch Hospitality Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;amelia.evans@silverbirchhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Crescent Summit Resorts&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accountspayable@crescentsummitresorts.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://payments.silverbirchhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SBH<span style="color:#b5cea8;">-20561</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CSR<span style="color:#b5cea8;">-909</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Banquet catering for corporate retreat&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2400</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2400</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Coffee break service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">310</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">620</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">3020</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3020</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3020</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;SBH<span style="color:#b5cea8;">-20594</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CSR<span style="color:#b5cea8;">-914</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Linen rental for executive event&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">78</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">390</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Reception staffing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">95</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">380</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">770</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">770</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 50</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ella.johnson@harborstreetmarket.com
From: jakub.nowak@oaklinetrade.com
Subject: OTD-77834 remaining balance

Hi Ella,

Following up re the old balance for Harbor Street Market.

Invoice OTD-77834 was issued 05.04.2026 and was due 10.05.2026, so it is overdue now. Current status is partially paid.

A few line details again below, just so we are looking at the same document:
- Bulk order of paper cups: 12 x EUR 29, line total EUR 348
- Packaging materials - deli wrap: 10 x EUR 41, line total EUR 410
- Restocking fee adjustment: 1 x EUR 65, line total EUR 65

Totals on that invoice were net EUR 823, VAT standard 23% = EUR 189.29, gross EUR 1012.29. The remaining outstanding amount is EUR 212.29.

A late fee already applies as well: EUR 15, due by 28.07.2026.

Please pay by bank transfer to:
Account holder: Oakline Trade Distributors
Bank: PKO Bank Polski
IBAN: PL61109010140000071219812874
BIC: BPKOPLPW

If payment has crossed already, great, just send confirmation because our ledger is a bit behind this week. Thanks.

Regards,
Jakub Nowak
Receivables
jakub.nowak@oaklinetrade.com
Oakline Trade Distributors</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Oakline Trade Distributors&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;jakub.nowak@oaklinetrade.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Street Market&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ella Johnson&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ella.johnson@harborstreetmarket.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Oakline Trade Distributors&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;PKO Bank Polski&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;PL61109010140000071219812874&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BPKOPLPW&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;OTD<span style="color:#b5cea8;">-77834</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of paper cups&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">29</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">348</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - deli wrap&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">41</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">410</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Restocking fee adjustment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">65</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">65</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">823</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">189.29</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1012.29</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">212.29</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">15</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 51</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nathan.cole@terrabloombotanicals.com
From: sophie.dubois@lumenforgecreative.com
Subject: Re: Invoice LFC-3106 for TerraBloom Botanicals

Hi Nathan,

Just sending over a quick payment request for TerraBloom Botanicals re invoice LFC-3106, linked to PO TB-4401. It was issued on 09.06.2026 and the due date is 08.07.2026. Current status is unpaid, and the amount still outstanding is EUR 3012.

A small breakdown below so it’s all in one place:

Invoice LFC-3106
Issued: 09.06.2026 | Due: 08.07.2026 | Status: unpaid

Description                           Qty   Unit price   Line total
Brand design refinement               1     EUR 1850     EUR 1850
Print production for retail flyers    3     EUR 220      EUR 660

Net amount: EUR 2510
VAT: standard, 20% = EUR 502
Gross total: EUR 3012
Outstanding: EUR 3012

Payment can be made either by bank transfer or through our payment page:
https://pay.lumenforgecreative.com

Bank details:
Account holder: Lumen Forge Creative
Bank: BNP Paribas
IBAN: FR7630006000011234567890189
BIC: BNPAFRPP

If helpful, the total due is three thousand twelve euro (EUR 3012). Please send remittance once done — sorry, tiny chase from my side.

Best,
Sophie Dubois
Accounts
Lumen Forge Creative</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Lumen Forge Creative&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.dubois@lumenforgecreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;TerraBloom Botanicals&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nathan Cole&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nathan.cole@terrabloombotanicals.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Lumen Forge Creative&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;BNP Paribas&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;FR7630006000011234567890189&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BNPAFRPP&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.lumenforgecreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;LFC<span style="color:#b5cea8;">-3106</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;TB<span style="color:#b5cea8;">-4401</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Brand design refinement&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1850</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1850</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production for retail flyers&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">220</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">660</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2510</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">502</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3012</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3012</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 52</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@willowcourtresidences.com
From: mohammed.hassan@granitearcfacilities.com
Subject: Invoice GAF-6021 payment request

Hello AP team,

Please can you arrange payment for Willow Court Residences for invoice GAF-6021, PO WCR-PO-118. Invoice date was 27.06.2026 and payment falls due on 25.07.2026. Status is unpaid and the outstanding balance is EUR 900.

The invoice covers lift maintenance inspection, quantity 1 at EUR 480, line total EUR 480, plus replacement control relays, quantity 4 at EUR 67.5 each, line total EUR 270. Net amount is EUR 750. VAT is standard at 20%, VAT amount EUR 150, giving a gross total of EUR 900.

Please pay by bank transfer only:
Account holder: Granite Arc Facilities
Bank: Standard Chartered
IBAN: GB33SCBL60910411223344
BIC: SCBLGB2L

If anything on the invoice copy needs re-sending let me know.

Regards,
Mohammed Hassan
Billing
Granite Arc Facilities</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Granite Arc Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;mohammed.hassan@granitearcfacilities.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Willow Court Residences&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@willowcourtresidences.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Granite Arc Facilities&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Standard Chartered&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB33SCBL60910411223344&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;SCBLGB2L&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;GAF<span style="color:#b5cea8;">-6021</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;WCR-PO<span style="color:#b5cea8;">-118</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Lift maintenance inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">480</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">480</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement control relays&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">67.5</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">270</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">750</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">150</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">900</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">900</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 53</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chloe.baker@northgatehomewares.com
From: luca.rossi@blueatlaslogistics.com
Subject: FW: BAL-90155 and another open invoice

Hi Chloe,

I’m following up on two open items for NorthGate Homewares.

First one, invoice BAL-90155, PO NGH-PO-602, invoice date 19.05.2026, due 18.06.2026. Status is unpaid and it is overdue. Amount outstanding is GBP 1520. This one includes:
- Container drayage — qty 2 — unit price GBP 540 — line total GBP 1080
- Warehouse handling — qty 5 — unit price GBP 88 — line total GBP 440
Net GBP 1520. VAT 0%, zero-rated VAT, VAT amount GBP 0. Gross GBP 1520.
A late fee applies on this invoice already: GBP 27.5, payable on 26.07.2026.

Second item is invoice BAL-90208, PO NGH-PO-614, invoice date 23.06.2026, due 20.07.2026. Status unpaid, amount outstanding GBP 222.
- Last-mile delivery surcharge — qty 3 — unit price GBP 74 — line total GBP 222
Net GBP 222. VAT 0%, zero-rated VAT, VAT amount GBP 0. Gross GBP 222.

Please settle these through our payment portal only:
https://portal.blueatlaslogistics.com/pay

Combined open balance is GBP 1742, and with the applied fee on BAL-90155 the payable figure tied to that fee is clear as above. If your team has already scheduled one of them, just ignore my scruffy follow-up. Thanks.

Regards,
Luca Rossi
Receivables
Blue Atlas Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Blue Atlas Logistics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.rossi@blueatlaslogistics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;NorthGate Homewares&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Baker&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.baker@northgatehomewares.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.blueatlaslogistics.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BAL<span style="color:#b5cea8;">-90155</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NGH-PO<span style="color:#b5cea8;">-602</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Container drayage&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1080</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">88</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">440</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1520</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1520</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1520</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">27.5</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;BAL<span style="color:#b5cea8;">-90208</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NGH-PO<span style="color:#b5cea8;">-614</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Last-mile delivery surcharge&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">74</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">222</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">222</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">222</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">222</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 54</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@deltamarineengineering.com
From: anna.kowalska@forgerivercomponents.com
Subject: Payment follow-up on FRC-44270

Hello AP team,

Bit of a messy note, sorry — I’m checking two invoices for Delta Marine Engineering.

Invoice FRC-44270, PO DME-8012.
Issued 15.04.2026, due 25.05.2026.
Status: partially paid.
Still outstanding: EUR 972.81, and this one is overdue.
Items on it were: Stainless steel couplings, qty 12, unit price EUR 58, line total EUR 696; Pressure gauge assemblies, qty 4, unit price EUR 185, line total EUR 740; Machine calibration visit, qty 1, unit price EUR 525, line total EUR 525.
Net amount EUR 1961. VAT standard at 21%, VAT amount EUR 411.81. Gross total EUR 2372.81.

Second invoice is FRC-44311.
Issued 30.05.2026, due 06.07.2026.
Status unpaid.
Outstanding EUR 278.3.
Item: Seal kit replenishment, qty 5, unit price EUR 46, line total EUR 230.
Net EUR 230. VAT standard 21%, VAT amount EUR 48.3. Gross EUR 278.3.

Please arrange payment by bank transfer:
Account holder: ForgeRiver Components
Bank: ING Bank
IBAN: NL91INGB0001234567
BIC: INGBNL2A

There is no PO on FRC-44311, just so you don’t spend time hunting for one. Total still open across both is EUR 1251.11. If payment for the second invoice is already queued, great; the first one is the urgent one because the due date was 25.05.2026.

Kind regards,
Anna Kowalska
Accounts Receivable
ForgeRiver Components</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;ForgeRiver Components&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;anna.kowalska@forgerivercomponents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Delta Marine Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@deltamarineengineering.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;ForgeRiver Components&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;ING Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;NL91INGB0001234567&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;INGBNL2A&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;FRC<span style="color:#b5cea8;">-44270</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;DME<span style="color:#b5cea8;">-8012</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Stainless steel couplings&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">58</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">696</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Pressure gauge assemblies&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">185</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">740</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machine calibration visit&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">525</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">525</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1961</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">411.81</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2372.81</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">972.81</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;FRC<span style="color:#b5cea8;">-44311</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Seal kit replenishment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">46</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">230</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">230</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">48.3</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">278.3</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">278.3</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 55</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: zoe.carter@elmparksurgicalcentre.com
From: haruto.sato@morningsideclinical.com
Subject: MCS-14582 paid confirmation and record copy

Hi Zoe,

Quick note for Elm Park Surgical Centre so you have the full billing record in one place. Invoice MCS-14582, PO EPS-2301, was issued on 29.04.2026 and due on 08.06.2026. Payment status is paid, with amount outstanding EUR 0.

For completeness, the invoice lines were:
Equipment servicing - patient monitor, quantity 2, unit price EUR 360, line total EUR 720.
Calibration certificate processing, quantity 2, unit price EUR 55, line total EUR 110.

Net amount was EUR 830. VAT 0%, zero-rated VAT, VAT amount EUR 0. Gross amount EUR 830.

No action needed from your side now, but if your finance files need the remittance trail matched, payment on this account could be made either by bank transfer or via the billing page below for future invoices:
https://billing.morningsideclinical.com/pay

Bank details on file:
Account holder: Morningside Clinical Services
Bank: MUFG Bank
IBAN: JP12MUFG000123456789
BIC: BOTKJPJT

Just keeping the thread tidy really. どうぞよろしくお願いします.

Best regards,
Haruto Sato
Billing Support
Morningside Clinical Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Morningside Clinical Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;haruto.sato@morningsideclinical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Elm Park Surgical Centre&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Zoe Carter&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;zoe.carter@elmparksurgicalcentre.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Morningside Clinical Services&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;MUFG Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;JP12MUFG000123456789&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BOTKJPJT&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.morningsideclinical.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MCS<span style="color:#b5cea8;">-14582</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;EPS<span style="color:#b5cea8;">-2301</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Equipment servicing - patient monitor&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">360</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">720</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Calibration certificate processing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">55</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">110</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">830</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">830</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 56</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@riverstonecapitaladvisors.com
From: thandiwe.dlamini@northbridgecompliance.com
Subject: Re: NCP-6629 and other open invoice items

Hello AP team,

Quick follow-up from my side on two Northbridge invoices for Riverstone Capital Advisors. I think one may simply have slipped through.

Invoice NCP-6629, PO RCA-PO-330, was issued 20 Apr 2026 and was due 28 May 2026, so it is now overdue. Status is unpaid and the outstanding balance is USD 2,990. VAT not applicable; VAT rate 0% and VAT amount USD 0. Net USD 2,990, gross USD 2,990.

Items on NCP-6629:
- AML compliance review — qty 1 @ USD 2,250 = USD 2,250
- Policy gap assessment — qty 1 @ USD 740 = USD 740

A late fee already applies on that invoice: USD 54, payable by 30 Jul 2026.

The second item is invoice NCP-6661, issued 24 Jun 2026 and due 15 Jul 2026. No PO is attached to this one. Status shows unpaid and amount outstanding is USD 480. VAT not applicable here as well, with VAT rate 0% and VAT amount USD 0. Net USD 480, gross USD 480.

Item on NCP-6661:
- Regulatory update briefing — qty 1 @ USD 480 = USD 480

Current total still to be settled across both invoices is USD 3,470, three thousand four hundred seventy dollars, and if you include the applied fee on NCP-6629 the total payable comes to USD 3,524.

Payment should be made through our portal only:
https://pay.northbridgecompliance.com

If helpful, please reply with remittance timing. Thanks.

Best,
Thandiwe Dlamini
Billing
Northbridge Compliance Partners</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Northbridge Compliance Partners&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;thandiwe.dlamini@northbridgecompliance.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Riverstone Capital Advisors&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@riverstonecapitaladvisors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.northbridgecompliance.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NCP<span style="color:#b5cea8;">-6629</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;RCA-PO<span style="color:#b5cea8;">-330</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;AML compliance review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2250</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2250</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Policy gap assessment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">740</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">740</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2990</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2990</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2990</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">54</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NCP<span style="color:#b5cea8;">-6661</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Regulatory update briefing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">480</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">480</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">480</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">480</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">480</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 57</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: omar.farouk@saffronpeakconferencecenter.com
From: lucy.parker@velvettableevents.com
Subject: VTE-39017 outstanding balance

Hi Omar,

Just checking in on invoice VTE-39017 for Saffron Peak Conference Center.

Issued 17/05/2026, due 12/06/2026, PO SPC-1210. The status is partially paid, but there is still USD 830 outstanding and the invoice is overdue.

Breakdown is below:
Event staffing - registration desk: 8 x USD 95 = USD 760
AV equipment rental: 2 x USD 540 = USD 1,080
Cocktail catering setup: 1 x USD 890 = USD 890

Totals: net USD 2,730; VAT not applicable, VAT 0%, VAT amount USD 0; gross USD 2,730.

Please send the remaining amount by bank transfer to:
Account holder: Velvet Table Events
Bank: CIBC
IBAN: CA54CIBC00011222333444
BIC: CIBCCATT

If payment has already been arranged, no worries—just send over the remittance when you can.

Thanks,
Lucy Parker
Accounts
Velvet Table Events</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Velvet Table Events&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucy.parker@velvettableevents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Saffron Peak Conference Center&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Farouk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.farouk@saffronpeakconferencecenter.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Velvet Table Events&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;CIBC&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;CA54CIBC00011222333444&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;CIBCCATT&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;VTE<span style="color:#b5cea8;">-39017</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SPC<span style="color:#b5cea8;">-1210</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Event staffing - registration desk&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">95</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">760</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;AV equipment rental&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">540</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1080</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Cocktail catering setup&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">890</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">890</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2730</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2730</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">830</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 58</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: leila.haddad@juniperlanestores.com
From: benjamin.hall@marketquaysupply.com
Subject: MQS-58440 payment request

Hi Leila,

Could you please schedule invoice MQS-58440 for Juniper Lane Stores when you have a moment.

Invoice MQS-58440 | PO JLS-PO-814 | issued 16 June 2026 | due 18 July 2026 | status unpaid | outstanding USD 591.
Items: Bulk order of display tags, 9 at USD 31 each, line total USD 279; Packaging materials - gift tissue, 12 at USD 26 each, line total USD 312.
Net amount USD 591. VAT not applicable, VAT rate 0%, VAT amount USD 0. Gross amount USD 591.

Please pay by bank transfer to Account Holder MarketQuay Supply Co, Bank ANZ, IBAN AU81ANZB012345678901234, BIC ANZBAU3M.

Appreciate it.

Regards,
Benjamin Hall
Receivables
MarketQuay Supply Co</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;MarketQuay Supply Co&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;benjamin.hall@marketquaysupply.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Juniper Lane Stores&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@juniperlanestores.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;MarketQuay Supply Co&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;ANZ&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;AU81ANZB012345678901234&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ANZBAU3M&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MQS<span style="color:#b5cea8;">-58440</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;JLS-PO<span style="color:#b5cea8;">-814</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of display tags&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">9</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">31</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">279</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - gift tissue&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">26</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">312</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">591</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">591</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">591</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 59</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@everbrooklearningpress.com
From: renata.sousa@paperkitemarketing.com
Subject: FW: PKM-27088 account follow-up

Hello finance team,

I’m writing with a quick account check for Everbrook Learning Press because one invoice remains open and another has already been settled, but I want the full trail in one place so nothing gets crossed.

First one, invoice PKM-27088, PO ELP-PO-502. Issued 13.04.2026, due 19.05.2026, and it is overdue. Status is unpaid. Line items were: Campaign management for summer catalog, quantity 1 at EUR 1,680, line total EUR 1,680; Print production - poster series, quantity 5 at EUR 120, line total EUR 600. Net amount EUR 2,280. Standard VAT applies: VAT rate 20%, VAT amount EUR 456. Gross amount EUR 2,736. Amount outstanding today is EUR 2,736.

Also, a late fee already applies on PKM-27088: EUR 63.2, payable on 21.07.2026.

Second, invoice PKM-27111, PO ELP-PO-517, was issued 22.06.2026 and due 28.07.2026. Status is paid, and the amount outstanding is EUR 0. That invoice covered Social media creative adaptation, quantity 2 at EUR 245 each, line total EUR 490. Net EUR 490, standard VAT 20%, VAT amount EUR 98, gross EUR 588.

So the only balance needing action is PKM-27088. Payment is through our portal:
https://portal.paperkitemarketing.com/pay

If you can send a quick reply once queued, that would help a lot. Slightly chasing this one, sorry.

Best regards,
Renata Sousa
Accounts Receivable
Paper Kite Marketing House</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Paper Kite Marketing House&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;renata.sousa@paperkitemarketing.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Everbrook Learning Press&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@everbrooklearningpress.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.paperkitemarketing.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PKM<span style="color:#b5cea8;">-27088</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;ELP-PO<span style="color:#b5cea8;">-502</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Campaign management for summer catalog&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1680</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1680</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production - poster series&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">120</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">600</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2280</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">456</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2736</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2736</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">63.2</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PKM<span style="color:#b5cea8;">-27111</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;ELP-PO<span style="color:#b5cea8;">-517</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Social media creative adaptation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">245</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">490</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">490</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">98</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">588</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 60</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mina.park@cobaltoffices.com
From: sean.murphy@ironwoodbuildingcare.com
Subject: Re: IBC-44129 still showing open

Hi Mina,

Just nudging this again because invoice IBC-44129 for Cobalt Offices Ltd is still sitting open on our side.

Invoice details: IBC-44129, PO COL-PO-223, invoice date 09 May 2026, due date 04 June 2026. Payment status is unpaid, amount outstanding is EUR 1,402.2, and it is overdue.

Work billed on it:
- Electrical inspection — quantity 1, unit price EUR 720, line total EUR 720
- Replacement LED fixtures — quantity 10, unit price EUR 42, line total EUR 420

Totals are net EUR 1,140; standard VAT at 23%; VAT amount EUR 262.2; gross EUR 1,402.2. In words, the gross total is one thousand four hundred two euros and twenty cents.

You can settle it either way, whichever is easier:
Bank transfer to Account Holder Ironwood Building Care, Bank Ulster Bank, IBAN IE66ULSB98567412345678, BIC ULSBIE2D
or via the payment portal:
https://pay.ironwoodbuildingcare.com

Please send remittance once done. Cheers,
Sean Murphy
Accounts
Ironwood Building Care</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Ironwood Building Care&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;sean.murphy@ironwoodbuildingcare.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Cobalt Offices Ltd&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.park@cobaltoffices.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Ironwood Building Care&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Ulster Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IE66ULSB98567412345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ULSBIE2D&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.ironwoodbuildingcare.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;IBC<span style="color:#b5cea8;">-44129</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;COL-PO<span style="color:#b5cea8;">-223</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Electrical inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">720</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">720</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement LED fixtures&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">42</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">420</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1140</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">23</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">262.2</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1402.2</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1402.2</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 61</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@silverpinefurnishings.com
From: yusuf.rahman@eastbridgefreight.com
Subject: Re: EBF-18832 payment details and older balance

Hello AP team,

Just nudging this across because we still have two freight invoices sitting open for Silver Pine Furnishings, one current and one older balance that is already overdue.

Invoice EBF-18832 was issued 26.06.2026 and is due 31.07.2026. Status is unpaid, amount outstanding USD 1856. VAT is not applicable, VAT rate 0, VAT amount 0. Net USD 1856, gross USD 1856.

Items for EBF-18832:
Freight forwarding - regional distribution | qty 1 | unit price USD 1720 | line total USD 1720
Liftgate delivery surcharge | qty 2 | unit price USD 68 | line total USD 136

Invoice EBF-18857, linked to PO SPF-7044, was issued 01.05.2026 and was due 03.06.2026, so it is overdue now. Status is partially paid, with USD 92 still outstanding. VAT not applicable here as well, VAT rate 0 and VAT amount 0. Net USD 492, gross USD 492.

Item for EBF-18857:
Warehouse handling | qty 6 | unit price USD 82 | line total USD 492

A late fee already applies on EBF-18857: USD 17.5, payable on 27.07.2026.

Total currently open across both invoices is USD 1948.

Please remit by bank transfer to:
Account holder: EastBridge Freight Network
Bank: Emirates NBD
IBAN: AE070260000000123456789
BIC: EBILAEAD

If payment for either one has already been arranged, just reply with the remittance note and I’ll reconcile it on our side. Sorry for the extra chaser.

Best,
Yusuf Rahman
Billing
EastBridge Freight Network</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;EastBridge Freight Network&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;yusuf.rahman@eastbridgefreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Silver Pine Furnishings&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@silverpinefurnishings.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;EastBridge Freight Network&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Emirates NBD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;AE070260000000123456789&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;EBILAEAD&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;EBF<span style="color:#b5cea8;">-18832</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Freight forwarding - regional distribution&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1720</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1720</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Liftgate delivery surcharge&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">68</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">136</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1856</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1856</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1856</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;EBF<span style="color:#b5cea8;">-18857</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SPF<span style="color:#b5cea8;">-7044</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">82</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">492</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">492</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">492</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">92</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">17.5</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 62</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rachel.green@lakeshorepumpsystems.com
From: victor.ivanov@apexfoundrytools.com
Subject: FW: AFT-53007 still past due

Hi Rachel,

I’m following up on invoice AFT-53007 for Lakeshore Pump Systems. We issued it on 03.05.2026 against PO LPS-PO-9981, with due date 27.05.2026, and it remains overdue. Current status is unpaid and the full outstanding balance is EUR 2068.22.

Quick breakdown, sorry a bit rough below:
- Cutting tool inserts, 12 at EUR 39 each, line total EUR 468
- Machine alignment service, 1 at EUR 890, line total EUR 890
- Hydraulic seal assortment, 5 at EUR 76 each, line total EUR 380

Net amount is EUR 1738. Standard VAT applies: VAT 19%, VAT amount EUR 330.22, gross total EUR 2068.22. Two thousand sixty-eight euros and twenty-two cents remains open.

A late fee already applies as well: EUR 44.9, payable on 19.07.2026.

Please settle this through our payment portal:
https://billing.apexfoundrytools.com/pay

If your team already submitted it, send me the confirmation when you have a sec and I’ll stop bothering you. Thanks.

Regards,
Victor
Accounts Receivable
Apex Foundry Tools</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Apex Foundry Tools&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;victor.ivanov@apexfoundrytools.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Lakeshore Pump Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rachel Green&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rachel.green@lakeshorepumpsystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.apexfoundrytools.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;AFT<span style="color:#b5cea8;">-53007</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;LPS-PO<span style="color:#b5cea8;">-9981</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Cutting tool inserts&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">39</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">468</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machine alignment service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">890</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">890</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Hydraulic seal assortment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">76</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">380</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1738</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">330.22</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2068.22</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2068.22</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">44.9</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 63</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ethan.brooks@harborviewoncology.com
From: nadia.benali@clearpathimaging.com
Subject: CIS-90411 payment request

Hi Ethan,

Sending over the payment request for Harborview Oncology Center.

Invoice header:
A/C reference: CIS-90411
PO: HOC-PO-611
Issued: 11.06.2026
Due: 20.07.2026
Status: unpaid
Outstanding: EUR 1275

Work billed:
- Ultrasound probe servicing — quantity 1 — unit price EUR 1180 — line total EUR 1180
- Calibration report issuance — quantity 1 — unit price EUR 95 — line total EUR 95

Totals:
Net EUR 1275
VAT 0%, zero-rated VAT, VAT amount EUR 0
Gross EUR 1275

Please arrange payment by bank transfer:
Account holder: ClearPath Imaging Services
Bank: Crédit Agricole
IBAN: FR1420041010050500013M02606
BIC: AGRIFRPP

That should be everything from our side; if you need a copy PDF resent, I can forward it again.

Kind regards,
Nadia Benali
ClearPath Imaging Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;ClearPath Imaging Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.benali@clearpathimaging.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Harborview Oncology Center&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Brooks&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.brooks@harborviewoncology.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;ClearPath Imaging Services&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Crédit Agricole&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;FR1420041010050500013M02606&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;AGRIFRPP&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CIS<span style="color:#b5cea8;">-90411</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;HOC-PO<span style="color:#b5cea8;">-611</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Ultrasound probe servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1180</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1180</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Calibration report issuance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">95</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">95</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1275</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1275</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1275</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 64</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ava.mitchell@pineharborshipping.com
From: jonas.weber@meridiantaxadvisory.com
Subject: Re: MTA-7426 and additional invoice details

Hi Ava,

Could you please have a look at two open items for Pine Harbor Shipping Ltd. I’m putting all of it in one note because finance asked us not to split the chasers too much, though this one got a bit messy.

First, MTA-7426 / PO PHS-PO-177. Issued 17.04.2026, due 30.05.2026, and it is overdue. Status shows partially paid. The amount still outstanding is EUR 618.
Items were:
VAT filing support - qty 1 - unit price EUR 960 - line total EUR 960
Quarterly tax advisory - qty 1 - unit price EUR 1240 - line total EUR 1240
Net was EUR 2200, standard VAT 19%, VAT amount EUR 418, gross EUR 2618.

Second item is MTA-7452. Issued 25.06.2026 and due 24.07.2026. Status unpaid, outstanding EUR 928.2.
Item:
Transfer pricing memo review, quantity 1, unit price EUR 780, line total EUR 780.
Net EUR 780, standard VAT 19%, VAT amount EUR 148.2, gross EUR 928.2.

So total open on our ledger is EUR 1546.2.

Please pay by bank transfer to the following account:
Account holder: Meridian Tax Advisory
Bank: Commerzbank
IBAN: DE88500400009876543210
BIC: COBADEFFXXX

If useful for your reconciliation, MTA-7426 is only the residual balance after part-payment, while MTA-7452 is still fully open. Sorry, bit of an admin-ish email, but wanted everything explicit.

Best regards,
Jonas Weber
Client Billing
Meridian Tax Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Meridian Tax Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.weber@meridiantaxadvisory.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Pine Harbor Shipping Ltd&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ava Mitchell&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ava.mitchell@pineharborshipping.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Meridian Tax Advisory&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Commerzbank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;DE88500400009876543210&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;COBADEFFXXX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MTA<span style="color:#b5cea8;">-7426</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;PHS-PO<span style="color:#b5cea8;">-177</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;VAT filing support&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">960</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">960</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Quarterly tax advisory&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1240</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1240</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2200</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">418</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2618</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">618</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MTA<span style="color:#b5cea8;">-7452</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Transfer pricing memo review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">780</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">780</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">780</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">148.2</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">928.2</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">928.2</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 65</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@bluesummitvenues.com
From: ana.petrovic@harborcrestcatering.com
Subject: HCC-33109 overdue payment reminder

Hello finance team,

I’m writing about invoice HCC-33109 for Blue Summit Venues, which is still past due on our side.

Invoice HCC-33109 was issued on 14.05.2026 under PO BSV-PO-553, and the due date was 11.06.2026, so it is overdue. Payment status is unpaid and the full amount outstanding is GBP 2064.

Line details:
Catering for executive breakfast | quantity 2 | unit price GBP 620 | line total GBP 1240
Service staff | quantity 5 | unit price GBP 96 | line total GBP 480

Totals for the invoice are:
Net GBP 1720
Standard VAT 20%
VAT amount GBP 344
Gross GBP 2064

A late fee already applies on this invoice: GBP 31.8, payable on 17.07.2026.

Please make payment through our portal here:
https://pay.harborcrestcatering.com

If your team has already processed it, please ignore this slightly naggy note and send the receipt over when convenient. Thanks very much.

Best,
Ana
Harbor Crest Catering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Crest Catering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;ana.petrovic@harborcrestcatering.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Blue Summit Venues&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@bluesummitvenues.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.harborcrestcatering.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HCC<span style="color:#b5cea8;">-33109</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;BSV-PO<span style="color:#b5cea8;">-553</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Catering for executive breakfast&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">620</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1240</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Service staff&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">96</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">480</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1720</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">344</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2064</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2064</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">31.8</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 66</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hana.kim@freshrootorganics.com
From: owen.thompson@prairiegatedistribution.com
Subject: Quick note on invoice PGD-61024

Hi Hana,

Just nudging this over because I think it may still be sitting in queue for Fresh Root Organics.

We have invoice PGD-61024 tied to PO FRO-PO-841, issued 30.05.2026 and due 13.07.2026. Status on our side is unpaid, with USD 703 outstanding.

Breakdown below:

PGD-61024
- Bulk order of produce crates: 7 x USD 54 = USD 378
- Packaging materials - produce liners: 10 x USD 29 = USD 290
- Restocking fee reversal adjustment: 1 x USD 35 = USD 35

Totals for this invoice: net USD 703. VAT not applicable, VAT 0%, VAT amount USD 0. Gross amount USD 703.

Payment is by bank transfer only. Please remit to:
Account holder: Prairie Gate Distribution
Bank: Royal Bank of Canada
IBAN: CA18ROYC00044332211009
BIC: ROYCCAT2

If you&#39;ve already scheduled it, all good - just ignore my note. If not, could you send me a quick reply when the transfer is booked? Small thing, but it helps me clear my sheet. Also using your AP reference is fine if you have one, no worries.

You can reach me here as well: owen.thompson@prairiegatedistribution.com.

Best,
Owen Thompson
Accounts Receivable
Prairie Gate Distribution</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Prairie Gate Distribution&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;owen.thompson@prairiegatedistribution.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Fresh Root Organics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@freshrootorganics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Prairie Gate Distribution&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Royal Bank of Canada&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;CA18ROYC00044332211009&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;ROYCCAT2&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PGD<span style="color:#b5cea8;">-61024</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;FRO-PO<span style="color:#b5cea8;">-841</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of produce crates&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">7</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">54</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">378</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - produce liners&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">10</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">29</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">290</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Restocking fee reversal adjustment&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">35</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">35</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">703</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">703</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">703</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 67</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@beaconheritagemuseum.com
From: maria.garcia@canvasquillagency.com
Subject: Re: CQA-11890 payment details

Hello AP team,

Following up from our side on invoice CQA-11890 for Beacon Heritage Museum. It was issued on 06.06.2026 against PO BHM-PO-2230, and the due date is 19.07.2026. Right now the payment status is unpaid, and the amount outstanding is EUR 3158.1.

The work on that invoice is:
- Exhibition brochure print production, 3 units at EUR 410 each, line total EUR 1230
- Campaign management for member outreach, 1 unit at EUR 1380, line total EUR 1380

Net total is EUR 2610. VAT is standard: 21% VAT, amount EUR 548.1. Gross total comes to EUR 3158.1.

You can settle it either way, whichever is easier for your accounting process:
1) bank transfer to account holder Canvas &amp; Quill Agency, bank BBVA, IBAN ES9121000418450200056789, BIC BBVAESMMXXX
2) online payment portal: https://billing.canvasquillagency.com/pay

For reference, this note is coming from maria.garcia@canvasquillagency.com. If remittance has already gone out, feel free to ignore this email and, if handy, send the payment confirmation over when you have a sec. Gracias.

Kind regards,
Maria Garcia
Billing
Canvas &amp; Quill Agency</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Canvas &amp; Quill Agency&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;maria.garcia@canvasquillagency.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Beacon Heritage Museum&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@beaconheritagemuseum.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Canvas &amp; Quill Agency&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;BBVA&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;ES9121000418450200056789&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BBVAESMMXXX&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.canvasquillagency.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CQA<span style="color:#b5cea8;">-11890</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;BHM-PO<span style="color:#b5cea8;">-2230</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Exhibition brochure print production&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">410</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1230</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Campaign management for member outreach&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1380</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1380</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2610</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">548.1</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3158.1</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3158.1</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 68</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lina.ahmed@oakterracebusinesspark.com
From: peter.novak@everstoneproperty.com
Subject: Multiple invoices - EPM-27005 and current balance

Hi Lina,

I’m writing with a quick account check for Oak Terrace Business Park because we have two open items showing on our ledger, one older balance and one current invoice.

Invoice EPM-27005
Issued: 24.04.2026
Due: 26.05.2026
PO: OTB-PO-402
Status: partially paid
This one is overdue, and the remaining amount outstanding is EUR 518.9.
Items:
- Grounds maintenance - monthly service: 2 x EUR 340 = EUR 680
- Drainage inspection: 1 x EUR 410 = EUR 410
Totals: net EUR 1090, standard VAT 21%, VAT amount EUR 228.9, gross EUR 1318.9.

Invoice EPM-27049
Issued: 29.06.2026
Due: 27.07.2026
PO: OTB-PO-417
Status: unpaid
Amount outstanding: EUR 183.92
Item:
- Replacement corridor signage: 4 x EUR 38 = EUR 152
Totals: net EUR 152, standard VAT 21%, VAT amount EUR 31.92, gross EUR 183.92.

So the open balance across both invoices is EUR 702.82 in total, seven hundred two euros and eighty-two cents. Payment method is bank transfer. Please send payment to account holder EverStone Property Maintenance, bank ČSOB, IBAN CZ6508000000192000145399, BIC CEKOCZPP.

This email is from peter.novak@everstoneproperty.com in case your team needs the sender matched in your system. If EPM-27005 was split intentionally, that’s completely fine, I just need the timing for the remaining EUR 518.9. A short reply is enough, even just “scheduled”.

Thanks,
Peter Novak
Accounts
EverStone Property Maintenance</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;EverStone Property Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.novak@everstoneproperty.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Oak Terrace Business Park&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Ahmed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.ahmed@oakterracebusinesspark.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;EverStone Property Maintenance&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;ČSOB&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;CZ6508000000192000145399&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;CEKOCZPP&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;EPM<span style="color:#b5cea8;">-27005</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;OTB-PO<span style="color:#b5cea8;">-402</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Grounds maintenance - monthly service&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">340</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">680</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Drainage inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">410</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">410</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1090</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">228.9</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1318.9</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">518.9</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;EPM<span style="color:#b5cea8;">-27049</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;OTB-PO<span style="color:#b5cea8;">-417</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement corridor signage&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">38</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">152</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">152</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">21</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">31.92</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">183.92</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">183.92</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 69</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: james.hill@arbortextiletraders.com
From: elena.popescu@polarrouteshipping.com
Subject: FW: PRS-51207 receipt / settled status

Hi James,

Probably just crossing wires here, but I wanted to send a clean written confirmation for Arbor Textile Traders on invoice PRS-51207.

Invoice PRS-51207 was issued 08.05.2026 and due 05.06.2026. Current payment status is paid, and the amount outstanding is EUR 0.

The billed services were:
Customs clearance - quantity 1, unit price EUR 460, line total EUR 460
Ocean freight documentation - quantity 2, unit price EUR 140, line total EUR 280
Warehouse handling - quantity 4, unit price EUR 72, line total EUR 288

Totals on the invoice were net EUR 1028. VAT treatment was zero-rated, so VAT 0% and VAT amount EUR 0. Gross amount was EUR 1028.

As this account uses portal payment, any review or receipt lookup should be through https://portal.polarrouteshipping.com/payments. No bank transfer details on this one from our side, just the portal.

I know this is not actually a payment request since it already shows settled, but some customers ask for the full invoice facts in one place and I’d rather send that now than have someone dig through old mails later. The sender for your records is elena.popescu@polarrouteshipping.com.

Thanks,
Elena
Billing desk
Polar Route Shipping</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Polar Route Shipping&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.popescu@polarrouteshipping.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Arbor Textile Traders&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;James Hill&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;james.hill@arbortextiletraders.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.polarrouteshipping.com/payments&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PRS<span style="color:#b5cea8;">-51207</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Customs clearance&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">460</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">460</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Ocean freight documentation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">140</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">280</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse handling&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">72</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">288</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1028</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1028</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 70</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@vistarailsystems.com
From: sara.conti@helixforgemfg.com
Subject: Reminder re HFM-82204 and HFM-82176

Hello Finance team,

I’m chasing two invoices for Vista Rail Systems that are still showing open here, one current and one older item that now has an added fee. Sorry to pile both into one email, but it seemed easier than sending two separate notes.

First:
Invoice HFM-82176 | PO VRS-PO-5188 | issued 01.06.2026 | due 06.07.2026
Status: unpaid
Outstanding: EUR 1644.56
Lines:
- Machined bracket assemblies, 12 x EUR 74 = EUR 888
- Dimensional quality audit, 1 x EUR 460 = EUR 460
Totals: net EUR 1348, standard VAT 22%, VAT amount EUR 296.56, gross EUR 1644.56.

Second:
Invoice HFM-82204 | PO VRS-PO-5201 | issued 12.04.2026 | due 19.05.2026
Status: unpaid
This invoice is overdue. Outstanding amount is EUR 1683.6.
Line:
- Replacement gearbox housing, 2 x EUR 690 = EUR 1380
Totals: net EUR 1380, standard VAT 22%, VAT amount EUR 303.6, gross EUR 1683.6.
A late fee applies on this invoice: EUR 58, payable on 16.07.2026.

Combined open amount, including the already-applied fee, is EUR 3386.16 plus the EUR 58 fee item noted above against HFM-82204 if you are paying items separately in your system. If you prefer to clear by bank transfer, please remit to:
Account holder: Helix Forge Manufacturing
Bank: UniCredit
IBAN: IT60X0542811101000000123456
BIC: UNCRITMM

This message is from sara.conti@helixforgemfg.com. If payment has been entered but not yet landed, send me the remittance advice and I’ll stop bugging you :) otherwise I’d appreciate timing on HFM-82204 especially, since that one is already past due from 19.05.2026.

Regards,
Sara Conti
Receivables
Helix Forge Manufacturing</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Helix Forge Manufacturing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.conti@helixforgemfg.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Vista Rail Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@vistarailsystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Helix Forge Manufacturing&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;UniCredit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;IT60X0542811101000000123456&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;UNCRITMM&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HFM<span style="color:#b5cea8;">-82176</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;VRS-PO<span style="color:#b5cea8;">-5188</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Machined bracket assemblies&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">74</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">888</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Dimensional quality audit&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">460</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">460</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1348</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">296.56</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1644.56</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1644.56</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HFM<span style="color:#b5cea8;">-82204</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;VRS-PO<span style="color:#b5cea8;">-5201</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement gearbox housing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">690</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1380</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1380</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">22</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">303.6</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1683.6</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1683.6</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">58</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 71</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: thomas.young@northmeadowpediatrics.com
From: reem.yousef@wellspringclinical.com
Subject: WCE-24019 payment details

Hi Thomas,

Just sending over a payment request for North Meadow Pediatrics for invoice WCE-24019. Sorry if this crosses with something already in your queue.

Invoice WCE-24019, linked to PO NMP-PO-90, was issued on 18.06.2026 and is due on 16.07.2026. Status on our side is unpaid, with USD 1052 outstanding.

Breakdown below:

WCE-24019
- Pediatric exam table servicing — qty 1 at USD 740, line total USD 740
- Blood pressure cuff sets — qty 6 at USD 52, line total USD 312

Totals:
Net USD 1052
VAT not applicable
VAT rate 0%
VAT amount USD 0
Gross USD 1052
Amount currently due: USD 1052

Payment method is bank transfer.
Please remit to:
Account holder: WellSpring Clinical Equipment
Bank: QNB
IBAN: QA58QNBA000000123456789123456
BIC: QNBAQAQA

If you could send the remittance once scheduled, that helps us match it quicker. Total due is USD 1052 (one thousand fifty-two dollars).

Best,
Reem Yousef
Billing
reem.yousef@wellspringclinical.com
WellSpring Clinical Equipment</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;WellSpring Clinical Equipment&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;reem.yousef@wellspringclinical.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;North Meadow Pediatrics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Thomas Young&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;thomas.young@northmeadowpediatrics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;WellSpring Clinical Equipment&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;QNB&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;QA58QNBA000000123456789123456&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;QNBAQAQA&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;WCE<span style="color:#b5cea8;">-24019</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;NMP-PO<span style="color:#b5cea8;">-90</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Pediatric exam table servicing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">740</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">740</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Blood pressure cuff sets&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">52</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">312</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1052</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1052</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1052</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 72</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: yara.saeed@monarchestatesgroup.com
From: henry.foster@argentledger.com
Subject: Re: ALA-9072 outstanding balance

Hi Yara,

A quick follow-up on the remaining balance for Monarch Estates Group.

Invoice ALA-9072 was issued 10.05.2026 against PO MEG-PO-3312 and fell due on 09.06.2026, so it is now overdue. The invoice status is partially paid, and the amount still outstanding is GBP 940.

The original billing was:
Audit services for rental income accounts, quantity 1, unit price GBP 2140, line total GBP 2140. Supporting schedules review, quantity 1, unit price GBP 560, line total GBP 560.

Net amount was GBP 2700, VAT at the standard rate of 20% was GBP 540, giving a gross total of GBP 3240.

You can settle this either way:
- online at https://pay.argentledger.com
- or by bank transfer to Account Holder Argent Ledger Advisory, Standard Bank, IBAN ZA21SBZA0510010001234567, BIC SBZAZAJJ

If useful, the remaining GBP 940 is nine hundred forty pounds. Please let me know once paid and I’ll have it marked off.

Regards,
Henry Foster
Accounts
henry.foster@argentledger.com
Argent Ledger Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Argent Ledger Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;henry.foster@argentledger.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Monarch Estates Group&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Saeed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.saeed@monarchestatesgroup.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Argent Ledger Advisory&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Standard Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;ZA21SBZA0510010001234567&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;SBZAZAJJ&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.argentledger.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;ALA<span style="color:#b5cea8;">-9072</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;MEG-PO<span style="color:#b5cea8;">-3312</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Audit services for rental income accounts&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">2140</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">2140</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Supporting schedules review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">560</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">560</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2700</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">540</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3240</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">940</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 73</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ap@grandpierhospitality.com
From: claire.lefebvre@maplehallevents.com
Subject: MHE-66042 and additional invoice for payment

Hello AP team,

I’m writing about two open invoices for Grand Pier Hospitality. One is already overdue and one is still within terms, so I’ve listed both cleanly below because our statements have been a bit messy this month.

Invoice MHE-66042
Issued: 02.05.2026
Due: 31.05.2026
PO: GPH-PO-501
Status: unpaid
This one is overdue, with GBP 3108 outstanding.
Items:
- Venue rental - breakout hall | qty 1 | GBP 1950 each | line total GBP 1950
- AV technician support | qty 2 | GBP 320 each | line total GBP 640
Totals:
Net GBP 2590
VAT standard, 20%
VAT amount GBP 518
Gross GBP 3108
A late fee applies on this invoice already: GBP 72.4, payable on 11.07.2026.

Invoice MHE-66091
Issued: 28.06.2026
Due: 22.07.2026
Status: unpaid
Amount outstanding: GBP 422.4
Items:
- Event staffing - ushers | qty 4 | GBP 88 each | line total GBP 352
Totals:
Net GBP 352
VAT standard, 20%
VAT amount GBP 70.4
Gross GBP 422.4

Payment method for these is via portal only:
https://portal.maplehallevents.com/pay

Combined outstanding across both invoices is GBP 3530.4, and the late fee amount is separate at GBP 72.4 payable on 11.07.2026. If you can process both in the same run, great; if not, even a note back helps. Thanks.

Kind regards,
Claire Lefebvre
Accounts Receivable
claire.lefebvre@maplehallevents.com
Maple Hall Event Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Maple Hall Event Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;claire.lefebvre@maplehallevents.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Grand Pier Hospitality&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ap@grandpierhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.maplehallevents.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MHE<span style="color:#b5cea8;">-66042</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;GPH-PO<span style="color:#b5cea8;">-501</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Venue rental - breakout hall&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1950</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1950</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;AV technician support&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">320</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">640</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2590</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">518</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">3108</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">3108</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">72.4</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;MHE<span style="color:#b5cea8;">-66091</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;GBP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Event staffing - ushers&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">88</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">352</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">352</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">70.4</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">422.4</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">422.4</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 74</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ruby.adams@cloverstreetconvenience.com
From: diego.morales@harborshelfwholesale.com
Subject: FW: HSW-11487 remittance?

Hi Ruby,

Following up on invoice HSW-11487 for Clover Street Convenience — maybe it is already lined up, not sure, but I wanted to send the full detail again so nothing gets lost.

Invoice HSW-11487 / PO CSC-PO-770
issued 17.06.2026
payable by 14.07.2026
status: unpaid
open amount: USD 860

Items were:
Bulk order of beverage carriers, qty 8, unit price USD 34, line total USD 272
Packaging materials - receipt rolls, qty 12, unit price USD 27, line total USD 324
Store cleaning consumables, qty 6, unit price USD 44, line total USD 264

Totals, just to keep it all in one place:
net USD 860
VAT not applicable
VAT rate 0%
VAT amount USD 0
gross USD 860

Please pay by bank transfer to:
Account holder: Harbor Shelf Wholesale
Bank: Banco Santander México
IBAN: MX74BSMX00012345678901
BIC: BSMXMXMM

USD 860 remains due, eight hundred sixty dollars all in. If your team has already sent it today, ignore me — our inbox lags sometimes. Gracias.

Regards,
Diego Morales
Receivables
Diego
Diego.morales@harborshelfwholesale.com
Harbor Shelf Wholesale</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Shelf Wholesale&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.morales@harborshelfwholesale.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Clover Street Convenience&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ruby Adams&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ruby.adams@cloverstreetconvenience.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Shelf Wholesale&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Banco Santander México&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;MX74BSMX00012345678901&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BSMXMXMM&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;HSW<span style="color:#b5cea8;">-11487</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CSC-PO<span style="color:#b5cea8;">-770</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Bulk order of beverage carriers&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">8</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">34</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">272</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Packaging materials - receipt rolls&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">27</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">324</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Store cleaning consumables&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">6</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">44</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">264</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">860</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">860</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">860</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 75</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sienna.price@willowharbordistillery.com
From: tariq.ali@northlightbrandworks.com
Subject: Re: NBW-48002 remaining balance

Hi Sienna,

Hope you’re well. I’m chasing the balance still open for Willow Harbor Distillery on invoice NBW-48002.

Invoice NBW-48002 was issued on 22.04.2026 under PO WHD-PO-220, with a due date of 01.06.2026. It is now overdue. Current status is partially paid, and the remaining amount outstanding is EUR 600.

For reference, the billed work was:

NBW-48002
- Label redesign concept work — quantity 1, unit price EUR 1320, line total EUR 1320
- Print production supervision — quantity 2, unit price EUR 340, line total EUR 680

Totals on the invoice were:
Net EUR 2000
VAT standard at 20%
VAT amount EUR 400
Gross EUR 2400

Payment is by bank transfer to the following account:
Account holder: Northlight Brand Works
Bank: HSBC
IBAN: GB18MIDL40051512345678
BIC: MIDLGB22

The only amount still to settle is EUR 600, six hundred euros. If it has already been sent, please disregard this nudge and, if handy, send over the remittance advice so we can reconcile it. Thanks.

Best regards,
Tariq Ali
Finance
tariq.ali@northlightbrandworks.com
Northlight Brand Works</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Northlight Brand Works&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.ali@northlightbrandworks.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Willow Harbor Distillery&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sienna Price&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sienna.price@willowharbordistillery.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Northlight Brand Works&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;HSBC&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;GB18MIDL40051512345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;MIDLGB22&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;NBW<span style="color:#b5cea8;">-48002</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;WHD-PO<span style="color:#b5cea8;">-220</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Label redesign concept work&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1320</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1320</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Print production supervision&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">340</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">680</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2000</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">400</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2400</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">600</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 76</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@larkspurretailparks.com
From: julia.schmidt@primegridbuilding.com
Subject: PBS-77351 payment request

Hello AP team,

Just sending over a payment request for Larkspur Retail Parks re invoice PBS-77351. I think this may already be in your queue, but I wanted to flag the details clearly so it doesn&#39;t get missed.

Invoice PBS-77351 | issued 07.06.2026 | due 25.07.2026 | status unpaid
PO reference: LRP-PO-1603
Currency: EUR

Fire alarm inspection ............ qty 1 x EUR 860 = EUR 860
Replacement emergency signage .... qty 5 x EUR 39 = EUR 195

Net: EUR 1055
VAT: standard VAT 19% = EUR 200.45
Gross total: EUR 1255.45
Outstanding: EUR 1255.45

For payment, this one is to be settled through our payment portal only:
https://billing.primegridbuilding.com/pay

Please make sure the remittance is matched against PBS-77351. Total due is EUR 1255.45, one thousand two hundred fifty-five euro and 45 cents. If anything on the line breakdown looks off, send me a note and I&#39;ll check it from our side.

Best,
Julia Schmidt
Billing
PrimeGrid Building Solutions</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;PrimeGrid Building Solutions&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;julia.schmidt@primegridbuilding.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Larkspur Retail Parks&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@larkspurretailparks.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://billing.primegridbuilding.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;PBS<span style="color:#b5cea8;">-77351</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;LRP-PO<span style="color:#b5cea8;">-1603</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Fire alarm inspection&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">860</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">860</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Replacement emergency signage&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">5</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">39</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">195</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1055</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">200.45</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1255.45</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1255.45</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 77</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lily.cooper@mossbrookinteriors.com
From: andrei.iliev@terrawavetransport.com
Subject: Re: TWT-21964 and other open invoice

Hi Lily,

A quick follow-up from our side for Mossbrook Interiors — there are two open amounts showing, one of them already overdue, sorry to chase.

Invoice TWT-21964 was dated 01.05.2026 and due 07.06.2026. Status is unpaid and it is overdue. PO on that one is MBI-PO-3108. It covers Freight forwarding - upholstery materials, quantity 1 at EUR 1640, line total EUR 1640, plus Pallet storage, quantity 4 at EUR 58, line total EUR 232. Net is EUR 1872. VAT 0%, zero-rated VAT, VAT amount EUR 0. Gross is EUR 1872. Amount outstanding is EUR 1872. A late fee applies already: EUR 39.6, payable on 14.07.2026.

Invoice TWT-22011 was dated 24.06.2026 and due 18.07.2026. Status unpaid. It is for Regional delivery surcharge, quantity 2 at EUR 66, line total EUR 132. Net EUR 132. VAT 0%, VAT amount EUR 0. Gross EUR 132. Outstanding EUR 132.

So the open invoice balance is EUR 2004, and with the applied fee on TWT-21964 the total payable showing is EUR 2043.6.

You can pay either way:
Portal: https://pay.terrawavetransport.com
Bank transfer:
Account holder: TerraWave Transport
Bank: UniCredit Bulbank
IBAN: BG18UNCR70001512345678
BIC: UNCRBGSF

If you&#39;ve already sent one of these, pls ignore my email and just send the remittance advice.

Regards,
Andrei Iliev
Accounts Receivable
TerraWave Transport</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;TerraWave Transport&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrei.iliev@terrawavetransport.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Mossbrook Interiors&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lily Cooper&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lily.cooper@mossbrookinteriors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;both&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;TerraWave Transport&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;UniCredit Bulbank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;BG18UNCR70001512345678&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;UNCRBGSF&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://pay.terrawavetransport.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;TWT<span style="color:#b5cea8;">-21964</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;MBI-PO<span style="color:#b5cea8;">-3108</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Freight forwarding - upholstery materials&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1640</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1640</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Pallet storage&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">4</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">58</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">232</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1872</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1872</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1872</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">39.6</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;TWT<span style="color:#b5cea8;">-22011</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Regional delivery surcharge&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">66</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">132</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">132</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;zero_rated&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">132</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">132</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 78</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mason.turner@crownliftequipment.com
From: irina.stoica@axismetalfab.com
Subject: AMF-55028 due for payment

Hi Mason,

Can you check invoice AMF-55028 for CrownLift Equipment when you have a sec. I know month-end gets messy.

Invoice header:
AMF-55028
Issued: 19.06.2026
Due: 17.07.2026
PO: CLE-PO-901
Currency: EUR
Status: unpaid

Items
- Laser-cut steel brackets — 12 units at EUR 42 each, line total EUR 504
- Welded frame subassemblies — 3 units at EUR 310 each, line total EUR 930

Totals
Net amount: EUR 1434
Standard VAT 19%: EUR 272.46
Gross amount: EUR 1706.46
Amount outstanding: EUR 1706.46

Please arrange payment by bank transfer only, under invoice reference AMF-55028:
Account holder: Axis Metal Fabrication
Bank: Banca Transilvania
IBAN: RO49BTRL12345678901234
BIC: BTRLRO22

Gross due is EUR 1706.46, one thousand seven hundred six euro and 46 cents. If your AP side needs the PDF resent, let me know, no problem.

Thanks,
Irina
Finance desk
Axis Metal Fabrication</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Axis Metal Fabrication&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;irina.stoica@axismetalfab.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;CrownLift Equipment&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mason Turner&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mason.turner@crownliftequipment.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Axis Metal Fabrication&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Banca Transilvania&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;RO49BTRL12345678901234&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;BTRLRO22&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;AMF<span style="color:#b5cea8;">-55028</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;CLE-PO<span style="color:#b5cea8;">-901</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Laser-cut steel brackets&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">12</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">42</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">504</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Welded frame subassemblies&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">3</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">310</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">930</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">1434</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">19</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">272.46</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">1706.46</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">1706.46</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 79</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accountspayable@sunrisewomenshealth.com
From: ji.eun.park@crescentpathlabs.com
Subject: FW: CPL-41075 outstanding balance

Hello team,

Following up on invoice CPL-41075 for Sunrise Women&#39;s Health. We received a partial payment already, thank you, but there is still an open balance sitting on the account and it is past due from 22.05.2026.

A bit messy below, sorry:

CPL-41075 / dated 09.04.2026 / due 22.05.2026 / status partially paid
PO SWH-PO-120
USD invoice

Hormone panel lab testing - qty 7 @ USD 115 = USD 805
Specimen transport - qty 2 @ USD 48 = USD 96

Net amount was USD 901.
VAT not applicable. VAT rate 0 and VAT amount USD 0.
Gross total USD 901.
Amount still outstanding: USD 201.

Please arrange the remaining payment through our portal:
https://portal.crescentpathlabs.com/pay

If payment has already been submitted, could you send the confirmation when convenient? We&#39;re only chasing the remaining USD 201 here, not the full original amount again. Thanks for checking, and apologies for the extra nudge.

Best regards,
Ji-Eun Park
Billing Support
Crescent Path Lab Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Crescent Path Lab Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;ji.eun.park@crescentpathlabs.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;Sunrise Women&#<span style="color:#b5cea8;">39</span>;s Health&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accountspayable@sunrisewomenshealth.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;payment_portal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#ce9178;">&quot;https://portal.crescentpathlabs.com/pay&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;CPL<span style="color:#b5cea8;">-41075</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;SWH-PO<span style="color:#b5cea8;">-120</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.04</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;USD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Hormone panel lab testing&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">7</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">115</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">805</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Specimen transport&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">48</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">96</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">901</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;not_applicable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">0</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">901</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;partially_paid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">201</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 80</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nadia.rahman@blueferninsurance.com
From: martin.kovac@oakridgefiduciary.com
Subject: OFS-19224 payment reminder and open balance summary

Hi Nadia,

I&#39;m writing with a quick but complete summary of the two open invoices on the BlueFern Insurance Brokers account. One is already overdue and carries an applied fee; the second is still within its stated payment term.

First, invoice OFS-19224. It was issued on 15.05.2026 and due on 13.06.2026. Status is unpaid, and it is overdue. PO reference is BFI-PO-451. The line details are: Trust account reconciliation, quantity 1 at EUR 1480, line total EUR 1480; Compliance documentation review, quantity 1 at EUR 690, line total EUR 690. Net amount is EUR 2170. Standard VAT 20% is EUR 434. Gross amount is EUR 2604. Amount outstanding remains EUR 2604. A late fee applies on this invoice in the amount of EUR 46, payable on 12.07.2026.

Second, invoice OFS-19263. It was issued on 26.06.2026 and is due on 23.07.2026. Status is unpaid. This one covers Board governance memo, quantity 1 at EUR 520, line total EUR 520. Net amount is EUR 520. Standard VAT 20% is EUR 104. Gross amount is EUR 624. Amount outstanding is EUR 624.

Across the two invoices, the open invoice value is EUR 3228. Including the applied fee on OFS-19224, the current amount payable is EUR 3274.

Please settle by bank transfer to:
Account holder: Oakridge Fiduciary Services
Bank: Raiffeisen Bank
IBAN: AT483200000012345864
BIC: RLNWATWW

If useful, reply and I can resend copies right away — our files get kicked back sometimes for silly formatting reasons, so no worries if that&#39;s the hold-up.

Kind regards,
Martin Kovac
Client Accounts
Oakridge Fiduciary Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;vendor&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;vendorName&quot;</span>: <span style="color:#ce9178;">&quot;Oakridge Fiduciary Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;vendorEmail&quot;</span>: <span style="color:#ce9178;">&quot;martin.kovac@oakridgefiduciary.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;customer&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;customerCompany&quot;</span>: <span style="color:#ce9178;">&quot;BlueFern Insurance Brokers&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia Rahman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.rahman@blueferninsurance.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;paymentDetails&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;paymentMethod&quot;</span>: <span style="color:#ce9178;">&quot;bank_transfer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;bankDetails&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;accountHolder&quot;</span>: <span style="color:#ce9178;">&quot;Oakridge Fiduciary Services&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bankName&quot;</span>: <span style="color:#ce9178;">&quot;Raiffeisen Bank&quot;</span>,
      <span style="color:#9cdcfe;">&quot;iban&quot;</span>: <span style="color:#ce9178;">&quot;AT483200000012345864&quot;</span>,
      <span style="color:#9cdcfe;">&quot;bic&quot;</span>: <span style="color:#ce9178;">&quot;RLNWATWW&quot;</span>
    },
    <span style="color:#9cdcfe;">&quot;paymentPortalUrl&quot;</span>: <span style="color:#dcdcaa;">null</span>
  },
  <span style="color:#9cdcfe;">&quot;invoices&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;OFS<span style="color:#b5cea8;">-19224</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#ce9178;">&quot;BFI-PO<span style="color:#b5cea8;">-451</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.05</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Trust account reconciliation&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">1480</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">1480</span>
        },
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Compliance documentation review&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">690</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">690</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">2170</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">434</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">2604</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">2604</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#b5cea8;">46</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;invoiceNumber&quot;</span>: <span style="color:#ce9178;">&quot;OFS<span style="color:#b5cea8;">-19263</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;poNumber&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;invoiceDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;dueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currency&quot;</span>: <span style="color:#ce9178;">&quot;EUR&quot;</span>,
      <span style="color:#9cdcfe;">&quot;lineItems&quot;</span>: [
        {
          <span style="color:#9cdcfe;">&quot;description&quot;</span>: <span style="color:#ce9178;">&quot;Board governance memo&quot;</span>,
          <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
          <span style="color:#9cdcfe;">&quot;unitPrice&quot;</span>: <span style="color:#b5cea8;">520</span>,
          <span style="color:#9cdcfe;">&quot;lineTotal&quot;</span>: <span style="color:#b5cea8;">520</span>
        }
      ],
      <span style="color:#9cdcfe;">&quot;netAmount&quot;</span>: <span style="color:#b5cea8;">520</span>,
      <span style="color:#9cdcfe;">&quot;vatTreatment&quot;</span>: <span style="color:#ce9178;">&quot;standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;vatRate&quot;</span>: <span style="color:#b5cea8;">20</span>,
      <span style="color:#9cdcfe;">&quot;vatAmount&quot;</span>: <span style="color:#b5cea8;">104</span>,
      <span style="color:#9cdcfe;">&quot;grossAmount&quot;</span>: <span style="color:#b5cea8;">624</span>,
      <span style="color:#9cdcfe;">&quot;paymentStatus&quot;</span>: <span style="color:#ce9178;">&quot;unpaid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;amountOutstanding&quot;</span>: <span style="color:#b5cea8;">624</span>,
      <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeApplies&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
      <span style="color:#9cdcfe;">&quot;lateFeeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>
