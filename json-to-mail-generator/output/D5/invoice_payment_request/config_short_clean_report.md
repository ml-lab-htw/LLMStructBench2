# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_short_clean` |
| **tier_name** | |
| `tier_name` | `Short Clean Configuration` |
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
| `e_length` | `1` |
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
Subject: Payment reminder - NSF-2606-184

Hello AP team,

This is a reminder regarding invoices for Aurelia Property Holdings.

NSF-2606-184 | PO PO-78431 | issued 04.05.2026 | due 17.06.2026 | unpaid | overdue. Items: HVAC maintenance - June service visit, qty 2, EUR 420, line EUR 840; Replacement air filters, qty 8, EUR 32.5, line EUR 260; Emergency call-out labor, qty 1, EUR 285, line EUR 285. Net EUR 1385, VAT 20% EUR 277, gross EUR 1662, outstanding EUR 1662. A late fee applies: EUR 48.5, payable on 20.07.2026.

NSF-2606-201 | issued 13.06.2026 | due 05.07.2026 | unpaid. Item: Electrical inspection of common areas, qty 1, EUR 690, line EUR 690. Net EUR 690, VAT 20% EUR 138, gross EUR 828, outstanding EUR 828.

Please pay by bank transfer to account holder NorthSpan Facilities Group, Barclays, IBAN GB12BARC20201544321098, BIC BARCGB22.

Emma Clarke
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
Subject: Re: HLF-44791 balance due

Hi Sofia,

For Maple Ridge Imports, invoice HLF-44791 under PO MRI-PO-2208 was issued 11.05.2026 and due 09.06.2026, so the remaining balance is now overdue. Freight forwarding - Shenzhen to Los Angeles: 1 x USD 2350 = USD 2350; Customs clearance handling: 1 x USD 410 = USD 410; Warehouse handling: 3 x USD 95 = USD 285. Net USD 3045; VAT not applicable, VAT 0% and VAT amount 0; gross USD 3045. Status is partially paid, with USD 1245 still outstanding.

Please settle through our payment portal: https://pay.harborlinefreight.com/invoices

Liam O&#39;Connor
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
Subject: Invoice IPW-10377

Hello team,

For Valewood Packaging Ltd:

Invoice IPW-10377
Issued 28.05.2026 | Due 16.07.2026 | PO VP-PO-6114 | unpaid
- Machine calibration service: 2 x EUR 780 = EUR 1560
- Spare spindle bearings: 6 x EUR 118 = EUR 708
Net EUR 2268 | VAT 19% EUR 430.92 | Gross EUR 2698.92 | Outstanding EUR 2698.92

Invoice IPW-10402
Issued 23.04.2026 | Due 29.05.2026 | PO VP-PO-6190 | paid
- Quality audit of forming line: 1 x EUR 1250 = EUR 1250
Net EUR 1250 | VAT 19% EUR 237.5 | Gross EUR 1487.5 | Outstanding EUR 0

You can pay either by bank transfer to Ironcrest Precision Works, Deutsche Bank, IBAN DE44500105175407324931, BIC DEUTDEFF, or via https://billing.ironcrestprecision.com/pay

Nina Petrov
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
Subject: FW: CMS-88214 payment request

Hi Daniel,

Just following up on two Cedarbrook invoices for Westhaven Family Clinic.

CMS-88214 - PO WF-3098, issued 28.04.2026, due 15.06.2026, unpaid and overdue.
Sterile examination gloves - bulk cartons, 12 at EUR 48, total EUR 576; Disposable syringe packs, 10 at EUR 64, total EUR 640; Diagnostic swab kits, 6 at EUR 92, total EUR 552.
Net EUR 1768, zero-rated VAT 0%, VAT amount EUR 0, gross EUR 1768, outstanding EUR 1768. A late fee applies: EUR 36, due on 18.07.2026.

CMS-88302 - issued 10.06.2026, due 24.07.2026, unpaid.
Autoclave servicing, 1 at EUR 540, total EUR 540.
Net EUR 540, zero-rated VAT 0%, VAT amount EUR 0, gross EUR 540, outstanding EUR 540.

Please pay by bank transfer to account holder Cedarbrook Medical Supply, HSBC UK, IBAN GB98HBUK40201577894561, BIC HBUKGB4B.

Aisha Khan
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
Subject: BAA-2607-55 outstanding balance

Hello Accounts team,

A quick note regarding Solstice Renewables PLC. Invoice BAA-2607-55, PO SR-PO-9042, was issued 18.06.2026 and is due 26.07.2026. The work covered Quarterly compliance review, qty 1 at GBP 1850, line total GBP 1850, and Internal control testing, qty 1 at GBP 920, line total GBP 920. Net amount is GBP 2770, VAT 20% is GBP 554, and gross is GBP 3324. Status is partially paid, with GBP 1240 still outstanding.

Please settle via our payment portal: https://portal.bramwellaudit.com/payments

Oliver Bennett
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

This is a payment request for Regency Harbor Suites. Invoice SBE-60431, PO RHS-PO-2119, was issued 03.06.2026 and is due 12.07.2026. Line items: Reception catering, qty 1 at GBP 2250, line total GBP 2250; Event staffing, qty 6 at GBP 102, line total GBP 612. Net GBP 2862, standard VAT 20%, VAT GBP 572.4, gross GBP 3434.4. Status: unpaid. Amount outstanding: GBP 3434.4. Please pay via portal: https://billing.starlinebanquet.com/pay.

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

Hi Accounts Payable,

A quick note regarding Village Pantry Group: invoice NOS-33018, PO VPG-PO-703, invoice date 28.04.2026 and due date 27.05.2026, is marked paid. The line details are 12 x Bulk order of paper napkins at USD 28 = USD 336, and 10 x Packaging materials - sandwich wraps at USD 33 = USD 330. Net USD 666. VAT not applicable, VAT rate 0%, VAT amount USD 0. Gross USD 666. Payment status paid, amount outstanding USD 0.

For reference, payment method is bank transfer to account holder North Orchard Supply House, Bank of New Zealand, IBAN NZ62BNZC010012345678900, BIC BKNZNZ22.

Regards,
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
Subject: VTC-77014 outstanding balance and July invoice

Hi Samuel,

Please see the current billing summary for Harbor Glen Vineyards.

Invoice VTC-77014
Issued 16.05.2026 | Due 15.06.2026 | PO HGV-PO-499
- Campaign management for tasting season: 1 x EUR 1760 = EUR 1760
- Bottle neck-tag print production: 4 x EUR 135 = EUR 540
Net EUR 2300 | standard VAT 22% | VAT EUR 506 | Gross EUR 2806
Status: partially paid | Amount outstanding: EUR 806
This invoice is overdue, based on the 15.06.2026 due date.

Invoice VTC-77045
Issued 20.06.2026 | Due 26.07.2026 | PO HGV-PO-503
- Point-of-sale poster adaptation: 2 x EUR 180 = EUR 360
Net EUR 360 | standard VAT 22% | VAT EUR 79.2 | Gross EUR 439.2
Status: unpaid | Amount outstanding: EUR 439.2

You can settle by bank transfer or through our payment portal. Bank details: account holder Vivid Trail Creative Partners, Intesa Sanpaolo, IBAN IT23P0306909606100000123456, BIC BCITITMM. Portal: https://pay.vividtrailcreative.com.

Kind regards,
Alessia Ricci
Finance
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
Subject: Invoice CFE-12866 due 09.07.2026

Hi Sophie,

For Elmwood Commercial Estates, invoice CFE-12866 was issued 12.06.2026 and is due 09.07.2026. Boiler maintenance service: 1 x USD 980 = USD 980. Replacement pressure valves: 3 x USD 74 = USD 222. Net USD 1202. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 1202. Status unpaid, amount outstanding USD 1202. Payment method is bank transfer to CrownPoint Facilities Engineering at Ecobank, IBAN GH41ECOB1234567890123456, BIC ECOCGHAC, account holder CrownPoint Facilities Engineering.

