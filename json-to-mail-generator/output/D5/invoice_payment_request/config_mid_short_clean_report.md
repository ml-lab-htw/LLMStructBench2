# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_short_clean` |
| **tier_name** | |
| `tier_name` | `Mid Short Clean Configuration` |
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
| `e_tone` | `1` |
| `e_length` | `2` |
| `e_structure` | `1` |
| `p_noise` | `0` |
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
Subject: Payment reminder - invoice NSF-2606-184

Hello AP team,

This is a reminder regarding invoices for Aurelia Property Holdings.

Invoice NSF-2606-184 | PO PO-78431 | issued 04.05.2026 | due 17.06.2026 | status unpaid | outstanding EUR 1662 | overdue
HVAC maintenance - June service visit: 2 x EUR 420 = EUR 840
Replacement air filters: 8 x EUR 32.5 = EUR 260
Emergency call-out labor: 1 x EUR 285 = EUR 285
Net EUR 1385 | VAT 20% EUR 277 | Gross EUR 1662
A late fee applies: EUR 48.5, payable on 20.07.2026.

Invoice NSF-2606-201 | issued 13.06.2026 | due 05.07.2026 | status unpaid | outstanding EUR 828
Electrical inspection of common areas: 1 x EUR 690 = EUR 690
Net EUR 690 | VAT 20% EUR 138 | Gross EUR 828

Please pay by bank transfer to account holder NorthSpan Facilities Group, Barclays, IBAN GB12BARC20201544321098, BIC BARCGB22.

Best regards,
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

Just following up on invoice HLF-44791 for Maple Ridge Imports. It was issued on 11.05.2026 against PO MRI-PO-2208 and was due on 09.06.2026, so the remaining balance is now overdue. The invoice status is partially paid, with USD 1245 still outstanding from the gross total of USD 3045.

Breakdown: Freight forwarding - Shenzhen to Los Angeles, 1 x USD 2350 = USD 2350; Customs clearance handling, 1 x USD 410 = USD 410; Warehouse handling, 3 x USD 95 = USD 285. Net USD 3045. VAT not applicable, VAT 0% and VAT amount 0. Gross USD 3045.

Please settle through our payment portal: https://pay.harborlinefreight.com/invoices

Thanks,
Liam O&#39;Connor
Collections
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

Please see the current invoice position for Valewood Packaging Ltd.

Invoice IPW-10377
Issued: 28.05.2026
Due: 16.07.2026
PO: VP-PO-6114
Status: unpaid
Outstanding: EUR 2698.92
Items:
- Machine calibration service — 2 x EUR 780 = EUR 1560
- Spare spindle bearings — 6 x EUR 118 = EUR 708
Totals: net EUR 2268, VAT 19% EUR 430.92, gross EUR 2698.92.

Invoice IPW-10402
Issued: 23.04.2026
Due: 29.05.2026
PO: VP-PO-6190
Status: paid
Outstanding: EUR 0
Item:
- Quality audit of forming line — 1 x EUR 1250 = EUR 1250
Totals: net EUR 1250, VAT 19% EUR 237.5, gross EUR 1487.5.

Payment can be made either by bank transfer to Ironcrest Precision Works, Deutsche Bank, IBAN DE44500105175407324931, BIC DEUTDEFF, or via https://billing.ironcrestprecision.com/pay

Kind regards,
Nina Petrov
Billing Team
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
Subject: FW: CMS-88214 and another open invoice

Hi Daniel,

Quick note re Westhaven Family Clinic.

CMS-88214, PO WF-3098, issued 28.04.2026, due 15.06.2026, status unpaid, amount outstanding EUR 1768 - this one is overdue.
Items were: Sterile examination gloves - bulk cartons, 12 x EUR 48 = EUR 576; Disposable syringe packs, 10 x EUR 64 = EUR 640; Diagnostic swab kits, 6 x EUR 92 = EUR 552.
Net EUR 1768, zero-rated VAT, VAT 0%, VAT amount 0, gross EUR 1768.
A late fee applies: EUR 36, due on 18.07.2026.

Also open: CMS-88302, issued 10.06.2026, due 24.07.2026, status unpaid, outstanding EUR 540.
Autoclave servicing, 1 x EUR 540 = EUR 540.
Net EUR 540, zero-rated VAT, VAT 0%, VAT amount 0, gross EUR 540.

Please pay by bank transfer to Cedarbrook Medical Supply, HSBC UK, IBAN GB98HBUK40201577894561, BIC HBUKGB4B.

Regards,
Aisha Khan
Accounts Receivable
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
Subject: BAA-2607-55 payment link

Hello Accounts team,

A quick note regarding Solstice Renewables PLC and invoice BAA-2607-55. This invoice was issued on 18.06.2026 under PO SR-PO-9042 and is due on 26.07.2026. Current status is partially paid, with GBP 1240 still outstanding.

Services billed were Quarterly compliance review, 1 x GBP 1850 = GBP 1850, and Internal control testing, 1 x GBP 920 = GBP 920. Net GBP 2770, VAT 20% GBP 554, gross GBP 3324.

Please complete payment through the portal here: https://portal.bramwellaudit.com/payments

Kind regards,
Oliver Bennett
Finance Team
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
Subject: Invoice SBE-60431 due 12 Jul 2026

Hi Kenji,

This is a payment request regarding invoice SBE-60431 for Regency Harbor Suites. PO reference RHS-PO-2119, issued 03.06.2026 and due 12.07.2026.

Invoice SBE-60431
Description                     Qty   Unit Price   Line Total
Reception catering              1     GBP 2250     GBP 2250
Event staffing                  6     GBP 102      GBP 612
Net: GBP 2862
VAT treatment: standard, VAT 20%, VAT amount GBP 572.4
Gross total: GBP 3434.4
Status: unpaid
Outstanding: GBP 3434.4

Please settle this via our payment portal: https://billing.starlinebanquet.com/pay

Best regards,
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
Subject: Re: NOS-33018 payment record

Hello AP team,

A quick note on invoice NOS-33018 for Village Pantry Group. It was issued on 28.04.2026, due 27.05.2026, under PO VPG-PO-703. The items were 12 x paper napkins at USD 28 = USD 336, and 10 x packaging materials - sandwich wraps at USD 33 = USD 330. Net USD 666; VAT not applicable, VAT 0%, VAT amount USD 0; gross USD 666. Status is paid and the outstanding balance is USD 0.

For your file, payment method on our side is bank transfer. Account holder: North Orchard Supply House. Bank: Bank of New Zealand. IBAN: NZ62BNZC010012345678900. BIC: BKNZNZ22.

Regards,
Adrian Lee
Billing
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
Subject: VTC-77014 and additional invoice details

Hi Samuel,

I’m following up on two invoices for Harbor Glen Vineyards.

Invoice VTC-77014
Issued: 16.05.2026 | Due: 15.06.2026 | PO: HGV-PO-499
Status: partially paid | Amount still outstanding: EUR 806
Items:
- Campaign management for tasting season — 1 x EUR 1760 = EUR 1760
- Bottle neck-tag print production — 4 x EUR 135 = EUR 540
Net EUR 2300
VAT treatment: standard
VAT 22% = EUR 506
Gross EUR 2806
This invoice is overdue, with the due date 15.06.2026.

Invoice VTC-77045
Issued: 20.06.2026 | Due: 26.07.2026 | PO: HGV-PO-503
Status: unpaid | Amount outstanding: EUR 439.2
Items:
- Point-of-sale poster adaptation — 2 x EUR 180 = EUR 360
Net EUR 360
VAT treatment: standard
VAT 22% = EUR 79.2
Gross EUR 439.2

You can pay either by bank transfer or via portal:
Account holder: Vivid Trail Creative Partners
Bank: Intesa Sanpaolo
IBAN: IT23P0306909606100000123456
BIC: BCITITMM
Portal: https://pay.vividtrailcreative.com

Thanks,
Alessia Ricci
Finance Team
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
Subject: CFE-12866 due 09.07.2026

Hi Sophie,

Please find the payment request for Elmwood Commercial Estates, invoice CFE-12866. Issued 12.06.2026, due 09.07.2026. Boiler maintenance service: 1 at USD 980, total USD 980. Replacement pressure valves: 3 at USD 74, total USD 222. Net amount USD 1202. VAT not applicable, VAT 0%, VAT amount USD 0. Gross amount USD 1202. Status: unpaid. Amount outstanding: USD 1202.

Please pay by bank transfer to CrownPoint Facilities Engineering, Ecobank, IBAN GH41ECOB1234567890123456, BIC ECOCGHAC.

Kind regards,
Michael Owusu
Accounts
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
Subject: Reminder: SHT-44508 past due

Hello AP team,

This is a reminder for Auric Office Furnishings regarding invoice SHT-44508, PO AOF-PO-1022. The invoice date was 30.04.2026 and the due date was 29.05.2026. Current status is unpaid, and the amount outstanding is EUR 1662.

