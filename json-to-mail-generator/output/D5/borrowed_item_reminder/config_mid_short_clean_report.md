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
| `max_items` | `5` |
| `overdueRate` | `0.5` |
| `p_fee_when_overdue` | `0.6` |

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: amina.diallo@lumenforge.ai
From: Equipment Control &lt;equipment.control@lumenforge.ai&gt;
Subject: Return reminder for checked-out field gear

Hi Amina,

This is a quick follow-up for the Field Engineering team regarding two LumenForge Robotics items still checked out under your name:

- Thermal Imaging Camera, qty 1 — borrowed 18.06.2026, originally due back 03.07.2026
- Calibration Toolkit, qty 1 — borrowed 20.06.2026, originally due back 01.07.2026

Both items are now overdue. Per the extension already noted on our side, please return them by 14.07.2026 to the equipment room.

There is also a pending late charge of USD 86, due by 17.07.2026.

If the gear has already been dropped off, just reply and we’ll update the log.

Best,
Marta Klein
Asset &amp; Tools Desk
LumenForge Robotics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Amina Diallo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.diallo@lumenforge.ai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;LumenForge Robotics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Thermal Imaging Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Calibration Toolkit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">86</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hiro.tanaka@northquarrysystems.com
From: IT Asset Desk &lt;itassets@northquarrysystems.com&gt;
Subject: Reminder: upcoming returns for dock and spare badge

Hello Hiro,

Just a friendly reminder from the IT Operations side at NorthQuarry Systems about two items currently checked out to you.

The Laptop Docking Station (1) was picked up on 29.06.2026 and is due on 05.07.2026. The Spare Access Badge (1) was issued on 27.06.2026 and is due on 12.07.2026.

When convenient, please return both to the IT desk before their due dates. If one of them is still needed a bit longer, send us a note and we can check availability.

Regards,
Nina Brooks
IT Asset Desk
NorthQuarry Systems</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@northquarrysystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthQuarry Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Laptop Docking Station&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Spare Access Badge&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: logistics@verdantaxislabs.com
From: Lab Equipment Office &lt;equipment.office@verdantaxislabs.com&gt;
Subject: Follow-up on analyzer and antenna return

Hello,

A quick note for the Logistics team at Verdant Axis Labs: we still show the following equipment as out.

- Portable Spectrum Analyzer, 1 unit — taken on 06.06.2026, original return date 18.06.2026
- RF Test Antenna, 2 units — taken on 09.06.2026, original return date 29.06.2026

These are past their original dates, but we have extended the return deadline to 11.07.2026. No late charge is being added at this time.

Please send the items back to the lab equipment room by that date, or reply here if pickup needs to be arranged.

Thanks,
Elena Price
Lab Equipment Office
Verdant Axis Labs</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;logistics@verdantaxislabs.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Logistics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Verdant Axis Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Spectrum Analyzer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;RF Test Antenna&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sofia.herrera@cobaltreefmedia.com
From: Production Equipment Desk &lt;gearroom@cobaltreefmedia.com&gt;
Subject: Re: gear return dates this week

Hi Sofía,

Sending a quick reminder from the Production team equipment desk at Cobalt Reef Media.

You currently have 2 Wireless Microphone Kits checked out, borrowed on 01.07.2026, with return due on 06.07.2026. You also have 1 Portable LED Light Panel, borrowed on 30.06.2026, due back on 09.07.2026.

Please drop everything at the gear room before those dates if the shoot schedule allows. If you need us to stay open a little later for handoff, just let us know.

Thanks,
Jules
Production Equipment Desk
Cobalt Reef Media</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sofía Herrera&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.herrera@cobaltreefmedia.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Production&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Cobalt Reef Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Wireless Microphone Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable LED Light Panel&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: luca.bianchi@auroragridenergy.com
From: Safety Gear &amp; Tools &lt;toolsdesk@auroragridenergy.com&gt;
Subject: Action needed: overdue safety equipment return

Dear Luca,

I’m writing from the tools desk at AuroraGrid Energy regarding equipment assigned to you for the Grid Maintenance group.

Our records show the following items are still out:
- Voltage Tester, 1 unit — borrowed 14.06.2026, originally due 28.06.2026
- Arc Flash Face Shield, 1 unit — borrowed 16.06.2026, originally due 04.07.2026
- Insulated Tool Set, 1 unit — borrowed 15.06.2026, originally due 22.06.2026

These items remain outstanding, and the updated return deadline is 23.07.2026. Please bring them back to the maintenance tool crib by that date.

There is also a late fee balance of EUR 41.50, payable by 19.07.2026.

If any of the items were transferred to another crew or already returned, please reply so we can reconcile the record.

Kind regards,
Paola Ricci
Safety Gear &amp; Tools
AuroraGrid Energy</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Luca Bianchi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.bianchi@auroragridenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Grid Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraGrid Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Voltage Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Arc Flash Face Shield&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Insulated Tool Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">41.5</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: diego.fernandez@lakesideprintmedia.com
From: equipmentdesk@lakesideprintmedia.com
Subject: Reminder: upcoming return dates for studio equipment

Hi Diego,

Just a quick note for Studio Operations about two items still checked out under your name.

- 1 Photo Light Meter, borrowed on 27.06.2026, due back on 10.07.2026
- 1 Large Format Printer Key, borrowed on 29.06.2026, due back on 16.07.2026

Please return both to the equipment room before their due dates, or let us know if you need us to coordinate handoff timing.

Thanks,
Equipment Desk
Lakeside Print Media</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Fernández&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.fernandez@lakesideprintmedia.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Studio Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Lakeside Print Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Photo Light Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Large Format Printer Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@copperleafresidences.com
From: assets@copperleafresidences.com
Subject: Follow-up on overdue facilities items

Hello,

This is a reminder regarding two Facilities items that have not yet been returned.

The Boiler Room Access Key (1) was checked out on 18.06.2026 and was originally due on 26.06.2026. The Thermostat Programmer (1) was checked out on 21.06.2026 and was originally due on 04.07.2026.

We have extended the return deadline to 20.07.2026. Please drop both items back with the facilities office by that date.

There is also a late charge of $35 associated with this checkout, payable by 08.07.2026.

Thank you,
Facilities Asset Control
CopperLeaf Residences</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@copperleafresidences.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CopperLeaf Residences&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Boiler Room Access Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Thermostat Programmer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">35</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: arjun.malhotra@silversprucetelecom.com
From: toolcontrol@silversprucetelecom.com
Subject: Re: return dates for field tools

Hi Arjun,

For the Network Deployment team, here’s a quick reminder on the tools you still have checked out:

- 1 Splicing Tool Kit, borrowed 03.07.2026, due on 14.07.2026
- 1 Optical Power Meter, borrowed 01.07.2026, due on 26.07.2026

When you’re finished, please bring them back to Tool Control at the depot. If the splicing kit is still needed on-site, just send us a note before the 14th.

Best,
Tool Control
SilverSpruce Telecom</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Malhotra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;arjun.malhotra@silversprucetelecom.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Network Deployment&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverSpruce Telecom&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Splicing Tool Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Optical Power Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: noura.benali@crystalforgeglass.com
From: safetylogistics@crystalforgeglass.com
Subject: Return reminder for kiln floor protective equipment

Dear Noura,

I’m writing about two items still outstanding from Kiln Operations.

The Heat-Resistant Face Shield (1) was borrowed on 14.06.2026 and its original return date was 24.06.2026. The Annealing Temperature Logger (1) was borrowed on 16.06.2026 and was originally due back on 02.07.2026.

Both items are now past their original dates. We’ve updated the return deadline to 19.07.2026, so please have them returned to the safety cage before then. No late charge is being added at this time.

Regards,
Safety &amp; Equipment Coordination
CrystalForge Glass</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Noura Benali&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;noura.benali@crystalforgeglass.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Kiln Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrystalForge Glass&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Heat-Resistant Face Shield&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Annealing Temperature Logger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@harborvieweducation.org
From: avadmin@harborvieweducation.org
Subject: Upcoming return reminder for shared admin equipment

Hello,

A quick reminder from HarborView Education regarding items currently signed out by the Administration team.

The Lecture Hall Microphone (1) was borrowed on 04.07.2026 and is due on 06.07.2026. The Tablet Charging Cabinet Key (1) was borrowed on 02.07.2026 and is due on 12.07.2026.

Please return both to reception or the AV/admin desk on or before those dates. If one of the rooms is still in use, just let us know so we can plan around it.

Kind regards,
Admin Support
HarborView Education</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;admin@harborvieweducation.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Administration&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HarborView Education&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Lecture Hall Microphone&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Tablet Charging Cabinet Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: tariq.hassan@obsidianfreight.com
From: Equipment Control &lt;equipment.control@obsidianfreight.com&gt;
Subject: Return reminder for dock equipment