Regards,
Michael Owusu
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
Subject: Re: SHT-44508 past due

Hi Accounts Payable,

This is a reminder for Auric Office Furnishings about invoice SHT-44508, PO AOF-PO-1022. Invoice date 30.04.2026, due date 29.05.2026. Regional freight service: 2 x EUR 690 = EUR 1380. Warehouse handling: 3 x EUR 94 = EUR 282. Net EUR 1662. VAT 0% as zero-rated VAT, VAT amount EUR 0. Gross EUR 1662. Status unpaid, amount outstanding EUR 1662.

The invoice is overdue as of the 29.05.2026 due date. A late fee applies: EUR 34.5, payable on 23.07.2026. Please pay through the portal: https://portal.swiftharbortransport.com/pay.

Thanks,
Mila Jovanovic
Billing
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
Subject: Invoice BTD-90731 due 19/07/2026

Hi Maya,

This is a payment request for Titan Agro Machinery for invoice BTD-90731, PO TAM-PO-610, issued 23.06.2026 and due 19.07.2026. Items: Precision die maintenance x1 at EUR 1340 = EUR 1340; Hardened guide pins x8 at EUR 58 = EUR 464; Tolerance inspection report x1 at EUR 185 = EUR 185. Net EUR 1989, standard VAT 23% EUR 457.47, gross EUR 2446.47. Status is unpaid and the amount outstanding is EUR 2446.47.

Please pay by bank transfer to account holder Blackridge Tool &amp; Die, AIB, IBAN IE47AIBK93115287654321, BIC AIBKIE2D.

Regards,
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

A quick follow-up on Cedar Grove Health Network: invoice SPD-55281, PO CGH-PO-188, dated 25.05.2026, was due 22.06.2026 and is now overdue. VAT is not applicable, so VAT 0 and VAT amount 0. The original gross total was USD 842; payment status is partially paid, and the amount still outstanding is USD 242.

Line summary:
Lab testing - metabolic panel, 6 × USD 122 = USD 732
Specimen pickup service, 2 × USD 55 = USD 110
Net USD 842 | Gross USD 842

A late fee applies: USD 24.4, payable on 24.07.2026. You can pay either by bank transfer to Sterling Path Diagnostics, Attijariwafa Bank, IBAN MA6401151900000123456789012, BIC BCMAMAMC, or via https://billing.sterlingpathdx.com/pay.

Best,
Amina Belkacem
Billing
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
Subject: PRA-21005 past due

Hello AP team,

For Harborline Trustees Ltd, invoice PRA-21005 (PO HTL-PO-902) was issued 14.04.2026 and due 18.05.2026, and it is now past due. Status: unpaid. Amount outstanding: GBP 3720.

Invoice PRA-21005
Enterprise risk assessment — 1 × GBP 2420 = GBP 2420
Governance workshop preparation — 1 × GBP 680 = GBP 680
Net GBP 3100
Standard VAT 20%: GBP 620
Gross GBP 3720

Please settle by bank transfer to account holder Pinnacle Risk &amp; Advisory, Santander UK, IBAN GB09ABBY09012644556677, BIC ABBYGB2L.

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

Sending over the payment reminder for Northshore Business Hotels. Invoice LCC-68394, PO NBH-PO-412, dated 10.06.2026 and due 08.07.2026, is currently unpaid with EUR 3050.4 outstanding.

Venue rental for training seminar 1 x EUR 2100 = EUR 2100; Coffee service 2 x EUR 190 = EUR 380. Net EUR 2480, standard VAT 23% EUR 570.4, gross EUR 3050.4.

Please make payment through the portal only: https://pay.lakesideconference.com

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
Subject: Re: RWT-44861 outstanding amount

Hi Oliver,

A note on the remaining balance for Pecan Trail Supermarket. Invoice RWT-44861, linked to PO PTS-PO-622, was issued 22.05.2026 and due 20.06.2026, so it is overdue. Payment status is partially paid, with EUR 235.66 still outstanding.

Breakdown:
- Bulk order of shelf-edge labels: 10 x EUR 29 = EUR 290
- Cleaning consumables: 8 x EUR 46 = EUR 368
- Net: EUR 658
- Standard VAT 27%: EUR 177.66
- Gross: EUR 835.66

A late fee applies already in the amount of EUR 18.25, due on 15.07.2026. Please pay by bank transfer to RiverPort Wholesale Traders, OTP Bank, IBAN HU42117730161111101800000000, BIC OTPVHUHB.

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

Hello AP team,

This is a reminder regarding invoices for Silver Oak Publishers. Invoice ELD-50118, PO SOP-PO-1017, dated 04.05.2026 and due 02.06.2026, is unpaid and overdue: Book cover redesign 1 x USD 1540 = USD 1540; Print production coordination 1 x USD 620 = USD 620; net USD 2160, VAT not applicable, VAT 0% and VAT amount USD 0, gross USD 2160, outstanding USD 2160. Invoice ELD-50163, PO SOP-PO-1032, dated 16.06.2026 and due 11.07.2026, is unpaid: Catalog layout adaptation 2 x USD 260 = USD 520; net USD 520, VAT not applicable, VAT 0% and VAT amount USD 0, gross USD 520, outstanding USD 520. Please pay by bank transfer to account holder Ember Lane Design House, Banque Misr, IBAN EG380019000500000000263180002, BIC BMISEGCX, or via https://portal.emberlanedesign.com/pay.

Best,
Yasmin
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
Subject: BRF-74102 payment status

Hi Ahmed,

Quick note for Harbor Square Offices: invoice BRF-74102 under PO HSO-PO-607 was issued 27.04.2026 and due 24.05.2026. Electrical inspection was 1 x USD 640 = USD 640, replacement circuit breakers were 6 x USD 38 = USD 228. Net amount USD 868; VAT not applicable, VAT 0%, VAT amount USD 0; gross USD 868. Status is paid and the amount outstanding is USD 0.

If you need the remittance reference matched, our bank transfer details are account holder Beacon Ridge Facilities, Bank of Alexandria, IBAN EG800033000100000012345678901, BIC ALEXEGCX.

Regards,
Nora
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
Subject: Reminder on SLF-88031

Hello AP team,

For Tidal Craft Imports, there are two open items in the portal at https://pay.summitlanefreight.com.

Invoice SLF-88031 | PO TCI-PO-740 | issued 18.05.2026 | due 16.06.2026 | status partially paid | outstanding EUR 654. Freight forwarding - ceramics shipment 1 x EUR 1880 = EUR 1880; Customs clearance 1 x EUR 390 = EUR 390; Warehouse handling 2 x EUR 92 = EUR 184. Net EUR 2454, zero-rated VAT, VAT 0%, VAT amount EUR 0, gross EUR 2454. This balance is overdue.

Invoice SLF-88076 | PO TCI-PO-752 | issued 29.06.2026 | due 21.07.2026 | status unpaid | outstanding EUR 95. Documentation amendment fee 1 x EUR 95 = EUR 95. Net EUR 95, zero-rated VAT, VAT 0%, VAT amount EUR 0, gross EUR 95.

Please settle both through the payment portal.

Thanks,
Pablo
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
Subject: RIP-62350 due 06.07.2026

Hi Henry,

For Beacon Quarry Equipment, please see invoice RIP-62350, PO BQE-PO-519, issued 05.06.2026 and due 06.07.2026. Hydraulic hose assemblies: 6 x EUR 84 = EUR 504. Bearing replacement set: 3 x EUR 128 = EUR 384. Net EUR 888; standard VAT 23%, VAT amount EUR 204.24; gross EUR 1092.24. Current status is unpaid and the amount outstanding is EUR 1092.24.

Please make payment by bank transfer to account holder RedForge Industrial Parts, mBank, IBAN PL27114020040000300201355387, BIC BREXPLPWMBK.

Kind regards,
Marta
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
Subject: Payment follow-up on NBS-31044

Hi Elliot,

This is a payment follow-up for Harbor Children&#39;s Clinic.