Line summary:
Regional freight service, 2 x EUR 690 = EUR 1380
Warehouse handling, 3 x EUR 94 = EUR 282
Net EUR 1662
VAT treatment: zero-rated VAT, VAT 0%, VAT amount EUR 0
Gross EUR 1662

This invoice is overdue as of the due date 29.05.2026. A late fee applies already: EUR 34.5, payable on 23.07.2026.

Please make payment through the portal only: https://portal.swiftharbortransport.com/pay

Regards,
Mila Jovanovic
Billing Desk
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
Subject: Invoice BTD-90731 due 19 Jul 2026

Hi Maya,

This is a payment request regarding invoice BTD-90731 for Titan Agro Machinery, linked to PO TAM-PO-610. The invoice was issued on 23.06.2026 and is due on 19.07.2026. Status is unpaid, with EUR 2446.47 outstanding.

Invoice BTD-90731
Description                          Qty   Unit     Total
Precision die maintenance             1   EUR 1340  EUR 1340
Hardened guide pins                   8   EUR 58    EUR 464
Tolerance inspection report           1   EUR 185   EUR 185
Net: EUR 1989 | VAT standard 23%: EUR 457.47 | Gross: EUR 2446.47

Please pay by bank transfer to account holder Blackridge Tool &amp; Die, AIB, IBAN IE47AIBK93115287654321, BIC AIBKIE2D.

Best regards,
Eoin Gallagher
Accounts Receivable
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

A quick follow-up on invoice SPD-55281 for Cedar Grove Health Network, PO CGH-PO-188. It was dated 25.05.2026 and due on 22.06.2026, and it is now overdue. Current status is partially paid, with USD 242 still outstanding.

The invoice covered Lab testing - metabolic panel, quantity 6 at USD 122 each, line total USD 732, and Specimen pickup service, quantity 2 at USD 55 each, line total USD 110. Net was USD 842; VAT not applicable, VAT 0% and VAT amount USD 0; gross total USD 842.

A late fee applies: USD 24.4, payable on 24.07.2026. You can pay either by bank transfer to Sterling Path Diagnostics, Attijariwafa Bank, IBAN MA6401151900000123456789012, BIC BCMAMAMC, or through https://billing.sterlingpathdx.com/pay.

Regards,
Amina
Billing Team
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
Subject: PRA-21005 payment reminder

Hello AP team,

Please review the outstanding balance for Harborline Trustees Ltd.

Invoice PRA-21005
PO: HTL-PO-902
Issued: 14.04.2026
Due: 18.05.2026
Status: unpaid
Amount outstanding: GBP 3720
This invoice is overdue.

Items:
- Enterprise risk assessment — 1 x GBP 2420 = GBP 2420
- Governance workshop preparation — 1 x GBP 680 = GBP 680

Totals:
Net GBP 3100
VAT standard 20%: GBP 620
Gross GBP 3720

Please remit by bank transfer to account holder Pinnacle Risk &amp; Advisory, bank Santander UK, IBAN GB09ABBY09012644556677, BIC ABBYGB2L.

Kind regards,
George Mills
Finance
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

Just sending over the payment details for invoice LCC-68394 for Northshore Business Hotels. It was issued 10.06.2026 against PO NBH-PO-412 and is due on 08.07.2026. Status is unpaid and the outstanding amount is EUR 3050.4.

Breakdown: Venue rental for training seminar, 1 at EUR 2100, total EUR 2100; Coffee service, 2 at EUR 190, total EUR 380. Net amount EUR 2480, standard VAT 23% is EUR 570.4, gross total EUR 3050.4.

Please settle via our payment portal only: https://pay.lakesideconference.com.

Thanks,
Ines Martins
Accounts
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
Subject: Re: RWT-44861 remaining balance

Hi Oliver,

I’m following up on invoice RWT-44861 for Pecan Trail Supermarket, under PO PTS-PO-622. The invoice date was 22.05.2026 and the due date was 20.06.2026, so it is now overdue. Status shows partially paid, with EUR 235.66 still outstanding.

The billed items were: Bulk order of shelf-edge labels, qty 10 at EUR 29 each, line total EUR 290; and Cleaning consumables, qty 8 at EUR 46 each, line total EUR 368. Net amount was EUR 658. Standard VAT 27% came to EUR 177.66, bringing the gross invoice total to EUR 835.66.

A late fee applies on this balance: EUR 18.25, due by 15.07.2026. Please arrange payment by bank transfer to account holder RiverPort Wholesale Traders at OTP Bank, IBAN HU42117730161111101800000000, BIC OTPVHUHB.

Regards,
Daniela Ilic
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
Subject: Payment request for invoice ELD-50118

Hello Accounts Payable,

This is a reminder regarding invoices for Silver Oak Publishers.

Invoice ELD-50118 | PO SOP-PO-1017 | issued 04.05.2026 | due 02.06.2026 | status unpaid | amount outstanding USD 2160
Book cover redesign — qty 1 × USD 1540 = USD 1540
Print production coordination — qty 1 × USD 620 = USD 620
Net USD 2160 | VAT not applicable, VAT 0%, VAT amount USD 0 | Gross USD 2160
This invoice is overdue as of 02.06.2026.

Invoice ELD-50163 | PO SOP-PO-1032 | issued 16.06.2026 | due 11.07.2026 | status unpaid | amount outstanding USD 520
Catalog layout adaptation — qty 2 × USD 260 = USD 520
Net USD 520 | VAT not applicable, VAT 0%, VAT amount USD 0 | Gross USD 520

Total currently outstanding across both invoices: USD 2680.
Payment can be made by bank transfer or via https://portal.emberlanedesign.com/pay.
Bank details: account holder Ember Lane Design House, Banque Misr, IBAN EG380019000500000000263180002, BIC BMISEGCX.

Best regards,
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
Subject: Invoice BRF-74102 payment confirmation

Hi Ahmed,

For Harbor Square Offices, I’m sending the full payment status for invoice BRF-74102. It was issued on 27.04.2026 against PO HSO-PO-607 and was due on 24.05.2026. The current status is paid, with amount outstanding USD 0.

Items were: Electrical inspection, quantity 1 at USD 640, line total USD 640; Replacement circuit breakers, quantity 6 at USD 38, line total USD 228. Net amount USD 868. VAT not applicable, VAT 0%, VAT amount USD 0. Gross amount USD 868.

If you need the remittance copy matched on your side, payment by bank transfer was to account holder Beacon Ridge Facilities at Bank of Alexandria, IBAN EG800033000100000012345678901, BIC ALEXEGCX.

Regards,
Nora Murphy
Billing Team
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
Subject: Re: SLF-88031 outstanding balance

Hello AP team,

Please see the current balance details for Tidal Craft Imports.

Invoice SLF-88031
PO TCI-PO-740 | invoice date 18.05.2026 | due 16.06.2026
Status: partially paid | outstanding: EUR 654
Lines:
- Freight forwarding - ceramics shipment, 1 x EUR 1880 = EUR 1880
- Customs clearance, 1 x EUR 390 = EUR 390
- Warehouse handling, 2 x EUR 92 = EUR 184
Net EUR 2454 | zero-rated VAT, VAT 0%, VAT amount EUR 0 | Gross EUR 2454
This balance is overdue from 16.06.2026.

Invoice SLF-88076
PO TCI-PO-752 | invoice date 29.06.2026 | due 21.07.2026
Status: unpaid | outstanding: EUR 95
Lines:
- Documentation amendment fee, 1 x EUR 95 = EUR 95
Net EUR 95 | zero-rated VAT, VAT 0%, VAT amount EUR 0 | Gross EUR 95

Total outstanding is EUR 749. Please pay through our portal only: https://pay.summitlanefreight.com.

Thanks,
Pablo
Accounts Receivable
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
Subject: RIP-62350 due on 06.07.2026

Hi Henry,

Quick note for Beacon Quarry Equipment on invoice RIP-62350, PO BQE-PO-519. Issued 05.06.2026 and due 06.07.2026, status unpaid, amount outstanding EUR 1092.24.

Items: Hydraulic hose assemblies, 6 at EUR 84, total EUR 504; Bearing replacement set, 3 at EUR 128, total EUR 384. Net EUR 888. Standard VAT applies: VAT 23%, VAT amount EUR 204.24, gross EUR 1092.24.

Please settle by bank transfer to account holder RedForge Industrial Parts, mBank, IBAN PL27114020040000300201355387, BIC BREXPLPWMBK.

Best,
Marta Zielinska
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
Subject: Payment follow-up for NBS-31044 and current balance

Hi Elliot,

I’m following up on two open invoices for Harbor Children&#39;s Clinic.

Invoice NBS-31044, PO HCC-PO-311, was issued on 15.04.2026 and was due on 17.05.2026. Status is unpaid and the amount outstanding is USD 1050. Line details: Infusion pump servicing, quantity 2 at USD 460 each, line total USD 920; Calibration certificate issuance, quantity 2 at USD 65 each, line total USD 130. Net USD 1050. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 1050. This invoice is overdue, and a late fee applies: USD 29.9, payable on 22.07.2026.