Hi Tariq,

A quick note for the Cross-Dock Operations team: we still have two Obsidian Freight items checked out under your name.

- Forklift Battery Tester, qty 1 — taken on 12.06.2026, originally due back 18.06.2026
- Dock Door Remote, qty 1 — taken on 22.06.2026, originally due back 30.06.2026

Both are now overdue. Per the extension on file, please return them to the equipment cage by 18.07.2026.

There is also a pending late charge of USD 64.50, payable by 24.07.2026.

Thanks,
Marcus Reed
Equipment Control
Obsidian Freight</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Hassan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.hassan@obsidianfreight.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cross-Dock Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Obsidian Freight&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Forklift Battery Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Dock Door Remote&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">64.5</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mila.petrovic@greenhollowagri.com
From: Research Equipment Desk &lt;equipmentdesk@greenhollowagri.com&gt;
Subject: Upcoming return dates for field gear

Hello Mila,

Just sending a reminder from GreenHollow Agri about the equipment currently with the Field Research team.

You have 2 Soil Moisture Sensors borrowed on 28.06.2026, due on 07.07.2026, and 1 Handheld Weather Station borrowed on 29.06.2026, due on 20.07.2026.

When you are finished with them, please drop the items back at the research equipment room before their respective due dates. If anything needs to stay out a bit longer, just let us know in advance and we can check availability.

Best,
Elena
Research Equipment Desk
GreenHollow Agri</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mila Petrović&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mila.petrovic@greenhollowagri.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Research&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GreenHollow Agri&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Soil Moisture Sensor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Handheld Weather Station&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: operations@whitelanternmuseums.org
From: Facilities Office &lt;facilities@whitelanternmuseums.org&gt;
Subject: Follow-up on museum access items

Hello,

This is a quick follow-up for the Operations team at White Lantern Museums regarding two items still out from Facilities.

- Exhibit Case Key, 1 copy, collected on 19.06.2026, original return date 27.06.2026
- Portable Humidity Meter, 1 unit, collected on 20.06.2026, original return date 01.07.2026

Both items are currently outstanding. We have extended the return deadline to 10.07.2026, so please send them back to the Facilities desk or leave them with reception by then.

No late charge is being applied at this time.

Kind regards,
A. Mercer
Facilities Office
White Lantern Museums</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;operations@whitelanternmuseums.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;White Lantern Museums&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Exhibit Case Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Humidity Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ren.ito@sterlingwavecapital.com
From: Workplace Support &lt;workplacesupport@sterlingwavecapital.com&gt;
Subject: Meeting room tablet return reminder

Hi Ren,

A friendly reminder from SterlingWave Capital: the Meeting Room Tablet issued to the Workplace Services team was checked out on 01.07.2026 and is due on 11.07.2026.

Please return the tablet to the reception services counter by that date, or send us a note if the room setup still requires it for a scheduled use.

Thank you,
Dana Cole
Workplace Support
SterlingWave Capital</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ren Ito&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ren.ito@sterlingwavecapital.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Workplace Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SterlingWave Capital&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: gabriela.silva@ironrootmining.com
From: Safety Equipment Office &lt;safetyequipment@ironrootmining.com&gt;
Subject: Outstanding safety gear return

Dear Gabriela,

I’m writing from IronRoot Mining regarding several Safety items still checked out.

1) Gas Detector, qty 1 — borrowed 10.06.2026, original due date 16.06.2026
2) Cap Lamp Charger, qty 1 — borrowed 18.06.2026, original due date 29.06.2026
3) Blast Area Radio, qty 1 — borrowed 20.06.2026, original due date 04.07.2026

These items are overdue. The revised return deadline is 15.07.2026. Please return all three to the safety equipment room as soon as possible, or at the latest by that date.

An administrative late charge of EUR 88.80 is also pending, with payment due by 09.07.2026.

Regards,
L. Bennett
Safety Equipment Office
IronRoot Mining</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriela Silva&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriela.silva@ironrootmining.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Safety&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronRoot Mining&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Gas Detector&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Cap Lamp Charger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Blast Area Radio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">88.8</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: engineering@violetpeaksoftware.com
From: IT Asset Desk &lt;assets@violetpeaksoftware.com&gt;
Subject: Reminder: upcoming return dates for checked-out equipment

Hello,

Just a quick reminder for the Engineering team at VioletPeak Software about a few items still signed out.

- 1 Test Device Kit, checked out on 30.06.2026, due back on 06.07.2026
- 2 Portable SSDs, checked out on 01.07.2026, due back on 17.07.2026

Please return them to the IT desk before the listed dates, or let us know if there is an active project that needs a little more time.

Thanks,
IT Asset Desk
VioletPeak Software</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;engineering@violetpeaksoftware.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VioletPeak Software&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Test Device Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable SSD&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hana.kim@redmesaarchaeology.org
From: Lab Equipment Coordinator &lt;equipment@redmesaarchaeology.org&gt;
Subject: Re: return of field lab equipment

Hi Hana,

I’m following up on two Field Lab items that are still out past their original dates at RedMesa Archaeology.

- Artifact Photography Light, borrowed 13.06.2026, originally due 21.06.2026
- Portable Microscope, borrowed 17.06.2026, originally due 03.07.2026

Per the extension already noted, please return both items no later than 12.07.2026 to the lab equipment room.

There is also a pending late charge of USD 142.20, with payment due by 19.07.2026. If the equipment has already been dropped off, just reply and we’ll update the log.

Best,
Lab Equipment Coordinator
RedMesa Archaeology</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@redmesaarchaeology.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Lab&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RedMesa Archaeology&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Artifact Photography Light&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Microscope&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">142.2</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: amir.rahimi@seabrightfisheries.com
From: Marine Equipment Control &lt;gearcontrol@seabrightfisheries.com&gt;
Subject: Upcoming return reminder for vessel support equipment

Dear Amir,

A quick note from SeaBright Fisheries regarding equipment currently assigned to you through the Vessel Support group.

Our records show:
- 1 Sonar Display Unit, borrowed on 29.06.2026, due on 18.07.2026
- 1 Deck Radio, borrowed on 01.07.2026, due on 23.07.2026

When they’re no longer needed, please return both items to the marine stores counter. If you expect a scheduling conflict with either return date, let us know in advance and we can review it.

Kind regards,
Marine Equipment Control
SeaBright Fisheries</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Amir Rahimi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;amir.rahimi@seabrightfisheries.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Vessel Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SeaBright Fisheries&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Sonar Display Unit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Deck Radio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: maintenance@bronzebridgehotels.com
From: Facilities Control &lt;facilities@bronzebridgehotels.com&gt;
Subject: Please return outstanding maintenance items by 17.07.2026

Hello,

This is a reminder from Facilities at BronzeBridge Hotels that two items assigned to the Maintenance team are still outstanding beyond their original return dates:

- Plumbing Inspection Camera, borrowed 11.06.2026, originally due 22.06.2026
- Master Utility Key, borrowed 14.06.2026, originally due 28.06.2026

We’ve extended the return window to 17.07.2026. Please drop both items at the facilities office by end of day on that date.

No late charge is being applied at this time as part of the extension. If either item has already been handed back, please disregard this note and let us know so we can close it out.

Regards,
Facilities Control
BronzeBridge Hotels</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;maintenance@bronzebridgehotels.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BronzeBridge Hotels&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Plumbing Inspection Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Master Utility Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: olivia.brown@pioneeratlasresearch.com
From: Operations Equipment Desk &lt;opsdesk@pioneeratlasresearch.com&gt;
Subject: Friendly reminder on upcoming equipment returns

Hi Olivia,

Just sending a quick reminder from Pioneer Atlas Research for the items currently out with Research Operations:

- 1 Digital Voice Recorder, borrowed on 04.07.2026, due on 07.07.2026
- 1 Portable Scanner, borrowed on 02.07.2026, due on 15.07.2026

Please return them to the operations desk by their listed dates. If you’re still using either one for active fieldwork or interviews, feel free to send a quick note so we can plan around it.

Thank you,
Operations Equipment Desk
Pioneer Atlas Research</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Olivia Brown&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;olivia.brown@pioneeratlasresearch.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Pioneer Atlas Research&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Digital Voice Recorder&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kofi.boateng@monarchbeverageworks.com
From: QA Equipment Desk &lt;qa-assets@monarchbeverageworks.com&gt;
Subject: Reminder: return of QA equipment

Hello Kofi,