Invoice NBS-31044, PO HCC-PO-311, issued 15.04.2026 and due 17.05.2026, is unpaid and overdue. Items: Infusion pump servicing 2 x USD 460 = USD 920; Calibration certificate issuance 2 x USD 65 = USD 130. Net USD 1050, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 1050, amount outstanding USD 1050. A late fee applies on this invoice: USD 29.9, payable on 22.07.2026.

Invoice NBS-31081, issued 20.06.2026 and due 25.07.2026, is unpaid. Item: Vital signs monitor battery pack 4 x USD 78 = USD 312. Net USD 312, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 312, amount outstanding USD 312.

Payment can be made either by bank transfer to account holder NovaCare Biomedical Services, Habib Bank, IBAN PK36HABB0000001122334455, BIC HABBPKKA, or via https://billing.novacarebiomedical.com/pay.

Regards,
Sana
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

This is a payment request for Greenway Asset Management.

Invoice SCL-12093 | PO GAM-PO-2058 | issued 21.06.2026 | due 20.07.2026 | status unpaid
Legal advisory on fund documentation: 1 x USD 2480 = USD 2480
Compliance review memo: 1 x USD 760 = USD 760
Net USD 3240. VAT not applicable, rate 0%, VAT amount USD 0. Gross USD 3240. Outstanding USD 3240.

Please pay by bank transfer to Account Holder: Sterling Counsel LLP, Bank of America, IBAN US42BOFA00012345678965, BIC BOFAUS3N.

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
Subject: Payment request for BEH-50872

Hello AP team,

Please process the balance for Cedar Coast Resorts through our payment portal: https://pay.blueemberhospitality.com.
Invoice BEH-50872, PO CCR-PO-144, dated 01.06.2026 and due 05.07.2026, remains unpaid with USD 1070 outstanding. Items were Outdoor reception staffing, 5 at USD 110, line total USD 550, and Buffet service equipment rental, 2 at USD 260, line total USD 520. Net USD 1070; VAT not applicable, 0%, VAT USD 0; gross USD 1070.

Regards,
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
Subject: Re: CRS-44711 outstanding balance

Hi Aria,

A quick follow-up for Poppy Hill Mart on invoice CRS-44711.
Issued 30.04.2026, due 02.06.2026, status partially paid, and it is now overdue. PO PHM-PO-931.

Items:
- Bulk order of thermal receipt rolls: 12 x USD 26 = USD 312
- Store cleaning consumables: 9 x USD 37 = USD 333

Net USD 645. VAT not applicable, 0%, VAT USD 0. Gross USD 645. Amount still outstanding: USD 145.
A late fee applies: USD 14, payable on 29.07.2026.

Please remit by bank transfer to Account Holder Crestline Retail Supply, TD Canada Trust, IBAN CA77TDOM00055667788990, BIC TDOMCATTTOR.

Thanks,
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
Subject: FW: JIC-26603 past due

Hi David,

Just sending a reminder for Marlow Fine Chocolates regarding invoice JIC-26603.
It was issued on 17.05.2026, due 14.06.2026, status unpaid, and it is overdue. PO MFC-PO-708. Seasonal packaging artwork was 1 x EUR 1280 = EUR 1280; Print production - gift box sleeves was 4 x EUR 155 = EUR 620. Net EUR 1900, VAT standard at 25%, VAT EUR 475, gross EUR 2375. Outstanding amount is EUR 2375.

You can pay either by bank transfer to Account Holder Juniper Ink Creative at SEB, IBAN SE4550000000058398257466, BIC ESSESESS, or via https://billing.juniperinkcreative.com/pay.

Best regards,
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

Please see two open invoices for Highgate Civic Centre, both payable by bank transfer.

PSM-17844 | PO HCC-PO-990 | issued 20.06.2026 | due 22.07.2026 | status unpaid
Site cleanup: 2 x EUR 360 = EUR 720
Temporary barrier installation: 3 x EUR 115 = EUR 345
Net EUR 1065 | VAT standard 23% = EUR 244.95 | Gross EUR 1309.95 | Outstanding EUR 1309.95

PSM-17868 | issued 26.04.2026 | due 23.05.2026 | status unpaid
Drainage channel clearing: 1 x EUR 540 = EUR 540
Net EUR 540 | VAT standard 23% = EUR 124.2 | Gross EUR 664.2 | Outstanding EUR 664.2
This invoice is overdue. A late fee applies: EUR 21.3, payable on 18.07.2026.

Transfer details: Account Holder PillarStone Site Management, Bank Pekao, IBAN PL10124055551111000012345678, BIC PKOPPLPW.

Regards,
Tomasz Wi5bniewski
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

This is a payment request regarding Briar &amp; Co Imports. Invoice AML-93126, PO BCI-PO-1420, was issued 12.06.2026 and is due 10.07.2026. Freight forwarding - artisan goods: 1 x GBP 1940 = GBP 1940; Customs documentation: 1 x GBP 210 = GBP 210. Net GBP 2150. VAT 0% (zero-rated), VAT amount GBP 0. Gross GBP 2150. Status: unpaid. Amount outstanding: GBP 2150.

Please pay via our portal: https://portal.atlasmeridianlogistics.com/pay.

Best,
Farah Hassan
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

A quick note on the open balance for NorthPeak Drilling Systems. Invoice GIF-60315, linked to PO NDS-PO-4501, was issued on 23.05.2026 and was due on 19.06.2026, so it is now overdue. The invoice covers 10 machined steel sleeves at EUR 61 each = EUR 610, 2 heat treatment surcharge entries at EUR 140 each = EUR 280, and 1 quality audit report at EUR 320 = EUR 320.

Net is EUR 1210, VAT is standard at 25%, VAT amount EUR 302.5, gross total EUR 1512.5. Status is partially paid, and the amount still outstanding is EUR 412.5.

Please settle by bank transfer to: account holder Granby Industrial Fabricators, Privredna banka Zagreb, IBAN HR1723400091112223334, BIC PBZGHR2X.

Regards,
Lukas Horvat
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
Subject: SMS-21908 past due

Hi Victor,

For Parkview Urgent Care, invoice SMS-21908 / PO PUC-PO-617 was issued 09.05.2026 and due 07.06.2026, and it is now past due. Items are: ECG machine servicing, 1 at USD 880, line total USD 880; replacement sensor cable set, 3 at USD 74, line total USD 222.

Net USD 1102. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 1102. Status: unpaid. Amount outstanding: USD 1102. A late fee applies: USD 26.75, payable on 09.07.2026.

You can pay either by portal at https://pay.silverlinemedtech.com or by bank transfer to Silverline MedTech Support, OCBC Bank, IBAN SG15OCBC1234567890123, BIC OCBCSGSG.

Thanks,
Laura Nguyen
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
Subject: Invoice BFA-33270 for payment

Hello team,

Please see the payment details below for Stonebrook Leasing Corp.

Invoice BFA-33270 | PO SLC-PO-730 | issued 14.06.2026 | due 17.07.2026
- Financial due diligence review: 1 x GBP 2360 = GBP 2360
- Supporting analytics pack: 1 x GBP 590 = GBP 590
- Net: GBP 2950
- VAT: standard, 20%, GBP 590
- Gross: GBP 3540
- Status: unpaid
- Outstanding: GBP 3540

Kindly remit by bank transfer to account holder Bridgewell Financial Advisory, Lloyds Bank, IBAN GB43LOYD30124599887766, BIC LOYDGB21012.

Regards,
Andrew Baker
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
Subject: Re: OCE-14856 outstanding via portal

Hi Marcus,

Just following up on the remaining balance for Lantern Bay Convention Hotel.
Invoice OCE-14856, PO LBH-PO-204, issue date 02.06.2026, due 30.06.2026, is overdue.

AV equipment rental - 3 x EUR 420 = EUR 1260
Event staffing - 5 x EUR 98 = EUR 490
Net EUR 1750
Standard VAT 22% = EUR 385
Gross EUR 2135
Status: partially paid
Still outstanding: EUR 635