Invoice NBS-31081 was issued on 20.06.2026 and is due on 25.07.2026. Status is unpaid and the amount outstanding is USD 312. Line: Vital signs monitor battery pack, quantity 4 at USD 78, line total USD 312. Net USD 312. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 312.

You can pay either by bank transfer or through https://billing.novacarebiomedical.com/pay. Bank details are: account holder NovaCare Biomedical Services, Habib Bank, IBAN PK36HABB0000001122334455, BIC HABBPKKA.

Kind regards,
Sana Mirza
Billing Support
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
Subject: Invoice SCL-12093 due 20 Jul 2026

Hi Ivy,

This is a reminder regarding invoice SCL-12093 for Greenway Asset Management.

Invoice SCL-12093 | PO GAM-PO-2058 | issued 21.06.2026 | due 20.07.2026 | status unpaid
- Legal advisory on fund documentation: qty 1 x USD 2480 = USD 2480
- Compliance review memo: qty 1 x USD 760 = USD 760
Net amount: USD 3240
VAT not applicable; VAT rate 0%; VAT amount USD 0
Gross amount: USD 3240
Amount outstanding: USD 3240

Please arrange payment by bank transfer to account holder Sterling Counsel LLP, Bank of America, IBAN US42BOFA00012345678965, BIC BOFAUS3N.

Best regards,
Robert King
Billing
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
Subject: BEH-50872 payment request

Hello Accounts Payable,

A quick note on invoice BEH-50872 for Cedar Coast Resorts. It was issued on 01.06.2026 against PO CCR-PO-144 and is due on 05.07.2026. Status is unpaid, with USD 1070 outstanding.

Outdoor reception staffing: 5 x USD 110 = USD 550. Buffet service equipment rental: 2 x USD 260 = USD 520. Net USD 1070. VAT not applicable, 0%, VAT amount USD 0. Gross USD 1070.

Please settle this through our payment portal: https://pay.blueemberhospitality.com

Thanks,
Noemi Santos
Accounts Receivable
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
Subject: Past due balance on CRS-44711

Hi Aria,

I’m following up on the remaining balance for Poppy Hill Mart.

Invoice CRS-44711
PO: PHM-PO-931
Issued: 30.04.2026
Due: 02.06.2026
Status: partially_paid

Items:
- Bulk order of thermal receipt rolls — 12 x USD 26 = USD 312
- Store cleaning consumables — 9 x USD 37 = USD 333

Net: USD 645
VAT not applicable; VAT rate 0%; VAT amount USD 0
Gross: USD 645
Amount still outstanding: USD 145

This invoice is overdue from 02.06.2026. A late fee applies: USD 14, payable by 29.07.2026.

Please remit by bank transfer to account holder Crestline Retail Supply at TD Canada Trust, IBAN CA77TDOM00055667788990, BIC TDOMCATTTOR.

Regards,
Jonah Brown
Receivables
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
Subject: Re: JIC-26603 outstanding payment

Hi David,

Just circling back on invoice JIC-26603 for Marlow Fine Chocolates — issued 17.05.2026, due 14.06.2026, and currently unpaid. It is now overdue, and the full amount outstanding is EUR 2375.

For the record, the billing was:
Seasonal packaging artwork, 1 x EUR 1280 = EUR 1280; Print production - gift box sleeves, 4 x EUR 155 = EUR 620.
Net EUR 1900, standard VAT 25%, VAT amount EUR 475, gross EUR 2375.

You can pay either by bank transfer or through our portal. Bank details: account holder Juniper Ink Creative, SEB, IBAN SE4550000000058398257466, BIC ESSESESS. Portal: https://billing.juniperinkcreative.com/pay

Many thanks,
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
Subject: Multiple invoices incl. PSM-17844

Hi Alicia,

Please see the payment request below for Highgate Civic Centre. There are two open invoices on the account, one current and one overdue.

Invoice PSM-17844 | PO HCC-PO-990 | issued 20.06.2026 | due 22.07.2026 | status unpaid
- Site cleanup: 2 x EUR 360 = EUR 720
- Temporary barrier installation: 3 x EUR 115 = EUR 345
Net EUR 1065 | standard VAT 23% | VAT EUR 244.95 | Gross EUR 1309.95
Outstanding: EUR 1309.95

Invoice PSM-17868 | issued 26.04.2026 | due 23.05.2026 | status unpaid
- Drainage channel clearing: 1 x EUR 540 = EUR 540
Net EUR 540 | standard VAT 23% | VAT EUR 124.2 | Gross EUR 664.2
Outstanding: EUR 664.2
This invoice is overdue from 23.05.2026. A late fee applies: EUR 21.3, payable on 18.07.2026.

Please pay by bank transfer to account holder PillarStone Site Management, bank Bank Pekao, IBAN PL10124055551111000012345678, BIC PKOPPLPW.

Kind regards,
Tomasz Wiśniewski
Accounts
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
Subject: Invoice AML-93126 due 10 Jul 2026

Hello AP team,

This is a quick payment request regarding Briar &amp; Co Imports. Please arrange payment for invoice AML-93126, linked to PO BCI-PO-1420. It was issued on 12.06.2026 and is due on 10.07.2026.

Invoice AML-93126
Description                              Qty   Unit      Total
Freight forwarding - artisan goods       1     GBP 1940  GBP 1940
Customs documentation                    1     GBP 210   GBP 210
Net: GBP 2150 | VAT 0% zero-rated, VAT amount GBP 0 | Gross: GBP 2150
Status: unpaid | Outstanding: GBP 2150
Payment method: payment portal
Portal: https://portal.atlasmeridianlogistics.com/pay

Kind regards,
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

Following up on the remaining balance for NorthPeak Drilling Systems under invoice GIF-60315, PO NDS-PO-4501. The invoice date was 23.05.2026 and the due date was 19.06.2026, so it is now overdue. Status is partially paid, with EUR 412.5 still outstanding.

The invoice covers machined steel sleeves, quantity 10 at EUR 61 each, line total EUR 610; heat treatment surcharge, quantity 2 at EUR 140 each, line total EUR 280; and quality audit report, quantity 1 at EUR 320, line total EUR 320. Net amount was EUR 1210, VAT charged at the standard rate of 25% was EUR 302.5, and the gross total was EUR 1512.5.

Please remit the outstanding EUR 412.5 by bank transfer to Account Holder: Granby Industrial Fabricators, Bank: Privredna banka Zagreb, IBAN: HR1723400091112223334, BIC: PBZGHR2X.

Best regards,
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
Subject: Payment request for SMS-21908

Hi Victor,

A reminder on the open balance for Parkview Urgent Care.

Invoice SMS-21908 | PO PUC-PO-617
Issued: 09.05.2026
Due: 07.06.2026
Status: unpaid
This invoice is overdue.

Items:
- ECG machine servicing — 1 x USD 880 = USD 880
- Replacement sensor cable set — 3 x USD 74 = USD 222

Net USD 1102
VAT not applicable, rate 0%, VAT amount USD 0
Gross USD 1102
Outstanding USD 1102

A late fee applies: USD 26.75, payable on 09.07.2026.
You can pay either by bank transfer or through our portal: https://pay.silverlinemedtech.com
Bank details: Account Holder Silverline MedTech Support, OCBC Bank, IBAN SG15OCBC1234567890123, BIC OCBCSGSG.

Thanks,
Laura Nguyen
Billing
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
Subject: BFA-33270 for payment

Hello team,

Please see the current payment request for Stonebrook Leasing Corp.
Invoice BFA-33270, against PO SLC-PO-730, was issued on 14.06.2026 and falls due on 17.07.2026.

Work billed:
Financial due diligence review - qty 1 - GBP 2360 - total GBP 2360
Supporting analytics pack - qty 1 - GBP 590 - total GBP 590

Totals are straightforward: net GBP 2950, VAT at the standard 20% rate GBP 590, gross GBP 3540. Payment status is unpaid and the amount currently outstanding is GBP 3540.

Please pay by bank transfer to the following account:
Account holder: Bridgewell Financial Advisory
Bank: Lloyds Bank
IBAN: GB43LOYD30124599887766
BIC: LOYDGB21012

Many thanks,
Andrew Baker
Client Accounts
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
Subject: Re: OCE-14856 outstanding amount

Hi Marcus,

Just sending a follow-up for Lantern Bay Convention Hotel on invoice OCE-14856 / PO LBH-PO-204. Invoice date was 02.06.2026 and the due date was 30.06.2026, so this balance is now overdue.

Invoice OCE-14856
Description                              Qty   Unit Price   Line Total
AV equipment rental                      3     EUR 420      EUR 1260
Event staffing                           5     EUR 98       EUR 490

Net amount: EUR 1750
VAT at standard 22%: EUR 385
Gross amount: EUR 2135
Payment status: partially paid
Amount outstanding: EUR 635