This is a quick reminder from Monarch BeverageWorks regarding two items still checked out for the Quality Assurance team:
- 1 CO2 Pressure Gauge, borrowed on 09.06.2026, originally due back on 17.06.2026
- 1 Brix Refractometer, borrowed on 16.06.2026, originally due back on 04.07.2026

Both are now outstanding. Per the extension already noted, please return them to the QA equipment room by 08.07.2026.

There is also a late charge of USD 52 due by 22.07.2026. If the items were already dropped off, please reply so we can update the log.

Best,
Rita Mensah
QA Equipment Desk
Monarch BeverageWorks</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Boateng&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kofi.boateng@monarchbeverageworks.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Quality Assurance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Monarch BeverageWorks&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;CO2 Pressure Gauge&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Brix Refractometer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">52</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@northstarresorts.com
From: Facilities Asset Control &lt;assetdesk@northstarresorts.com&gt;
Subject: Upcoming return dates for shared equipment

Hello,

Just sending a reminder for the Facilities group at NorthStar Resorts about two shared items currently signed out:

- 1 Snowcat Radio, taken on 03.07.2026, due on 09.07.2026
- 1 Lift Maintenance Key, taken on 01.07.2026, due on 27.07.2026

Please return both to the main facilities office or reception before their respective due dates. If someone else on the team is holding either item now, a quick note back is appreciated so we can update our tracking.

Thanks,
Evan Pike
Facilities Asset Control
NorthStar Resorts</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@northstarresorts.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthStar Resorts&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Snowcat Radio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Lift Maintenance Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: salma.youssef@echobridgeaudio.com
From: Studio Equipment Office &lt;equipment@echobridgeaudio.com&gt;
Subject: Re: return reminder for studio gear

Hi Salma,

A quick follow-up from EchoBridge Audio on the equipment still out with the Audio Engineering department:
- 1 Reference Microphone, signed out on 08.06.2026, first return date 19.06.2026
- 1 Audio Interface, signed out on 15.06.2026, first return date 01.07.2026
- 1 Studio Headphone Amp, signed out on 17.06.2026, first return date 03.07.2026

These are still pending return. We have extended the drop-off deadline to 09.07.2026, and no late charge is being added at this time.

Please bring the gear back to the studio equipment room when you can, ideally all together. If anything is still in active session use, just let us know.

Regards,
Mina Hart
Studio Equipment Office
EchoBridge Audio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Salma Youssef&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;salma.youssef@echobridgeaudio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Audio Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EchoBridge Audio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Reference Microphone&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Audio Interface&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Studio Headphone Amp&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: tomas.dvorak@elmstonecivics.org
From: Program Support Desk &lt;support@elmstonecivics.org&gt;
Subject: Reminder for headset set return on 12.07.2026

Dear Tomáš,

Just a note from ElmStone Civics about the Portable Translation Headset Set currently checked out for Community Programs. Our record shows 1 set borrowed on 30.06.2026, with return due on 12.07.2026.

Please drop it back at the program support office or front reception by that date. If the headset set is being used for a scheduled event through the weekend, let us know in advance and we can note it.

Kind regards,
Lena Brookes
Program Support Desk
ElmStone Civics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Tomáš Dvořák&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomas.dvorak@elmstonecivics.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Community Programs&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ElmStone Civics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Translation Headset Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: fieldteam@highridgeecology.com
From: Field Equipment Coordinator &lt;gearroom@highridgeecology.com&gt;
Subject: Return reminder for field equipment and admin fee

Hello,

Following up on field gear still out with the Field Team at HighRidge Ecology:
- 2 Trail Cameras, borrowed on 07.06.2026, originally due 20.06.2026
- 1 GPS Beacon, borrowed on 12.06.2026, originally due 02.07.2026

These items have not yet been checked back into the equipment room. The revised return date is 13.07.2026, so please have everything dropped off by then, including batteries/accessories if applicable.

Please also note that an administrative late fee of EUR 126.30 is currently pending, with payment due by 16.07.2026. If the team has already returned the gear or needs the charge reviewed, reply to this email and we will verify the handover record.

Thank you,
Sophie Vale
Field Equipment Coordinator
HighRidge Ecology</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;fieldteam@highridgeecology.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Team&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HighRidge Ecology&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Trail Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;GPS Beacon&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">126.3</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aya.nakamura@auroravaleinteriors.com
From: tools.desk@auroravaleinteriors.com
Subject: Reminder: upcoming return of installation tools

Hi Aya,

Just a quick reminder from the tools desk at AuroraVale Interiors regarding two items currently signed out for the Installation team.

- 1 Laser Level, borrowed on 29.06.2026, due on 08.07.2026
- 1 Stud Finder, borrowed on 01.07.2026, due on 18.07.2026

Please return both items to the equipment room before their respective due dates, or let us know if you need us to note a scheduling conflict.

Thanks,
Facilities &amp; Tool Control
AuroraVale Interiors</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aya Nakamura&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aya.nakamura@auroravaleinteriors.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Installation&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraVale Interiors&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Laser Level&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Stud Finder&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rosa.martinez@cinderpathbrewery.com
From: equipment.admin@cinderpathbrewery.com
Subject: Re: return of cellar equipment and fee notice

Hello Rosa,

I’m following up from Equipment Admin at CinderPath Brewery about two items still out with the Cellar Operations team. Both are now beyond the original return dates:

- 1 Temperature Data Logger, borrowed on 10.06.2026, originally due 25.06.2026
- 1 Keg Tracking Scanner, borrowed on 18.06.2026, originally due 04.07.2026

We’ve recorded an updated return deadline of 22.07.2026. Please drop the equipment at the receiving counter or reply if someone else from your area will bring it back.

There is also a late charge of EUR 31.20 on this checkout, payable by 18.07.2026. This is just to keep the record straight on our side.

Thank you,
Asset &amp; Equipment Office
CinderPath Brewery</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rosa Martínez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rosa.martinez@cinderpathbrewery.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cellar Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CinderPath Brewery&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Temperature Data Logger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Keg Tracking Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">31.2</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: services@opalhavenbank.com
From: facilities.support@opalhavenbank.com
Subject: Upcoming return dates for shared front-desk equipment

Hello,

Sending a quick note to the Services team at OpalHaven Bank about two shared items currently checked out.

The Visitor Badge Printer was borrowed on 02.07.2026 and is due back on 10.07.2026. The Portable Document Camera was borrowed on 01.07.2026 and is due on 14.07.2026.

When finished, please return both to Facilities at reception so we can log them back in for the next booking. If the team still needs either item close to the due date, just send us a note.

Best,
Facilities Support
OpalHaven Bank</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;services@opalhavenbank.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalHaven Bank&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Visitor Badge Printer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Document Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: tendai.moyo@verdantforgeenergy.com
From: maint.assets@verdantforgeenergy.com
Subject: Updated return date for maintenance equipment

Dear Tendai,

This is a follow-up from the asset desk at VerdantForge Energy regarding items still assigned to Plant Maintenance. Our records show the following are still out past their original dates:

- 1 Vibration Analyzer, borrowed on 15.06.2026, originally due 23.06.2026
- 1 Infrared Inspection Camera, borrowed on 17.06.2026, originally due 30.06.2026
- 1 Control Room Access Card, borrowed on 19.06.2026, originally due 02.07.2026

An extension has been entered, and the revised date to return all three items is 26.07.2026. Please bring them to the maintenance equipment room by then.

No additional charge is being applied at this time.

Regards,
Maintenance Asset Control
VerdantForge Energy</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Tendai Moyo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;tendai.moyo@verdantforgeenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Plant Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VerdantForge Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Vibration Analyzer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Infrared Inspection Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Control Room Access Card&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sven.larsson@meadowcircuithomes.com
From: fieldtools@meadowcircuithomes.com
Subject: Quick reminder on two install tools

Hi Sven,

Quick reminder from Field Tools at MeadowCircuit Homes for the Smart Home Installations team:

The Network Crimping Tool was borrowed on 03.07.2026 and is due on 06.07.2026. The Signal Strength Meter was borrowed on 30.06.2026 and is due on 21.07.2026.

Please return each item to the install equipment cabinet by its due date so we can release it for the next job.

Thanks,
Field Tools Coordinator
MeadowCircuit Homes</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sven Larsson&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sven.larsson@meadowcircuithomes.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Smart Home Installations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MeadowCircuit Homes&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Network Crimping Tool&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Signal Strength Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: warehouse@bluestonelabsupply.com
From: Equipment Control &lt;equipment.control@bluestonelabsupply.com&gt;
Subject: Return reminder for warehouse equipment

Hello,

A quick follow-up for the Warehouse team at BlueStone Lab Supply: we still show 1 Forklift Key checked out on 21.06.2026, originally due back on 29.06.2026, and 1 Pallet Scanner checked out on 22.06.2026, originally due on 03.07.2026.

