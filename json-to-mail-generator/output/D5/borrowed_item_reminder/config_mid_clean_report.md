# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_clean` |
| **tier_name** | |
| `tier_name` | `Midlength Clean Configuration` |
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
| `e_length` | `3` |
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
Subject: Return reminder for field equipment

Hi Amina,

I’m following up on two LumenForge Robotics items still checked out under your name for the Field Engineering team.

Our log shows:
- Thermal Imaging Camera, 1 unit — collected on 18.06.2026, originally due back on 03.07.2026
- Calibration Toolkit, 1 unit — collected on 20.06.2026, originally due back on 01.07.2026

Both items are now outstanding past the original return dates. Per the extension already noted on our side, please return them no later than 14.07.2026 to the equipment room on the ground floor.

There is also a pending late charge of USD 86, due by 17.07.2026. If the equipment has already been dropped off, just reply and we’ll confirm receipt and update the record.

Best,
Mara Stein
Equipment Control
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
Subject: Quick reminder: company items due soon

Hello Hiro,

Just a quick note from the IT Asset Desk at NorthQuarry Systems for your IT Operations equipment check-out.

You currently have:
- 1 Laptop Docking Station, picked up on 29.06.2026, due on 05.07.2026
- 1 Spare Access Badge, picked up on 27.06.2026, due on 12.07.2026

When you’re finished with them, please return both items to the IT desk on level 2 by their listed dates. If you still need either item for a bit longer, let us know before the due date and we can check availability.

Thanks,
Nina Cole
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
From: Lab Asset Coordination &lt;assets@verdantaxislabs.com&gt;
Subject: Reminder to return testing equipment

Hello,

I’m reaching out regarding a few items still checked out for the Logistics group at Verdant Axis Labs.

According to our equipment register, the following are still out:
- Portable Spectrum Analyzer, quantity 1 — signed out on 06.06.2026, original return date 18.06.2026
- RF Test Antenna, quantity 2 — signed out on 09.06.2026, original return date 29.06.2026

These dates have now passed, but we’ve extended the return window and can accept the items back by 11.07.2026. Please drop them at the lab equipment room or send a short reply if a pickup needs to be arranged.

At this stage, no late charge is being applied.

Regards,
Evan Price
Lab Asset Coordination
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
From: Production Equipment Desk &lt;equipment@cobaltreefmedia.com&gt;
Subject: Re: gear return dates this week

Hi Sofía,

A quick reminder from the equipment desk at Cobalt Reef Media for the Production team.

Still checked out on your side:
- Wireless Microphone Kit, 2 units — taken on 01.07.2026, due on 06.07.2026
- Portable LED Light Panel, 1 unit — taken on 30.06.2026, due on 09.07.2026

Please return the kits and light panel to the production cage before those dates, or send us a note if the shoot schedule shifted and you need us to review availability. Just trying to keep the rotation tidy ahead of next week’s bookings.

Thanks a lot,
Jess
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
From: Safety Gear &amp; Tools Office &lt;tools@auroragridenergy.com&gt;
Subject: Follow-up on overdue tool and PPE return

Dear Luca,

I’m writing from the Safety Gear &amp; Tools Office at AuroraGrid Energy regarding several items issued to you for Grid Maintenance.

Our records show the following are still checked out:
- Voltage Tester, 1 unit — issued 14.06.2026, original return date 28.06.2026
- Arc Flash Face Shield, 1 unit — issued 16.06.2026, original return date 04.07.2026
- Insulated Tool Set, 1 unit — issued 15.06.2026, original return date 22.06.2026

Since the original deadlines have passed, the return has been extended on an administrative basis. Please bring all three items back to the maintenance stores counter by 23.07.2026.

There is also a late charge on the account: EUR 41.5, payable by 19.07.2026. Once the tools and protective gear are returned, we will close the checkout record accordingly. If anything has already been handed in, please reply with the drop-off date so we can reconcile it on our end.

Kind regards,
Elena Riva
Safety Gear &amp; Tools Office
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
From: Equipment Desk &lt;equipmentdesk@lakesideprintmedia.com&gt;
Subject: Reminder: upcoming returns for studio equipment

Hi Diego,

Just a quick note from Lakeside Print Media to remind you about two items currently checked out for the Studio Operations team.

- 1 Photo Light Meter, signed out on 27.06.2026, due back on 10.07.2026
- 1 Large Format Printer Key, signed out on 29.06.2026, due back on 16.07.2026

When you’re finished with them, please drop both items at the equipment room on the ground floor. If the printer key is still needed for a live job, just reply and let us know so we can note it on our side.

Thanks for helping us keep the shared gear in circulation.

Best,
Marta Klein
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
From: Building Administration &lt;admin@copperleafresidences.com&gt;
Subject: Follow-up on overdue facilities items

Hello,

I’m following up on two CopperLeaf Residences items still out with the Facilities group.

Our log shows:
- 1 Boiler Room Access Key, collected on 18.06.2026, originally due back 26.06.2026
- 1 Thermostat Programmer, collected on 21.06.2026, originally due back 04.07.2026

Both are now overdue. We’ve extended the return deadline to 20.07.2026 so there is still time to close this out without further follow-up. Please return them to the front office reception desk, or let us know if someone from building admin should pick them up.

There is also an administrative late charge of $35 currently pending, with payment due by 08.07.2026. If the items have already been dropped off, send over a quick note and we’ll recheck the register.

Thank you,
Elena Ward
Building Administration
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
From: Field Tools Coordinator &lt;tools@silversprucetelecom.com&gt;
Subject: Re: return dates for deployment gear

Hi Arjun,

Sending a quick reminder on the equipment currently assigned to you in Network Deployment at SilverSpruce Telecom.

At the moment we have:
- 1 Splicing Tool Kit, checked out on 03.07.2026, due on 14.07.2026
- 1 Optical Power Meter, checked out on 01.07.2026, due on 26.07.2026

No action needed today if you’re still within the work window, but please return each item to the field equipment counter once the job is wrapped up and before its listed date. The splicing kit comes up first, so we wanted to flag that one early.

If either item needs to stay out longer for a site visit, just reply before the return date and we’ll review it.

Regards,
Samir Holt
Field Tools Coordinator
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
From: Safety Stores &lt;safetystores@crystalforgeglass.com&gt;
Subject: Reminder to return kiln floor safety equipment

Hi Noura,

I’m checking in regarding two items still signed out for use in Kiln Operations at CrystalForge Glass.

According to our sheet:
- 1 Heat-Resistant Face Shield, borrowed on 14.06.2026, with an original return date of 24.06.2026
- 1 Annealing Temperature Logger, borrowed on 16.06.2026, with an original return date of 02.07.2026

Both items are now overdue. We’ve extended the return deadline to 19.07.2026, so please send them back to Safety Stores by then. If the logger is still needed for a running cycle, just let us know and we’ll make a note rather than keep chasing you.

At this point no late fee is being charged; we’re treating this as a courtesy extension.

Thanks,
Rhea Collins
Safety Stores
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
From: Campus Office Services &lt;office.services@harborvieweducation.org&gt;
Subject: Upcoming return reminder for shared AV/admin items

Hello,

This is a friendly reminder from HarborView Education about two shared items currently checked out by Administration.

Please note the return dates below:
- 1 Lecture Hall Microphone, taken on 04.07.2026, due on 06.07.2026
- 1 Tablet Charging Cabinet Key, taken on 02.07.2026, due on 12.07.2026