A late fee applies in the amount of EUR 32, payable on 20.07.2026.
Please settle via payment portal here: https://billing.opalcrestevents.com/pay

Best,
Bianca Moretti
Billing Coordinator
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

This is a reminder regarding the open invoice for Hearthside Mini Mart.

Invoice GTS-27519 | issued 19.06.2026 | due 23.07.2026 | status unpaid
- Bulk order of storage bins: 6 x EUR 52 = EUR 312
- Packaging materials - carry bags: 12 x EUR 25 = EUR 300
Net amount: EUR 612
VAT: standard, 19%, EUR 116.28
Gross total: EUR 728.28
Outstanding: EUR 728.28

Please pay by bank transfer to account holder GreenPort Trade Supplies, BCR, IBAN RO09RNCB0072049712340001, BIC RNCBROBU.

Best regards,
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

I’m following up on invoice NCS-39861 for Riverbend Home Goods, linked to PO RHG-PO-901. It was issued on 06.05.2026 and was due on 04.06.2026, so it is now overdue. Status is unpaid and the outstanding balance remains EUR 3135.40.

The invoice covers catalog print production, 2 x EUR 540 = EUR 1080, and campaign management - summer sale, 1 x EUR 1490 = EUR 1490. Net amount is EUR 2570. VAT is standard at 22%, VAT amount EUR 565.40, bringing the gross total to EUR 3135.40.

You can pay either by bank transfer to North Canvas Studio, BPER Banca, IBAN IT21Q0538701601000001234567, BIC BPMOIT22XXX, or through our payment page: https://pay.northcanvasstudio.com.

Kind regards,
Chiara Bianchi
Billing Team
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
Subject: TFW-50814 and TFW-50859 payment request

Hi Sara,

Please see the current balances for Maple Court Residences below.

Invoice TFW-50814
Issued 25.04.2026 | Due 23.05.2026 | PO MCR-PO-517 | Status unpaid
Roof drainage inspection - 1 x USD 690 = USD 690
Common-area lighting repair - 2 x USD 185 = USD 370
Net: USD 1060
VAT not applicable, rate 0%, VAT amount USD 0
Gross: USD 1060
Outstanding: USD 1060
This invoice is overdue. A late fee applies: USD 23.4, payable on 31.07.2026.

Invoice TFW-50859
Issued 28.06.2026 | Due 27.07.2026 | Status unpaid
Replacement door closers - 4 x USD 48 = USD 192
Net: USD 192
VAT not applicable, rate 0%, VAT amount USD 0
Gross: USD 192
Outstanding: USD 192

Payment method is bank transfer to TrueNorth Facility Works, Scotiabank, IBAN CA89NOSC00066778899001, BIC NOSCCATT.

Regards,
Kevin Anderson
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

A quick note on invoice CRF-66701 for Elm River Imports, PO ERI-PO-233. Issued 18.06.2026, due 16.07.2026, status unpaid, amount outstanding EUR 678.

Items were: customs clearance, 1 x EUR 420 = EUR 420; warehouse handling, 3 x EUR 86 = EUR 258. Net EUR 678. VAT is zero-rated: VAT 0%, VAT amount EUR 0. Gross total EUR 678.

Please pay through the portal here: https://portal.cobaltroutefreight.com/pay.

Thanks,
Sofia Ivanova
Accounts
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
Subject: Follow-up on invoice SFE-28440

Hello AP team,

I’m writing about the remaining balance on invoice SFE-28440 for Harbor Steel Fabricators, under PO HSF-PO-1448. The invoice was issued on 31.05.2026 and due on 28.06.2026, and it is now past due. Current status is partially paid, with EUR 493.40 still outstanding.

The original invoice details were:
- Replacement cutting heads: 4 x EUR 215 = EUR 860
- Machine calibration: 1 x EUR 610 = EUR 610
Net amount: EUR 1470
VAT treatment: standard VAT, 22%
VAT amount: EUR 323.40
Gross amount: EUR 1793.40

Please settle the outstanding EUR 493.40 by bank transfer. Payment details: account holder Summit Forge Equipment, bank NLB Banka, IBAN SI56192001234567892, BIC LJBASI2X.

Thank you,
Marko Knezevic
Finance Desk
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
Subject: Reminder: invoice HMS-99270 now overdue

Hi Aiden,

This is a payment reminder regarding the open balance for Springfield Dental Care.

Invoice HMS-99270 | PO SDC-PO-771 | issued 20.05.2026 | due 18.06.2026 | status unpaid
- Dental sterilization pouches: 12 x EUR 31 = EUR 372
- Chair-side suction tips: 10 x EUR 29 = EUR 290
- Autoclave servicing: 1 x EUR 460 = EUR 460
Net EUR 1122 | VAT 0% (zero-rated VAT), VAT amount EUR 0 | Gross EUR 1122
Outstanding: EUR 1122. The invoice is overdue, with the original due date of 18.06.2026. A late fee applies: EUR 28.6, payable on 27.07.2026.

You can pay either by bank transfer or through our portal: https://pay.harborviewmedical.com
Bank details: Account holder HarborView Medical Supplies; Bank Alpha Bank; IBAN GR1601101250000000012300695; BIC CRBAGRAA.

Best regards,
Olga Mihailova
Accounts Receivable
olga.mihailova@harborviewmedical.com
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
Subject: Invoice NTL-54018 due 29.07.2026

Hi Mila,

A quick note on our current invoice for Aster Holdings BV. Invoice NTL-54018, linked to PO AHB-PO-9022, was issued on 24.06.2026 and is due on 29.07.2026. Status is unpaid, with EUR 2904 outstanding.

The work billed is: Corporate compliance review, 1 at EUR 1980, total EUR 1980; Board resolution drafting, 1 at EUR 420, total EUR 420. Net amount is EUR 2400, VAT is charged at 21% for EUR 504, and gross total is EUR 2904.

Please settle by bank transfer to Account Holder NorthBridge Tax &amp; Legal, ABN AMRO, IBAN NL14ABNA0417164300, BIC ABNANL2A.

Kind regards,
Paul Henderson
Billing
paul.henderson@northbridgetaxlegal.com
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
Subject: Re: VOE-71266 payment request

Hello AP team,

Please see the balance due for Riverside Boutique Hotel below.

Invoice VOE-71266
PO: RBH-PO-117
Issued: 11.04.2026
Due: 14.05.2026
Status: unpaid

Items:
- Wedding reception planning fee — 1 x GBP 2350 = GBP 2350
- AV equipment rental — 2 x GBP 410 = GBP 820

Net: GBP 3170
VAT: standard rate 20%, GBP 634
Gross total: GBP 3804
Amount outstanding: GBP 3804

This invoice is overdue; the due date was 14.05.2026. A late fee applies in the amount of GBP 81, payable on 24.07.2026.

Payment is through our portal only: https://billing.velvetoakevents.com/pay

Regards,
Natalie Ross
Accounts
natalie.ross@velvetoakevents.com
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
Subject: BMS-30672 for payment

Hi Emma,

Sending over the payment request for TownSquare Grocers.
Invoice BMS-30672 / PO TSG-PO-643 / issued 15.06.2026 / due 19.07.2026 / status unpaid.
Bulk order of shelf labels, qty 12 at EUR 25, line total EUR 300; Cleaning consumables, qty 7 at EUR 39, line total EUR 273.
Net EUR 573, VAT at the standard 19% rate EUR 108.87, gross EUR 681.87. Amount outstanding is EUR 681.87.

Please pay by bank transfer to Brookfield Merchants Supply, Sparkasse, IBAN DE55760501010012345678, BIC BYLADEM1NRS.

Thanks,
Felix Schröder
felix.schroder@brookfieldmerchants.com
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
Subject: Follow-up on invoice LSC-88015

Hi Noah,

I’m following up on the remaining balance for Cedar Lane Stationery.

Invoice LSC-88015 | PO CLS-PO-441 | issued 28.05.2026 | due 26.06.2026 | status partially paid
- Brand design refresh: 1 x EUR 1720 = EUR 1720
- Print production for in-store signage: 3 x EUR 210 = EUR 630
Net EUR 2350 | VAT 20% EUR 470 | Gross EUR 2820
Outstanding balance: EUR 720

The invoice is overdue, as the due date was 26.06.2026. There is no portal restriction on this one; payment can be made either by bank transfer or via https://pay.lighthousestorycreative.com
Bank transfer details: Account holder Lighthouse Story Creative, Société Générale, IBAN FR7630003000400002021690705, BIC SOGEFRPP.

Kind regards,
Camille Dupont
Billing
camille.dupont@lighthousestorycreative.com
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
Subject: Payment reminder for invoice GLE-7148

Hi Lucas,

This is a reminder regarding invoice GLE-7148 for Orchid Bay Hotels. Invoice date was 25.04.2026 and the due date was 21.05.2026, so it is now overdue. PO reference: OBH-PO-771.