Both items are now overdue. Per the extension already noted, please return them to the equipment window by 12.07.2026.

There is also a pending late charge of $18, payable by 07.07.2026.

Thanks,
Equipment Control
BlueStone Lab Supply</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;warehouse@bluestonelabsupply.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueStone Lab Supply&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Forklift Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Pallet Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">18</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ines.carvalho@goldenreefbiotech.com
From: Lab Equipment Desk &lt;labassets@goldenreefbiotech.com&gt;
Subject: Friendly reminder: calibration kit and charger return dates

Hi Inês,

Just sending a quick reminder from GoldenReef Biotech for the Lab Automation team.

We have the following still signed out to you:
- 1 Plate Reader Calibration Kit, collected on 01.07.2026, due on 08.07.2026
- 1 Electronic Pipette Charger, collected on 02.07.2026, due on 19.07.2026

If you&#39;re finished with either item earlier, feel free to drop it at the lab equipment desk. Otherwise, please return each one by its listed date.

Best,
Lab Equipment Desk
GoldenReef Biotech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Inês Carvalho&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.carvalho@goldenreefbiotech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Lab Automation&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GoldenReef Biotech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Plate Reader Calibration Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Electronic Pipette Charger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: farid.aziz@pineharborlogistics.com
From: Asset &amp; Operations Support &lt;assets@pineharborlogistics.com&gt;
Subject: Re: outstanding Route Control equipment

Hi Farid,

I’m checking in from PineHarbor Logistics regarding two Route Control items still out under your name: 1 Dispatch Tablet borrowed on 16.06.2026, originally due back 24.06.2026, and 1 Trailer Seal Cutter borrowed on 18.06.2026, originally due 01.07.2026.

Since both are still outstanding, the revised return deadline is 16.07.2026. Please drop them with Operations Support once they’re back on site.

There is also a late charge of USD 79 due by 17.07.2026.

Regards,
Asset &amp; Operations Support
PineHarbor Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Farid Aziz&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;farid.aziz@pineharborlogistics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Route Control&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PineHarbor Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Dispatch Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Trailer Seal Cutter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">79</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: production@starfieldanimation.com
From: Studio Asset Room &lt;assets@starfieldanimation.com&gt;
Subject: Upcoming return dates for checked-out production gear

Hello,

This is a reminder for the Production group at Starfield Animation that we still have two items checked out: 1 Motion Capture Sensor Kit borrowed on 29.06.2026, due on 11.07.2026, and 1 Render Node Access Key borrowed on 01.07.2026, due on 24.07.2026.

Please return both to the studio asset room by their respective dates, or let us know if you need to coordinate handoff timing.

Thank you,
Studio Asset Room
Starfield Animation</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;production@starfieldanimation.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Production&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Starfield Animation&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Motion Capture Sensor Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Render Node Access Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lindiwe.dlamini@coppertrailmotors.com
From: Tools &amp; Asset Desk &lt;tools@coppertrailmotors.com&gt;
Subject: Extended return date for diagnostic equipment

Hi Lindiwe,

A note from CopperTrail Motors on the Service Diagnostics equipment still checked out to you.

We have 1 OBD-II Scanner borrowed on 11.06.2026, originally due 22.06.2026, and 1 Battery Load Tester borrowed on 18.06.2026, originally due 04.07.2026. Both are outstanding at the moment.

We’ve extended the return date to 23.07.2026. Please bring both items back to the tools desk by then. No fee is being added at this stage; we’re just trying to close the loan cleanly.

Thanks,
Tools &amp; Asset Desk
CopperTrail Motors</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lindiwe Dlamini&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lindiwe.dlamini@coppertrailmotors.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Service Diagnostics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CopperTrail Motors&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;OBD-II Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Battery Load Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kenji.watanabe@riverglassmedia.com
From: Equipment Desk &lt;equipmentdesk@riverglassmedia.com&gt;
Subject: Reminder: upcoming return dates for media gear

Hi Kenji,

Just a quick reminder from the equipment desk for Broadcast Operations at RiverGlass Media.

We still have the following checked out under your name:
- 1 Field Mixer, collected on 03.07.2026, due back on 07.07.2026
- 1 Camera Lens Case, collected on 02.07.2026, due back on 18.07.2026

When you’re finished with them, please drop both items at the equipment room on 2F. If the schedule has changed on your side, just let us know so we can update the log.

Thanks,
Maya Chen
Equipment Desk
RiverGlass Media</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Watanabe&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.watanabe@riverglassmedia.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Broadcast Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RiverGlass Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Field Mixer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Camera Lens Case&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: engineering@northfieldautomation.com
From: Tool Control &lt;toolcontrol@northfieldautomation.com&gt;
Subject: Follow-up on outstanding equipment return

Hello,

This is a follow-up from Tool Control for the Engineering team at NorthField Automation regarding several shared items that are still out.

Current list on our side:
- 1 PLC Programming Cable, taken on 08.06.2026, originally due 16.06.2026
- 1 HMI Test Panel, taken on 14.06.2026, originally due 26.06.2026
- 1 Lockout Key Set, taken on 17.06.2026, originally due 02.07.2026

These are now behind schedule. We’ve updated the return deadline to 11.07.2026, so please send them back to the tool crib by that date.

There is also a late charge of USD 163.90 on this checkout, payable by 21.07.2026. If anything has already been returned, reply with a quick note and we’ll verify it.

Regards,
N. Patel
Tool Control
NorthField Automation</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;engineering@northfieldautomation.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthField Automation&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;PLC Programming Cable&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;HMI Test Panel&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Lockout Key Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">163.9</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: alina.popescu@seacliffrenewables.com
From: Inspection Assets &lt;inspectionassets@seacliffrenewables.com&gt;
Subject: Re: equipment return dates coming up

Hi Alina,

A quick note before next week gets busy. For the Turbine Inspection group at SeaCliff Renewables, we still show these items checked out to you:

- 1 Blade Inspection Camera, signed out on 30.06.2026, due on 09.07.2026
- 1 Harness Inspection Tagger, signed out on 01.07.2026, due on 20.07.2026

Please return them to the inspection stores counter once the work is wrapped up, or before the listed dates if they’re no longer needed. If you need us to confirm receiving hours, I can send those over.

Best,
Rhea
Inspection Assets
SeaCliff Renewables</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Alina Popescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;alina.popescu@seacliffrenewables.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Turbine Inspection&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SeaCliff Renewables&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Blade Inspection Camera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Harness Inspection Tagger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mohamed.salah@terracoregeology.com
From: Lab Equipment Office &lt;labequipment@terracoregeology.com&gt;
Subject: Return request for checked-out analysis equipment

Dear Mohamed,

I’m writing from the Lab Equipment Office at TerraCore Geology about a few items still assigned to you in Core Analysis.

Our register shows:
- 1 Core Sample Scanner, borrowed on 09.06.2026, with an original return date of 18.06.2026
- 1 Rock Hardness Tester, borrowed on 15.06.2026, with an original return date of 28.06.2026
- 1 Field GPS Tablet, borrowed on 20.06.2026, with an original return date of 03.07.2026

As discussed, the revised deadline for returning all three items is 24.07.2026. Please bring them back to the lab equipment room by then.

There is also an outstanding late fee of EUR 97.25, due on 15.07.2026. Once the equipment is returned, we’ll close the checkout on our side.

Kind regards,
Elena Morris
Lab Equipment Office
TerraCore Geology</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mohamed Salah&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mohamed.salah@terracoregeology.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Core Analysis&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;TerraCore Geology&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Core Sample Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Rock Hardness Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Field GPS Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">97.25</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: it@springvalecharter.org
From: Campus Asset Desk &lt;assets@springvalecharter.org&gt;
Subject: Upcoming return reminder for network and tablet accessories

Hello,

Sending a quick reminder to the IT team at SpringVale Charter about two items currently signed out:

- 1 Classroom Router, picked up on 02.07.2026, due on 06.07.2026
- 1 Tablet Sync Cable Set, picked up on 01.07.2026, due on 16.07.2026

Please return both to the campus IT desk once they’re no longer needed, or by the listed dates. If one of them needs to stay in service a little longer, just email back before the return date and we can check availability.

Thank you,
Jon
Campus Asset Desk
SpringVale Charter</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@springvalecharter.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SpringVale Charter&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Classroom Router&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Tablet Sync Cable Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: operations@solsticemarine.tech
From: Equipment Control &lt;equipment.control@solsticemarine.tech&gt;
Subject: Return reminder for marine gear due in July

Hello,