When they’re no longer needed, please bring both back to reception at the main office so we can check them in for the next booking. The microphone has the earlier date, so if that one can be returned first, that would help.

If either item has already been handed back, feel free to ignore this note.

Best regards,
Mina Porter
Campus Office Services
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
Subject: Return reminder for Cross-Dock Operations equipment

Hi Tariq,

I’m following up on two Obsidian Freight items still checked out under your name for the Cross-Dock Operations team.

- Forklift Battery Tester, qty 1 — checked out on 12.06.2026, originally due back on 18.06.2026
- Dock Door Remote, qty 1 — checked out on 22.06.2026, originally due back on 30.06.2026

Both items are now outstanding past the original dates. Per the extension already noted on our side, please return them no later than 18.07.2026 to the equipment room by the dock office.

There is also an open late charge of USD 64.50, with payment due by 24.07.2026. If the items were already dropped off, just reply and I’ll reconcile the log.

Best,
Martin Cole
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
From: Field Equipment Desk &lt;fieldassets@greenhollowagri.com&gt;
Subject: Quick reminder on your field kit return dates

Hello Mila,

Just a quick note from GreenHollow Agri before the upcoming return dates roll around for the Field Research equipment you signed out.

We currently have:
- Soil Moisture Sensor, qty 2 — checked out on 28.06.2026, due back on 07.07.2026
- Handheld Weather Station, qty 1 — checked out on 29.06.2026, due on 20.07.2026

Please send the two soil sensors back first, and the weather station by its own return date. Drop-off can be made at the field equipment desk in the main stores room, or let us know if someone from the team is consolidating returns.

If you need the gear for active plots a little longer, reply before the due date and we can check availability.

Kind regards,
A. Varga
Field Equipment Desk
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
From: Facilities &amp; Collections Support &lt;facilities@whitelanternmuseums.org&gt;
Subject: Follow-up on outstanding museum access items

Hello,

A quick follow-up for the Operations group at White Lantern Museums regarding two items still showing as checked out.

Our log shows:
- Exhibit Case Key, qty 1 — taken on 19.06.2026, originally due back 27.06.2026
- Portable Humidity Meter, qty 1 — taken on 20.06.2026, originally due back 01.07.2026

These are now beyond the original return dates. We’ve extended the return window to 10.07.2026, so please have both items brought back to the facilities office or left with front reception for collection by then.

No additional charge is being applied at this stage; we’re treating this as a courtesy extension. If the key or meter has already been handed over to another staff member, please send a quick reply so we can update the register.

Thank you,
Elena Marsh
Facilities &amp; Collections Support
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
From: Workplace Services &lt;workplaceservices@sterlingwavecapital.com&gt;
Subject: Meeting Room Tablet return date

Hi Ren,

Just sending a reminder from SterlingWave Capital about the Meeting Room Tablet assigned through Workplace Services.

The record shows 1 tablet checked out on 01.07.2026, with return due on 11.07.2026. When you’re finished with it, please bring it back to the Workplace Services desk on level 3 so we can clear it from inventory and prep it for the next booking.

If your team still needs it through that date, no action needed yet.

Regards,
Nadia Brooks
Workplace Services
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
From: Safety Stores &lt;safetystores@ironrootmining.com&gt;
Subject: Outstanding safety equipment return and admin charge

Dear Gabriela,

I’m writing from Safety Stores at IronRoot Mining regarding several items still out with the Safety team.

Please see the current record below:
- Gas Detector, qty 1 — checked out on 10.06.2026, originally due 16.06.2026
- Cap Lamp Charger, qty 1 — checked out on 18.06.2026, originally due 29.06.2026
- Blast Area Radio, qty 1 — checked out on 20.06.2026, originally due 04.07.2026

As these return dates have now passed, the revised deadline on file is 15.07.2026. Please return all three items to the safety cage before end of day on that date, or let us know immediately if any of them are still in active site use so we can note it properly.

There is also an administrative late charge of EUR 88.80 currently pending, payable by 09.07.2026. This is separate from the physical return, so if finance has already processed it, a confirmation reply would help us close the loop.

Thanks for sorting this out.

Sincerely,
Dean Mercer
Safety Stores Coordinator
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
Subject: Reminder: upcoming returns for checked-out equipment

Hello,

Just a quick reminder for the Engineering team at VioletPeak Software about a couple of items still signed out.

We have:
- 1 Test Device Kit, checked out on 30.06.2026, due back on 06.07.2026
- 2 Portable SSDs, checked out on 01.07.2026, due back on 17.07.2026

Please send these back to the IT desk before their listed return dates, or let us know if someone on the team still needs them for active testing so we can note it properly.

If it helps, drop-off at reception is also fine and we can collect from there.

Best regards,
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
Subject: Follow-up on overdue lab equipment return

Hi Hana,

I’m following up on two items still out with the Field Lab at RedMesa Archaeology. Our records show the Artifact Photography Light was borrowed on 13.06.2026 and originally scheduled back for 21.06.2026. The Portable Microscope was borrowed on 17.06.2026 and its original return date was 03.07.2026.

Both items are now overdue, but we have recorded an extension through 12.07.2026. Please return them to the equipment room by that date, or reply if there is an issue with transport from the lab side.

Also, there is a pending late charge of USD 142.20 connected to this checkout. Please have that settled by 19.07.2026 through the usual admin process.

Thanks for taking care of this,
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
From: Marine Equipment Control &lt;equipment.control@seabrightfisheries.com&gt;
Subject: Return reminder for vessel support equipment

Dear Amir,

A quick note from Marine Equipment Control at SeaBright Fisheries regarding equipment currently assigned to you in Vessel Support.

According to the log:
- 1 Sonar Display Unit was collected on 29.06.2026 and is due on 18.07.2026
- 1 Deck Radio was collected on 01.07.2026 and is due on 23.07.2026

No action is needed today other than planning the return. When the work is finished, please drop both items back to the equipment room at the dock office on or before their listed dates. If you expect either unit to be needed longer, just send us a note ahead of time.

Regards,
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
Subject: Please return outstanding facilities items by 17.07.2026

Hello,

This is a reminder from Facilities Control at BronzeBridge Hotels regarding two items still checked out to the Maintenance team.

The current record shows:
- 1 Plumbing Inspection Camera, borrowed on 11.06.2026, originally due back 22.06.2026
- 1 Master Utility Key, borrowed on 14.06.2026, originally due back 28.06.2026

Both items are now outstanding past the original return dates. We’ve extended the return window and need them brought back no later than 17.07.2026. Please return them to Facilities or leave them with reception in a sealed envelope/package marked for our team.

At this stage, no late fee is being charged. We’d appreciate the items being cleared from the log by the revised date.

Thank you,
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
From: Operations Equipment Desk &lt;ops.equipment@pioneeratlasresearch.com&gt;
Subject: Friendly reminder on recorder and scanner return dates

Hi Olivia,

Just sending a quick reminder from the Operations Equipment Desk at Pioneer Atlas Research for the items currently with you in Research Operations.

We have a Digital Voice Recorder borrowed on 04.07.2026, with a return date of 07.07.2026, and a Portable Scanner borrowed on 02.07.2026, scheduled to come back on 15.07.2026.

When you’re finished with them, please drop both items at the front operations desk, and we’ll check them back in from there. If the recorder is still needed through the interview cycle, that’s fine — just let us know before the listed date so the calendar stays accurate.