GLE-7148
Conference room AV equipment rental | 2 x USD 650 = USD 1300
Event staffing - banquet support | 6 x USD 140 = USD 840
Stage backdrop installation | 1 x USD 525 = USD 525
Net: USD 2665 | VAT not applicable, rate 0%, VAT amount USD 0 | Gross: USD 2665
Status: unpaid | Outstanding: USD 2665

Please arrange payment by bank transfer to Account Holder: Golden Lantern Events, Bank: DBS Bank, IBAN: SG62DBSS0001234567890, BIC: DBSSSGSG.

Best regards,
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
Subject: SWM-55188 and other open invoice items

Hello AP team,

For Green Basket Grocers, we have two open items on file. Invoice SWM-55109, dated 03.06.2026 and due 22.07.2026, is unpaid with USD 827 outstanding. It covers Bulk order of shelf labels, 10 at USD 27.5 for USD 275, and Packaging materials - kraft bags, 12 at USD 46 for USD 552. Net is USD 827; VAT is not applicable, rate 0%, VAT amount USD 0; gross is USD 827.

Invoice SWM-55188 (PO GBG-22419), dated 08.05.2026 and due 14.06.2026, is partially paid and now overdue. Remaining outstanding is USD 144. Items were Restocking fee for returned dry goods, 1 at USD 180 for USD 180, and Bulk order of cleaning consumables, 8 at USD 58 for USD 464. Net USD 644; VAT not applicable, rate 0%, VAT amount USD 0; gross USD 644. A late fee applies: USD 19.75, payable on 13.07.2026.

You can pay either by bank transfer to Account Holder Summit Wholesale Mercantile, Wells Fargo, IBAN US64WFBI00098765432145, BIC WFBIUS6S, or via https://pay.summitwholesale.com.

Regards,
Noah Wilson
Receivables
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
Subject: BCS-26091 due 10.07.2026

Hi Priya,

A quick note on invoice BCS-26091 for Northfield Artisan Foods, under PO NAF-PO-1182. It was issued on 20.05.2026 and is due on 10.07.2026. Status is unpaid, with EUR 3369.85 outstanding.

Items on the invoice are: Print production for seasonal packaging inserts, 4 × EUR 210 = EUR 840; Campaign management - social launch, 1 × EUR 1450 = EUR 1450; Product photography retouching, 3 × EUR 165 = EUR 495.

Totals: net EUR 2785, standard VAT 21%, VAT amount EUR 584.85, gross EUR 3369.85. Please settle through our payment portal: https://billing.brightharborcreative.com/pay.

Thanks,
Isla Fraser
Billing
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
Subject: Follow-up on SSS-9816

Hi Grace,

Just following up on two invoices for Red Elm Developments.

Invoice SSS-9816, PO RED-PO-4437, issued 12.05.2026, due 03.06.2026, is partially paid and overdue. Item lines were: Site cleanup and debris removal - 3 x EUR 390 = EUR 1170; Temporary fencing rental - 2 x EUR 210 = EUR 420; Portable lighting setup - 1 x EUR 325 = EUR 325. Net EUR 1915, standard VAT 20%, VAT EUR 383, gross EUR 2298. Outstanding balance is EUR 898. A late fee applies in the amount of EUR 42, due on 25.07.2026.

Invoice SSS-9864, issued 21.06.2026, due 30.07.2026, is unpaid. Concrete washout area maintenance - 1 x EUR 275 = EUR 275. Net EUR 275, standard VAT 20%, VAT EUR 55, gross EUR 330. Outstanding is EUR 330.

Please pay by bank transfer to Account Holder Stonegate Site Services, NatWest, IBAN GB45NWBK60161331945028, BIC NWBKGB2L.

Kind regards,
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
Subject: Invoice TVC-33218 for payment

Hello Finance team,

Please find below the payment details for invoice TVC-33218 for Aurora Components LLC, linked to PO ACL-5572. The invoice was issued on 26.05.2026 and falls due on 17.07.2026. Current status is unpaid, and the outstanding amount is EUR 1550.

Line items:
- Palletized road freight: 4 x EUR 315 = EUR 1260
- Cross-dock handling: 2 x EUR 145 = EUR 290

Totals are net EUR 1550, zero-rated VAT 0%, VAT amount EUR 0, gross EUR 1550.

Payment method is bank transfer. Please remit to Account Holder: TransVale Cargo Partners; Bank: Santander; IBAN: ES4821000418450200051332; BIC: CAIXESBBXXX.

Regards,
Camila Silva
Accounts Receivable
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
Subject: Payment reminder - MIS-62044

Hi Emily,

This is a reminder regarding invoices for Pioneer Glass Fabrication.

Invoice      PO            Issued       Due         Status         Outstanding
MIS-62044    PGF-PO-8920   27.04.2026   02.06.2026  unpaid, overdue EUR 3094
  - Servo motor replacement kit: 2 x EUR 980 = EUR 1960
  - On-site machine calibration: 1 x EUR 640 = EUR 640
  Net EUR 2600 | VAT standard 19% = EUR 494 | Gross EUR 3094

MIS-62107    PGF-PO-8951   18.06.2026   21.07.2026  unpaid         EUR 1404.2
  - Quality audit of tempering line: 1 x EUR 1180 = EUR 1180
  Net EUR 1180 | VAT standard 19% = EUR 224.2 | Gross EUR 1404.2

Please arrange payment through our portal: https://pay.mekoraindustrial.com/invoice

Best regards,
Hiro Tanaka
Accounts Receivable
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
Subject: Re: RDL-11873 outstanding balance

Hi Michael,

A quick follow-up on the remaining balance for Pinecrest Community Hospital. Invoice RDL-11873 was issued on 14.04.2026 and due on 13.05.2026, so it is now overdue. The current payment status is partially paid, with GBP 306 still outstanding.

Items were: Lab testing - hematology panel, 9 at GBP 86, line total GBP 774; Courier transport for specimens, 3 at GBP 44, line total GBP 132. Net amount GBP 906. VAT is zero-rated: VAT 0%, VAT amount GBP 0, gross GBP 906.

A late fee already applies: GBP 22, payable on 10.07.2026.

You can pay either by portal at https://portal.riversidediagnostics.com/pay or by bank transfer to Riverside Diagnostic Labs, Lloyds Bank, IBAN GB21LOYD30987655443322, BIC LOYDGB2L.

Kind regards,
Fatima Elamin
Billing Team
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
Subject: Invoice KLC-4470 due 14.07.2026

Hi Mateo,

Please find the payment details below for Eastmoor Infrastructure Ltd.

Invoice KLC-4470
PO EIL-PO-1173
Issued 07.06.2026
Due 14.07.2026
Status: unpaid
Outstanding: EUR 3012.9

Items:
- Contract review for subcontractor agreements: 1 x EUR 1650 = EUR 1650
- Regulatory filing support: 2 x EUR 420 = EUR 840

Totals:
Net EUR 2490
VAT standard 21%: EUR 522.9
Gross EUR 3012.9

Please remit by bank transfer to account holder Keystone Legal Chambers, Bank of Ireland, IBAN IE29AIBK93115212345678, BIC AIBKIE2D.

Best,
Charlotte Hughes
Finance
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
Subject: Follow-up on SBH-20561

Hello Accounts Payable,

Just checking in on two invoices for Crescent Summit Resorts.

SBH-20561 / PO CSR-909 / issued 02.06.2026 / due 01.07.2026 / status unpaid / outstanding USD 3020 / overdue.
Items: Banquet catering for corporate retreat, 1 at USD 2400, line total USD 2400; Coffee break service, 2 at USD 310, line total USD 620. Net USD 3020. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 3020.

SBH-20594 / PO CSR-914 / issued 20.06.2026 / due 29.07.2026 / status paid / outstanding USD 0.
Items: Linen rental for executive event, 5 at USD 78, line total USD 390; Reception staffing, 4 at USD 95, line total USD 380. Net USD 770. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 770.

Payment for the open balance can be made through the portal: https://payments.silverbirchhospitality.com

Thanks,
Amelia Evans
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
Subject: Re: OTD-77834 balance due

Hi Ella,

This is a reminder for Harbor Street Market regarding invoice OTD-77834, issued 05.04.2026 and due 10.05.2026. The invoice is partially paid and now overdue, with EUR 212.29 still outstanding.

Line details:
- Bulk order of paper cups: 12 x EUR 29 = EUR 348
- Packaging materials - deli wrap: 10 x EUR 41 = EUR 410
- Restocking fee adjustment: 1 x EUR 65 = EUR 65

Net amount is EUR 823. VAT is standard at 23%, VAT amount EUR 189.29, gross total EUR 1012.29.

A late fee already applies: EUR 15, payable on 28.07.2026.

Please pay by bank transfer to Oakline Trade Distributors, PKO Bank Polski, IBAN PL61109010140000071219812874, BIC BPKOPLPW.

Regards,
Jakub Nowak
Accounts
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
Subject: Invoice LFC-3106 due 08 Jul 2026