A quick note for the Operations team at Solstice Marine Tech: we still have two company items checked out under this mailbox.

- 1 Handheld GPS Unit, collected on 23.06.2026, due back on 08.07.2026
- 1 Marine Radio, collected on 25.06.2026, due back on 19.07.2026

Please send both items back to the equipment room before their due dates, or drop them at reception if that is easier.

Thank you,
Equipment Control
Solstice Marine Tech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;operations@solsticemarine.tech&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Solstice Marine Tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Handheld GPS Unit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Marine Radio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: priya.nair@oakroutelogistics.com
From: Fleet Assets Desk &lt;assets@oakroutelogistics.com&gt;
Subject: Re: outstanding equipment return and admin charge

Hi Priya,

I’m following up on a few Fleet Support items that are still checked out and now beyond their original return dates.

- 1 Vehicle Diagnostic Scanner, taken on 10.06.2026, originally due 17.06.2026
- 1 Fuel Card Reader, taken on 12.06.2026, originally due 24.06.2026
- 1 Depot Gate Key, taken on 20.06.2026, originally due 02.07.2026

We’ve extended the return window to 20.07.2026. Please return everything to the fleet counter or leave it with depot reception before then.

There is also a pending late charge of USD 122, with payment due by 16.07.2026. If the items have already been handed back, just reply and we’ll check the log.

Regards,
Fleet Assets Desk
OakRoute Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@oakroutelogistics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Fleet Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OakRoute Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Vehicle Diagnostic Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Fuel Card Reader&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Depot Gate Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">122</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: thabo.mbeki@helixharvestbio.com
From: Lab Equipment Office &lt;labassets@helixharvestbio.com&gt;
Subject: Friendly reminder: lab items due back soon

Hello Thabo,

Just a reminder from the Lab Services side at HelixHarvest Bio that two shared lab items are still signed out to you.

The Centrifuge Rotor was taken on 28.06.2026 and is due on 10.07.2026. The Pipette Set was taken on 30.06.2026 and is due on 14.07.2026.

When you’re finished, please return both to the lab equipment office so we can release them for the next booking. If they’re still in active use, that’s fine—just make sure they come back by the listed dates.

Best,
Lab Equipment Office
HelixHarvest Bio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Mbeki&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;thabo.mbeki@helixharvestbio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Lab Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HelixHarvest Bio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Centrifuge Rotor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Pipette Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@silverpinesecurity.com
From: Facilities Office &lt;facilities@silverpinesecurity.com&gt;
Subject: Master Key Fob return extension

Hello,

This is a reminder for the Administration team at Silver Pine Security about a company access item still out on loan.

We show 1 Master Key Fob collected on 17.06.2026, with the original return date of 25.06.2026. Since it has not yet come back, we’ve noted an extension and ask that it be returned no later than 18.07.2026.

Please drop it with Facilities or leave it at the front desk in a sealed envelope. No fee is being added at this time.

Regards,
Facilities Office
Silver Pine Security</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;admin@silverpinesecurity.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Administration&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Silver Pine Security&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Master Key Fob&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mei.lin@redcanopydesign.com
From: Studio Asset Coordinator &lt;assets@redcanopydesign.com&gt;
Subject: Quick reminder on checked-out studio equipment

Hi Mei,

Just sending a quick heads-up from the Creative Technology team records at Red Canopy Design.

You currently have 1 Drawing Tablet checked out from 22.06.2026, due on 05.07.2026, and 1 Color Calibration Device checked out from 24.06.2026, due on 18.07.2026.

Please return them to the studio equipment shelf or reception by the listed dates, whichever works best. If you need us to confirm drop-off hours, happy to send them over.

Thanks,
Studio Asset Coordinator
Red Canopy Design</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mei Lin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@redcanopydesign.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Creative Technology&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Red Canopy Design&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Drawing Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Color Calibration Device&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jakub.nowak@glacierpathanalytics.com
From: Data Center Equipment Desk &lt;equipmentdesk@glacierpathanalytics.com&gt;
Subject: Return reminder for checked-out tools

Hi Jakub,

A quick follow-up from the Data Center Operations equipment desk at GlacierPath Analytics. We still show the following tools checked out to you:

- 1 Rack Mount Toolkit, signed out on 13.06.2026, originally due back on 21.06.2026
- 1 Fiber Optic Tester, signed out on 18.06.2026, originally due back on 04.07.2026

Both items are now overdue. We’ve extended the return deadline to 07.07.2026. Please drop them off at the data center equipment room by that date.

There is also a pending late charge of USD 67, payable by 15.07.2026.

Best regards,
Marta Klein
Equipment Desk
GlacierPath Analytics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jakub Nowak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jakub.nowak@glacierpathanalytics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Center Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GlacierPath Analytics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Rack Mount Toolkit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Fiber Optic Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">67</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: valentina.rossi@blueorbitaviation.com
From: Operations Asset Control &lt;assetcontrol@blueorbitaviation.com&gt;
Subject: Reminder: upcoming return dates for flight gear

Hello Valentina,

Just sending a friendly reminder for the Flight Operations team at BlueOrbit Aviation that two checked-out items are still on your record:

- 1 Noise-Canceling Headset, borrowed on 26.06.2026, due on 07.07.2026
- 1 Portable Weather Meter, borrowed on 27.06.2026, due on 20.07.2026

When you’re finished with them, please return both to the Flight Ops equipment counter. If you need the headset a little longer for scheduling reasons, just let us know before the due date.

Kind regards,
Andrea
Operations Asset Control
BlueOrbit Aviation</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Rossi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.rossi@blueorbitaviation.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Flight Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueOrbit Aviation&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Noise-Canceling Headset&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Weather Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: research@cedarcrestphotonics.com
From: Lab Asset Coordination &lt;labassets@cedarcrestphotonics.com&gt;
Subject: Follow-up on lab equipment return

Hello,

I’m writing from Lab Asset Coordination for the Research group at CedarCrest Photonics regarding several items still checked out under this mailbox:

- 1 Laser Power Meter, borrowed 11.06.2026, originally due 20.06.2026
- 1 Optical Bench Clamp Set, borrowed 15.06.2026, originally due 30.06.2026
- 1 Beam Alignment Goggles, borrowed 16.06.2026, originally due 03.07.2026

These items are now overdue. We have updated the return deadline to 15.07.2026. Please return them to the lab equipment room by that date, or reply if someone on the team is still actively using them.

A late fee of EUR 154.75 is currently pending, with payment due by 21.07.2026.

Thank you,
Elena Park
Lab Asset Coordination
CedarCrest Photonics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;research@cedarcrestphotonics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarCrest Photonics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Laser Power Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Optical Bench Clamp Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Beam Alignment Goggles&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">154.75</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nadia.elmansouri@brightshorehealth.com
From: Clinical Equipment Office &lt;equipment.office@brightshorehealth.com&gt;
Subject: Portable ultrasound probe return reminder

Dear Nadia,

This is a quick reminder from the Clinical Operations equipment office at BrightShore Health. Our log shows 1 Portable Ultrasound Probe borrowed on 29.06.2026, with a return date of 11.07.2026.

Please send it back to the clinical equipment room or leave it with reception before the due date if it’s no longer needed. If the care schedule changes and you still require it close to that date, feel free to reach out.

Sincerely,
R. Patel
Clinical Equipment Office
BrightShore Health</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia El Mansouri&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.elmansouri@brightshorehealth.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Clinical Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BrightShore Health&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Ultrasound Probe&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: carlos.mendoza@ironweavefab.com
From: Tool Crib &lt;toolcrib@ironweavefab.com&gt;
Subject: Extended return date for maintenance tools

Hi Carlos,

Checking in from the Tool Crib at IronWeave Fabrication about two items assigned through the Maintenance team:

- 1 Torque Wrench Set, borrowed on 08.06.2026, originally due 26.06.2026
- 1 Laser Distance Meter, borrowed on 19.06.2026, originally due 02.07.2026

Both are currently overdue, but we’ve added an extension and can accept them back by 19.07.2026. Please return them to the tool room before end of day on that date.

At this point, no late fee is being charged.

Thanks,
Dana Reeves
Tool Crib
IronWeave Fabrication</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendoza&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;carlos.mendoza@ironweavefab.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronWeave Fabrication&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Torque Wrench Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Laser Distance Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: yuki.sato@riverstonelegaltech.com
From: Office Services &lt;office.services@riverstonelegaltech.com&gt;
Subject: Reminder: upcoming return dates for checked-out equipment

Hi Yuki,

Just a quick note from Office Services at Riverstone LegalTech. You currently have the following items checked out for the Office Services team:

- 1 Conference Room Projector, collected on 04.07.2026, due back on 06.07.2026
- 1 Visitor Access Tablet, collected on 02.07.2026, due back on 21.07.2026