Many thanks,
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
From: QA Equipment Desk &lt;qa.assets@monarchbeverageworks.com&gt;
Subject: Reminder: return of QA testing equipment

Hi Kofi,

I’m following up on two Monarch BeverageWorks items still checked out for the Quality Assurance team.

- 1 CO2 Pressure Gauge, taken on 09.06.2026, originally due back on 17.06.2026
- 1 Brix Refractometer, taken on 16.06.2026, originally due back on 04.07.2026

Both are now past the original return dates. Per our last update, the revised return deadline is 08.07.2026. Please drop both items at the QA equipment room as soon as you can.

There is also a late charge of USD 52 currently pending, with payment due by 22.07.2026. If the equipment has already been returned, just reply and I’ll have the log corrected.

Best regards,
Nadia Mensah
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
From: Asset Control &lt;assetcontrol@northstarresorts.com&gt;
Subject: Upcoming return reminder for Facilities gear

Hello,

Just a quick note for the Facilities team at NorthStar Resorts about two items currently signed out.

We have 1 Snowcat Radio borrowed on 03.07.2026, due on 09.07.2026, and 1 Lift Maintenance Key borrowed on 01.07.2026, due on 27.07.2026.

Please return each item to the facilities office reception by its listed date, or send us a note if either one is still needed on site so we can update the schedule. This is only a routine reminder ahead of the due dates.

Thanks,
M. Hale
Asset Control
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
From: Studio Assets &lt;studioassets@echobridgeaudio.com&gt;
Subject: Re: return schedule for borrowed studio equipment

Hi Salma,

Could you please check on the following EchoBridge Audio gear from Audio Engineering?

- 1 Reference Microphone, checked out on 08.06.2026, first due back on 19.06.2026
- 1 Audio Interface, checked out on 15.06.2026, first due back on 01.07.2026
- 1 Studio Headphone Amp, checked out on 17.06.2026, first due back on 03.07.2026

These items are still showing as not yet returned, so they’re beyond the original dates in our log. We’ve extended the return window to 09.07.2026. Please bring everything to the equipment cabinet next to Studio B by then.

No charge is being added at this point; we’re just trying to get the inventory back in rotation. If you already dropped any of this off, send me a quick reply and I’ll reconcile the list.

Thank you,
Renee Park
Studio Assets Coordinator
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
From: Program Support &lt;equipment@elmstonecivics.org&gt;
Subject: Reminder before headset return date

Dear Tomáš,

This is a friendly reminder from ElmStone Civics regarding the Portable Translation Headset Set currently checked out for the Community Programs team.

Our record shows 1 set was collected on 30.06.2026, with return due on 12.07.2026. When you’re finished with it, please bring it back to the front reception desk so we can check it back into inventory and prep it for the next event booking.

If the set is still needed through the weekend, just let us know before the due date and we can review availability.

Kind regards,
Leah
Program Support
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
From: Field Equipment Office &lt;gearlog@highridgeecology.com&gt;
Subject: Return reminder and outstanding charge for field gear

Hello,

I’m writing about equipment still assigned to the Field Team at HighRidge Ecology.

According to the checkout log, the following items remain out:

- 2 Trail Camera units, signed out on 07.06.2026, originally due back on 20.06.2026
- 1 GPS Beacon, signed out on 12.06.2026, originally due back on 02.07.2026

These return dates have now passed. The updated deadline on our side is 13.07.2026, so please have the cameras and beacon brought back to the field equipment room by then, or contact us today if the team is still off-site and needs a handoff arrangement.

There is also an outstanding late fee of EUR 126.30 attached to this checkout record. Payment is due by 16.07.2026. This note is only to keep the admin side current; if the return or payment has already been handled, just reply and we’ll verify it.

Regards,
Alicia Brenner
Field Equipment Office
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
Subject: Reminder: upcoming tool returns for Installation

Hi Aya,

Just a quick note from the tool desk at AuroraVale Interiors regarding two items currently signed out to you for the Installation team.

We have:
- 1 Laser Level, checked out on 29.06.2026, due back on 08.07.2026
- 1 Stud Finder, checked out on 01.07.2026, due back on 18.07.2026

When you’re finished with them, please return both to the equipment room on the ground floor. If you still need either item beyond the listed date, please let us know before the return day so we can update the booking.

Thanks for helping us keep the shared tools moving.

Best,
Marta Klein
Tool &amp; Facilities Desk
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
From: asset.control@cinderpathbrewery.com
Subject: Re: overdue equipment return and admin fee

Hello Rosa,

I’m following up from Asset Control at CinderPath Brewery about two items still checked out under Cellar Operations.

Our records show:
- 1 Temperature Data Logger, collected on 10.06.2026, original return date 25.06.2026
- 1 Keg Tracking Scanner, collected on 18.06.2026, original return date 04.07.2026

Both items are now outstanding past their original return dates. We’ve extended the return window and need them back by 22.07.2026.

There is also a late charge of EUR 31.20 on this checkout, with payment due by 18.07.2026. This is just the standard administrative fee applied when equipment remains out beyond the scheduled dates.

Please return the logger and scanner to the operations equipment cabinet near the cellar office, or reply if they are already on the way so we can update the log.

Thank you,
Nina Foster
Asset Control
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
From: facilities@opalhavenbank.com
Subject: Reminder before scheduled equipment return

Hello,

A quick reminder from Facilities at OpalHaven Bank for the Services team about two shared items currently on loan.

The items on record are:
- 1 Visitor Badge Printer, taken on 02.07.2026, due on 10.07.2026
- 1 Portable Document Camera, taken on 01.07.2026, due on 14.07.2026

Please send these back to reception once they are no longer needed, and in any case before the listed dates above. If another group in Services still needs one of them, just reply and we can check availability and arrange an updated booking.

Appreciate the help keeping front-office equipment in circulation.

Kind regards,
Elaine Wu
Facilities &amp; Office Support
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
From: maintenance.assets@verdantforgeenergy.com
Subject: Updated return deadline for maintenance equipment

Hi Tendai,

I’m writing from the asset room at VerdantForge Energy regarding a few items still checked out to you in Plant Maintenance.

The current list is:
- 1 Vibration Analyzer, signed out on 15.06.2026, originally due back 23.06.2026
- 1 Infrared Inspection Camera, signed out on 17.06.2026, originally due back 30.06.2026
- 1 Control Room Access Card, signed out on 19.06.2026, originally due back 02.07.2026

All three are still outstanding, so this is a reminder that they need to be returned. We’ve extended the return deadline to 26.07.2026 to give you a bit of time to close this out. No fee is being applied at the moment.

Please drop the analyzer, camera, and access card back at the maintenance stores window when you’re next on site. If any of the items are currently tied up in active work, send over a quick update so we know where things stand.

Regards,
Lewis Hart
Maintenance Assets Coordinator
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
From: installsupport@meadowcircuithomes.com
Subject: Smart Home Installations return reminder

Dear Sven,

This is a friendly reminder from Install Support at MeadowCircuit Homes about two tools currently assigned to you for Smart Home Installations.

According to our checkout log:
- 1 Network Crimping Tool was picked up on 03.07.2026 and is due on 06.07.2026
- 1 Signal Strength Meter was picked up on 30.06.2026 and is due on 21.07.2026