Hi Nathan,

This is a quick payment request regarding invoice LFC-3106 for TerraBloom Botanicals. PO TB-4401, issued 09.06.2026, due 08.07.2026. Status is unpaid and the amount currently outstanding is EUR 3012.

LFC-3106
Brand design refinement | qty 1 | EUR 1850 | line total EUR 1850
Print production for retail flyers | qty 3 | EUR 220 | line total EUR 660
Net EUR 2510 | VAT 20% EUR 502 | Gross EUR 3012

Payment can be made either by bank transfer or through our payment portal: https://pay.lumenforgecreative.com
Bank details:
Account holder: Lumen Forge Creative
Bank: BNP Paribas
IBAN: FR7630006000011234567890189
BIC: BNPAFRPP

Kind regards,
Sophie Dubois
Billing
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
Subject: Payment request for invoice GAF-6021

Hello AP team,

Please arrange payment for Willow Court Residences against invoice GAF-6021. It was issued on 27.06.2026 under PO WCR-PO-118 and is due on 25.07.2026. The invoice is unpaid, in EUR, with EUR 900 outstanding.

Summary:
- Lift maintenance inspection, quantity 1, unit price EUR 480, line total EUR 480.
- Replacement control relays, quantity 4, unit price EUR 67.5, line total EUR 270.
- Net EUR 750, standard VAT 20% = EUR 150, gross EUR 900.

Please pay by bank transfer only:
Account holder Granite Arc Facilities
Bank Standard Chartered
IBAN GB33SCBL60910411223344
BIC SCBLGB2L

Regards,
Mohammed Hassan
Accounts Receivable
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
Subject: Re: BAL-90155 and other open invoice

Hi Chloe,

A quick note on two open invoices for NorthGate Homewares.

Invoice BAL-90155 | PO NGH-PO-602 | issued 19.05.2026 | due 18.06.2026 | status unpaid | outstanding GBP 1520. This one is overdue. Lines: Container drayage, qty 2, GBP 540 each, total GBP 1080; Warehouse handling, qty 5, GBP 88 each, total GBP 440. Net GBP 1520, zero-rated VAT 0%, VAT amount GBP 0, gross GBP 1520. A late fee applies: GBP 27.5, payable on 26.07.2026.

Invoice BAL-90208 | PO NGH-PO-614 | issued 23.06.2026 | due 20.07.2026 | status unpaid | outstanding GBP 222. Line: Last-mile delivery surcharge, qty 3, GBP 74, total GBP 222. Net GBP 222, VAT 0%, VAT amount GBP 0, gross GBP 222.

Please settle both via the payment portal: https://portal.blueatlaslogistics.com/pay

Best,
Luca Rossi
Accounts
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
Subject: FRC-44270 payment follow-up

Hello AP team,

I&#39;m following up on two invoices for Delta Marine Engineering.

FRC-44270
issued 15.04.2026, due 25.05.2026, status partially paid, amount outstanding EUR 972.81. This invoice is overdue.
Items:
- Stainless steel couplings, qty 12, unit EUR 58, line total EUR 696
- Pressure gauge assemblies, qty 4, unit EUR 185, line total EUR 740
- Machine calibration visit, qty 1, unit EUR 525, line total EUR 525
Totals: net EUR 1961, standard VAT 21% EUR 411.81, gross EUR 2372.81.

FRC-44311
issued 30.05.2026, due 06.07.2026, status unpaid, amount outstanding EUR 278.3.
Item:
- Seal kit replenishment, qty 5, unit EUR 46, line total EUR 230
Totals: net EUR 230, standard VAT 21% EUR 48.3, gross EUR 278.3.

Please remit by bank transfer to:
Account holder: ForgeRiver Components
Bank: ING Bank
IBAN: NL91INGB0001234567
BIC: INGBNL2A

Thanks,
Anna Kowalska
Receivables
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
Subject: Receipt confirmation for MCS-14582

Hi Zoe,

Just sending a quick confirmation for Elm Park Surgical Centre that invoice MCS-14582, PO EPS-2301, issued 29.04.2026 and due 08.06.2026, is marked paid. The amount outstanding is EUR 0.

For reference, the invoice lines were: Equipment servicing - patient monitor, quantity 2 at EUR 360 each, line total EUR 720; Calibration certificate processing, quantity 2 at EUR 55 each, line total EUR 110. Net EUR 830, zero-rated VAT 0%, VAT amount EUR 0, gross EUR 830.

If you need a copy again, I can resend it. You may also use our portal or bank details for future payments: https://billing.morningsideclinical.com/pay ; account holder Morningside Clinical Services ; bank MUFG Bank ; IBAN JP12MUFG000123456789 ; BIC BOTKJPJT.

Best regards,
Haruto Sato
Billing Desk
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
Subject: Payment request for NCP-6629

Hello AP team,

This is a reminder regarding invoices for Riverstone Capital Advisors. Please review the two items below and arrange payment through our portal at https://pay.northbridgecompliance.com.

Invoice NCP-6629 | PO RCA-PO-330 | issued 20.04.2026 | due 28.05.2026 | status unpaid
- AML compliance review: 1 x USD 2250 = USD 2250
- Policy gap assessment: 1 x USD 740 = USD 740
Net USD 2990 | VAT not applicable, VAT 0%, VAT amount USD 0 | Gross USD 2990
Outstanding: USD 2990. This invoice is overdue. A late fee applies: USD 54, payable on 30.07.2026.

Invoice NCP-6661 | issued 24.06.2026 | due 15.07.2026 | status unpaid
- Regulatory update briefing: 1 x USD 480 = USD 480
Net USD 480 | VAT not applicable, VAT 0%, VAT amount USD 0 | Gross USD 480
Outstanding: USD 480.

Kindly confirm once payment has been submitted.

Best regards,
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
Subject: Re: VTE-39017 outstanding balance

Hi Omar,

A quick note on invoice VTE-39017 for Saffron Peak Conference Center, linked to PO SPC-1210. It was issued on 17.05.2026 and was due on 12.06.2026, so it is now overdue. Current status is partially paid, with USD 830 still outstanding.

The invoice breakdown is: Event staffing - registration desk, 8 at USD 95, total USD 760; AV equipment rental, 2 at USD 540, total USD 1080; Cocktail catering setup, 1 at USD 890, total USD 890. Net is USD 2730, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 2730.

Please pay by bank transfer to Velvet Table Events, CIBC, IBAN CA54CIBC00011222333444, BIC CIBCCATT.

Best,
Lucy Parker
Accounts Receivable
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
Subject: Invoice MQS-58440 due 18.07.2026

Hi Leila,

For Juniper Lane Stores, invoice MQS-58440 under PO JLS-PO-814 was issued 16.06.2026 and is due 18.07.2026. Status is unpaid and the amount outstanding is USD 591.

Items:
- Bulk order of display tags — 9 x USD 31 = USD 279
- Packaging materials - gift tissue — 12 x USD 26 = USD 312

Net USD 591. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 591.

Please settle by bank transfer to MarketQuay Supply Co, ANZ, IBAN AU81ANZB012345678901234, BIC ANZBAU3M.

Regards,
Benjamin Hall
Accounts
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
Subject: FW: PKM-27088 payment follow-up

Hello Finance team,

I’m following up on two recent invoices for Everbrook Learning Press through our payment portal: https://portal.paperkitemarketing.com/pay.

Invoice PKM-27088
PO ELP-PO-502
Issued 13.04.2026
Due 19.05.2026
Status: unpaid
- Campaign management for summer catalog: 1 x EUR 1680 = EUR 1680
- Print production - poster series: 5 x EUR 120 = EUR 600
Net EUR 2280
VAT 20%: EUR 456
Gross EUR 2736
Amount outstanding: EUR 2736
This invoice is overdue. A late fee applies: EUR 63.2, payable on 21.07.2026.

Invoice PKM-27111
PO ELP-PO-517
Issued 22.06.2026
Due 28.07.2026
Status: paid
- Social media creative adaptation: 2 x EUR 245 = EUR 490
Net EUR 490
VAT 20%: EUR 98
Gross EUR 588
Amount outstanding: EUR 0

Please use the portal above for settlement of the open balance on PKM-27088.

Kind regards,
Renata Sousa
Client Billing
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
Subject: Payment reminder - IBC-44129

Hi Mina,

This is a payment reminder for Cobalt Offices Ltd regarding invoice IBC-44129, PO COL-PO-223. It was issued on 09.05.2026 and due on 04.06.2026, and it is now overdue. Current status is unpaid, with EUR 1402.2 outstanding.

Breakdown:
Electrical inspection: 1 x EUR 720 = EUR 720
Replacement LED fixtures: 10 x EUR 42 = EUR 420
Net EUR 1140, VAT 23% EUR 262.2, gross EUR 1402.2.

You can pay either by bank transfer to Ironwood Building Care, Ulster Bank, IBAN IE66ULSB98567412345678, BIC ULSBIE2D, or via https://pay.ironwoodbuildingcare.com.