A late fee applies already: EUR 32, due on 20.07.2026.
Please pay through the billing portal: https://billing.opalcrestevents.com/pay

Best regards,
Bianca Moretti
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
Subject: Invoice GTS-27519 due 23 Jul 2026

Hi Chloe,

This is a payment request for Hearthside Mini Mart. Invoice GTS-27519 was issued on 19.06.2026 and is due on 23.07.2026; status is unpaid and the amount outstanding is EUR 728.28.

GTS-27519
Bulk order of storage bins: 6 x EUR 52 = EUR 312
Packaging materials - carry bags: 12 x EUR 25 = EUR 300
Net EUR 612 | VAT standard 19% = EUR 116.28 | Gross EUR 728.28

Please pay by bank transfer to account holder GreenPort Trade Supplies, BCR, IBAN RO09RNCB0072049712340001, BIC RNCBROBU.

Best regards,
Ivan Petrescu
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

Hello AP team,

We’re following up on invoice NCS-39861 for Riverbend Home Goods, PO RHG-PO-901. It was issued on 06.05.2026 and was due on 04.06.2026, so it is now overdue. Status remains unpaid, with EUR 3135.4 outstanding.

The invoice covers catalog print production, 2 at EUR 540 each, line total EUR 1080, and campaign management - summer sale, 1 at EUR 1490, line total EUR 1490. Net amount is EUR 2570. Standard VAT is 22%, VAT amount EUR 565.4, gross total EUR 3135.4.

You can settle this either by bank transfer to North Canvas Studio, BPER Banca, IBAN IT21Q0538701601000001234567, BIC BPMOIT22XXX, or through https://pay.northcanvasstudio.com.

Regards,
Chiara Bianchi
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
Subject: TFW-50814 / multiple invoices for payment

Hi Sara,

For Maple Court Residences, we have two open invoices by bank transfer only.

Invoice TFW-50814 | PO MCR-PO-517 | issued 25.04.2026 | due 23.05.2026. It is overdue, status unpaid, amount outstanding USD 1060. Items: Roof drainage inspection 1 x USD 690 = USD 690; Common-area lighting repair 2 x USD 185 = USD 370. Net USD 1060. VAT not applicable, VAT 0%, VAT amount 0, gross USD 1060. A late fee applies: USD 23.4, payable on 31.07.2026.

Invoice TFW-50859 | issued 28.06.2026 | due 27.07.2026. Status unpaid, amount outstanding USD 192. Item: Replacement door closers 4 x USD 48 = USD 192. Net USD 192. VAT not applicable, VAT 0%, VAT amount 0, gross USD 192.

Please remit to TrueNorth Facility Works, Scotiabank, IBAN CA89NOSC00066778899001, BIC NOSCCATT.

Thanks,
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

Quick note for Elm River Imports on invoice CRF-66701, PO ERI-PO-233. Issued 18.06.2026, due 16.07.2026, status unpaid, outstanding EUR 678.
Customs clearance 1 x EUR 420 = EUR 420; Warehouse handling 3 x EUR 86 = EUR 258.
Net EUR 678. VAT is zero-rated: VAT 0%, VAT amount EUR 0, gross EUR 678.
Please pay via the portal: https://portal.cobaltroutefreight.com/pay.

Best,
Sofia Ivanova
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
Subject: Re: SFE-28440 outstanding balance

Hello AP team,

I’m writing about the remaining balance for Harbor Steel Fabricators on invoice SFE-28440, PO HSF-PO-1448. The invoice date was 31.05.2026 and the due date was 28.06.2026, so it is now overdue. Current status is partially paid, and the amount still outstanding is EUR 493.4.

Breakdown:
- Replacement cutting heads: 4 x EUR 215 = EUR 860
- Machine calibration: 1 x EUR 610 = EUR 610
Net amount: EUR 1470
Standard VAT: 22%
VAT amount: EUR 323.4
Gross amount: EUR 1793.4

Please arrange payment by bank transfer to account holder Summit Forge Equipment, NLB Banka, IBAN SI56192001234567892, BIC LJBASI2X.

Kind regards,
Marko Knezevic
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
Subject: Reminder: HMS-99270 payment

Hi Aiden,

This is a reminder regarding invoices for Springfield Dental Care. Invoice HMS-99270, PO SDC-PO-771, issued 20.05.2026 and due 18.06.2026, remains unpaid and overdue. Items: Dental sterilization pouches 12 x EUR 31 = EUR 372; Chair-side suction tips 10 x EUR 29 = EUR 290; Autoclave servicing 1 x EUR 460 = EUR 460. Net EUR 1122, zero-rated VAT 0%, VAT EUR 0, gross EUR 1122. Outstanding: EUR 1122. A late fee applies: EUR 28.6, payable on 27.07.2026.

You can pay by bank transfer to account holder HarborView Medical Supplies, Alpha Bank, IBAN GR1601101250000000012300695, BIC CRBAGRAA, or via https://pay.harborviewmedical.com.

Best,
Olga Mihailova
Billing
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
Subject: NTL-54018 due 29.07.2026

Hi Mila,

A quick note on the open invoice for Aster Holdings BV. Invoice NTL-54018 (PO AHB-PO-9022) was issued 24.06.2026 and is due 29.07.2026; status is unpaid, with EUR 2904 outstanding.

Summary:
- Corporate compliance review: 1 x EUR 1980 = EUR 1980
- Board resolution drafting: 1 x EUR 420 = EUR 420
- Net EUR 2400; VAT 21% = EUR 504; Gross EUR 2904

Please remit by bank transfer to NorthBridge Tax &amp; Legal, ABN AMRO, IBAN NL14ABNA0417164300, BIC ABNANL2A.

Regards,
Paul Henderson
Accounts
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
Subject: VOE-71266 outstanding balance

Hello AP team,

For Riverside Boutique Hotel, invoice VOE-71266 / PO RBH-PO-117 was issued 11.04.2026 and due 14.05.2026. It is unpaid, with GBP 3804 outstanding, and is now overdue.

Wedding reception planning fee — 1 x GBP 2350 = GBP 2350
AV equipment rental — 2 x GBP 410 = GBP 820
Net GBP 3170
VAT 20% GBP 634
Gross GBP 3804

A late fee applies: GBP 81, due by 24.07.2026. Payment should be made through the portal only: https://billing.velvetoakevents.com/pay.

Kind regards,
Natalie Ross
Accounts Receivable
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
Subject: BMS-30672 payment details

Hi Emma,

Just sending over the payment details for TownSquare Grocers.

Invoice BMS-30672, PO TSG-PO-643, issued 15.06.2026, due 19.07.2026, status unpaid. Shelf labels 12 x EUR 25 = EUR 300; Cleaning consumables 7 x EUR 39 = EUR 273. Net EUR 573, VAT 19% EUR 108.87, gross EUR 681.87. Amount outstanding is EUR 681.87.

Please pay by bank transfer to Brookfield Merchants Supply, Sparkasse, IBAN DE55760501010012345678, BIC BYLADEM1NRS.

Thanks,
Felix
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
Subject: Re: LSC-88015 remaining balance

Hi Noah,

Following up on the remaining balance for Cedar Lane Stationery. Invoice LSC-88015, linked to PO CLS-PO-441, was issued 28.05.2026 and was due 26.06.2026. Current status is partially paid, and the outstanding balance is EUR 720, so the invoice is overdue.

Items on LSC-88015:
- Brand design refresh: 1 x EUR 1720 = EUR 1720
- Print production for in-store signage: 3 x EUR 210 = EUR 630

Totals are: net EUR 2350, VAT 20% EUR 470, gross EUR 2820.

Payment can be made either by bank transfer to account holder Lighthouse Story Creative, Société Générale, IBAN FR7630003000400002021690705, BIC SOGEFRPP, or through the portal: https://pay.lighthousestorycreative.com.

Best regards,
Camille Dupont
Accounts Receivable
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
Subject: Reminder: Invoice GLE-7148 outstanding