Please return each item to the install support bench once your field work is wrapped up, and make sure the crimping tool comes back by 06.07.2026. If you expect a scheduling conflict with either return date, feel free to send a note ahead of time and we’ll see what can be arranged.

Thanks,
Hanna Berg
Install Support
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

I’m following up on two company items still checked out for the Warehouse team at BlueStone Lab Supply.

Our log shows:
- 1 Forklift Key, taken on 21.06.2026, originally due back on 29.06.2026
- 1 Pallet Scanner, taken on 22.06.2026, originally due back on 03.07.2026

Both items are now outstanding beyond the original return dates. We’ve updated the return deadline to 12.07.2026. Please have them dropped back to the equipment window in the warehouse office by that date.

There is also an administrative late charge of $18, with payment due by 07.07.2026.

If either item has already been returned, please reply so I can correct the record.

Regards,
Martin Hale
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
From: Lab Assets Desk &lt;labassets@goldenreefbiotech.com&gt;
Subject: Quick reminder: calibration kit and charger return dates

Hi Inês,

Just a friendly note from the Lab Automation side at GoldenReef Biotech about the equipment you have checked out.

You currently have:
- 1 Plate Reader Calibration Kit borrowed on 01.07.2026, due on 08.07.2026
- 1 Electronic Pipette Charger borrowed on 02.07.2026, due on 19.07.2026

When you’re finished with them, please return both to the lab equipment room before their respective due dates. If the calibration kit is still in use this week, no problem, just keep us posted so we can plan around it.

Thanks for helping us keep the shared inventory moving.

Best,
Sofia Mendes
Lab Assets Desk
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
From: Asset &amp; Field Support &lt;assets@pineharborlogistics.com&gt;
Subject: Re: Route Control equipment still out

Hi Farid,

I’m writing from Asset &amp; Field Support at PineHarbor Logistics regarding two items still assigned to you from the Route Control group.

According to our checkout record:
- 1 Dispatch Tablet was collected on 16.06.2026 and was initially due back on 24.06.2026
- 1 Trailer Seal Cutter was collected on 18.06.2026 and was initially due back on 01.07.2026

As these have not yet been checked in, they are now beyond the original return dates. We’ve entered an updated return deadline of 16.07.2026 so there is still time to close this out cleanly. Please return both items to the transport admin desk when you’re next on site.

A late-use charge of USD 79 is currently pending, and that amount is due by 17.07.2026.

If one of the items has been handed over already, send me a quick note and I’ll verify with the desk log.

Kind regards,
Evan Brooks
Asset &amp; Field Support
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
From: Studio Resources &lt;resources@starfieldanimation.com&gt;
Subject: Upcoming return dates for shared production gear

Hi there,

A quick reminder from Studio Resources for the Production team at Starfield Animation.

We currently show these shared items on loan:
- 1 Motion Capture Sensor Kit, checked out on 29.06.2026, due on 11.07.2026
- 1 Render Node Access Key, checked out on 01.07.2026, due on 24.07.2026

Please send the sensor kit back to the equipment room by 11.07.2026 if the shoot block is wrapped, and return the access key by 24.07.2026 to the same desk once no longer needed. If either item needs to stay out a bit longer, just let us know before the due date and we can review availability.

Thank you,
Nora
Studio Resources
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
From: Workshop Equipment Desk &lt;equipmentdesk@coppertrailmotors.com&gt;
Subject: Service Diagnostics return follow-up

Dear Lindiwe,

I’m checking in about two diagnostic tools still listed under your name for the Service Diagnostics team at CopperTrail Motors.

The current record shows:
- 1 OBD-II Scanner borrowed on 11.06.2026, originally due on 22.06.2026
- 1 Battery Load Tester borrowed on 18.06.2026, originally due on 04.07.2026

Both items are still outstanding, so we have extended the return date to 23.07.2026. Please return them to the workshop equipment desk by then.

At this stage we are not applying any charge, as this extension is being treated as a courtesy. We’d appreciate a quick reply if the tools are still needed on an active job so we can note that in the register.

Many thanks,
Ravi Naidoo
Workshop Equipment Desk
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
Subject: Reminder: upcoming return dates for checked-out gear

Hi Kenji,

Just a quick note from the equipment desk for the Broadcast Operations team.

Our log shows you currently have the following RiverGlass Media gear checked out:
- 1 Field Mixer, signed out on 03.07.2026, due back on 07.07.2026
- 1 Camera Lens Case, signed out on 02.07.2026, due back on 18.07.2026

Please return each item to the equipment room by its listed date, or let us know if you still need it for an active shoot so we can update the schedule on our side.

Thanks,
Marta Ellis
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
Subject: Re: return reminder for checked-out Engineering equipment

Hello,

I’m following up on several items still assigned to the Engineering group at NorthField Automation. The original return dates on these have now passed, and we’ve updated the return deadline to 11.07.2026.

Current items on record:
- 1 PLC Programming Cable, taken on 08.06.2026, originally due 16.06.2026
- 1 HMI Test Panel, taken on 14.06.2026, originally due 26.06.2026
- 1 Lockout Key Set, taken on 17.06.2026, originally due 02.07.2026

Please have all three dropped back to the tool crib no later than 11.07.2026.

There is also an administrative late charge of USD 163.90 on this checkout, payable by 21.07.2026. If the equipment has already been returned, just reply and we’ll verify the intake records.

Best,
Nora Pike
Tool Control Coordinator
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
From: Asset Control &lt;assets@seacliffrenewables.com&gt;
Subject: Upcoming return reminder for inspection equipment

Hi Alina,

Sending a quick reminder from Asset Control at SeaCliff Renewables regarding two items currently checked out for the Turbine Inspection team.

On file we have:
- 1 Blade Inspection Camera, collected on 30.06.2026, due on 09.07.2026
- 1 Harness Inspection Tagger, collected on 01.07.2026, due on 20.07.2026

Please return them to the maintenance stores desk by those dates. If one of the jobs has shifted and you need the equipment a bit longer, let us know before the due day so we can check availability and avoid clashes with the next booking.

Many thanks,
Sophie Grant
Asset Control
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
From: Lab Equipment Office &lt;labassets@terracoregeology.com&gt;
Subject: Return follow-up and fee notice for checked-out lab gear

Dear Mohamed,

This is a follow-up from the Lab Equipment Office at TerraCore Geology concerning equipment still assigned to you in Core Analysis.

According to our checkout records, the following items remain outstanding:
- 1 Core Sample Scanner, borrowed on 09.06.2026, originally due back 18.06.2026
- 1 Rock Hardness Tester, borrowed on 15.06.2026, originally due back 28.06.2026
- 1 Field GPS Tablet, borrowed on 20.06.2026, originally due back 03.07.2026

We have noted an updated return deadline of 24.07.2026. Please bring the equipment to the lab receiving counter by that date, or reply if any of the items are currently in transit from a field site and you need us to note that.

A late charge of EUR 97.25 is also showing on this record. Please arrange payment by 15.07.2026 through the usual internal process. If you believe the amount was added in error, send me a note and I can review the timestamps.

Regards,
Helen Armitage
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
From: Campus Tech Assets &lt;assets@springvalecharter.org&gt;
Subject: Reminder to return network and tablet support items

Hello,

A quick reminder from Campus Tech Assets at SpringVale Charter for the IT team.

The following items are still checked out under your mailbox:
- 1 Classroom Router, picked up on 02.07.2026, due on 06.07.2026
- 1 Tablet Sync Cable Set, picked up on 01.07.2026, due on 16.07.2026