Please return both items to the front reception equipment shelf by their listed dates, or let us know if timing needs to be adjusted.

Thanks,
Office Services
Riverstone LegalTech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Sato&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.sato@riverstonelegaltech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Office Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Riverstone LegalTech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room Projector&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Visitor Access Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: engineering@novaspaninfrastructure.com
From: Equipment Control &lt;equipment.control@novaspaninfrastructure.com&gt;
Subject: Re: return of outstanding field equipment

Hello,

A quick follow-up for the Engineering group at NovaSpan Infrastructure: a few shared items are still out and their original return dates have now passed.

Items on record:
- 1 Survey Laser Level, taken on 07.06.2026, originally due 16.06.2026
- 1 Site Access Key Set, taken on 10.06.2026, originally due 27.06.2026
- 1 Concrete Moisture Meter, taken on 14.06.2026, originally due 01.07.2026

We have extended the return deadline to 24.07.2026. Please send everything back to the site equipment room by that date.

There is also a late charge of USD 95 due by 12.07.2026. If any of the items were already handed back, just reply so we can update the log.

Regards,
Equipment Control
NovaSpan Infrastructure</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;engineering@novaspaninfrastructure.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NovaSpan Infrastructure&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Survey Laser Level&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Site Access Key Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Concrete Moisture Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">95</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: anika.schneider@wildfernstudios.com
From: Gear Room &lt;gearroom@wildfernstudios.com&gt;
Subject: Friendly reminder on your equipment return dates

Hi Anika,

Just sending a quick reminder from WildFern Studios for the Media Production team. We still have these items checked out under your name:

- 1 Shotgun Microphone, signed out on 03.07.2026, due on 05.07.2026
- 1 Camera Battery Charger, signed out on 01.07.2026, due on 16.07.2026

When you’re done, please drop them back at the gear room desk so we can turn them around for the next booking.

Thank you,
Gear Room
WildFern Studios</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Anika Schneider&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;anika.schneider@wildfernstudios.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Media Production&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WildFern Studios&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Shotgun Microphone&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Camera Battery Charger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kwame.mensah@purelatticechem.com
From: Lab Asset Desk &lt;labassets@purelatticechem.com&gt;
Subject: Return follow-up for lab equipment

Dear Kwame,

I’m reaching out from the Lab Asset Desk at PureLattice Chem regarding two items still assigned within Quality Control.

Our records show:
- 1 Digital pH Meter, checked out on 18.06.2026, with an original return date of 23.06.2026
- 1 Sample Transport Case, checked out on 19.06.2026, with an original return date of 04.07.2026

Both items are outstanding. We’ve updated the return deadline to 26.07.2026, and ask that they be brought back to the lab stores counter by then.

Please also note that a late fee of EUR 58.25 is now pending, with payment due by 20.07.2026.

If the equipment has already been returned, please reply and we’ll verify it on our side.

Best regards,
Lab Asset Desk
PureLattice Chem</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Mensah&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kwame.mensah@purelatticechem.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Quality Control&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PureLattice Chem&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Digital pH Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Sample Transport Case&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">58.25</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: elena.petrova@cloudharborfinance.com
From: Corporate Services Support &lt;corpservices@cloudharborfinance.com&gt;
Subject: Boardroom speakerphone return reminder

Hi Elena,

This is a reminder from Corporate Services at CloudHarbor Finance about the Boardroom Speakerphone currently signed out for use by the Corporate Services team.

Record shows 1 unit borrowed on 28.06.2026, with return due on 13.07.2026.

Please bring it back to reception or the meeting support cabinet before that date so it’s available for the next booking.

Kind regards,
Corporate Services Support
CloudHarbor Finance</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Petrova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.petrova@cloudharborfinance.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CloudHarbor Finance&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Boardroom Speakerphone&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: support@tundrasignalnetworks.com
From: Equipment Desk &lt;equipmentdesk@tundrasignalnetworks.com&gt;
Subject: Return reminder for checked-out network tools

Hello,

A quick note for the Support team at Tundra Signal Networks regarding a few items still out on loan. Our log shows:
- 1 Network Cable Tester, checked out on 09.06.2026, originally due back 22.06.2026
- 1 Portable Router, checked out on 12.06.2026, originally due back 25.06.2026
- 1 Fiber Cleaning Kit, checked out on 21.06.2026, originally due back 03.07.2026

These are now behind schedule, but we’ve extended the return window to 13.07.2026. No fee is being added at this time.

Please drop everything at the equipment room or reception by the updated date.

Best regards,
Mara Ellison
Equipment Desk
Tundra Signal Networks</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;support@tundrasignalnetworks.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Tundra Signal Networks&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Network Cable Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Router&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Fiber Cleaning Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ravi.patel@everglenhospitality.com
From: AV &amp; Office Assets &lt;assets@everglenhospitality.com&gt;
Subject: Quick reminder: speaker and clicker return dates

Hi Ravi,

Just sending a quick reminder for the Events team before the return dates come up.

We still have 1 Portable PA Speaker checked out to you from 02.07.2026, due on 08.07.2026, and 1 Wireless Presentation Clicker checked out from 01.07.2026, due on 19.07.2026.

When you&#39;re done with them, please bring both items back to the AV cabinet near reception so we can mark them in. Thanks for helping us keep the gear cycle moving at EverGlen Hospitality.

Best,
Leah
AV &amp; Office Assets
EverGlen Hospitality</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ravi Patel&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ravi.patel@everglenhospitality.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Events&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EverGlen Hospitality&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable PA Speaker&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Wireless Presentation Clicker&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mariana.costa@opalridgearchitects.com
From: Facilities Tracking &lt;facilities@opalridgearchitects.com&gt;
Subject: Re: laser measuring device return and admin fee

Hi Mariana,

I’m following up on the Laser Measuring Device issued to the Site Planning group. Our record shows 1 unit checked out on 17.06.2026 with an original return date of 29.06.2026.

As of today the item has not yet been checked back in, so the revised return deadline is 10.07.2026. Please return it to the facilities desk by that date, or let us know if there’s an active site need we should note.

An administrative late charge of USD 133 is now on the account, with payment due by 22.07.2026. This is just to keep the asset log aligned—nothing else is needed beyond the return and fee settlement.

Thank you,
Daniel Hsu
Facilities Tracking
OpalRidge Architects</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Costa&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.costa@opalridgearchitects.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Site Planning&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalRidge Architects&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Laser Measuring Device&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">133</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: operations@sunvaultsolar.com
From: Field Equipment Control &lt;fieldassets@sunvaultsolar.com&gt;
Subject: Upcoming return dates for meter and drone

Hello,

For the Operations team at SunVault Solar, this is a reminder on two items currently signed out.

- 1 Clamp Meter, taken on 25.06.2026, due back 09.07.2026
- 1 Panel Inspection Drone, taken on 26.06.2026, due back 24.07.2026

No action needed today if they’re still in active use, but please send them back to the field equipment room before those dates. If someone else on the team will return them, that’s fine—just make sure the items are tagged with your name when dropped off.

Regards,
Nina Brooks
Field Equipment Control
SunVault Solar</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;operations@sunvaultsolar.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SunVault Solar&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Clamp Meter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Panel Inspection Drone&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: fatima.noor@granitemaplogistics.com
From: Warehouse Asset Control &lt;assetcontrol@granitemaplogistics.com&gt;
Subject: Reminder: outstanding scanner/tablet return

Hi Fatima,

I’m writing about a few devices still assigned within Warehouse Systems at GraniteMap Logistics.

We have 2 Barcode Scanners checked out on 20.06.2026, originally due back 28.06.2026, plus 1 Inventory Tablet checked out on 21.06.2026 with an original due date of 04.07.2026.

Since these haven’t been returned yet, we’ve updated the final drop-off date to 17.07.2026. Please return all three items to the warehouse equipment desk by then.

There is also a late charge of $28 currently pending, with payment due on 10.07.2026. If the equipment has already been handed in, just reply and we’ll recheck the log.

Thanks,
Owen Mercer
Warehouse Asset Control
GraniteMap Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Noor&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.noor@granitemaplogistics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GraniteMap Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Barcode Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Inventory Tablet&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">28</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: marek.kowalski@polarstreamlabs.com
From: Equipment Desk &lt;equipmentdesk@polarstreamlabs.com&gt;
Subject: Reminder: upcoming return dates for lab equipment

Hi Marek,

Just a quick note for the Prototype Testing team at PolarStream Labs about two items currently signed out to you.

- 1 Environmental Data Logger, borrowed on 30.06.2026, due back on 15.07.2026
- 1 Precision Scale, borrowed on 01.07.2026, due back on 22.07.2026