Hi Lucas,

This is a reminder regarding invoice GLE-7148 for Orchid Bay Hotels. Issued 25.04.2026, due 21.05.2026, it is now overdue and remains unpaid with USD 2665 outstanding. PO OBH-PO-771.

Items: Conference room AV equipment rental 2 x USD 650 = USD 1300; Event staffing - banquet support 6 x USD 140 = USD 840; Stage backdrop installation 1 x USD 525 = USD 525. Net USD 2665. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 2665.

Please pay by bank transfer to account holder Golden Lantern Events, DBS Bank, IBAN SG62DBSS0001234567890, BIC DBSSSGSG.

Best,
Mei Lin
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
Subject: Payment request for SWM-55109

Hello AP team,

Please see the current balances for Green Basket Grocers. Invoice SWM-55109 was issued 03.06.2026 and is due 22.07.2026; status unpaid, outstanding USD 827. VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 827. Items are Bulk order of shelf labels 10 x USD 27.5 = USD 275 and Packaging materials - kraft bags 12 x USD 46 = USD 552.

Invoice SWM-55188, PO GBG-22419, was issued 08.05.2026 and due 14.06.2026; status partially paid, outstanding USD 144, and it is overdue. VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 644. Items: Restocking fee for returned dry goods 1 x USD 180 = USD 180; Bulk order of cleaning consumables 8 x USD 58 = USD 464. A late fee applies: USD 19.75, payable on 13.07.2026.

Payment can be made either by bank transfer to Summit Wholesale Mercantile at Wells Fargo, IBAN US64WFBI00098765432145, BIC WFBIUS6S, account holder Summit Wholesale Mercantile, or via https://pay.summitwholesale.com.

Regards,
Noah Wilson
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
Subject: Invoice BCS-26091 due 10 July

Hi Priya,

A quick note on invoice BCS-26091 for Northfield Artisan Foods, PO NAF-PO-1182. It was issued 20.05.2026 and is due 10.07.2026; status is unpaid and the amount outstanding is EUR 3369.85.

Line items: Print production for seasonal packaging inserts 4 x EUR 210 = EUR 840; Campaign management - social launch 1 x EUR 1450 = EUR 1450; Product photography retouching 3 x EUR 165 = EUR 495. Net EUR 2785, standard VAT 21%, VAT amount EUR 584.85, gross EUR 3369.85.

Please pay through our payment portal: https://billing.brightharborcreative.com/pay.

Thanks,
Isla Fraser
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
Subject: Follow-up on invoice SSS-9816

Hi Grace,

Sending over a quick balance note for Red Elm Developments.

Invoice SSS-9816 | PO RED-PO-4437 | issued 12.05.2026 | due 03.06.2026 | status partially paid | outstanding EUR 898. This one is overdue. Items: Site cleanup and debris removal 3 x EUR 390 = EUR 1170; Temporary fencing rental 2 x EUR 210 = EUR 420; Portable lighting setup 1 x EUR 325 = EUR 325. Net EUR 1915, standard VAT 20%, VAT amount EUR 383, gross EUR 2298. A late fee applies: EUR 42, payable on 25.07.2026.

Invoice SSS-9864 | issued 21.06.2026 | due 30.07.2026 | status unpaid | outstanding EUR 330. Item: Concrete washout area maintenance 1 x EUR 275 = EUR 275. Net EUR 275, standard VAT 20%, VAT amount EUR 55, gross EUR 330.

Please settle by bank transfer to account holder Stonegate Site Services, NatWest, IBAN GB45NWBK60161331945028, BIC NWBKGB2L.

Regards,
Hugo Martin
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

Hello team,

Please arrange payment of invoice TVC-33218 for Aurora Components LLC, PO ACL-5572. The invoice date is 26.05.2026 and the due date is 17.07.2026. Status is unpaid and the outstanding amount is EUR 1550.

Details: Palletized road freight 4 x EUR 315 = EUR 1260; Cross-dock handling 2 x EUR 145 = EUR 290. Net EUR 1550. VAT is zero-rated, VAT 0%, VAT amount EUR 0. Gross EUR 1550.

Payment method is bank transfer to account holder TransVale Cargo Partners, bank Santander, IBAN ES4821000418450200051332, BIC CAIXESBBXXX.

Kind regards,
Camila Silva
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

MIS-62044 | PO PGF-PO-8920 | issued 27.04.2026 | due 02.06.2026 | unpaid and overdue
- Servo motor replacement kit: 2 x EUR 980 = EUR 1960
- On-site machine calibration: 1 x EUR 640 = EUR 640
Net EUR 2600 | standard VAT 19% = EUR 494 | gross EUR 3094 | outstanding EUR 3094

MIS-62107 | PO PGF-PO-8951 | issued 18.06.2026 | due 21.07.2026 | unpaid
- Quality audit of tempering line: 1 x EUR 1180 = EUR 1180
Net EUR 1180 | standard VAT 19% = EUR 224.2 | gross EUR 1404.2 | outstanding EUR 1404.2

Please pay via our portal: https://pay.mekoraindustrial.com/invoice

Best,
Hiro Tanaka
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

A quick follow-up for Pinecrest Community Hospital on invoice RDL-11873. Issued 14.04.2026 and due 13.05.2026, it is partially paid with GBP 306 still outstanding, and it is overdue. The invoice covers Lab testing - hematology panel, 9 x GBP 86 = GBP 774, and Courier transport for specimens, 3 x GBP 44 = GBP 132. Net GBP 906, zero-rated VAT 0% = GBP 0, gross GBP 906.

A late fee applies: GBP 22, payable on 10.07.2026.
You can pay either through https://portal.riversidediagnostics.com/pay or by bank transfer to Riverside Diagnostic Labs, Lloyds Bank, IBAN GB21LOYD30987655443322, BIC LOYDGB2L.

Kind regards,
Fatima Elamin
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

For Eastmoor Infrastructure Ltd, please see payment details for invoice KLC-4470, PO EIL-PO-1173.

Issued: 07.06.2026
Due: 14.07.2026
Status: unpaid

Items:
- Contract review for subcontractor agreements — 1 x EUR 1650 = EUR 1650
- Regulatory filing support — 2 x EUR 420 = EUR 840

Totals: net EUR 2490, standard VAT 21% EUR 522.9, gross EUR 3012.9, amount outstanding EUR 3012.9.

Please remit by bank transfer to Keystone Legal Chambers, Bank of Ireland, IBAN IE29AIBK93115212345678, BIC AIBKIE2D.

Regards,
Charlotte Hughes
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

Hello Accounts Payable,

Following up on billing for Crescent Summit Resorts.

Invoice SBH-20561 / PO CSR-909 / dated 02.06.2026 / due 01.07.2026 / status unpaid / outstanding USD 3020 - this one is overdue.
Banquet catering for corporate retreat, 1 x USD 2400 = USD 2400.
Coffee break service, 2 x USD 310 = USD 620.
Net USD 3020. VAT not applicable, VAT 0% = USD 0. Gross USD 3020.

Also for your records: invoice SBH-20594 / PO CSR-914 / dated 20.06.2026 / due 29.07.2026 / status paid / outstanding USD 0.
Linen rental for executive event, 5 x USD 78 = USD 390.
Reception staffing, 4 x USD 95 = USD 380.
Net USD 770. VAT not applicable, VAT 0% = USD 0. Gross USD 770.

Payment for the open balance should be made through our portal: https://payments.silverbirchhospitality.com

Thank you,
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
Subject: Re: OTD-77834 outstanding amount

Hi Ella,

Just a reminder for Harbor Street Market regarding invoice OTD-77834, issued 05.04.2026 and due 10.05.2026. It is partially paid, with EUR 212.29 still outstanding, and the balance is overdue.

Items were: Bulk order of paper cups 12 x EUR 29 = EUR 348; Packaging materials - deli wrap 10 x EUR 41 = EUR 410; Restocking fee adjustment 1 x EUR 65 = EUR 65. Net EUR 823, standard VAT 23% = EUR 189.29, gross EUR 1012.29.