When you’re finished with them, please return both to the IT storage counter at reception by the listed dates. If the router is still being used in a live classroom setup, just send a short reply so we can note it and plan around the next request.

Thank you,
Owen Blake
Campus Tech Assets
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
Subject: Return reminder for field navigation equipment

Hello,

Just a quick note for the Operations team at Solstice Marine Tech about two company items still checked out.

- 1 Handheld GPS Unit, signed out on 23.06.2026, due back on 08.07.2026
- 1 Marine Radio, signed out on 25.06.2026, due back on 19.07.2026

When you have a moment, please make sure both are returned to the equipment room before their due dates. If one of them is still needed for an active job, please reply so we can note it on our side.

You can drop them off with the dockside stores desk during regular hours.

Best regards,
Marta Ellis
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
From: Asset Desk &lt;assetdesk@oakroutelogistics.com&gt;
Subject: Follow-up: outstanding fleet items and updated return date

Hi Priya,

I’m following up from the Asset Desk regarding a few company items still checked out to you in Fleet Support.

Our records show:
- 1 Vehicle Diagnostic Scanner, collected on 10.06.2026, originally due 17.06.2026
- 1 Fuel Card Reader, collected on 12.06.2026, originally due 24.06.2026
- 1 Depot Gate Key, collected on 20.06.2026, originally due 02.07.2026

These are now outstanding past the original return dates. Per the extension already noted, please return all three items no later than 20.07.2026 to the fleet equipment counter at the main depot.

There is also a late charge of USD 122 attached to this checkout, with payment due by 16.07.2026. If the items have already been handed back, or if the charge is being reviewed, send me a quick reply and I’ll reconcile it.

Thanks for taking care of this.

Regards,
Daniel Reeves
Asset Desk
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
From: Lab Asset Coordination &lt;labassets@helixharvestbio.com&gt;
Subject: Reminder: upcoming return dates for shared lab equipment

Hi Thabo,

Sending a quick reminder from Lab Asset Coordination for the Lab Services group.

You currently have the following shared items on record:
- 1 Centrifuge Rotor, checked out on 28.06.2026, due on 10.07.2026
- 1 Pipette Set, checked out on 30.06.2026, due on 14.07.2026

Please return them to the instrument room bench-in desk by the listed dates, or let us know beforehand if you need us to coordinate a continued hold for scheduled work. We’re just trying to keep availability clear for the rest of the week.

Thanks very much.

Best,
Anika Vos
Lab Asset Coordination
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
Subject: Master key fob return - extended deadline

Hello,

A quick follow-up from Facilities for the Administration team at Silver Pine Security.

We still have 1 Master Key Fob listed as checked out, borrowed on 17.06.2026 with an original return date of 25.06.2026. Since that date has now passed, we’ve extended the hand-back deadline to 18.07.2026.

Please return the fob to reception or the facilities window by that date. No late charge is being added at this time; this is simply the revised deadline so we can close the record cleanly.

If it has already been dropped off, just reply and let us know who received it.

Regards,
S. Mercer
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
From: Studio Admin &lt;studioadmin@redcanopydesign.com&gt;
Subject: Re: borrowed studio gear - return dates coming up

Hi Mei,

Just sending a reminder from Studio Admin for Creative Technology.

We have two items currently signed out under your name:
- 1 Drawing Tablet, taken on 22.06.2026, due on 05.07.2026
- 1 Color Calibration Device, taken on 24.06.2026, due on 18.07.2026

Please return each item to the front equipment cabinet by its listed date. If the tablet is tied to an active project handoff, no problem, just let us know before the due date so we can plan around it.

Thank you,
Rosa
Studio Admin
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

I’m following up on two items still out with you for the Data Center Operations team at GlacierPath Analytics.

Our records show:
- 1 Rack Mount Toolkit, checked out on 13.06.2026, originally due back on 21.06.2026
- 1 Fiber Optic Tester, checked out on 18.06.2026, originally due back on 04.07.2026

Both are now overdue. We’ve updated the return deadline to 07.07.2026, so please drop them back at the equipment room by that date.

There is also a late charge of USD 67 due, with payment needed by 15.07.2026. If the items have already been returned, just reply and I’ll reconcile the log.

Best,
Marta Klein
Data Center Equipment Desk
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
Subject: Quick reminder on borrowed flight gear

Hello Valentina,

Just a quick note from BlueOrbit Aviation with a return reminder for a couple of items assigned to you in Flight Operations.

Currently checked out:
- 1 Noise-Canceling Headset, collected on 26.06.2026, due on 07.07.2026
- 1 Portable Weather Meter, collected on 27.06.2026, due on 20.07.2026

No action needed today if you’re still using them within schedule, but please make sure each item is brought back to the operations support desk by its listed date.

If plans changed and you need the headset or weather meter a bit longer, send us a quick reply so we can update the checkout sheet.

Kind regards,
Elena Brooks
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
From: Lab Asset Coordinator &lt;labassets@cedarcrestphotonics.com&gt;
Subject: Follow-up: return of shared lab equipment

Hello,

I’m writing to the Research group mailbox at CedarCrest Photonics regarding several shared lab items that are still showing as checked out.

The current list is:
- 1 Laser Power Meter, taken on 11.06.2026, with an original return date of 20.06.2026
- 1 Optical Bench Clamp Set, taken on 15.06.2026, with an original return date of 30.06.2026
- 1 Beam Alignment Goggles, taken on 16.06.2026, with an original return date of 03.07.2026

These items are now overdue. We’ve allowed an updated return deadline of 15.07.2026. Please have them brought back to the optics equipment room by then, or reply with the current holder if they were passed between benches.

A late charge of EUR 154.75 is also pending, payable by 21.07.2026. This is just for tracking and cost recovery on shared equipment usage.

Thanks for checking on this,
R. Hale
Lab Asset Coordinator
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
From: Clinical Equipment Office &lt;equipment@brightshorehealth.com&gt;
Subject: Reminder: ultrasound probe return date

Dear Nadia,

This is a friendly reminder from BrightShore Health about the Portable Ultrasound Probe currently signed out to you for Clinical Operations.

According to the equipment log, 1 Portable Ultrasound Probe was picked up on 29.06.2026 and is due back on 11.07.2026. Please return it to the clinical equipment desk by that date once your use is complete.

If the probe is still needed for scheduled patient work close to the return date, feel free to let us know in advance so we can plan availability.

Sincerely,
Amira D.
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
From: Maintenance Tool Crib &lt;toolcrib@ironweavefab.com&gt;
Subject: Extension noted for outstanding tools

Hi Carlos,

I’m reaching out from the tool crib at IronWeave Fabrication about two items still checked out under your name for the Maintenance team.

We have:
- 1 Torque Wrench Set, issued on 08.06.2026, originally due 26.06.2026
- 1 Laser Distance Meter, issued on 19.06.2026, originally due 02.07.2026

Both are currently overdue, but we’ve extended the return deadline to 19.07.2026. Please bring them back to the maintenance stores counter by then.

At this point no late charge is being applied; we’re treating this as a courtesy extension. If either item has already been handed back, just send me a quick note and I’ll update the register.

Regards,
Shawn Peters
Maintenance Tool Crib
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
From: Office Services Equipment Desk &lt;office.services@riverstonelegaltech.com&gt;
Subject: Reminder: upcoming return dates for borrowed meeting equipment