Please return both to the equipment room before their respective due dates. If you still need either item a bit longer, reply here and we can check availability.

Best,
Equipment Desk
PolarStream Labs</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Marek Kowalski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;marek.kowalski@polarstreamlabs.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Prototype Testing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PolarStream Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Environmental Data Logger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Precision Scale&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lucia.gomez@vertexlaneconsulting.com
From: Office Admin &lt;officeadmin@vertexlaneconsulting.com&gt;
Subject: Re: return of projector and webcam

Hello Lucía,

I’m following up on the AV equipment checked out for the Training team. Our records show:

- 1 Training Room Projector, borrowed on 18.06.2026, originally due 27.06.2026
- 1 HD Webcam, borrowed on 22.06.2026, originally due 01.07.2026

Both items are now outstanding, but we’ve extended the return deadline to 08.07.2026. Please drop them at reception or the office admin desk by that date.

No charge is being added at this time; we’re just trying to close the loop on the booking.

Thanks,
Office Admin
VertexLane Consulting</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lucía Gómez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.gomez@vertexlaneconsulting.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Training&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VertexLane Consulting&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Training Room Projector&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;HD Webcam&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@mistyharborhotels.com
From: Security Office &lt;securityoffice@mistyharborhotels.com&gt;
Subject: Master key programmer return reminder

Hello,

Friendly reminder from Misty Harbor Hotels regarding the Master Room Key Programmer currently out with the Facilities team.

It was checked out on 24.06.2026, and its return date is 06.07.2026. Please bring the unit back to the security office or front desk by then so it can be logged back in and made available if needed.

If the schedule has changed, just let us know.

Regards,
Security Office
Misty Harbor Hotels</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@mistyharborhotels.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Misty Harbor Hotels&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Master Room Key Programmer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chen.wei@quantummillmanufacturing.com
From: Tool Control &lt;toolcontrol@quantummillmanufacturing.com&gt;
Subject: Follow-up on outstanding metrology tools

Dear Chen,

This is a formal follow-up from QuantumMill Manufacturing regarding two tools still checked out within Production Engineering.

- 1 Digital Caliper Set, borrowed on 16.06.2026, originally due 19.06.2026
- 1 Surface Roughness Tester, borrowed on 18.06.2026, originally due 02.07.2026

As discussed, the revised deadline to return both items is 12.07.2026. Please deliver them to Tool Control as soon as possible if you have not already done so.

A late-use charge of EUR 177.40 is now on the account, with payment due by 18.07.2026. If either tool has already been returned, send a quick reply and we’ll reconcile the log.

Kind regards,
Tool Control
QuantumMill Manufacturing</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chen Wei&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chen.wei@quantummillmanufacturing.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Production Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;QuantumMill Manufacturing&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Digital Caliper Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Surface Roughness Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">177.4</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: isabella.moretti@harborlinemedical.com
From: Biomedical Assets &lt;biomedassets@harborlinemedical.com&gt;
Subject: Upcoming return dates for test equipment

Hi Isabella,

Sending a quick reminder from HarborLine Medical for equipment assigned through the Biomedical Engineering group.

We currently have the following on record:
- 1 ECG Monitor Cable Set, borrowed on 27.06.2026, due on 17.07.2026
- 1 Infusion Pump Tester, borrowed on 29.06.2026, due on 20.07.2026

Please return both items to the biomedical equipment room by their listed dates. If one of them is still needed for bench work, just let us know before the due date and we’ll review availability.

Thank you,
Biomedical Assets
HarborLine Medical</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Moretti&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.moretti@harborlinemedical.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Biomedical Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HarborLine Medical&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;ECG Monitor Cable Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Infusion Pump Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: samuel.okoye@aetherprintworks.com
From: Equipment Control &lt;equipment.control@aetherprintworks.com&gt;
Subject: Return reminder for maintenance tools

Hi Samuel,

Just a quick follow-up for the Press Maintenance team on three Aether PrintWorks items still checked out to you. We have the Color Densitometer borrowed on 12.06.2026, originally due back 26.06.2026; the Plate Alignment Tool borrowed on 15.06.2026, originally due 30.06.2026; and the Maintenance Access Key borrowed on 19.06.2026, originally due 03.07.2026.

These are now overdue, but we’ve extended the return deadline to 22.07.2026. No late fee is being applied at this time.

Please drop everything back to the maintenance equipment room by the new date, or reply if anything needs to be rebooked.

Regards,
Marta Ibeh
Equipment Control
Aether PrintWorks</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Okoye&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.okoye@aetherprintworks.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Press Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Aether PrintWorks&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Color Densitometer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Plate Alignment Tool&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Maintenance Access Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: it@brookfieldlearning.org
From: Asset Desk &lt;assets@brookfieldlearning.org&gt;
Subject: Upcoming return dates for shared classroom equipment

Hello,

Friendly reminder from Brookfield Learning that two shared items are still on loan with the IT team. We have the Chromebook Charger Cart Key checked out from 01.07.2026 and due on 10.07.2026, plus the Classroom Projector Remote checked out from 03.07.2026 and due on 18.07.2026.

When you have a moment, please make sure both are returned to the IT desk by their listed dates so they can be reissued for classroom use.

Thanks,
Jenna
Asset Desk
Brookfield Learning</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@brookfieldlearning.org&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Brookfield Learning&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Chromebook Charger Cart Key&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Classroom Projector Remote&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: noah.smith@skyquarrydrones.com
From: Test Equipment Desk &lt;testgear@skyquarrydrones.com&gt;
Subject: Re: overdue flight test equipment return

Hi Noah,

I’m writing from SkyQuarry Drones with a reminder about equipment signed out for Flight Testing. Our log shows 2 Drone Battery Packs borrowed on 11.06.2026 with an original return date of 20.06.2026, and 1 Propeller Balancing Kit borrowed on 14.06.2026 with an original return date of 24.06.2026.

These items are now overdue. The revised return deadline is 09.07.2026. A late charge of USD 49.99 is also pending, with payment due by 11.07.2026.

Please return the gear to the test equipment cage as soon as possible and let us know if anything is still in active use.

Best,
Alicia Tran
Test Equipment Desk
SkyQuarry Drones</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Smith&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.smith@skyquarrydrones.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Flight Testing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SkyQuarry Drones&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Drone Battery Pack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Propeller Balancing Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">49.99</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: leila.haddad@amberroutelegal.com
From: Office Services &lt;officeservices@amberroutelegal.com&gt;
Subject: Reminder: scanner and monitor return dates

Hi Leila,

Just sending a quick note from AmberRoute Legal about two office items currently assigned through Office Administration. The Document Scanner was checked out on 28.06.2026 and is due on 05.07.2026. The Portable Monitor was checked out on 30.06.2026 and is due on 25.07.2026.

Please return each item to reception on or before its due date. If you expect to need either one a bit longer, reply before the date listed and we can check availability.

Kind regards,
R. Patel
Office Services
AmberRoute Legal</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@amberroutelegal.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Office Administration&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AmberRoute Legal&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Document Scanner&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Monitor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: fieldops@cedartrailgeoservices.com
From: Field Equipment Coordination &lt;equipment@cedartrailgeoservices.com&gt;
Subject: Follow-up on outstanding survey gear

Hello,

This is a follow-up from CedarTrail GeoServices regarding equipment currently out with Field Operations. We still show the Soil Sampling Auger borrowed on 08.06.2026, originally due 23.06.2026; the Handheld GIS Receiver borrowed on 13.06.2026, originally due 02.07.2026; and the Survey Tripod borrowed on 14.06.2026, originally due 27.06.2026.

All three are overdue. We’ve updated the return deadline to 16.07.2026. Please also note that a late fee of $111 is now on the account, payable by 14.07.2026.

Kindly have the items dropped at the field equipment room or sent back with the next depot run.

Sincerely,
Evan Cole
Field Equipment Coordination
CedarTrail GeoServices</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;fieldops@cedartrailgeoservices.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarTrail GeoServices&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Soil Sampling Auger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Handheld GIS Receiver&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Survey Tripod&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">111</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mateo.alvarez@clearbrookretailtech.com
From: IT Asset Desk &lt;itassets@clearbrookretailtech.com&gt;
Subject: Reminder: upcoming return dates for POS equipment

Hi Mateo,

Just a quick note for the Store Systems team about two ClearBrook RetailTech items still checked out to you.

- POS Terminal Tester — 1 unit, taken on 02.07.2026, due back on 07.07.2026
- Barcode Printer — 1 unit, taken on 29.06.2026, due back on 13.07.2026