Thanks,
Sean Murphy
Accounts Receivable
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
Subject: Payment request for invoice EBF-18832

Hello AP team,

This is a reminder regarding invoices for Silver Pine Furnishings. Please see the details below.

Invoice EBF-18832 | issued 26.06.2026 | due 31.07.2026 | status unpaid
Freight forwarding - regional distribution | qty 1 | unit price USD 1720 | line total USD 1720
Liftgate delivery surcharge | qty 2 | unit price USD 68 | line total USD 136
Net USD 1856 | VAT not applicable | VAT 0% | VAT amount USD 0 | Gross USD 1856
Outstanding: USD 1856

Invoice EBF-18857 | PO SPF-7044 | issued 01.05.2026 | due 03.06.2026 | status partially paid
Warehouse handling | qty 6 | unit price USD 82 | line total USD 492
Net USD 492 | VAT not applicable | VAT 0% | VAT amount USD 0 | Gross USD 492
Outstanding: USD 92
This invoice is overdue. A late fee applies: USD 17.5, payable on 27.07.2026.

Please remit by bank transfer to Account Holder: EastBridge Freight Network, Bank: Emirates NBD, IBAN: AE070260000000123456789, BIC: EBILAEAD.

Best regards,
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
Subject: Re: AFT-53007 payment follow-up

Hi Rachel,

A quick follow-up on invoice AFT-53007 for Lakeshore Pump Systems, linked to PO LPS-PO-9981. It was issued on 03.05.2026 and due on 27.05.2026, so it is now overdue.

Items supplied: Cutting tool inserts, 12 at EUR 39 each, total EUR 468; Machine alignment service, 1 at EUR 890, total EUR 890; Hydraulic seal assortment, 5 at EUR 76, total EUR 380.

Net EUR 1738, VAT 19% EUR 330.22, gross EUR 2068.22. Payment status is unpaid and the full outstanding balance is EUR 2068.22. A late fee applies in the amount of EUR 44.9, payable on 19.07.2026.

Please settle through our payment portal: https://billing.apexfoundrytools.com/pay

Kind regards,
Victor Ivanov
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

Please arrange payment for Harborview Oncology Center on the below invoice.

Invoice CIS-90411
PO HOC-PO-611
Issued 11.06.2026
Due 20.07.2026
Status: unpaid

- Ultrasound probe servicing | 1 x EUR 1180 = EUR 1180
- Calibration report issuance | 1 x EUR 95 = EUR 95

Net EUR 1275
VAT 0% (zero-rated VAT), VAT amount EUR 0
Gross EUR 1275
Outstanding amount: EUR 1275

Payment method is bank transfer to Account Holder ClearPath Imaging Services, Bank Crédit Agricole, IBAN FR1420041010050500013M02606, BIC AGRIFRPP.

Regards,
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
Subject: Payment reminder - MTA-7426 and current invoice

Hi Ava,

I am sending a quick account summary for Pine Harbor Shipping Ltd.

Invoice MTA-7426, PO PHS-PO-177, issued 17.04.2026, due 30.05.2026. Items: VAT filing support, qty 1, EUR 960, line total EUR 960; Quarterly tax advisory, qty 1, EUR 1240, line total EUR 1240. Net EUR 2200, VAT 19% EUR 418, gross EUR 2618. Status is partially paid. Outstanding amount is EUR 618. This invoice is overdue.

Invoice MTA-7452, issued 25.06.2026, due 24.07.2026. Item: Transfer pricing memo review, qty 1, EUR 780, line total EUR 780. Net EUR 780, VAT 19% EUR 148.2, gross EUR 928.2. Status is unpaid. Outstanding amount is EUR 928.2.

Please pay by bank transfer to Account Holder: Meridian Tax Advisory, Bank: Commerzbank, IBAN: DE88500400009876543210, BIC: COBADEFFXXX.

Thank you,
Jonas Weber
Finance Team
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
Subject: Re: HCC-33109 outstanding payment

Hello team,

Please can you settle invoice HCC-33109 for Blue Summit Venues.

PO BSV-PO-553, issued 14.05.2026, due 11.06.2026, status unpaid and now overdue. Catering for executive breakfast: 2 x GBP 620 = GBP 1240. Service staff: 5 x GBP 96 = GBP 480. Net GBP 1720, VAT 20% GBP 344, gross GBP 2064. Amount outstanding is GBP 2064. A late fee applies of GBP 31.8, payable on 17.07.2026.

Payment method is via portal only: https://pay.harborcrestcatering.com

Best,
Ana Petrovic
Accounts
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
Subject: Invoice PGD-61024 due 13 Jul 2026

Hi Hana,

This is a quick payment request regarding the open balance for Fresh Root Organics.

Invoice   PO           Issued       Due          Status   Outstanding
PGD-61024 FRO-PO-841   30.05.2026   13.07.2026   unpaid   USD 703

Items:
- Bulk order of produce crates: 7 x USD 54 = USD 378
- Packaging materials - produce liners: 10 x USD 29 = USD 290
- Restocking fee reversal adjustment: 1 x USD 35 = USD 35

Net amount: USD 703
VAT not applicable; VAT 0% = USD 0
Gross total: USD 703

Please remit by bank transfer to account holder Prairie Gate Distribution, Royal Bank of Canada, IBAN CA18ROYC00044332211009, BIC ROYCCAT2.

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
Subject: Re: CQA-11890 payment request

Hello Accounts Payable,

I’m following up on invoice CQA-11890 for Beacon Heritage Museum, PO BHM-PO-2230. It was issued on 06.06.2026 and is due on 19.07.2026. Status is unpaid, and the amount currently outstanding is EUR 3158.1.

The work billed is: exhibition brochure print production, 3 at EUR 410 each, line total EUR 1230; and campaign management for member outreach, 1 at EUR 1380, line total EUR 1380. Net is EUR 2610, standard VAT at 21% is EUR 548.1, and gross is EUR 3158.1.

You can pay either by bank transfer or through our portal: https://billing.canvasquillagency.com/pay. Bank details: account holder Canvas &amp; Quill Agency, bank BBVA, IBAN ES9121000418450200056789, BIC BBVAESMMXXX.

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
Subject: Payment request for EPM-27005 and related invoice

Hi Lina,

Please review the two open invoices for Oak Terrace Business Park.

Invoice EPM-27005
PO: OTB-PO-402
Issued: 24.04.2026
Due: 26.05.2026
Status: partially_paid
Outstanding: EUR 518.9
Items:
- Grounds maintenance - monthly service, 2 x EUR 340 = EUR 680
- Drainage inspection, 1 x EUR 410 = EUR 410
Net: EUR 1090
Standard VAT 21%: EUR 228.9
Gross: EUR 1318.9
This invoice is overdue since 26.05.2026.

Invoice EPM-27049
PO: OTB-PO-417
Issued: 29.06.2026
Due: 27.07.2026
Status: unpaid
Outstanding: EUR 183.92
Items:
- Replacement corridor signage, 4 x EUR 38 = EUR 152
Net: EUR 152
Standard VAT 21%: EUR 31.92
Gross: EUR 183.92

Payment method is bank transfer. Please send funds to EverStone Property Maintenance, bank ČSOB, IBAN CZ6508000000192000145399, BIC CEKOCZPP.

Regards,
Peter Novak
Accounts Team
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
Subject: PRS-51207 payment status

Hi James,

Just sending a quick status note for Arbor Textile Traders re invoice PRS-51207.
Issued 08.05.2026, due 05.06.2026, status paid, outstanding EUR 0.

Items were:
Customs clearance 1 x EUR 460 = EUR 460
Ocean freight documentation 2 x EUR 140 = EUR 280
Warehouse handling 4 x EUR 72 = EUR 288

Net EUR 1028. VAT is zero-rated, VAT 0% = EUR 0. Gross EUR 1028.
Payment method on file is portal payment via https://portal.polarrouteshipping.com/payments.

Best regards,
Elena Popescu
Accounts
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
Subject: HFM-82204 and HFM-82176 - payment follow-up

Hello Accounts Payable,

I’m writing about two invoices for Vista Rail Systems that still need attention.

Invoice HFM-82176 / PO VRS-PO-5188 / issued 01.06.2026 / due 06.07.2026 / status unpaid / amount outstanding EUR 1644.56. Line details: Machined bracket assemblies, 12 x EUR 74 = EUR 888; Dimensional quality audit, 1 x EUR 460 = EUR 460. Net EUR 1348, standard VAT 22% EUR 296.56, gross EUR 1644.56.

Invoice HFM-82204 / PO VRS-PO-5201 / issued 12.04.2026 / due 19.05.2026 / status unpaid / amount outstanding EUR 1683.6. Line detail: Replacement gearbox housing, 2 x EUR 690 = EUR 1380. Net EUR 1380, standard VAT 22% EUR 303.6, gross EUR 1683.6. This invoice is overdue, with the due date being 19.05.2026. A late fee applies: EUR 58, payable on 16.07.2026.