Hi Yuki,

Just a quick note from Office Services at Riverstone LegalTech about two items currently checked out to you for the Office Services team.

Our log shows:
- 1 Conference Room Projector, borrowed on 04.07.2026, due back on 06.07.2026
- 1 Visitor Access Tablet, borrowed on 02.07.2026, due back on 21.07.2026

When you’re finished with them, please return both items to the reception equipment counter on the 3rd floor. If the projector has already been packed away for handoff, that’s perfect—just make sure the tablet comes back by its listed date as well.

If anything needs to be kept a little longer, please let us know before the due date so we can update the booking.

Best regards,
Mina Chen
Office Services Equipment Desk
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
From: Field Assets &amp; Facilities &lt;assets@novaspaninfrastructure.com&gt;
Subject: Re: return of checked-out site equipment

Hello,

This is a reminder for the Engineering group at NovaSpan Infrastructure regarding several company items that are still out and now beyond their original return dates.

According to our equipment log:
- 1 Survey Laser Level, borrowed on 07.06.2026, originally due 16.06.2026
- 1 Site Access Key Set, borrowed on 10.06.2026, originally due 27.06.2026
- 1 Concrete Moisture Meter, borrowed on 14.06.2026, originally due 01.07.2026

We have extended the return deadline to 24.07.2026. Please send these back to the field equipment room or drop them with main reception before that date if easier.

A late-use charge of USD 95 is currently pending on this checkout record, with payment due by 12.07.2026. If any of the items have already been handed back, please reply so we can reconcile the log and adjust the record if needed.

Thank you,
Darren Cole
Field Assets &amp; Facilities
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
From: Production Equipment Room &lt;gear.room@wildfernstudios.com&gt;
Subject: Friendly reminder on audio/camera kit return dates

Hi Anika,

Just sending a quick reminder from WildFern Studios about a couple of items still checked out under your name for the Media Production team.

Here’s what we have on file:
- 1 Shotgun Microphone, borrowed on 03.07.2026, due on 05.07.2026
- 1 Camera Battery Charger, borrowed on 01.07.2026, due on 16.07.2026

Please return them to the production equipment room once the shoot wrap is done, or hand them over at front desk if you’re passing by after hours. If you’re still actively using the charger ahead of 16 July, that’s totally fine—just keep us posted in case the booking needs to be noted for the next crew.

Thanks a lot,
Marta
Production Equipment Room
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
From: Lab Support &amp; Asset Control &lt;lab.support@purelatticechem.com&gt;
Subject: Return reminder for QC equipment on extension

Hello Kwame,

I’m following up from Lab Support at PureLattice Chem regarding two items still checked out for use by the Quality Control team.

Our records show:
- 1 Digital pH Meter, borrowed on 18.06.2026, originally due back on 23.06.2026
- 1 Sample Transport Case, borrowed on 19.06.2026, originally due back on 04.07.2026

Both items are currently outstanding, and we’ve updated the return deadline to 26.07.2026. Please bring them back to the lab equipment window by that date, or leave them with reception for internal transfer if that is easier.

There is also a pending late charge of EUR 58.25 associated with this loan, payable by 20.07.2026. Once the equipment is returned, we’ll close the file on our side. If either item has already been dropped off, please reply and let me know where it was left so I can confirm receipt.

Regards,
S. Iqbal
Lab Support &amp; Asset Control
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
From: Corporate Services Admin &lt;corpservices@cloudharborfinance.com&gt;
Subject: Boardroom speakerphone return on 13 July

Hi Elena,

A quick reminder from CloudHarbor Finance before the return date comes up for the Boardroom Speakerphone currently signed out through Corporate Services.

We have 1 Boardroom Speakerphone borrowed on 28.06.2026, with return due on 13.07.2026.

Please drop it back to the facilities/reception desk once your meetings are wrapped up. If you expect to need it beyond 13 July, send me a note ahead of time and we’ll check availability.

Many thanks,
Rachel Moore
Corporate Services Admin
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
Subject: Return reminder for network tools currently out with Support

Hello,

A quick note from the equipment desk at Tundra Signal Networks regarding a few items still checked out to the Support team.

Our records show:
- 1 Network Cable Tester, borrowed on 09.06.2026, originally due back on 22.06.2026
- 1 Portable Router, borrowed on 12.06.2026, originally due back on 25.06.2026
- 1 Fiber Cleaning Kit, borrowed on 21.06.2026, originally due back on 03.07.2026

These return dates have now passed. We’ve extended the return window and ask that everything be dropped at the equipment room no later than 13.07.2026.

No fee is being applied at this time; we’re just trying to close out the checkouts cleanly. If any of the items are still in active use, please reply with a quick update.

Thanks,
Asset &amp; Equipment Desk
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
From: Events Equipment Office &lt;equipment@everglenhospitality.com&gt;
Subject: Friendly reminder: AV gear return dates coming up

Hi Ravi,

Just a friendly reminder from the equipment side at EverGlen Hospitality for the Events team.

You currently have:
- 1 Portable PA Speaker, checked out on 02.07.2026, due on 08.07.2026
- 1 Wireless Presentation Clicker, checked out on 01.07.2026, due on 19.07.2026

Please return both items to the AV cabinet at reception on or before their listed dates. If the speaker is being used for a booking that runs close to 08.07, just let us know so we can note it correctly.

Appreciate it,
Events Equipment Office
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
From: Site Equipment Control &lt;assets@opalridgearchitects.com&gt;
Subject: Re: Laser measuring device return and admin fee

Dear Mariana,

I’m following up from Site Equipment Control at OpalRidge Architects regarding the Laser Measuring Device assigned through the Site Planning group.

The record shows 1 Laser Measuring Device borrowed on 17.06.2026, with an original return date of 29.06.2026. As of today it remains outstanding, so the revised return deadline on file is 10.07.2026.

Please return the device to the main facilities counter by that date, or reply if it has already been handed back and not yet logged.

A late administration charge of USD 133 is currently attached to this checkout. Payment is due by 22.07.2026. If you need the reference details for internal processing, I can send those over separately.

Thank you for taking care of this promptly.

Kind regards,
Asset Coordination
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
From: Field Tools &amp; Assets &lt;tools@sunvaultsolar.com&gt;
Subject: Upcoming return dates for shared Operations equipment

Hello,

Sending a quick reminder from Field Tools &amp; Assets at SunVault Solar for the Operations team.

The following items are still checked out:
- 1 Clamp Meter, borrowed on 25.06.2026, due on 09.07.2026
- 1 Panel Inspection Drone, borrowed on 26.06.2026, due on 24.07.2026

When each item is no longer needed in the field, please return it to the equipment room so we can prepare it for the next booking. The clamp meter is the earlier date to keep an eye on; the drone remains scheduled through 24.07.2026.

If there’s already a handoff planned within the team, no problem—just make sure the return is logged at drop-off.

Best,
Field Tools &amp; Assets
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
From: Warehouse Asset Desk &lt;assets@granitemaplogistics.com&gt;
Subject: Return follow-up for scanners/tablet and applicable fee

Hi Fatima,

I’m writing from the Warehouse Asset Desk at GraniteMap Logistics about a few items still assigned to you for Warehouse Systems.

At the moment we have the following open:
- 2 Barcode Scanners, borrowed on 20.06.2026, originally due 28.06.2026
- 1 Inventory Tablet, borrowed on 21.06.2026, originally due 04.07.2026