Please return both to the IT desk before their due dates, or let us know if you need them a little longer so we can update the log.

Thanks,
Nina Cole
IT Asset Desk
ClearBrook RetailTech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@clearbrookretailtech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Store Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearBrook RetailTech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;POS Terminal Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Barcode Printer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aiko.yamamoto@frostlinebiologics.com
From: Lab Asset Control &lt;labassets@frostlinebiologics.com&gt;
Subject: Re: return extension for lab equipment

Hello Aiko,

I’m following up on the equipment checked out within Sample Management. Our records still show the Cryogenic Sample Rack, borrowed on 10.06.2026 and originally due 21.06.2026, and the Temperature Probe, borrowed on 12.06.2026 and originally due 04.07.2026, as not yet returned.

We’ve extended the return deadline to 25.07.2026 for both items. For now, Frostline Biologics is not applying any late charge on this extension.

Please send them back to the lab equipment room by 25.07.2026, or reply if there’s an active use case we should note.

Best,
R. Ellis
Lab Asset Control
Frostline Biologics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aiko Yamamoto&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aiko.yamamoto@frostlinebiologics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sample Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Frostline Biologics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Cryogenic Sample Rack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Temperature Probe&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: operations@maplecrestaviation.com
From: Ground Equipment Office &lt;groundsupport@maplecrestaviation.com&gt;
Subject: Upcoming return reminder for airside equipment

Hello,

A quick reminder for the Operations group at MapleCrest Aviation: we still have two company items signed out under this mailbox.

Ramp Radio — 1, collected 26.06.2026, due on 08.07.2026
Aircraft Towbar Pin Set — 1, collected 27.06.2026, due on 19.07.2026

When finished, please drop both back at the ground equipment room. If someone on shift is still using either item, just reply so we can note it on our side.

Regards,
Evan Mercer
Ground Equipment Office
MapleCrest Aviation</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;operations@maplecrestaviation.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MapleCrest Aviation&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Ramp Radio&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Aircraft Towbar Pin Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: zanele.khumalo@bricklanecivils.com
From: Plant &amp; Tools Admin &lt;toolsadmin@bricklanecivils.com&gt;
Subject: Return reminder and admin charge for outstanding site kit

Hi Zanele,

This is a follow-up regarding two BrickLane Civils items still out with Site Operations.

- Rebar Locator — 1 unit, signed out on 09.06.2026, originally due back 18.06.2026
- Site Radio Charger — 1 unit, signed out on 11.06.2026, originally due back 01.07.2026

Both items are now overdue. The revised return deadline is 21.07.2026, so please have them dropped at the site stores counter by then.

There is also an admin late charge of USD 73.60 currently attached to this record. Please arrange payment by 23.07.2026.

If the equipment has already been handed back, just send over the return note and we’ll straighten it out.

Thanks,
Mara Singh
Plant &amp; Tools Admin
BrickLane Civils</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Zanele Khumalo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;zanele.khumalo@bricklanecivils.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Site Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BrickLane Civils&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Rebar Locator&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Site Radio Charger&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">73.6</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jin.park@tidalwaveevents.com
From: AV Inventory &lt;avinventory@tidalwaveevents.com&gt;
Subject: FW: AV gear due back this week

Hi Jin,

Flagging a couple of TidalWave Events items still checked out for the AV Services crew.

The Wireless Receiver Rack (1) was picked up on 03.07.2026 and is due on 06.07.2026. The Stage Intercom Beltpack units (2) were picked up on 02.07.2026 and are due on 15.07.2026.

Please return them to the AV cage once the show pack is cleared. If you need a handoff after hours, let us know and we’ll sort it.

Best,
Cam
AV Inventory
TidalWave Events</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jin Park&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jin.park@tidalwaveevents.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;AV Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;TidalWave Events&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Wireless Receiver Rack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Stage Intercom Beltpack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">2</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: maintenance@stonebranchfoundry.com
From: toolcrib@stonebranchfoundry.com
Subject: Return reminder for checked-out maintenance equipment

Hello,

This is a reminder for the Maintenance team that a few company tools are still checked out and now beyond their original return dates.

Our log shows:
- 1 Infrared Thermometer, borrowed on 07.06.2026, originally due back 19.06.2026
- 1 Bearing Puller Set, borrowed on 13.06.2026, originally due back 28.06.2026
- 1 Lockout Tagout Kit, borrowed on 16.06.2026, originally due back 04.07.2026

We’ve updated the return deadline to 11.07.2026. Please drop the items back at the maintenance tool room as soon as possible.

There is also a late-use charge of USD 144, payable by 13.07.2026.

Thank you,
Equipment Control
StoneBranch Foundry</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;maintenance@stonebranchfoundry.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Maintenance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StoneBranch Foundry&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Infrared Thermometer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Bearing Puller Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Lockout Tagout Kit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">144</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: camila.torres@ivorypeakconsulting.com
From: officeadmin@ivorypeakconsulting.com
Subject: Quick reminder: projector return on 07.07

Hi Camila,

Just a quick note from Office Admin at IvoryPeak Consulting for the Client Services team: the Portable Projector you signed out on 04.07.2026 is due on 07.07.2026. When you’re done with it, please return it to reception on the 3rd floor.

If you still need it for a client meeting, let us know before the due date and we can check availability.

Best,
Nina
Office Admin
IvoryPeak Consulting</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Torres&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.torres@ivorypeakconsulting.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Client Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IvoryPeak Consulting&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Portable Projector&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: omar.farouk@nebulacargotech.com
From: assetcontrol@nebulacargotech.com
Subject: Re: return of terminal access equipment

Hello Omar,

Following up from Asset Control at Nebula CargoTech regarding two items assigned through the Terminal Systems group.

We still have open checkouts for:
- 1 Container Seal Reader — borrowed on 17.06.2026, original return date 22.06.2026
- 1 Yard Access Transponder — borrowed on 20.06.2026, original return date 03.07.2026

Both are now outstanding, but we’ve extended the return window to 24.07.2026. No late charge is being added at this time.

Please return both items to the equipment window by that date, or send me a quick note if they’re still needed on shift.

Regards,
Martin Hale
Asset Control
Nebula CargoTech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Farouk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.farouk@nebulacargotech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Terminal Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Nebula CargoTech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Container Seal Reader&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Yard Access Transponder&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lab@emeraldshorepharma.com
From: labassets@emeraldshorepharma.com
Subject: Upcoming return dates for shared lab equipment

Hi there,

A quick reminder for the Lab team at EmeraldShore Pharma about two shared items currently on loan.

- 1 Tablet Hardness Tester, checked out on 01.07.2026, due on 09.07.2026
- 1 Analytical Balance Weight Set, checked out on 30.06.2026, due on 23.07.2026

Please send both back to the lab equipment room by their respective due dates once testing is complete. If either unit is still needed close to the return date, just email us ahead of time so we can plan usage around other requests.

Thanks,
Lab Asset Desk
EmeraldShore Pharma</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lab@emeraldshorepharma.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Lab&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EmeraldShore Pharma&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Tablet Hardness Tester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Analytical Balance Weight Set&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: petra.novak@horizonrailsystems.com
From: fieldassets@horizonrailsystems.com
Subject: Follow-up on rail inspection equipment return

Dear Petra,

I’m writing from Field Assets at Horizon Rail Systems regarding two items issued to the Track Inspection team that have not yet been returned.

According to our records:
- 1 Ultrasonic Rail Flaw Detector was borrowed on 06.06.2026 and was originally due back on 20.06.2026
- 1 Track Gauge was borrowed on 15.06.2026 and was originally due back on 01.07.2026

An updated return deadline of 14.07.2026 has been placed on both items. Please return them to the field equipment room by then.

A late equipment charge of EUR 190 is also pending, with payment due by 20.07.2026. If the gear has already been handed back, please reply and we’ll reconcile the log.

Kind regards,
Elaine Mercer
Field Assets Coordinator
Horizon Rail Systems</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Petra Novak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;petra.novak@horizonrailsystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Track Inspection&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Horizon Rail Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;borrowedItems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Ultrasonic Rail Flaw Detector&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;itemName&quot;</span>: <span style="color:#ce9178;">&quot;Track Gauge&quot;</span>,
      <span style="color:#9cdcfe;">&quot;quantity&quot;</span>: <span style="color:#b5cea8;">1</span>,
      <span style="color:#9cdcfe;">&quot;borrowedDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.06</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;expectedReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isOverdue&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newReturnDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;pendingLateFees&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;feeAmount&quot;</span>: <span style="color:#b5cea8;">190</span>,
  <span style="color:#9cdcfe;">&quot;feeDueDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>
}</pre></div>
</div>
</div>

</details>