A late fee applies: EUR 15, due by 28.07.2026.
Please pay by bank transfer to Oakline Trade Distributors, PKO Bank Polski, IBAN PL61109010140000071219812874, BIC BPKOPLPW.

Best regards,
Jakub Nowak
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

This is a payment request for TerraBloom Botanicals.

Invoice LFC-3106, PO TB-4401, issued 09.06.2026, due 08.07.2026. Items: Brand design refinement, qty 1, unit price EUR 1850, line total EUR 1850; Print production for retail flyers, qty 3, unit price EUR 220, line total EUR 660. Net EUR 2510, VAT 20% EUR 502, gross EUR 3012. Status: unpaid. Amount outstanding: EUR 3012.

You can pay by bank transfer or via https://pay.lumenforgecreative.com. Bank details: account holder Lumen Forge Creative, BNP Paribas, IBAN FR7630006000011234567890189, BIC BNPAFRPP.

Best,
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
Subject: GAF-6021 for payment

Hello AP team,

Please arrange payment for Willow Court Residences for invoice GAF-6021. PO WCR-PO-118, invoice date 27.06.2026, due 25.07.2026, status unpaid, outstanding EUR 900.

Lift maintenance inspection: 1 x EUR 480 = EUR 480. Replacement control relays: 4 x EUR 67.5 = EUR 270. Net EUR 750, standard VAT 20% EUR 150, gross EUR 900.

Payment is by bank transfer only: Granite Arc Facilities, Standard Chartered, IBAN GB33SCBL60910411223344, BIC SCBLGB2L.

Regards,
Mohammed Hassan
Accounts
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

Quick note on two invoices for NorthGate Homewares.

BAL-90155 | PO NGH-PO-602 | issued 19.05.2026 | due 18.06.2026 | status unpaid | outstanding GBP 1520. This one is overdue. Container drayage 2 x GBP 540 = GBP 1080; Warehouse handling 5 x GBP 88 = GBP 440. Net GBP 1520, VAT 0% GBP 0, gross GBP 1520. A late fee applies: GBP 27.5, payable on 26.07.2026.

BAL-90208 | PO NGH-PO-614 | issued 23.06.2026 | due 20.07.2026 | status unpaid | outstanding GBP 222. Last-mile delivery surcharge 3 x GBP 74 = GBP 222. Net GBP 222, zero-rated VAT 0% GBP 0, gross GBP 222.

Please pay through https://portal.blueatlaslogistics.com/pay.

Regards,
Luca Rossi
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
Subject: Payment follow-up: FRC-44270

Hello AP team,

Please review the open balances for Delta Marine Engineering.

Invoice FRC-44270, issued 15.04.2026, due 25.05.2026, is partially paid and overdue. Outstanding amount is EUR 972.81. Lines: Stainless steel couplings, 12 x EUR 58 = EUR 696; Pressure gauge assemblies, 4 x EUR 185 = EUR 740; Machine calibration visit, 1 x EUR 525 = EUR 525. Net EUR 1961, VAT 21% EUR 411.81, gross EUR 2372.81.

Invoice FRC-44311, issued 30.05.2026, due 06.07.2026, status unpaid, outstanding EUR 278.3. Seal kit replenishment, 5 x EUR 46 = EUR 230. Net EUR 230, VAT 21% EUR 48.3, gross EUR 278.3.

Please remit by bank transfer to account holder ForgeRiver Components, ING Bank, IBAN NL91INGB0001234567, BIC INGBNL2A.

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
Subject: MCS-14582 payment confirmation reference

Hi Zoe,

For Elm Park Surgical Centre, this is a record note for invoice MCS-14582. PO EPS-2301, issued 29.04.2026, due 08.06.2026. Equipment servicing - patient monitor: 2 x EUR 360 = EUR 720; Calibration certificate processing: 2 x EUR 55 = EUR 110. Net EUR 830, zero-rated VAT 0% EUR 0, gross EUR 830. Status: paid. Amount outstanding: EUR 0.

Payment method on file is bank transfer or portal: Morningside Clinical Services, MUFG Bank, IBAN JP12MUFG000123456789, BIC BOTKJPJT, or https://billing.morningsideclinical.com/pay.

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
Subject: Payment request for invoice NCP-6629

Hi Accounts Payable,

This is a reminder regarding invoices for Riverstone Capital Advisors. Invoice NCP-6629, PO RCA-PO-330, issued 20.04.2026 and due 28.05.2026, remains unpaid and overdue: AML compliance review 1 x USD 2250 = USD 2250; Policy gap assessment 1 x USD 740 = USD 740. Net USD 2990, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 2990, outstanding USD 2990. A late fee applies: USD 54, payable by 30.07.2026.

Invoice NCP-6661, issued 24.06.2026 and due 15.07.2026, is unpaid: Regulatory update briefing 1 x USD 480 = USD 480. Net USD 480, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 480, outstanding USD 480. Please pay via our portal: https://pay.northbridgecompliance.com.

Regards,
Thandiwe Dlamini
Accounts Receivable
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

A quick note on invoice VTE-39017 for Saffron Peak Conference Center. Issued 17.05.2026, due 12.06.2026, PO SPC-1210, status partially paid, and the remaining balance of USD 830 is overdue.

Breakdown: Event staffing - registration desk 8 x USD 95 = USD 760; AV equipment rental 2 x USD 540 = USD 1080; Cocktail catering setup 1 x USD 890 = USD 890. Net USD 2730, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 2730.

Please remit by bank transfer to Velvet Table Events, CIBC, IBAN CA54CIBC00011222333444, BIC CIBCCATT.

Best,
Lucy Parker
Billing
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

For Juniper Lane Stores, invoice MQS-58440 was issued on 16.06.2026 and is due 18.07.2026. PO JLS-PO-814, status unpaid, amount outstanding USD 591.

Items: Bulk order of display tags 9 x USD 31 = USD 279; Packaging materials - gift tissue 12 x USD 26 = USD 312. Net USD 591, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 591.

Please pay by bank transfer to MarketQuay Supply Co at ANZ, account holder MarketQuay Supply Co, IBAN AU81ANZB012345678901234, BIC ANZBAU3M.

Thanks,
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

Hello finance team,

For Everbrook Learning Press:

Invoice PKM-27088
issued 13.04.2026, due 19.05.2026, PO ELP-PO-502.
Status: unpaid. This one is overdue.
Campaign management for summer catalog — 1 x EUR 1680 = EUR 1680
Print production - poster series — 5 x EUR 120 = EUR 600
Net EUR 2280, VAT at 20% EUR 456, gross EUR 2736, outstanding EUR 2736.
A late fee applies: EUR 63.2, due by 21.07.2026.

Invoice PKM-27111
issued 22.06.2026, due 28.07.2026, PO ELP-PO-517.
Status: paid. Outstanding EUR 0.
Social media creative adaptation — 2 x EUR 245 = EUR 490
Net EUR 490, VAT at 20% EUR 98, gross EUR 588.

Payment for the open balance should be made through https://portal.paperkitemarketing.com/pay.

Kind regards,
Renata Sousa
Billing Desk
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
Subject: Re: IBC-44129 now past due

Hi Mina,

This is a payment request for Cobalt Offices Ltd. Invoice IBC-44129, PO COL-PO-223, was issued 09.05.2026 and due 04.06.2026. Status is unpaid and it is now overdue.

Line items: Electrical inspection 1 x EUR 720 = EUR 720; Replacement LED fixtures 10 x EUR 42 = EUR 420. Net EUR 1140, VAT 23% EUR 262.2, gross EUR 1402.2, amount outstanding EUR 1402.2.

You can pay either by bank transfer to Ironwood Building Care, Ulster Bank, IBAN IE66ULSB98567412345678, BIC ULSBIE2D, or through https://pay.ironwoodbuildingcare.com.

Regards,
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
Subject: Payment request for EBF-18832

Hello AP team,