Because those return dates have passed, we’ve put an updated return deadline in place of 17.07.2026. Please bring the equipment back to the warehouse equipment window by then, or send me a quick note if one of the devices is still tied to an active count cycle.

There is also a late charge of $28 on this checkout, with payment due by 10.07.2026. This is just the standard admin charge for items kept beyond the original return window.

Once the equipment is returned, we’ll update the log accordingly.

Regards,
Warehouse Asset Desk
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

Just a quick note from the Equipment Desk at PolarStream Labs for the Prototype Testing team. We still have two items checked out under your name:

- 1 Environmental Data Logger, collected on 30.06.2026, due back on 15.07.2026
- 1 Precision Scale, collected on 01.07.2026, due back on 22.07.2026

Nothing urgent yet, this is simply a reminder ahead of the return dates. When you&#39;re finished with them, please drop both items at the lab equipment room on the ground floor, or reply if you need us to coordinate pickup.

If your testing window changed, let us know before the due dates so we can update the schedule.

Best regards,
Nina Petrov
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
From: Office Support &lt;officesupport@vertexlaneconsulting.com&gt;
Subject: Re: return of projector and webcam

Hello Lucía,

I’m following up on two items still out with the Training group at VertexLane Consulting.

Our records show:
- Training Room Projector — borrowed 18.06.2026, originally due 27.06.2026
- HD Webcam — borrowed 22.06.2026, originally due 01.07.2026

Both are now beyond the original return dates. As discussed, we’ve extended the return window and ask that the equipment be brought back by 08.07.2026. For now, no late charge is being added.

Please leave the projector and webcam with reception or send me a quick note if someone from your side needs a different handoff arrangement. If they’ve already been returned, feel free to ignore this and accept my thanks.

Kind regards,
Elena Ruiz
Office Support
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
From: Property Access Control &lt;accesscontrol@mistyharborhotels.com&gt;
Subject: Reminder: key programmer return on 06 July

Hello,

A quick reminder from Property Access Control at Misty Harbor Hotels: the Master Room Key Programmer checked out by the Facilities team on 24.06.2026 is scheduled for return on 06.07.2026.

Please send it back to the facilities office counter by the end of that day, or let us know if it is still needed for active room access work so we can plan around it. We just want to make sure the device is available for the next maintenance rotation.

Thanks,
Adrian Cole
Property Access Control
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
From: Tool Control Office &lt;toolcontrol@quantummillmanufacturing.com&gt;
Subject: Follow-up on outstanding metrology tools and admin charge

Dear Chen,

This is a follow-up from the Tool Control Office at QuantumMill Manufacturing regarding two metrology tools still assigned to you in Production Engineering.

Items on record:
- 1 Digital Caliper Set, signed out on 16.06.2026, originally due back 19.06.2026
- 1 Surface Roughness Tester, signed out on 18.06.2026, originally due back 02.07.2026

Both items are currently outstanding beyond their original return dates. The revised deadline on file is 12.07.2026, and we ask that both be returned to the tool crib by that date if this has not already been done.

Please also note that an administrative late fee of EUR 177.40 is now attached to this checkout. Payment is due by 18.07.2026. If the tools were handed back recently and the system has not caught up yet, send us a reply and we’ll verify before closing the matter.

Thank you for taking care of this promptly.

Sincerely,
Martin Hsu
Tool Control Office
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

Dear Isabella,

A friendly reminder from Biomedical Assets at HarborLine Medical regarding equipment currently signed out for the Biomedical Engineering team.

We have the following listed:
- ECG Monitor Cable Set, 1 unit, collected on 27.06.2026, due on 17.07.2026
- Infusion Pump Tester, 1 unit, collected on 29.06.2026, due on 20.07.2026

There’s no action needed today other than planning the return. Once your checks are complete, please bring both items back to the biomed equipment room, or message us if you need a courier run between departments.

If your bench schedule is likely to run close to either date, a quick heads-up would help us manage availability for the next request.

Best,
Sofia Rinaldi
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

I’m following up on a few company items still signed out to you in Press Maintenance.

Our log shows:
- 1 Color Densitometer, checked out on 12.06.2026, originally due back 26.06.2026
- 1 Plate Alignment Tool, checked out on 15.06.2026, originally due back 30.06.2026
- 1 Maintenance Access Key, checked out on 19.06.2026, originally due back 03.07.2026

These are now behind schedule. We’ve extended the return deadline to 22.07.2026, so please drop everything back to the maintenance tool room before end of day on that date. At this point, no charge is being added; we’re treating this as a courtesy extension.

If any of the items are still in active use, just reply and let us know.

Regards,
Marta Klein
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
Subject: Friendly reminder on two checked-out AV/IT items

Hello,

Just sending a quick reminder from Brookfield Learning before the return dates come up.

We still have these items signed out for the IT team:
- 1 Chromebook Charger Cart Key, taken on 01.07.2026, due on 10.07.2026
- 1 Classroom Projector Remote, taken on 03.07.2026, due on 18.07.2026

Please return them to the IT desk once they’re no longer needed, and in any case by the dates above. If one of these is being used for a room setup or device rollout, a short reply is helpful so we can keep the checkout list current.

Thanks,
Nina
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
From: Test Equipment Office &lt;testgear@skyquarrydrones.com&gt;
Subject: Re: outstanding return of flight test equipment

Hi Noah,

This is a reminder regarding equipment still checked out under your name for Flight Testing at SkyQuarry Drones.

According to our records, the following items have not yet been returned:
- 2 Drone Battery Pack units, borrowed on 11.06.2026, originally due 20.06.2026
- 1 Propeller Balancing Kit, borrowed on 14.06.2026, originally due 24.06.2026

These items are now outstanding past the original dates. The updated return deadline agreed on our side is 09.07.2026. Please bring them back to the test equipment room by then, or reply if there is an operational reason they still need to remain in circulation.

A late-use charge of USD 49.99 is currently pending and should be cleared by 11.07.2026. Admin can assist if you need the charge routed to the correct cost center.

Thank you,
Elena Ward
Test Equipment Office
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
From: Office Services &lt;office.services@amberroutelegal.com&gt;
Subject: Upcoming return dates for office equipment

Dear Leila,

A quick note from Office Services at AmberRoute Legal to remind you about two items currently checked out for use by Office Administration.

We have:
- 1 Document Scanner, collected on 28.06.2026, due on 05.07.2026
- 1 Portable Monitor, collected on 30.06.2026, due on 25.07.2026

Please return both items to reception or the office support cabinet by their respective due dates. If the scanner is likely to be needed beyond 05.07.2026, let us know before then and we can review availability.

Much appreciated,
Karen Doyle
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
From: Field Asset Coordinator &lt;assets@cedartrailgeoservices.com&gt;
Subject: Return request and fee notice for checked-out survey gear

Hello,

I’m writing from the equipment side at CedarTrail GeoServices regarding several items still out with the Field Operations group.

Current record:
- 1 Soil Sampling Auger, signed out on 08.06.2026, first due back 23.06.2026
- 1 Handheld GIS Receiver, signed out on 13.06.2026, first due back 02.07.2026
- 1 Survey Tripod, signed out on 14.06.2026, first due back 27.06.2026

As of today, these returns are still outstanding. We’ve updated the deadline to 16.07.2026, and we’d appreciate the gear being dropped at the field equipment room by that date, cleaned and checked in if possible.