Please pay by bank transfer to account holder Helix Forge Manufacturing at UniCredit, IBAN IT60X0542811101000000123456, BIC UNCRITMM.

Thank you,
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
Subject: Invoice WCE-24019 due 16 Jul 2026

Hi Thomas,

This is a quick payment request regarding services and supplies provided for North Meadow Pediatrics.

Invoice   WCE-24019 | PO NMP-PO-90 | issued 18.06.2026 | due 16.07.2026
Items     Pediatric exam table servicing, qty 1, unit price USD 740, line total USD 740; Blood pressure cuff sets, qty 6, unit price USD 52, line total USD 312
Totals    Net USD 1052 | VAT not applicable | VAT rate 0% | VAT amount USD 0 | Gross USD 1052
Status    unpaid | Outstanding USD 1052

Please remit by bank transfer to account holder WellSpring Clinical Equipment, QNB, IBAN QA58QNBA000000123456789123456, BIC QNBAQAQA.

Best regards,
Reem Yousef
Billing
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

A quick follow-up on the balance for Monarch Estates Group. Invoice ALA-9072, linked to PO MEG-PO-3312, was issued on 10.05.2026 and due on 09.06.2026, so it is now overdue. It covers Audit services for rental income accounts, quantity 1 at GBP 2140, line total GBP 2140, and Supporting schedules review, quantity 1 at GBP 560, line total GBP 560.

Summary: net GBP 2700; standard VAT 20%; VAT GBP 540; gross GBP 3240. Current status is partially paid, with GBP 940 still outstanding.

You can pay either by bank transfer to Argent Ledger Advisory, Standard Bank, IBAN ZA21SBZA0510010001234567, BIC SBZAZAJJ, or through https://pay.argentledger.com.

Regards,
Henry Foster
Accounts Receivable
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
Subject: Payment request for MHE-66042

Hello Accounts Payable,

Please review the two open invoices for Grand Pier Hospitality below.

Invoice MHE-66042
PO: GPH-PO-501
Issued: 02.05.2026
Due: 31.05.2026
Status: unpaid
This invoice is overdue.
- Venue rental - breakout hall | qty 1 | GBP 1950 | line total GBP 1950
- AV technician support | qty 2 | GBP 320 | line total GBP 640
Net GBP 2590 | standard VAT 20% | VAT GBP 518 | Gross GBP 3108
Outstanding: GBP 3108
A late fee applies: GBP 72.4, payable on 11.07.2026.

Invoice MHE-66091
Issued: 28.06.2026
Due: 22.07.2026
Status: unpaid
- Event staffing - ushers | qty 4 | GBP 88 | line total GBP 352
Net GBP 352 | standard VAT 20% | VAT GBP 70.4 | Gross GBP 422.4
Outstanding: GBP 422.4

Payment method is via portal only: https://portal.maplehallevents.com/pay

Kind regards,
Claire Lefebvre
Collections Team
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
Subject: HSW-11487 payment due 14/07/2026

Hi Ruby,

Just sending over the payment reminder for Clover Street Convenience.

Invoice HSW-11487, PO CSC-PO-770, issued 17.06.2026, due 14.07.2026, status unpaid, outstanding USD 860.
Bulk order of beverage carriers x8 at USD 34 = USD 272; Packaging materials - receipt rolls x12 at USD 27 = USD 324; Store cleaning consumables x6 at USD 44 = USD 264.
Net USD 860, VAT not applicable, VAT rate 0%, VAT amount USD 0, gross USD 860.

Please pay by bank transfer to Harbor Shelf Wholesale, Banco Santander México, IBAN MX74BSMX00012345678901, BIC BSMXMXMM.

Thanks,
Diego Morales
Accounts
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

Following up on the remaining balance for Willow Harbor Distillery. Invoice NBW-48002 was issued on 22.04.2026 against PO WHD-PO-220 and was due on 01.06.2026, so the balance is now overdue.

The invoice covers Label redesign concept work, quantity 1, unit price EUR 1320, line total EUR 1320, plus Print production supervision, quantity 2, unit price EUR 340, line total EUR 680.

Totals are: net EUR 2000, standard VAT at 20%, VAT amount EUR 400, gross EUR 2400. Payment status is partially paid, and the amount still outstanding is EUR 600.

Please arrange payment by bank transfer to account holder Northlight Brand Works, bank HSBC, IBAN GB18MIDL40051512345678, BIC MIDLGB22.

Best,
Tariq Ali
Finance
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
Subject: Invoice PBS-77351 due 25/07

Hello AP team,

This is a payment request regarding the attached billing for Larkspur Retail Parks.

Invoice PBS-77351 | PO LRP-PO-1603 | issued 07.06.2026 | due 25.07.2026 | status unpaid
Fire alarm inspection: 1 x EUR 860 = EUR 860
Replacement emergency signage: 5 x EUR 39 = EUR 195
Net EUR 1055 | VAT 19% = EUR 200.45 | Gross EUR 1255.45
Outstanding amount: EUR 1255.45

Please pay via our payment portal only: https://billing.primegridbuilding.com/pay

You can reach me at julia.schmidt@primegridbuilding.com if anything needs matching on your side.

Best regards,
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
Subject: Re: TWT-21964 payment follow-up

Hi Lily,

A quick note on two open invoices for Mossbrook Interiors.

Invoice TWT-21964, PO MBI-PO-3108, dated 01.05.2026, was due 07.06.2026 and is still unpaid. It is now overdue. The items were Freight forwarding - upholstery materials, 1 x EUR 1640 = EUR 1640, and Pallet storage, 4 x EUR 58 = EUR 232. Net EUR 1872, VAT 0% / zero-rated VAT EUR 0, gross EUR 1872. Outstanding: EUR 1872. A late fee applies already: EUR 39.6, payable on 14.07.2026.

Invoice TWT-22011, dated 24.06.2026, is due 18.07.2026 and remains unpaid. Regional delivery surcharge: 2 x EUR 66 = EUR 132. Net EUR 132, VAT 0% / zero-rated VAT EUR 0, gross EUR 132. Outstanding: EUR 132.

You can pay either by portal at https://pay.terrawavetransport.com or by bank transfer to TerraWave Transport, UniCredit Bulbank, IBAN BG18UNCR70001512345678, BIC UNCRBGSF.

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
Subject: AMF-55028 due 17 Jul 2026

Hi Mason,

Please see the current payment request for CrownLift Equipment.

Invoice AMF-55028
PO: CLE-PO-901
Invoice date: 19.06.2026
Due date: 17.07.2026
Status: unpaid

Items:
- Laser-cut steel brackets — 12 x EUR 42 = EUR 504
- Welded frame subassemblies — 3 x EUR 310 = EUR 930

Net amount: EUR 1434
Standard VAT: 19% = EUR 272.46
Gross amount: EUR 1706.46
Amount outstanding: EUR 1706.46

Please remit by bank transfer to Axis Metal Fabrication, Banca Transilvania, IBAN RO49BTRL12345678901234, BIC BTRLRO22.

Kind regards,
Irina Stoica
Finance Team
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

Hello Accounts Payable,

Following up on invoice CPL-41075 for Sunrise Women&#39;s Health — invoice date 09.04.2026, due 22.05.2026, status partially paid. It is overdue and the remaining balance is USD 201.

Breakdown below,
Hormone panel lab testing 7 x USD 115 = USD 805
Specimen transport 2 x USD 48 = USD 96
net USD 901, VAT not applicable, VAT 0% and VAT amount USD 0, gross USD 901.

Please settle the outstanding USD 201 through our payment portal: https://portal.crescentpathlabs.com/pay
If your remittance already went out, just ignore this note and send the reference to ji.eun.park@crescentpathlabs.com.

Best,
Ji-eun Park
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
Subject: Re: OFS-19224 and open balance items

Hi Nadia,

I am writing about two open invoices for BlueFern Insurance Brokers.

Invoice OFS-19224 | PO BFI-PO-451 | issued 15.05.2026 | due 13.06.2026 | status unpaid. This invoice is overdue. Trust account reconciliation: 1 x EUR 1480 = EUR 1480. Compliance documentation review: 1 x EUR 690 = EUR 690. Net EUR 2170, standard VAT 20% = EUR 434, gross EUR 2604. Amount outstanding is EUR 2604. A late fee applies in the amount of EUR 46, due by 12.07.2026.

Invoice OFS-19263 | issued 26.06.2026 | due 23.07.2026 | status unpaid. Board governance memo: 1 x EUR 520 = EUR 520. Net EUR 520, standard VAT 20% = EUR 104, gross EUR 624. Amount outstanding is EUR 624.

Please pay by bank transfer to account holder Oakridge Fiduciary Services, bank Raiffeisen Bank, IBAN AT483200000012345864, BIC RLNWATWW.

Thank you,
Martin Kovac
Receivables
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