This is a reminder regarding invoices for Silver Pine Furnishings. Invoice EBF-18832, dated 26.06.2026 and due 31.07.2026: Freight forwarding - regional distribution 1 x USD 1720 = USD 1720; Liftgate delivery surcharge 2 x USD 68 = USD 136. Net USD 1856, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 1856; status unpaid, outstanding USD 1856.

Invoice EBF-18857 (PO SPF-7044), dated 01.05.2026 and due 03.06.2026, is overdue. Warehouse handling 6 x USD 82 = USD 492. Net USD 492, VAT not applicable, VAT 0%, VAT amount USD 0, gross USD 492; status partially paid, outstanding USD 92. A late fee applies: USD 17.5, payable on 27.07.2026.

Please pay by bank transfer to account holder EastBridge Freight Network, Emirates NBD, IBAN AE070260000000123456789, BIC EBILAEAD.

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

A quick follow-up for Lakeshore Pump Systems on invoice AFT-53007, PO LPS-PO-9981. Issued 03.05.2026, due 27.05.2026, and now overdue. Items were: Cutting tool inserts 12 x EUR 39 = EUR 468; Machine alignment service 1 x EUR 890 = EUR 890; Hydraulic seal assortment 5 x EUR 76 = EUR 380. Net EUR 1738, VAT 19% = EUR 330.22, gross EUR 2068.22. Status is unpaid and the outstanding balance is EUR 2068.22. A late fee applies in the amount of EUR 44.9, due on 19.07.2026.

Payment method is via portal only: https://billing.apexfoundrytools.com/pay

Regards,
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

Please process invoice CIS-90411 for Harborview Oncology Center, issued 11.06.2026 and due 20.07.2026.

Ultrasound probe servicing — 1 x EUR 1180 = EUR 1180
Calibration report issuance — 1 x EUR 95 = EUR 95
PO HOC-PO-611
Net EUR 1275; zero-rated VAT, VAT 0%, VAT amount EUR 0; gross EUR 1275.
Status: unpaid. Outstanding: EUR 1275.

Please remit by bank transfer to ClearPath Imaging Services, Crédit Agricole, IBAN FR1420041010050500013M02606, BIC AGRIFRPP.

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
Subject: Payment reminder - MTA-7426 and additional invoice

Hi Ava,

Sending a short billing note for Pine Harbor Shipping Ltd covering multiple invoices.

Invoice MTA-7426
Issued 17.04.2026 | Due 30.05.2026 | PO PHS-PO-177 | now overdue
- VAT filing support: 1 x EUR 960 = EUR 960
- Quarterly tax advisory: 1 x EUR 1240 = EUR 1240
Net EUR 2200, VAT 19% EUR 418, gross EUR 2618. Status partially paid. Amount outstanding: EUR 618.

Invoice MTA-7452
Issued 25.06.2026 | Due 24.07.2026
- Transfer pricing memo review: 1 x EUR 780 = EUR 780
Net EUR 780, VAT 19% EUR 148.2, gross EUR 928.2. Status unpaid. Amount outstanding: EUR 928.2.

Please settle by bank transfer to account holder Meridian Tax Advisory, Commerzbank, IBAN DE88500400009876543210, BIC COBADEFFXXX.

Best,
Jonas Weber
Accounts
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

We are following up on invoice HCC-33109 for Blue Summit Venues, PO BSV-PO-553. It was issued 14.05.2026 and due 11.06.2026, and it is now overdue.

Items supplied:
Catering for executive breakfast, 2 x GBP 620 = GBP 1240
Service staff, 5 x GBP 96 = GBP 480

Net amount GBP 1720, VAT 20% GBP 344, gross GBP 2064. Payment status is unpaid and the outstanding amount is GBP 2064. A late fee applies in the amount of GBP 31.8, payable on 17.07.2026.

Please complete payment through the portal: https://pay.harborcrestcatering.com

Kind regards,
Ana Petrovic
Accounts Receivable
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

This is a payment request for Fresh Root Organics regarding invoice PGD-61024, PO FRO-PO-841, issued 30.05.2026 and due 13.07.2026. Items: Bulk order of produce crates 7 x USD 54 = USD 378; Packaging materials - produce liners 10 x USD 29 = USD 290; Restocking fee reversal adjustment 1 x USD 35 = USD 35. Net USD 703; VAT not applicable, VAT 0% and VAT amount USD 0; gross USD 703. Status: unpaid. Amount outstanding: USD 703. Please pay by bank transfer to account holder Prairie Gate Distribution, Royal Bank of Canada, IBAN CA18ROYC00044332211009, BIC ROYCCAT2.

Regards,
Owen Thompson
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
Subject: Payment request for CQA-11890

Hello AP team,

Please arrange payment for Beacon Heritage Museum invoice CQA-11890, PO BHM-PO-2230. Issued 06.06.2026, due 19.07.2026, currency EUR. Line details: Exhibition brochure print production, 3 at EUR 410, line total EUR 1230; Campaign management for member outreach, 1 at EUR 1380, line total EUR 1380. Net EUR 2610, standard VAT 21%, VAT amount EUR 548.1, gross EUR 3158.1. Payment status is unpaid and the amount outstanding is EUR 3158.1. You can pay either by bank transfer to Canvas &amp; Quill Agency, BBVA, IBAN ES9121000418450200056789, BIC BBVAESMMXXX, or via https://billing.canvasquillagency.com/pay.

Best,
Maria Garcia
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
Subject: EPM-27005 and additional invoice summary

Hi Lina,

Please review two invoices for Oak Terrace Business Park.

Invoice EPM-27005 | PO OTB-PO-402 | issued 24.04.2026 | due 26.05.2026 | EUR.
Grounds maintenance - monthly service: 2 x EUR 340 = EUR 680.
Drainage inspection: 1 x EUR 410 = EUR 410.
Net EUR 1090; standard VAT 21%; VAT EUR 228.9; gross EUR 1318.9.
Status: partially paid. Amount outstanding: EUR 518.9. This invoice is overdue.

Invoice EPM-27049 | PO OTB-PO-417 | issued 29.06.2026 | due 27.07.2026 | EUR.
Replacement corridor signage: 4 x EUR 38 = EUR 152.
Net EUR 152; standard VAT 21%; VAT EUR 31.92; gross EUR 183.92.
Status: unpaid. Amount outstanding: EUR 183.92.

Please send payment by bank transfer to EverStone Property Maintenance, ČSOB, IBAN CZ6508000000192000145399, BIC CEKOCZPP.

Thanks,
Peter Novak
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
Subject: PRS-51207 payment status confirmation

Hi James,

Quick note for Arbor Textile Traders on invoice PRS-51207, issued 08.05.2026 and due 05.06.2026, in EUR. Items were Customs clearance 1 x EUR 460 = EUR 460, Ocean freight documentation 2 x EUR 140 = EUR 280, and Warehouse handling 4 x EUR 72 = EUR 288. Net EUR 1028; VAT 0%, zero-rated VAT, VAT amount EUR 0; gross EUR 1028. Status is paid, and the amount outstanding is EUR 0. Payment method on this account is via portal: https://portal.polarrouteshipping.com/payments.

Regards,
Elena Popescu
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
Subject: Payment request for HFM-82176 and HFM-82204

Hello AP team,

Please arrange payment for Vista Rail Systems on the two invoices below.

Invoice HFM-82176, PO VRS-PO-5188, issued 01.06.2026, due 06.07.2026, EUR. Machined bracket assemblies 12 x EUR 74 = EUR 888; Dimensional quality audit 1 x EUR 460 = EUR 460. Net EUR 1348, standard VAT 22%, VAT amount EUR 296.56, gross EUR 1644.56. Status: unpaid. Amount outstanding: EUR 1644.56.

Invoice HFM-82204, PO VRS-PO-5201, issued 12.04.2026, due 19.05.2026, EUR. Replacement gearbox housing 2 x EUR 690 = EUR 1380. Net EUR 1380, standard VAT 22%, VAT amount EUR 303.6, gross EUR 1683.6. Status: unpaid. Amount outstanding: EUR 1683.6. This invoice is past due. A late fee applies: EUR 58, payable on 16.07.2026.