Please also note that a late fee of $111 is now on the account, with payment due by 14.07.2026. This is just the standard administrative charge for extended checkout time. If you need the fee assigned internally or want us to confirm which site crew had the kit last, send me a note and I’ll help sort it.

Best,
R. Patel
Field Asset Coordinator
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
Subject: Reminder: equipment return dates coming up

Hi Mateo,

Just a quick note from the IT Asset Desk at ClearBrook RetailTech for the Store Systems team.

Our checkout log shows you currently have:
- 1 POS Terminal Tester, collected on 02.07.2026, due back on 07.07.2026
- 1 Barcode Printer, collected on 29.06.2026, due back on 13.07.2026

Please return both items to the IT desk before their due dates, or let us know if you still need them for active testing so we can review availability. If it helps, you can drop them off separately based on each due date rather than all at once.

Thanks for keeping the kit moving.

Best,
Nadia Price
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
From: Lab Equipment Control &lt;equipment.control@frostlinebiologics.com&gt;
Subject: Re: return of sample handling equipment

Hello Aiko,

I’m following up on two Frostline Biologics items still checked out under your name for the Sample Management group.

According to our records:
- 1 Cryogenic Sample Rack was taken on 10.06.2026 and was originally due back on 21.06.2026
- 1 Temperature Probe was taken on 12.06.2026 and was originally due back on 04.07.2026

Both items are now overdue. We’ve extended the return window and ask that they be brought back no later than 25.07.2026. At this point we are not applying any late charge; we’re treating this as a courtesy extension while we close out the current inventory cycle.

Please return them to the lab equipment room when practical, or reply if either item is still in active use and needs a short hold noted on the log.

Thank you,
Mira Collins
Lab Equipment Control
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
From: Ground Support Stores &lt;gse.stores@maplecrestaviation.com&gt;
Subject: Upcoming return reminder for checked-out ramp equipment

Hello,

Sending a quick reminder to the Operations team at MapleCrest Aviation about equipment currently signed out from Ground Support Stores.

The following items are still on loan:
- 1 Ramp Radio, signed out on 26.06.2026, due on 08.07.2026
- 1 Aircraft Towbar Pin Set, signed out on 27.06.2026, due on 19.07.2026

Please have these returned to the equipment room by the listed dates, or let us know who is holding them if they need to stay with the shift crew a bit longer so we can keep the register accurate. The radio and pin set can be returned together or separately, whichever fits your turnaround schedule.

Many thanks,
Leah Morgan
Ground Support Stores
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
From: Plant &amp; Tools Admin &lt;tools.admin@bricklanecivils.com&gt;
Subject: Follow-up: outstanding tool return and admin charge

Hi Zanele,

I’m writing from Plant &amp; Tools Admin at BrickLane Civils regarding two items still showing as checked out to you in Site Operations.

Current record:
- 1 Rebar Locator, issued on 09.06.2026, original return date 18.06.2026
- 1 Site Radio Charger, issued on 11.06.2026, original return date 01.07.2026

Both items remain outstanding, so the file has now moved into overdue status. We have updated the return deadline to 21.07.2026. Please make sure both pieces are dropped back to the site stores or main tool cage by that date.

An administrative late charge of USD 73.60 is also now attached to the checkout record. Please arrange payment by 23.07.2026. If the items were already handed back, send me a quick note and we’ll reconcile the log before finance closes it out.

Appreciate your help getting this cleared.

Regards,
Karen Doyle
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
Subject: AV gear return reminder for this week

Hi Jin,

Quick check-in from AV Inventory at TidalWave Events for the AV Services team.

You currently have the following gear out:
- 1 Wireless Receiver Rack, checked out on 03.07.2026, due on 06.07.2026
- 2 Stage Intercom Beltpacks, checked out on 02.07.2026, due on 15.07.2026

When you’re done with the pack, please send everything back to the equipment room with the next warehouse run, or drop it at reception if you’re returning from site after hours. If the receiver rack is finishing first, that one can come back ahead of the beltpacks.

Thanks a lot.

Best,
Corey Miles
AV Inventory Coordinator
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

I’m following up from the tool crib regarding a few StoneBranch Foundry items still checked out by the Maintenance team. Our log shows the following:

- 1 Infrared Thermometer, borrowed on 07.06.2026, originally due back on 19.06.2026
- 1 Bearing Puller Set, borrowed on 13.06.2026, originally due back on 28.06.2026
- 1 Lockout Tagout Kit, borrowed on 16.06.2026, originally due back on 04.07.2026

These are now overdue. We’ve updated the return deadline to 11.07.2026. Please send them back to the maintenance equipment room by that date, or let us know if anything is still actively in use so we can note it properly.

There is also a late charge of USD 144 due, with payment requested by 13.07.2026. If the equipment has already been dropped off, just reply and we’ll reconcile the record.

Thanks,
Tool Crib Coordinator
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
Subject: Quick reminder: projector return on 07.07.2026

Hi Camila,

Just a quick note from office admin at IvoryPeak Consulting. The Portable Projector signed out for the Client Services team on 04.07.2026 is due on 07.07.2026.

When you’re finished with it, please drop it back at reception before end of day on the 7th so we can make it available for the next booking. If you’ve already arranged handoff with someone on our side, no action needed beyond a quick reply.

Thank you,
Office Administration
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
From: assets@nebulacargotech.com
Subject: Re: extension for terminal equipment return

Hello Omar,

I’m writing from the asset desk at Nebula CargoTech about two items still out with the Terminal Systems group:

- 1 Container Seal Reader, borrowed on 17.06.2026, with the original return date of 22.06.2026
- 1 Yard Access Transponder, borrowed on 20.06.2026, with the original return date of 03.07.2026

Both items are currently outstanding, so I’ve noted an extension on the file. Please return them by 24.07.2026 to the equipment counter near operations reception.

At this point we are not adding any charge; this is just a courtesy extension so we can close the checkout cleanly. If either item is still needed for active work, send me a quick reply and I’ll update the record.

Best,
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

A quick reminder from lab assets at EmeraldShore Pharma for the Lab team on two shared instruments currently signed out.

We have:
- 1 Tablet Hardness Tester, borrowed on 01.07.2026, due on 09.07.2026
- 1 Analytical Balance Weight Set, borrowed on 30.06.2026, due on 23.07.2026

Please return each item to the equipment cabinet once work is complete and no later than its listed date. If the Hardness Tester is finished earlier, that would help since there’s another request pending for it.

If anything needs to stay out a bit longer, just let us know before the due date and we can check availability.

Regards,
Lab Asset Coordinator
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
Subject: Follow-up on inspection equipment return

Dear Petra,

This is a follow-up from field assets at Horizon Rail Systems regarding equipment currently assigned to the Track Inspection team.

Our records show:
- 1 Ultrasonic Rail Flaw Detector, borrowed on 06.06.2026, originally due back on 20.06.2026
- 1 Track Gauge, borrowed on 15.06.2026, originally due back on 01.07.2026

Both items remain out beyond the original return dates. We have recorded an updated deadline of 14.07.2026 for the return. Please arrange drop-off at the field equipment room by that date, or reply if there is a handover issue we should note.

A late charge of EUR 190 applies on this file, with payment due by 20.07.2026. We’re keeping this administrative only and can review it promptly if the return has already been completed but not yet logged.

Kind regards,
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