Payment method is bank transfer to Helix Forge Manufacturing, UniCredit, IBAN IT60X0542811101000000123456, BIC UNCRITMM.

Kind regards,
Sara Conti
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

This is a quick payment request for North Meadow Pediatrics. Invoice WCE-24019, PO NMP-PO-90, was issued 18.06.2026 and is due 16.07.2026. Items: Pediatric exam table servicing x1 at USD 740 = USD 740; Blood pressure cuff sets x6 at USD 52 = USD 312. Net USD 1052. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 1052. Status: unpaid. Outstanding: USD 1052. Please pay by bank transfer to account holder WellSpring Clinical Equipment, QNB, IBAN QA58QNBA000000123456789123456, BIC QNBAQAQA.

Regards,
Reem Yousef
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

A quick follow-up for Monarch Estates Group: invoice ALA-9072, linked to PO MEG-PO-3312, was issued on 10.05.2026 and was due on 09.06.2026, so it is now overdue. It covers Audit services for rental income accounts, 1 at GBP 2140, line total GBP 2140, and Supporting schedules review, 1 at GBP 560, line total GBP 560. Net GBP 2700, VAT at 20% GBP 540, gross GBP 3240. Status is partially paid, with GBP 940 still outstanding. Payment can be made either by bank transfer to Argent Ledger Advisory, Standard Bank, IBAN ZA21SBZA0510010001234567, BIC SBZAZAJJ, or through https://pay.argentledger.com.

Best,
Henry Foster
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

Please review the two invoices for Grand Pier Hospitality.

MHE-66042 | PO GPH-PO-501 | issued 02.05.2026 | due 31.05.2026 | status unpaid | overdue | outstanding GBP 3108.
Venue rental - breakout hall: 1 x GBP 1950 = GBP 1950.
AV technician support: 2 x GBP 320 = GBP 640.
Net GBP 2590, VAT 20% GBP 518, gross GBP 3108. A late fee applies: GBP 72.4, payable on 11.07.2026.

MHE-66091 | issued 28.06.2026 | due 22.07.2026 | status unpaid | outstanding GBP 422.4.
Event staffing - ushers: 4 x GBP 88 = GBP 352.
Net GBP 352, VAT 20% GBP 70.4, gross GBP 422.4.

Please pay through the portal: https://portal.maplehallevents.com/pay

Kind regards,
Claire Lefebvre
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

Just sending over the payment request for Clover Street Convenience — invoice HSW-11487, PO CSC-PO-770. Issued 17.06.2026, due 14.07.2026, status unpaid, amount outstanding USD 860.

Items: Bulk order of beverage carriers 8 x USD 34 = USD 272; Packaging materials - receipt rolls 12 x USD 27 = USD 324; Store cleaning consumables 6 x USD 44 = USD 264.

Net USD 860. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 860.
Please pay by bank transfer: account holder Harbor Shelf Wholesale, Banco Santander México, IBAN MX74BSMX00012345678901, BIC BSMXMXMM.

Thanks,
Diego Morales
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

A brief reminder for Willow Harbor Distillery regarding invoice NBW-48002 under PO WHD-PO-220. The invoice was issued on 22.04.2026 and was due on 01.06.2026, so the remaining balance is now overdue.

Work billed was:
- Label redesign concept work — 1 x EUR 1320 = EUR 1320
- Print production supervision — 2 x EUR 340 = EUR 680

Net amount is EUR 2000, VAT is charged at 20% and comes to EUR 400, making the gross total EUR 2400. The invoice status is partially paid, and the amount still outstanding is EUR 600.

Please settle by bank transfer to account holder Northlight Brand Works, bank HSBC, IBAN GB18MIDL40051512345678, BIC MIDLGB22.

Regards,
Tariq Ali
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
Subject: Invoice PBS-77351 due 25 Jul 2026

Hello AP team,

This is a reminder regarding invoice PBS-77351 for Larkspur Retail Parks. Issued 07.06.2026, due 25.07.2026, PO LRP-PO-1603, status unpaid, amount outstanding EUR 1255.45.

Invoice PBS-77351
Fire alarm inspection — qty 1 x EUR 860 = EUR 860
Replacement emergency signage — qty 5 x EUR 39 = EUR 195
Net EUR 1055 | VAT 19% = EUR 200.45 | Gross EUR 1255.45
Please pay via our portal: https://billing.primegridbuilding.com/pay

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
Subject: Re: TWT-21964 payment and open balance

Hi Lily,

I’m following up on two open invoices for Mossbrook Interiors.

TWT-21964 was issued 01.05.2026 and due 07.06.2026. PO MBI-PO-3108. Freight forwarding - upholstery materials: 1 x EUR 1640 = EUR 1640; Pallet storage: 4 x EUR 58 = EUR 232. Net EUR 1872, VAT 0% and VAT amount EUR 0, gross EUR 1872. Status: unpaid. This invoice is overdue, with EUR 1872 outstanding. A late fee applies: EUR 39.6, payable on 14.07.2026.

TWT-22011 was issued 24.06.2026 and due 18.07.2026. Regional delivery surcharge: 2 x EUR 66 = EUR 132. Net EUR 132, zero-rated VAT 0%, VAT amount EUR 0, gross EUR 132. Status unpaid, amount outstanding EUR 132.

You can pay by bank transfer to TerraWave Transport, UniCredit Bulbank, IBAN BG18UNCR70001512345678, BIC UNCRBGSF, or through https://pay.terrawavetransport.com.

Best,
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
Subject: AMF-55028 due 17/07

Hi Mason,

Please see open invoice AMF-55028 for CrownLift Equipment. Issued 19.06.2026, due 17.07.2026, PO CLE-PO-901, status unpaid, outstanding EUR 1706.46.

Items:
- Laser-cut steel brackets, 12 x EUR 42 = EUR 504
- Welded frame subassemblies, 3 x EUR 310 = EUR 930
Net EUR 1434; VAT 19% EUR 272.46; gross EUR 1706.46.

Payment is by bank transfer to Axis Metal Fabrication, Banca Transilvania, IBAN RO49BTRL12345678901234, BIC BTRLRO22.

Regards,
Irina Stoica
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

Quick note on invoice CPL-41075 for Sunrise Women&#39;s Health — invoice date 09.04.2026, due date 22.05.2026. Status is partially paid and the amount still outstanding is USD 201.

Breakdown: Hormone panel lab testing, 7 x USD 115 = USD 805; Specimen transport, 2 x USD 48 = USD 96. Net USD 901. VAT not applicable, VAT 0%, VAT amount USD 0. Gross USD 901.

The invoice is overdue since 22.05.2026. Please settle the remaining balance through our payment portal: https://portal.crescentpathlabs.com/pay

Thank you,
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
Subject: OFS-19224 and OFS-19263 payment follow-up

Hi Nadia,

I’m writing about two open invoices for BlueFern Insurance Brokers.

Invoice OFS-19224, dated 15.05.2026 and due 13.06.2026, PO BFI-PO-451, remains unpaid. Trust account reconciliation: 1 x EUR 1480 = EUR 1480. Compliance documentation review: 1 x EUR 690 = EUR 690. Net EUR 2170, VAT 20% EUR 434, gross EUR 2604. Amount outstanding is EUR 2604. This invoice is overdue, and a late fee applies: EUR 46, due on 12.07.2026.

Invoice OFS-19263, dated 26.06.2026 and due 23.07.2026, is also unpaid. Board governance memo: 1 x EUR 520 = EUR 520. Net EUR 520, VAT 20% EUR 104, gross EUR 624. Amount outstanding is EUR 624.

Please remit by bank transfer to Oakridge Fiduciary Services, Raiffeisen Bank, IBAN AT483200000012345864, BIC RLNWATWW.

Kind regards,
Martin Kovac
Accounts Receivable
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
