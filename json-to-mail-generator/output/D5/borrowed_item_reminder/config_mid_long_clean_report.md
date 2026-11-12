# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_long_clean` |
| **tier_name** | |
| `tier_name` | `Mid Long Clean Configuration` |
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
| `e_length` | `4` |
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
Subject: Return reminder for Field Engineering equipment

Hi Amina,

I’m following up from the equipment desk at LumenForge Robotics regarding a couple of items still checked out to you for the Field Engineering team.

Our log shows:
- Thermal Imaging Camera, qty 1 — checked out on 18.06.2026, originally due back on 03.07.2026
- Calibration Toolkit, qty 1 — checked out on 20.06.2026, originally due back on 01.07.2026

Both items are now outstanding past the original return dates. Per the extension already noted on the request, please return them no later than 14.07.2026.

There is also a late charge currently pending in the amount of $86, with payment due by 17.07.2026. If the equipment has already been dropped off, reply with the handoff details and we’ll reconcile the record on our side.

Please return the kit to the equipment room on Level 1, or let us know if pickup from the workshop is needed.

Best regards,
Marta Klein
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
Subject: Quick reminder: items due back this month

Hello Hiro,

Just a friendly reminder from the IT Asset Desk at NorthQuarry Systems for the IT Operations team.

You currently have these company items checked out:
- Laptop Docking Station, 1 unit — borrowed on 29.06.2026, due on 05.07.2026
- Spare Access Badge, 1 unit — borrowed on 27.06.2026, due on 12.07.2026

If you’re finished with either item before those dates, please drop them at the IT desk on the 2nd floor reception counter. If you still need them through the listed dates, no action is needed right away.

Once returned, we’ll close the record from our side. If there’s been a swap or handoff to another teammate, please send us a quick note so we can update the asset log correctly.

Thanks for helping us keep shared equipment moving.

Kind regards,
Elena Morris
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
From: Lab Asset Coordinator &lt;assets@verdantaxislabs.com&gt;
Subject: Follow-up on outstanding test equipment return

Hello,

I’m writing on behalf of the asset desk at Verdant Axis Labs regarding equipment still out with the Logistics group.

The following items remain on our checkout list:
- Portable Spectrum Analyzer, qty 1 — borrowed on 06.06.2026, original return date 18.06.2026
- RF Test Antenna, qty 2 — borrowed on 09.06.2026, original return date 29.06.2026

These return dates have now passed, but we’ve placed an extension on the file and are not applying any charge at this time. Please make sure the items are returned by 11.07.2026.

You can send them back to the lab equipment room, Building B receiving window, or reply here if your team needs a coordinated pickup. If part of the set has already come back and only some pieces are still in use, just let us know what was returned so we can straighten out the inventory.

Appreciate the help getting this cleared up.

Regards,
Nadia Reeve
Lab Asset Coordinator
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
Subject: Reminder before your gear return dates

Hi Sofía,

A quick note from the Production Equipment Desk at Cobalt Reef Media for the Production team.

You still have the following items signed out:
- Wireless Microphone Kit, 2 units — borrowed 01.07.2026, due on 06.07.2026
- Portable LED Light Panel, 1 unit — borrowed 30.06.2026, due on 09.07.2026

This is just a pre-return reminder so the handoff doesn’t get missed in the middle of shoot schedules. When you’re done with the gear, please bring it back to the equipment cage downstairs, ideally with batteries, cables, and cases together.

If the mics or light panel are being used on an active production right up to the listed dates, that’s fine—just return them on or before those dates. If anything has already been passed back to another coordinator, send me a quick reply and I’ll update the checkout sheet.

Thanks a lot,
Rafael Mendez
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
From: Safety Stores &lt;safetystores@auroragridenergy.com&gt;
Subject: Re: return of checked-out maintenance safety equipment

Dear Luca,

This is a follow-up from Safety Stores at AuroraGrid Energy regarding equipment still issued to you for Grid Maintenance.

Our records currently show the following items as not yet returned:
- Voltage Tester, qty 1 — borrowed on 14.06.2026, original due date 28.06.2026
- Arc Flash Face Shield, qty 1 — borrowed on 16.06.2026, original due date 04.07.2026
- Insulated Tool Set, qty 1 — borrowed on 15.06.2026, original due date 22.06.2026

As of today, all three items remain outstanding beyond their original return dates. We have updated the return window and ask that everything be brought back by 23.07.2026.

Please also note that an administrative late charge of EUR 41.50 is currently open on this checkout and is payable by 19.07.2026. If any of the equipment has already been returned in part, or if one item was transferred under another work order, let us know and we will review the charge accordingly.

Return can be made directly to Safety Stores at the east yard counter between 07:00 and 16:30. If the gear is still at a live maintenance site, reply with the site name and expected handoff date so we can note it.

Thank you for your prompt attention.

Sincerely,
Carla Neri
Safety Stores Coordinator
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

Just a quick note from the equipment desk at Lakeside Print Media regarding two items currently checked out for the Studio Operations team.

Our log shows:
- 1 Photo Light Meter, checked out on 27.06.2026, due back on 10.07.2026
- 1 Large Format Printer Key, checked out on 29.06.2026, due back on 16.07.2026

When you have a moment, please make sure both are returned by their listed dates. You can drop them off at the studio equipment room, or if you need someone to note a handoff from your area, just reply here and we can coordinate it.

Mainly sending this ahead of time so nothing gets missed during the week.

Best,
Mara Ellis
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
From: assetcontrol@copperleafresidences.com
Subject: Follow-up on overdue facilities items and updated return date

Hello,

I’m following up from asset control at CopperLeaf Residences about two Facilities items that are still showing as checked out beyond their original return dates.

The records we have are:
- 1 Boiler Room Access Key, taken on 18.06.2026, originally due back 26.06.2026
- 1 Thermostat Programmer, taken on 21.06.2026, originally due back 04.07.2026

We’ve updated the return deadline to 20.07.2026. Please have both items brought back to the facilities office by that date, or let us know beforehand if there is an active maintenance reason they still need to remain in use.

There is also a late charge currently pending in the amount of USD 35, with payment due by 08.07.2026. This is just the standard administrative charge for items kept out beyond the initial dates. If there has been a return or internal transfer not yet logged, send over the details and we’ll review before closing anything out.

Please drop the key and programmer at the main facilities counter when available.

Regards,
N. Porter
Asset Control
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
From: tools@silversprucetelecom.com
Subject: Re: return dates for deployment tools

Hi Arjun,

Sending a reminder from the tools desk at SilverSpruce Telecom about the equipment currently signed out under the Network Deployment group.

Here’s what we have on file:
- 1 Splicing Tool Kit, checked out 03.07.2026, return due 14.07.2026
- 1 Optical Power Meter, checked out 01.07.2026, return due 26.07.2026

No action needed right this second, but please plan to return each item by its listed date. If you’re coming back from a field job and it’s easier, you can leave them with the ground-floor equipment room and we’ll book them back in from there.

If either tool is being shared across crews, a quick reply helps us keep the log accurate.

Thanks,
Evan Cho
Field Tools Desk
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
From: opssupport@crystalforgeglass.com
Subject: Updated return deadline for kiln safety equipment

Hi Noura,

I’m reaching out from operations support at CrystalForge Glass regarding two items still checked out for use in Kiln Operations.

According to our log:
- 1 Heat-Resistant Face Shield, collected on 14.06.2026, originally due back on 24.06.2026
- 1 Annealing Temperature Logger, collected on 16.06.2026, originally due back on 02.07.2026

Both items are now beyond the original return dates. We’ve noted an extension and set a revised deadline of 19.07.2026 for the return.

Please bring them back to the kiln equipment room by then, or send me a quick note if the logger is still needed for an active cycle and we should hold the file open a little longer. At the moment we are not applying any charge for the extension; we just need the tracking updated and the equipment returned within the revised window.

Thanks for taking care of this.

Kind regards,
Leah Morton
Operations Support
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
From: campusadmin@harborvieweducation.org
Subject: AV and key return reminder

Hello,

A quick reminder from campus admin at HarborView Education for the Administration office.

We currently show the following items on loan:
- 1 Lecture Hall Microphone, picked up on 04.07.2026, due on 06.07.2026
- 1 Tablet Charging Cabinet Key, picked up on 02.07.2026, due on 12.07.2026

Please return both to reception or the front admin desk by their listed dates so they can be logged back in and made available for the next booking. If the microphone has already been handed off after an event, just let us know who received it and we’ll update the record.

Thanks,
Office Administration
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

I’m following up on two company items still checked out under your name for the Cross-Dock Operations team at Obsidian Freight.

Our log shows:
- 1 Forklift Battery Tester, checked out on 12.06.2026, originally due back on 18.06.2026
- 1 Dock Door Remote, checked out on 22.06.2026, originally due back on 30.06.2026

Both items are now outstanding beyond their original return dates. Per the extension already noted on our side, please have them returned by 18.07.2026.

You can drop both items at the equipment cage beside the dock supervisor office, or let us know if pickup needs to be arranged.

There is also a late charge pending for this checkout: USD 64.50, payable by 24.07.2026. If the items have already been returned and this crossed in transit, please send a quick note so we can reconcile the record.

Thanks for taking care of this.

Best,
Marissa Cole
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
From: Field Equipment Desk &lt;equipmentdesk@greenhollowagri.com&gt;
Subject: Upcoming return dates for field gear

Hello Mila,

Just a friendly reminder from the Field Equipment Desk at GreenHollow Agri regarding the items currently signed out for the Field Research team.

According to our checkout sheet, you picked up 2 Soil Moisture Sensors on 28.06.2026, and those are due back on 07.07.2026. You also collected 1 Handheld Weather Station on 29.06.2026, with a return date of 20.07.2026.

When you’re finished with them, please bring everything back to the field equipment room in the main operations building. If one of the research trips is still ongoing and you need us to note that internally, that’s fine—just send over a quick reply so we know the gear is still in active use.

No action needed today beyond keeping those dates in view, but I wanted to send a reminder before the first one comes up.

Kind regards,
Nina Varga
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
From: Collections Support &lt;collections.support@whitelanternmuseums.org&gt;
Subject: Follow-up on outstanding museum access items

Hello,

I’m writing to the Operations group at White Lantern Museums regarding two items still showing as out from our shared facilities log.

The record currently lists:
- 1 Exhibit Case Key, signed out on 19.06.2026, with an original return date of 27.06.2026
- 1 Portable Humidity Meter, signed out on 20.06.2026, with an original return date of 01.07.2026

As of today, both are still marked outstanding. We’ve extended the return window and ask that they be brought back no later than 10.07.2026.

Please return them to the collections office front desk, ideally in a labeled envelope or handoff pouch so we can close the loop quickly. For now, no charge is being applied; we’re treating this as a courtesy extension while the Operations team wraps up any open gallery work.

If the key and meter were already dropped off, just reply with the date and approximate handoff point and we’ll check again on our side.

Thank you,
Elena Marsh
Collections Support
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
From: Office Asset Coordinator &lt;facilities@sterlingwavecapital.com&gt;
Subject: Quick reminder: meeting room tablet due on 11 July

Hi Ren,

A quick note from Facilities at SterlingWave Capital about the device currently signed out for Workplace Services.

We have 1 Meeting Room Tablet checked out on 01.07.2026, with its return due on 11.07.2026. Please bring it back to the reception-side AV cabinet by that date so we can return it to the room pool and prep it for the next booking cycle.

If the tablet is still needed for room testing or setup work, just let me know before 11 July and I’ll note it on our side. Otherwise, a simple drop-off with reception is perfect.

Thanks,
Hannah Price
Office Asset Coordinator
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
Subject: Immediate return needed for outstanding safety gear

Dear Gabriela,

I’m reaching out from the Safety Equipment Office at IronRoot Mining regarding several items still checked out for the Safety team.

Our records show the following:
- 1 Gas Detector, collected on 10.06.2026, originally due back on 16.06.2026
- 1 Cap Lamp Charger, collected on 18.06.2026, originally due back on 29.06.2026
- 1 Blast Area Radio, collected on 20.06.2026, originally due back on 04.07.2026

These items are now beyond the original return dates. The updated final return deadline currently on file is 15.07.2026. Please return all three items to the safety gear window at the central stores counter by that date, or contact us right away if any of the equipment is still deployed in the field.

Please also note that an administrative late charge is outstanding in the amount of EUR 88.80. Payment is due by 09.07.2026. This fee relates to the extended retention period and will be cleared or adjusted if there is a discrepancy in the checkout log that we can verify.

If you’ve already sent any of the items back, a brief reply with the handoff date will help us trace them faster.

Regards,
Owen Mercer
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
Subject: Reminder: upcoming returns for Engineering equipment

Hello,

Just a quick reminder for the Engineering team at VioletPeak Software about a couple of items still checked out.

Our log shows 1 Test Device Kit borrowed on 30.06.2026, with return due on 06.07.2026.
We also have 2 Portable SSDs borrowed on 01.07.2026, with return due on 17.07.2026.

Nothing urgent beyond the listed dates, but please make sure both the device kit and the SSDs are brought back to the IT desk before their respective due dates so we can keep the checkout calendar accurate.

If someone on the team is still actively using them and needs a little more time, please send us a note before the return date and we can check availability.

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
Subject: Re: overdue return follow-up for Field Lab gear

Hi Hana,

I’m following up on two RedMesa Archaeology items that are still showing as checked out to you from the Field Lab.

The first is 1 Artifact Photography Light, borrowed on 13.06.2026 and originally due back on 21.06.2026.
The second is 1 Portable Microscope, borrowed on 17.06.2026 and originally due back on 03.07.2026.

Both are now overdue in the equipment register. Per our last update, the revised return date is 12.07.2026. Please return both items to the lab equipment room by that date, or let me know as soon as possible if there’s an issue with drop-off timing.

There is also a late charge currently pending in the amount of USD 142.20. Please arrange payment by 19.07.2026. If the fee needs to be routed through a project code or internal admin process, that’s fine—just reply and we’ll note it.

Thanks for taking care of this.

Best,
Mara Singh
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
From: Marine Equipment Control &lt;gear.control@seabrightfisheries.com&gt;
Subject: Upcoming return dates for borrowed vessel equipment

Hello Amir,

Sending a quick reminder regarding the equipment currently assigned to you in Vessel Support at SeaBright Fisheries.

We have 1 Sonar Display Unit on record as borrowed on 29.06.2026, with a scheduled return date of 18.07.2026.
We also show 1 Deck Radio borrowed on 01.07.2026, with return scheduled for 23.07.2026.

Please return both items to the marine equipment room before those dates, or hand them in through dock reception if you’re coming off shift outside normal desk hours. If either piece is still needed for an active vessel job, let us know ahead of time so we can update the booking and avoid conflicts with the next checkout.

Appreciate it.

Regards,
Lewis Hart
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
From: Facilities Administration &lt;facilities@bronzebridgehotels.com&gt;
Subject: Return extension for outstanding maintenance equipment

Hello,

This is a follow-up from Facilities regarding two BronzeBridge Hotels items still out with the Maintenance team.

We have 1 Plumbing Inspection Camera borrowed on 11.06.2026, originally due back on 22.06.2026.
We also have 1 Master Utility Key borrowed on 14.06.2026, originally due on 28.06.2026.

Both items are currently outstanding past the original return dates. We’ve extended the return deadline to 17.07.2026 so your team has a little more time to bring them back. Please return the camera and the key to Facilities reception by that updated date.

At this point, no late charge is being applied. We’re treating this as a courtesy extension, but we do need the key and inspection equipment back in circulation as soon as possible because they are shared across multiple properties.

If the items have already been handed over, just reply and let us know who received them so we can correct the record.

Kind regards,
Facilities Administration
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

Just reaching out with a quick reminder from the Operations Equipment Desk at Pioneer Atlas Research.

You currently have 1 Digital Voice Recorder borrowed on 04.07.2026, with return due on 07.07.2026, and 1 Portable Scanner borrowed on 02.07.2026, with return due on 15.07.2026.

Since these are shared across Research Operations, please drop them back to the equipment cabinet or front reception by their listed dates. If the recorder or scanner is still needed for active field notes or document capture, please let us know before the due date so we can see whether an extension is possible.

No action needed today beyond planning the return—just wanted to get the dates in front of you before they come up.

Best,
Nadia Cole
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
Subject: Reminder: return of QA instruments and updated deadline

Hi Kofi,

I’m following up on two Quality Assurance instruments that are still checked out under your name.

Our log shows:
- 1 CO2 Pressure Gauge, collected on 09.06.2026, originally due back on 17.06.2026
- 1 Brix Refractometer, collected on 16.06.2026, originally due back on 04.07.2026

Both items are now behind schedule. As discussed, we’ve extended the return window to 08.07.2026 so your team has a little more time to send them back.

Please return the gauge and refractometer to the QA equipment room at Monarch BeverageWorks by that date. If someone else in Quality Assurance is holding them at the moment, just let us know so we can update the log.

There is also a late-use charge currently pending in the amount of $52, with payment requested by 22.07.2026. If the items are returned before then and there’s any discrepancy in the record, we can review it on our side.

Thanks for taking care of this.

Best,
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
From: Central Asset Control &lt;assets@northstarresorts.com&gt;
Subject: Upcoming return dates for shared Facilities gear

Hello,

Just a quick reminder for the Facilities team at NorthStar Resorts about two shared items currently signed out.

According to our checkout record:
- 1 Snowcat Radio, borrowed on 03.07.2026, due on 09.07.2026
- 1 Lift Maintenance Key, borrowed on 01.07.2026, due on 27.07.2026

Nothing urgent beyond keeping these dates in view, but we wanted to send a note before the return windows come up. Please drop both items back to the Facilities stores counter once they’re no longer needed, or send us a quick reply if the radio or key needs to stay with the team a bit longer so we can plan around it.

If the Snowcat Radio is being handed between shifts, a short confirmation helps us avoid chasing the wrong person later.

Many thanks,
Jordan Pike
Central Asset Control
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
From: Studio Asset Coordinator &lt;equipment@echobridgeaudio.com&gt;
Subject: Re: return of borrowed studio equipment

Hi Salma,

I’m checking in regarding a few Audio Engineering items still out from the equipment room at EchoBridge Audio.

Here’s what we have on file:
- 1 Reference Microphone, taken on 08.06.2026, originally due back 19.06.2026
- 1 Audio Interface, taken on 15.06.2026, originally due back 01.07.2026
- 1 Studio Headphone Amp, taken on 17.06.2026, originally due back 03.07.2026

These return dates have now passed, so I wanted to send a proper reminder. We’ve extended the deadline to 09.07.2026 and, for now, we are not adding any late charge while that extension is in place.

Please return everything to the studio equipment room by the updated date, ideally with cables/accessories included if they went out as part of the kit. If one of the devices is still in active use for a session, just reply with a quick note and we’ll mark it accordingly.

Appreciate your help getting the inventory back in line.

Regards,
Mira Chen
Studio Asset Coordinator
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
Subject: Reminder before headset return date

Dear Tomáš,

This is a friendly reminder from ElmStone Civics regarding the Portable Translation Headset Set currently signed out for the Community Programs group.

Our record shows 1 set collected on 30.06.2026, with a scheduled return date of 12.07.2026.

When the session or event work is finished, please bring the set back to the reception equipment cabinet before or on 12.07.2026. If possible, return it with all charging parts and case contents together, since that helps us prep it for the next booking.

If your team expects to need it beyond that date, just send us a note before the 12th and we’ll check availability.

Thank you,
Hana Králová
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
From: Field Equipment Office &lt;gear@highridgeecology.com&gt;
Subject: Return reminder for field gear and outstanding charge

Hello,

I’m writing from the Field Equipment Office at HighRidge Ecology about gear that is still out with the Field Team.

The current record shows:
- 2 Trail Cameras, checked out on 07.06.2026, originally due back on 20.06.2026
- 1 GPS Beacon, checked out on 12.06.2026, originally due back on 02.07.2026

These items have not yet been returned, so they are now beyond the original dates listed above. We’ve updated the return deadline to 13.07.2026. Please bring all units back to the equipment cage by that date, or let us know right away if the gear is still deployed in the field and a pickup needs to be arranged.

There is also an outstanding late-use charge of USD 126.30 attached to this checkout record. Payment is due by 16.07.2026. This is just the standard administrative fee applied to extended holds; if there’s any issue with the inventory count or one of the cameras was returned separately, reply and we’ll review the entry.

Please make sure memory cards, mounts, and beacon accessories come back with the equipment if they were issued together.

Thanks,
Leah Morgan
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
From: tools.coordination@auroravaleinteriors.com
Subject: Reminder: upcoming return dates for borrowed installation tools

Hi Aya,

Just a quick note from the tools desk at AuroraVale Interiors regarding two items currently signed out for the Installation team.

Our log shows:
- 1 Laser Level, checked out on 29.06.2026, due back on 08.07.2026
- 1 Stud Finder, checked out on 01.07.2026, due back on 18.07.2026

Nothing urgent yet, this is simply a return reminder ahead of the due dates so we can keep equipment moving between jobs. When you’re finished with them, please drop both items back to the equipment room at the main workshop, or let us know if one of the site leads will return them on your behalf.

If your schedule has shifted and you expect to need either tool beyond the listed dates, send us a note before the return day and we can check availability.

Thanks for helping us keep the tool pool in order.

Best,
Mira Collins
Equipment Coordination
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
From: assetdesk@cinderpathbrewery.com
Subject: Re: return of checked-out cellar equipment

Hello Rosa,

I’m following up from the asset desk at CinderPath Brewery about two pieces of company equipment still assigned to you in Cellar Operations.

The items are:
- 1 Temperature Data Logger, checked out on 10.06.2026, originally due back 25.06.2026
- 1 Keg Tracking Scanner, checked out on 18.06.2026, originally due back 04.07.2026

Both items are now outstanding past their original return dates. Per the extension already noted on our side, please make sure they are returned no later than 22.07.2026. You can leave them with the receiving counter beside the cellar admin office, and the team there will book them back in.

There is also a late charge of EUR 31.20 currently pending on this checkout record. Please arrange payment or internal cost allocation by 18.07.2026 so finance can clear it in time.

If either item has already been handed back, just reply with the drop-off date and we’ll correct the record.

Regards,
Nadia Kerr
Asset &amp; Facilities Support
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
Subject: Upcoming return reminder for shared front-desk equipment

Hello,

This is a friendly reminder from Facilities at OpalHaven Bank for the Services team regarding two shared items currently checked out.

According to our register:
- 1 Visitor Badge Printer, collected on 02.07.2026, due on 10.07.2026
- 1 Portable Document Camera, collected on 01.07.2026, due on 14.07.2026

Please return them to the ground-floor facilities counter once they are no longer needed, ideally by the dates above so they remain available for other branches and internal bookings. If someone else on the team is handling the drop-off, that’s absolutely fine.

If plans change and you still need either item close to the return date, send us a quick reply and we’ll confirm whether we can keep the booking open a little longer.

Many thanks,
Liam Hart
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
Subject: Follow-up on outstanding maintenance equipment return

Dear Tendai,

I’m writing from the maintenance asset room at VerdantForge Energy with a follow-up on several items still checked out under your name for Plant Maintenance.

We currently show the following:
- 1 Vibration Analyzer, borrowed on 15.06.2026, original return date 23.06.2026
- 1 Infrared Inspection Camera, borrowed on 17.06.2026, original return date 30.06.2026
- 1 Control Room Access Card, borrowed on 19.06.2026, original return date 02.07.2026

As of today these items have not yet been booked back in, so they remain outstanding. We’ve extended the return window and updated the deadline to 26.07.2026. Please return all three to the maintenance stores window by that date, or have a supervisor drop them off if you’re still working shifts around the plant.

At this stage no late charge is being applied; we’re treating the revised date as a courtesy extension so the record can be closed cleanly.

If any of the above has already been returned, just send over the hand-back date and location and I’ll check it against the log.

Thank you,
Elena Price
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
Subject: Quick reminder on tool return dates

Hi Sven,

Sending a quick reminder from install support at MeadowCircuit Homes for the Smart Home Installations team.

You currently have:
- 1 Network Crimping Tool, checked out on 03.07.2026, due on 06.07.2026
- 1 Signal Strength Meter, checked out on 30.06.2026, due on 21.07.2026

Please return them to the equipment cabinet by reception once the job is wrapped up, or by the listed dates if you finish earlier. The crimping tool has the sooner return date, so if the meter is still needed after that, you can bring them back separately.

If site work is running longer than planned, let me know before the due date and I’ll see whether the booking can be adjusted.

Thanks,
Holly Dean
Installation Support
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
Subject: Return reminder - warehouse equipment still checked out

Hello,

I’m following up from Equipment Control at BlueStone Lab Supply regarding two warehouse items that are still checked out and now past their original return dates.

Our log shows:
- 1 Forklift Key, borrowed on 21.06.2026, originally due back on 29.06.2026
- 1 Pallet Scanner, borrowed on 22.06.2026, originally due back on 03.07.2026

We’ve updated the return deadline to 12.07.2026. Please have both items dropped back to the warehouse equipment window by that date, or let us know today if they are still needed for active work in the Warehouse team.

There is also an open late charge of $18 connected to this checkout. Please arrange payment by 07.07.2026.

If the scanner or key has already been handed in, just reply and we’ll correct the record.

Regards,
Marta Singh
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
Subject: Quick reminder on calibration kit and charger return dates

Hi Inês,

Just sending a friendly reminder from GoldenReef Biotech about the equipment currently signed out to you for the Lab Automation group.

We have the following on file:
- 1 Plate Reader Calibration Kit, borrowed on 01.07.2026, due on 08.07.2026
- 1 Electronic Pipette Charger, borrowed on 02.07.2026, due on 19.07.2026

No action needed today if you’re still within schedule, but please return each item to the lab asset cabinet before its listed date. If the calibration kit is finished earlier, feel free to drop it off sooner so it can be reissued.

If any of this timing needs to shift, just send me a note and we can update the checkout record before the due date.

Best,
Nadia Pereira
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
From: Operations Asset Desk &lt;assets@pineharborlogistics.com&gt;
Subject: Re: outstanding route equipment return

Dear Farid,

This is a follow-up from the Operations Asset Desk at PineHarbor Logistics concerning two items still assigned to you in Route Control.

According to our checkout record:
- 1 Dispatch Tablet was borrowed on 16.06.2026 and was originally due on 24.06.2026
- 1 Trailer Seal Cutter was borrowed on 18.06.2026 and was originally due on 01.07.2026

Both items are now outstanding past the initial return dates. We have entered an updated return deadline of 16.07.2026. Please return them to the operations equipment counter no later than that date.

There is also a late charge of USD 79 associated with this extended checkout. Please make sure that is cleared by 17.07.2026 through the normal internal admin process.

If either item has already been handed back, reply with the drop-off time and location and we’ll reconcile the log on our side.

Thank you,
Evan Cole
Operations Asset Desk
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
From: Studio Resource Office &lt;resources@starfieldanimation.com&gt;
Subject: Upcoming return dates for shared production equipment

Hello,

A quick reminder from the Studio Resource Office at Starfield Animation about two shared items currently checked out for the Production team.

Here’s what we have listed:
- 1 Motion Capture Sensor Kit, borrowed on 29.06.2026, due on 11.07.2026
- 1 Render Node Access Key, borrowed on 01.07.2026, due on 24.07.2026

Please return each item to the equipment room by its listed date. The motion capture kit comes up first, so if that session wraps before 11.07.2026, we’d appreciate getting it back promptly for the next booking. The access key can be returned separately closer to 24.07.2026.

If the booking has shifted or another producer is now holding either item, send over the updated details and we’ll amend the checkout record.

Thanks very much,
Rina Holt
Studio Resource Office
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
From: Tool Crib Admin &lt;toolcrib@coppertrailmotors.com&gt;
Subject: Service equipment return extension confirmation

Dear Lindiwe,

I’m writing from Tool Crib Admin at CopperTrail Motors regarding the diagnostic equipment still checked out under your name for the Service Diagnostics team.

Our records show:
- 1 OBD-II Scanner, borrowed on 11.06.2026, originally due back on 22.06.2026
- 1 Battery Load Tester, borrowed on 18.06.2026, originally due back on 04.07.2026

Both items are outstanding beyond the initial dates above. We have approved an extension and updated the return deadline to 23.07.2026. Please return both tools to the service tool room by then.

At this stage, no extra charge is being added. We’re treating this as a courtesy extension, so nothing further is needed except the return itself by 23.07.2026.

If one of the tools has already been passed back across the counter, just reply and let me know which one so I can clean up the record.

Kind regards,
Jonas Meyer
Tool Crib Admin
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
Subject: Reminder: upcoming return dates for loaned broadcast gear

Hi Kenji,

Just a quick note from the equipment desk at RiverGlass Media regarding two items still signed out for the Broadcast Operations team.

Our log shows:
- 1 Field Mixer, checked out on 03.07.2026, scheduled back on 07.07.2026
- 1 Camera Lens Case, checked out on 02.07.2026, scheduled back on 18.07.2026

Could you please return each item by its listed date, or let us know if the booking needs to be adjusted? The easiest drop-off point is the equipment room on the studio support floor.

If the mixer is still needed for an active shoot, that is fine, just send us a quick reply before 07.07 so we can update the calendar properly.

Thanks for keeping the gear rotation moving.

Best,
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
From: Asset Control &lt;asset.control@northfieldautomation.com&gt;
Subject: Follow-up on overdue equipment return and admin charge

Hello,

I’m writing from Asset Control at NorthField Automation with a follow-up for the Engineering group regarding several items that are still out beyond their original return dates.

The items on record are:
- 1 PLC Programming Cable, taken on 08.06.2026, originally due back 16.06.2026
- 1 HMI Test Panel, taken on 14.06.2026, originally due back 26.06.2026
- 1 Lockout Key Set, taken on 17.06.2026, originally due back 02.07.2026

We have updated the return deadline to 11.07.2026. Please have all three items brought back to the tool crib or front reception by that date.

Because the original dates have now been missed, an administrative late charge of USD 163.90 is currently pending. Please arrange payment by 21.07.2026. If the equipment has already been dropped off, reply with the handoff details and we’ll review the charge status accordingly.

Thank you for taking care of this promptly.

Regards,
Lena Morris
Asset Control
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
From: Inspection Equipment Office &lt;equipment.office@seacliffrenewables.com&gt;
Subject: Re: return schedule for inspection kit

Hi Alina,

A friendly reminder from the Inspection Equipment Office at SeaCliff Renewables about the gear currently assigned to you for the Turbine Inspection team.

According to our checkout sheet, you have:
- 1 Blade Inspection Camera, collected on 30.06.2026, due on 09.07.2026
- 1 Harness Inspection Tagger, collected on 01.07.2026, due on 20.07.2026

No action needed today other than planning the return around those dates. When you’re finished, please leave both items with the service counter in the maintenance bay, or message us if you need someone to receive them directly.

If site work shifts around, just let us know before the listed dates and we’ll check availability.

Thanks,
Jon Iversen
Inspection Equipment Office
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
From: Lab Assets Office &lt;labassets@terracoregeology.com&gt;
Subject: Overdue return notice for analysis equipment

Dear Mohamed,

I’m reaching out from the Lab Assets Office at TerraCore Geology regarding equipment still checked out under your name for work in Core Analysis.

Our records currently show the following:
- 1 Core Sample Scanner, signed out on 09.06.2026, with an original return date of 18.06.2026
- 1 Rock Hardness Tester, signed out on 15.06.2026, with an original return date of 28.06.2026
- 1 Field GPS Tablet, signed out on 20.06.2026, with an original return date of 03.07.2026

These items are now outstanding beyond the initial schedule. We have extended the return deadline to 24.07.2026, so please arrange to bring everything back to the lab intake desk by then.

There is also a pending late fee of EUR 97.25 associated with the delayed return. Please make sure that amount is settled by 15.07.2026. If you believe any of the equipment has already been handed back, send over the return details and we’ll verify before closing the file.

Appreciate your help getting this wrapped up.

Kind regards,
Sara Elwood
Lab Assets Office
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
From: Campus Tech Checkout &lt;techcheckout@springvalecharter.org&gt;
Subject: Friendly reminder on router and cable return dates

Hello,

This is a quick reminder from Campus Tech Checkout at SpringVale Charter for the IT team.

We still have two loaned items listed with your group:
- 1 Classroom Router, picked up on 02.07.2026, due on 06.07.2026
- 1 Tablet Sync Cable Set, picked up on 01.07.2026, due on 16.07.2026

When they’re no longer needed, please return them to the front IT desk in the admin building. If the router is still being used for a room setup, just let us know before 06.07 so we can keep the checkout record tidy.

Thanks for your help.

Best regards,
Nina Hart
Campus Tech Checkout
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
Subject: Return reminder for navigation gear due in July

Hello,

Just a quick reminder from Equipment Control at Solstice Marine Tech regarding two items currently checked out for the Operations team.

We still have the following on record:
- 1 Handheld GPS Unit, checked out on 23.06.2026, due back on 08.07.2026
- 1 Marine Radio, checked out on 25.06.2026, due back on 19.07.2026

When these are ready, please return them to the equipment room on the ground floor, or leave them with reception if you are coming in after hours and we’ll log them the next morning.

If either item is still needed for field work, that’s fine—just send us a note before the listed return dates so we can update the schedule on our side.

Thanks for helping us keep shared gear available.

Best regards,
Elena Price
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
From: Fleet Assets Desk &lt;fleetassets@oakroutelogistics.com&gt;
Subject: Follow-up: outstanding equipment return and admin charge

Hi Priya,

I’m following up from the Fleet Assets Desk about a few company items still showing as out with you in Fleet Support. Our log shows:

- 1 Vehicle Diagnostic Scanner, collected on 10.06.2026, originally due 17.06.2026
- 1 Fuel Card Reader, collected on 12.06.2026, originally due 24.06.2026
- 1 Depot Gate Key, collected on 20.06.2026, originally due 02.07.2026

These are now overdue, but we’ve noted an extension and can accept return by 20.07.2026. Please drop everything to the fleet counter or reception at the main depot, whichever is easier.

Also, there is a pending late fee of USD 122 associated with this checkout. Please arrange payment by 16.07.2026 through the usual internal finance process. If payment has already been sent over, no problem—just reply with a quick confirmation so we can reconcile it.

If any of the items have already been handed back and just haven’t been booked in yet, let me know and I’ll check manually.

Thanks,
Martin Cole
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
From: Lab Asset Coordination &lt;labassets@helixharvestbio.com&gt;
Subject: Reminder: upcoming return dates for shared lab equipment

Dear Thabo,

This is a friendly reminder from Lab Asset Coordination at HelixHarvest Bio about two shared items currently assigned within Lab Services.

According to our checkout record:
- 1 Centrifuge Rotor was issued on 28.06.2026 and is due on 10.07.2026
- 1 Pipette Set was issued on 30.06.2026 and is due on 14.07.2026

Please return both items to the lab equipment room once they are no longer needed, ideally by the dates above so they can be prepared for the next booking cycle. If you expect ongoing use beyond either date, just send us a quick email beforehand and we can review availability.

No action needed today if everything is still in use and on track—this is simply an advance reminder.

Many thanks,
Rina Vos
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
Subject: Re: master key fob return extension

Hello,

A quick note from Facilities for the Administration team: we still have one Master Key Fob checked out from 17.06.2026. Its original return date was 25.06.2026, and it has not yet been signed back in.

We’ve extended the return deadline to 18.07.2026 so there’s a bit of time to get it back to us. For now, no late fee is being applied. Please return the fob directly to the Facilities desk, or hand it to reception in a sealed envelope marked for key control if that’s easier.

Because this is a building access item, we’d appreciate a quick reply if it has already been returned or transferred internally, just so we can update the record at Silver Pine Security.

Regards,
N. Carter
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
From: Studio Asset Desk &lt;assets@redcanopydesign.com&gt;
Subject: Friendly reminder on checked-out creative equipment

Hi Mei,

Just sending a reminder from the Studio Asset Desk at Red Canopy Design about two items currently out with you in Creative Technology.

Here’s what we have listed:
- 1 Drawing Tablet, checked out on 22.06.2026, due on 05.07.2026
- 1 Color Calibration Device, checked out on 24.06.2026, due on 18.07.2026

Please return them to the studio equipment cabinet when you’re finished, or drop them with front desk and we’ll log them in for you. If the tablet is still needed for current project work before 05.07.2026, just let us know before that date so we can plan around it.

Mainly just trying to keep availability clear for the rest of the team.

Thanks a lot,
Sophie Grant
Studio Asset Desk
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
From: DC Equipment Desk &lt;equipmentdesk@glacierpathanalytics.com&gt;
Subject: Return reminder for rack and testing equipment

Hi Jakub,

I’m writing from the equipment desk at GlacierPath Analytics with a quick follow-up on two items still checked out for the Data Center Operations team.

Our log shows:
- 1 Rack Mount Toolkit, checked out on 13.06.2026, originally due back on 21.06.2026
- 1 Fiber Optic Tester, checked out on 18.06.2026, originally due back on 04.07.2026

Both items are now overdue. Per the extension already noted on our side, please return them no later than 07.07.2026.

There is also a late charge currently pending in the amount of USD 67, with payment due by 15.07.2026. If the equipment has already been dropped off, please reply with the handoff location so we can update the record and review the charge accordingly.

You can return the items to the Data Center equipment room reception during business hours.

Thank you,
Marta Klein
DC Equipment Desk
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
From: Ops Asset Control &lt;assetcontrol@blueorbitaviation.com&gt;
Subject: Friendly reminder: upcoming equipment returns

Hello Valentina,

Just a friendly note from Asset Control at BlueOrbit Aviation regarding two items currently assigned to you for the Flight Operations team.

According to our checkout log, you collected:
- 1 Noise-Canceling Headset on 26.06.2026, due on 07.07.2026
- 1 Portable Weather Meter on 27.06.2026, due on 20.07.2026

Nothing urgent beyond the normal reminder, but please plan to send both items back by their listed dates. If convenient, you can drop them at the Flight Operations support counter or leave them with reception for internal transfer.

If one of these is still needed for active duty scheduling, just let us know before the return date and we can check availability.

Best regards,
Irene Walsh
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
Subject: Follow-up on outstanding lab equipment return

Hello,

This is a follow-up from the lab asset desk at CedarCrest Photonics regarding equipment still checked out to the Research group.

The items on record are:
- 1 Laser Power Meter, checked out on 11.06.2026, with an original return date of 20.06.2026
- 1 Optical Bench Clamp Set, checked out on 15.06.2026, with an original return date of 30.06.2026
- 1 Beam Alignment Goggles, checked out on 16.06.2026, with an original return date of 03.07.2026

These items are now outstanding beyond their original return dates. We have updated the return deadline to 15.07.2026 to allow time for the team to bring everything back together. Please return the equipment to the optics lab equipment room or, if easier, hand it to the front reception desk for secure transfer.

Please also note that an administrative late charge of EUR 154.75 is currently open, with payment due by 21.07.2026. If any of the above items have already been returned, kindly reply with the date and handoff point so we can reconcile the record before finance closes the entry.

Regards,
Elena Brooks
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
From: Clinical Equipment Office &lt;equipment.office@brightshorehealth.com&gt;
Subject: Reminder before ultrasound probe return date

Dear Nadia,

A quick reminder from the Clinical Equipment Office at BrightShore Health about the Portable Ultrasound Probe currently signed out for Clinical Operations.

Our records show 1 Portable Ultrasound Probe was collected on 29.06.2026 and is due back on 11.07.2026. Please make arrangements to return it by that date to the clinical equipment room, or leave it with main reception in a labeled case if you are finishing late.

If the probe is still scheduled for patient support through the due date, feel free to send us a short note in advance so we can advise on next steps.

Kind regards,
Sophie Hanratty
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
From: Tool Crib Office &lt;toolcrib@ironweavefab.com&gt;
Subject: Extended return date for shop tools

Dear Carlos,

I’m reaching out from the tool crib at IronWeave Fabrication regarding two items still listed under your name for the Maintenance team.

Current record:
- 1 Torque Wrench Set, checked out on 08.06.2026, originally due 26.06.2026
- 1 Laser Distance Meter, checked out on 19.06.2026, originally due 02.07.2026

Both items are now outstanding past the original return dates. We’ve added an extension on this checkout and ask that you return both no later than 19.07.2026.

At this stage, no late fee is being charged. We’re treating this as a courtesy extension, so if the tools are still in use on an active maintenance job, please send a quick reply and let us know.

Otherwise, please drop them back at the maintenance tool room window or leave them with Facilities reception if you’re off shift when you come by.

Thank you for your help,
R. Patel
Tool Crib Office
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
Subject: Reminder: upcoming return dates for checked-out AV and access items

Hi Yuki,

Just a quick note from Office Services at Riverstone LegalTech regarding two items still signed out under your name for the Office Services team.

We have the following on record:
- 1 Conference Room Projector, borrowed on 04.07.2026, due back on 06.07.2026
- 1 Visitor Access Tablet, borrowed on 02.07.2026, due back on 21.07.2026

Please return each item by its listed date to the front reception desk, or let us know in advance if there is a scheduling conflict and we can check availability.

If the projector is still needed for a meeting setup, that is totally fine, we just need a quick heads-up so our log stays accurate. The visitor tablet can be dropped off separately if that is more convenient.

Thanks for helping us keep shared equipment moving.

Best regards,
Mina Chen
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
Subject: Re: return extension and admin fee for checked-out field equipment

Hello,

I’m writing on behalf of Equipment Control at NovaSpan Infrastructure with a follow-up for the Engineering group regarding several field items that are still out and now beyond their original return dates.

Our records show:
- 1 Survey Laser Level, borrowed on 07.06.2026, originally due 16.06.2026
- 1 Site Access Key Set, borrowed on 10.06.2026, originally due 27.06.2026
- 1 Concrete Moisture Meter, borrowed on 14.06.2026, originally due 01.07.2026

We have updated the return deadline to 24.07.2026. Please make sure all three items are sent back to the site equipment room by that date, or let us know if one of the active crews still has them so we can note the location.

There is also an administrative late charge of USD 95 associated with this checkout cycle. Please arrange for that amount to be settled by 12.07.2026. This is not meant as a penalty message, just a standard tracking step once equipment remains out past the original dates.

If anything has already been returned and not yet logged, reply with the handoff details and we’ll correct it.

Regards,
Daniel Price
Equipment Control Coordinator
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
From: Production Equipment Desk &lt;equipmentdesk@wildfernstudios.com&gt;
Subject: Friendly return reminder for audio kit items

Hi Anika,

A quick reminder from the Production Equipment Desk at WildFern Studios for your Media Production checkout.

The following items are still assigned to you:
- 1 Shotgun Microphone, borrowed on 03.07.2026, due on 05.07.2026
- 1 Camera Battery Charger, borrowed on 01.07.2026, due on 16.07.2026

Please return them to the equipment room by the listed dates. If the microphone is wrapping with a shoot before the charger comes back, no problem at all—they can be dropped off separately as long as each one comes in by its own due date.

If you need us to verify cable or pouch contents at hand-in, we can do that at the counter so nothing gets missed.

Thank you,
Rhea Collins
Production Equipment Desk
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
From: Lab Asset Control &lt;labassets@purelatticechem.com&gt;
Subject: Follow-up on outstanding QC equipment return

Dear Kwame,

I’m following up from Lab Asset Control at PureLattice Chem regarding two items still checked out for Quality Control. Both are now beyond the original return dates, so I wanted to send the updated details in one note.

Items currently outstanding:
- 1 Digital pH Meter, borrowed on 18.06.2026, originally due back on 23.06.2026
- 1 Sample Transport Case, borrowed on 19.06.2026, originally due back on 04.07.2026

An extension has been entered and the revised deadline for return is 26.07.2026. Please bring both items to the lab receiving window or hand them to the asset bench team before end of day on that date.

There is also a late charge pending in the amount of EUR 58.25. Please arrange payment by 20.07.2026 through the usual internal cost process. We keep the wording fairly dry on these notices, but the main thing is simply to close the loop on the equipment and the admin side together.

If one of the items has already been transferred between benches or is currently with another analyst, just reply with the details and we’ll update the log.

Kind regards,
Sonia Reed
Lab Asset Control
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

Hello Elena,

Just sending a quick reminder from Corporate Services Support at CloudHarbor Finance about the boardroom equipment currently on loan to you for the Corporate Services area.

We show:
- 1 Boardroom Speakerphone, borrowed on 28.06.2026, due on 13.07.2026

When you’re finished with it, please return it to reception on or before 13.07.2026 so we can prep it for the next room booking. If it’s still being used for a scheduled meeting close to that date, please let us know and we’ll note it internally.

Much appreciated.

Best,
Alicia Moore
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
Subject: Return reminder for network tools currently checked out

Hello,

I’m following up on a few items still checked out by the Support team at Tundra Signal Networks. Our log shows the following company equipment has not yet been returned:

- 1 Network Cable Tester, checked out on 09.06.2026, originally due back on 22.06.2026
- 1 Portable Router, checked out on 12.06.2026, originally due back on 25.06.2026
- 1 Fiber Cleaning Kit, checked out on 21.06.2026, originally due back on 03.07.2026

These dates have now passed, so just a quick reminder that the return is outstanding. We’ve extended the deadline and can accept the items back by 13.07.2026.

Please drop everything off at the equipment room on the ground floor when convenient, or reply if someone on the team still needs the gear for an active support job. No fee is being added at this time.

Thanks for helping us close this out.

Regards,
Maya Jensen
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
From: AV &amp; Equipment Coordination &lt;avdesk@everglenhospitality.com&gt;
Subject: Quick reminder on the speaker and clicker

Hi Ravi,

Just sending a quick reminder from AV support for the Events team at EverGlen Hospitality.

You currently have:
- 1 Portable PA Speaker, picked up on 02.07.2026, due on 08.07.2026
- 1 Wireless Presentation Clicker, picked up on 01.07.2026, due on 19.07.2026

If the speaker is no longer in use after the event setup, please return it to the reception-side equipment cabinet by its due date. The clicker can come back any time before 19.07.2026 as well.

If you need either item a little longer, just let us know before the due date so we can plan around other bookings.

Best,
Nina Brooks
AV &amp; Equipment Coordination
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
From: Field Equipment Admin &lt;assets@opalridgearchitects.com&gt;
Subject: Re: Laser measuring device return and admin charge

Hi Mariana,

I’m writing from Field Equipment Admin regarding the laser unit assigned to you in the Site Planning group at OpalRidge Architects.

Our checkout record shows:
- 1 Laser Measuring Device collected on 17.06.2026
- original return date: 29.06.2026

As of today the device is still outstanding. Per our earlier note, the revised return deadline is 10.07.2026. Please return it to the facilities counter on Level 1 no later than that date, or reply if it has already been handed back and we need to correct the log.

Because the original return date was missed, an administrative late charge of USD 133 is now on the account. That amount is due by 22.07.2026. This is just the standard equipment policy, nothing unusual, but we do need both the device and the fee cleared in the system.

If the measuring device is still out on a site visit, a quick update on location and expected handoff would help.

Thank you,
Elaine Moore
Field Equipment Admin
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
From: Tools &amp; Fleet Support &lt;tools@sunvaultsolar.com&gt;
Subject: Upcoming return dates for checked-out field equipment

Hello,

A quick reminder for the Operations team at SunVault Solar about two pieces of shared field equipment currently signed out:

- 1 Clamp Meter, checked out on 25.06.2026, due back on 09.07.2026
- 1 Panel Inspection Drone, checked out on 26.06.2026, due back on 24.07.2026

There’s nothing urgent here; this is just a planning reminder so the tools make it back into rotation on time. If the clamp meter is finished with sooner, you can leave it with reception or bring it straight to the tool room. The drone can be returned to the same location before 24.07.2026 once inspections wrap up.

If either item is tied to an active site schedule, please send us a quick note so we can plan availability for the next crew.

Thanks,
Jordan Lee
Tools &amp; Fleet Support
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
From: Asset Control &lt;assetcontrol@granitemaplogistics.com&gt;
Subject: Return follow-up for scanners/tablet and outstanding fee

Hi Fatima,

I’m following up on several devices checked out for the Warehouse Systems team at GraniteMap Logistics.

According to our asset log, the following items are still open:
- 2 Barcode Scanners, taken on 20.06.2026, originally due back on 28.06.2026
- 1 Inventory Tablet, taken on 21.06.2026, originally due back on 04.07.2026

Since those return dates have passed, we’ve updated the final hand-back date to 17.07.2026. Please return the scanners and tablet to the equipment window by that date, or let me know if they’ve already been dropped off and not yet checked in.

There is also a late charge associated with this checkout: $28, payable by 10.07.2026. Once the payment and item return are both completed, we’ll close the record fully.

If the tablet is still being used for a stock count or scanner replacement work, a short reply with status is perfectly fine.

Regards,
Hannah Rees
Asset Control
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

Just a quick note from the Equipment Desk at PolarStream Labs about two items currently signed out for your team in Prototype Testing.

We have the following on record:
- 1 Environmental Data Logger, checked out on 30.06.2026, due back on 15.07.2026
- 1 Precision Scale, checked out on 01.07.2026, due back on 22.07.2026

Nothing urgent yet, but we wanted to send a reminder before the return dates come up. Please drop both items back to the lab equipment room when they are no longer needed, or by the dates above at the latest.

If either item is still required for ongoing work, please let us know ahead of time so we can note it and check availability.

Thank you,
Nadia Zielińska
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
From: Office Services &lt;office.services@vertexlaneconsulting.com&gt;
Subject: Re: return of projector and webcam

Hello Lucía,

I’m following up on the equipment currently assigned to you for the Training group at VertexLane Consulting.

Our log shows:
- 1 Training Room Projector collected on 18.06.2026, originally due on 27.06.2026
- 1 HD Webcam collected on 22.06.2026, originally due on 01.07.2026

Both items are now outstanding, but we’ve noted an extended return date of 08.07.2026. Please return them to reception or the office services cupboard by that date.

At this point we are not adding any charge; this extension is just to help close the booking cleanly. If the projector or webcam is still being used for scheduled sessions, please reply with a quick update so we can keep the record accurate.

Thanks in advance,
Elena Ruiz
Office Services Coordinator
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
From: Security Admin &lt;security.admin@mistyharborhotels.com&gt;
Subject: Reminder to return key programming unit

Hello,

A quick reminder from Security Admin at Misty Harbor Hotels regarding the Master Room Key Programmer currently checked out by the Facilities team.

We have one unit recorded as collected on 24.06.2026, with a scheduled return date of 06.07.2026.

Please return it to the security office or front desk once the current work is wrapped up, and in any case by 06.07.2026. We’re trying to keep the programming equipment available for the next round of lock maintenance and room access support.

If the unit needs to stay out a bit longer for active property work, just send over a note so we can update the schedule on our side.

Best,
R. Patel
Security Admin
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
Subject: Overdue metrology tools - updated return date and charge notice

Dear Chen,

This is a formal follow-up from the Tool Control Office at QuantumMill Manufacturing concerning two metrology items issued to you in Production Engineering.

The current record shows:
- 1 Digital Caliper Set, signed out on 16.06.2026, originally due back on 19.06.2026
- 1 Surface Roughness Tester, signed out on 18.06.2026, originally due back on 02.07.2026

Both items are now overdue. Per the latest update on the booking, the revised deadline for returning them is 12.07.2026. Please bring both tools back to the tool crib by that date, or contact us immediately if there is a production hold or inspection dependency we should be aware of.

A late-use charge is currently pending in the amount of EUR 177.40. This amount is due by 18.07.2026. We are noting it here for visibility only so there are no surprises when accounts closes the month; if the return is already in transit, reply back and we will reconcile the timing on our end.

Please confirm receipt of this message and advise when the caliper set and tester will be dropped off.

Regards,
Martin He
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
From: Clinical Equipment Control &lt;equipment.control@harborlinemedical.com&gt;
Subject: Upcoming return dates for checked-out test equipment

Dear Isabella,

I hope all is well. I’m sending a friendly reminder from Clinical Equipment Control at HarborLine Medical regarding the equipment currently assigned to you for work in Biomedical Engineering.

According to our checkout log, you have:
- 1 ECG Monitor Cable Set, collected on 27.06.2026, due on 17.07.2026
- 1 Infusion Pump Tester, collected on 29.06.2026, due on 20.07.2026

These dates are still upcoming, so there is no action needed today beyond planning the return. When finished, please bring both items back to the biomedical equipment room so we can inspect and rebook them for the next request.

If your testing schedule changes and you think either item may need to remain with you beyond the listed date, just send us a message before the deadline and we’ll review availability.

Many thanks,
Sofia Bellini
Clinical Equipment Control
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

I’m following up from Aether PrintWorks regarding a few items still signed out for the Press Maintenance team. Our log shows the following are still with you:

- Color Densitometer, 1 unit — checked out on 12.06.2026, originally due back on 26.06.2026
- Plate Alignment Tool, 1 unit — checked out on 15.06.2026, originally due back on 30.06.2026
- Maintenance Access Key, 1 unit — checked out on 19.06.2026, originally due back on 03.07.2026

These are now behind schedule, but we’ve extended the return deadline to 22.07.2026 so your team has a bit more time to get everything back in. There is no charge being added at this stage.

Please return the items to the maintenance equipment room when practical, ideally before end of day on 22.07. If anything has already been dropped off, just reply and let me know so I can update the register.

Thanks,
Marina Eze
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
From: IT Asset Desk &lt;assets@brookfieldlearning.org&gt;
Subject: Quick reminder on shared AV/IT items

Hello,

Just a friendly reminder from Brookfield Learning about two shared items currently out with the IT group.

We have:
- Chromebook Charger Cart Key (1) — collected on 01.07.2026, due back on 10.07.2026
- Classroom Projector Remote (1) — collected on 03.07.2026, due back on 18.07.2026

No issue at the moment; this is simply a pre-due-date check so the desk can plan availability for the next requests. When each item is no longer needed, please drop it back at the IT desk in the main office and we’ll close it out.

If the charger cart key has already been returned and only the remote is still in use, that’s fine too—just send a quick note so we can correct our list.

Many thanks,
Rina Patel
IT Asset Desk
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
From: Test Equipment Office &lt;test.equipment@skyquarrydrones.com&gt;
Subject: Follow-up: return of flight test equipment

Hi Noah,

I’m writing from SkyQuarry Drones with a follow-up on equipment currently still checked out for Flight Testing.

According to our records, the following items remain outstanding:

- Drone Battery Pack, quantity 2 — taken on 11.06.2026, original return date 20.06.2026
- Propeller Balancing Kit, quantity 1 — taken on 14.06.2026, original return date 24.06.2026

As these return dates have now been missed, the revised deadline on file is 09.07.2026. Please have the battery packs and balancing kit returned to the test equipment cage by that date if they are still in your area.

There is also an administrative late charge of $49.99 associated with this checkout, payable by 11.07.2026. If the equipment has already been handed back but the log was not updated, reply to this message and we’ll review it before finance closes the entry.

Appreciate your help getting this cleared up.

Best,
Hannah Reeve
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
Subject: Reminder on scanner and monitor return dates

Dear Leila,

A quick note from AmberRoute Legal to help with equipment scheduling for Office Administration.

We currently show two items checked out under your name:

- Document Scanner, 1 unit — borrowed on 28.06.2026 and due on 05.07.2026
- Portable Monitor, 1 unit — borrowed on 30.06.2026 and due on 25.07.2026

This is only a reminder ahead of the listed return dates so we can keep shared equipment moving between teams without last-minute chasing. If you’re finished with either item before its due date, you can leave it with reception or bring it straight to Office Services.

If you still need the monitor closer to the end of July, that’s fine for now—just try to make sure the scanner comes back on time since it is booked again shortly after 05.07.

Thank you,
Marta Klein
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
From: Field Assets Coordinator &lt;fieldassets@cedartrailgeoservices.com&gt;
Subject: Outstanding field gear return and fee notice

Hello,

I’m reaching out from CedarTrail GeoServices regarding several pieces of shared gear still assigned to the Field Operations group.

Our checkout record currently shows:

- Soil Sampling Auger, 1 unit — signed out on 08.06.2026, with an original return date of 23.06.2026
- Handheld GIS Receiver, 1 unit — signed out on 13.06.2026, with an original return date of 02.07.2026
- Survey Tripod, 1 unit — signed out on 14.06.2026, with an original return date of 27.06.2026

These items are now outstanding beyond their original return dates. We have updated the return deadline to 16.07.2026 to allow time for the team to bring everything back from the field and check it in properly.

Please also note that a late-use charge of USD 111 is now attached to this set of equipment records, with payment due by 14.07.2026. This is being processed as a standard admin charge for extended checkout time, not as a disciplinary matter.

When the gear is back on site, please return it to the field equipment room so we can inspect and close the file. If any of the items were handed in separately, reply with what came back and when, and we’ll reconcile the log.

Regards,
Daniel Voss
Field Assets Coordinator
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
From: Retail Systems Equipment Desk &lt;equipmentdesk@clearbrookretailtech.com&gt;
Subject: Reminder: upcoming return dates for checkout devices

Hi Mateo,

Just sending a quick reminder from ClearBrook RetailTech about two items still checked out for the Store Systems team.

According to our log, you collected:
- 1 POS Terminal Tester on 02.07.2026, with return due on 07.07.2026
- 1 Barcode Printer on 29.06.2026, with return due on 13.07.2026

Nothing urgent yet, but we’re trying to keep the pool of shared equipment moving because a few other test requests are lining up this week. If you’re finished with either item before its due date, feel free to drop it back earlier.

Please return both items to the Retail Systems equipment counter on level 2, or let us know if there’s a scheduling conflict and we can note it down. When you bring them back, a quick handoff to the desk team is enough.

Thanks for keeping an eye on it.

Best,
Nora Singh
Equipment Coordinator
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
Subject: Re: return extension for sample handling equipment

Hello Aiko,

I’m following up on two Frostline Biologics lab assets currently still assigned to you in Sample Management.

Our records show:
- 1 Cryogenic Sample Rack borrowed on 10.06.2026, originally due back on 21.06.2026
- 1 Temperature Probe borrowed on 12.06.2026, originally due back on 04.07.2026

Both items are now beyond the original return dates. We’ve updated the return window and extended the deadline to 25.07.2026 so you have a bit of extra time to close this out properly. At the moment, no charge is being added for the extension.

Please send the equipment back to the lab support room on the ground floor, or hand it to the receiving bench if that is easier during your shift. If either item is still actively being used for sample work, just reply with a quick note so we can keep the log accurate.

We’d appreciate having both pieces returned by 25.07.2026.

Kind regards,
Elena Morris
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
From: Ground Equipment Control &lt;gec@maplecrestaviation.com&gt;
Subject: Upcoming return reminder for shared ramp gear

Hello,

This is a reminder from MapleCrest Aviation regarding shared equipment currently checked out by the Operations group.

On file we have the following:
- 1 Ramp Radio collected on 26.06.2026, due back on 08.07.2026
- 1 Aircraft Towbar Pin Set collected on 27.06.2026, due back on 19.07.2026

These dates are coming up soon, so please arrange return once the gear is no longer needed on shift. If the radio and pin set are being passed between team members, it would help if someone from Operations could confirm who will bring them back so we can avoid chasing the whole mailbox.

Return can be made to Ground Equipment Control beside the hangar stores counter during regular dispatch hours. If drop-off needs to happen after hours, reply here and we’ll note an alternate handover.

Thanks for your help.

Regards,
Darren Cole
Ground Equipment Control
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
From: Site Stores &lt;sitestores@bricklanecivils.com&gt;
Subject: Follow-up on outstanding tool return and admin charge

Hi Zanele,

I’m writing from BrickLane Civils site stores regarding two items still out with you from the Site Operations side.

The equipment listed on our sheet is:
- 1 Rebar Locator, signed out on 09.06.2026, originally due on 18.06.2026
- 1 Site Radio Charger, signed out on 11.06.2026, originally due on 01.07.2026

Both return dates have now passed, so we’ve updated the file with a revised return deadline of 21.07.2026. Please make sure the items are brought back to the stores cabin by that date, or sent in with the next supervisor run if you’re working off the main yard.

There is also an administrative late charge currently attached to this checkout: USD 73.60. Please arrange payment or internal cost allocation by 23.07.2026. This is just to close the record properly on our side; if there’s a usage issue or the gear is temporarily tied to an active job, let me know and I can add a note before finance chases it again.

If the rebar locator or charger has already been returned, please reply with the handover details so I can reconcile the log.

Thanks,
Melissa Hart
Site Stores Coordinator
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
Subject: AV gear return dates coming up

Hi Jin,

Quick note from TidalWave Events to flag the current checkout under AV Services.

You have:
- 1 Wireless Receiver Rack taken on 03.07.2026, due on 06.07.2026
- 2 Stage Intercom Beltpacks taken on 02.07.2026, due on 15.07.2026

Please send them back to the AV inventory room once the prep or strike window is done. The receiver rack has the earlier date, so if that unit is free first, feel free to return it separately rather than waiting to send everything together.

If any of the beltpacks are being held for a continuing show run, just reply with the event name and we’ll note it. Otherwise, a standard drop-off at the warehouse check-in desk is perfect.

Appreciate it.

Best,
Carla Mendes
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
From: Tool Crib &amp; Facilities &lt;tools@stonebranchfoundry.com&gt;
Subject: Return reminder for checked-out maintenance equipment

Hello,

I’m following up on a few company tools currently still checked out by the Maintenance team at StoneBranch Foundry. Our log shows the following items remain out:

- 1 Infrared Thermometer, checked out on 07.06.2026, originally due back on 19.06.2026
- 1 Bearing Puller Set, checked out on 13.06.2026, originally due back on 28.06.2026
- 1 Lockout Tagout Kit, checked out on 16.06.2026, originally due back on 04.07.2026

These items are now overdue. We’ve updated the return deadline to 11.07.2026. Please have everything dropped back to the maintenance tool room or sent over with whoever is next passing Facilities.

Also, there is an outstanding late charge of USD 144 connected with this checkout. Please arrange payment by 13.07.2026, or let us know if this needs to be routed through another internal contact.

If any of the equipment has already been returned, just reply and tell me what came back and when so I can correct the record.

Best regards,
Martin Hale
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
From: Office Services &lt;office.services@ivorypeakconsulting.com&gt;
Subject: Quick reminder: projector return on 07.07.2026

Hi Camila,

Just a quick note from Office Services at IvoryPeak Consulting. We have one Portable Projector still signed out to you for the Client Services team. Our record shows it was picked up on 04.07.2026 and is due back on 07.07.2026.

When you’re finished with it, please return it to the front reception desk on the 3rd floor, or hand it to Office Services if you’re nearby. If you need it a little longer, please send me a note before the due date so we can update the schedule.

Thanks for helping us keep the shared equipment moving.

Kind regards,
Alina Brooks
Office Services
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
From: Asset Control &lt;asset.control@nebulacargotech.com&gt;
Subject: Re: return of terminal equipment

Hello Omar,

I’m reaching out regarding two items still assigned to you in Terminal Systems at Nebula CargoTech. According to the equipment register, the following are still out:

- 1 Container Seal Reader, collected on 17.06.2026, with an original return date of 22.06.2026
- 1 Yard Access Transponder, collected on 20.06.2026, with an original return date of 03.07.2026

Both items are currently overdue. We’ve extended the return window and the revised date for getting them back to Asset Control is 24.07.2026. Please return them to the equipment cage in the terminal admin building, or reply if they are in active use and you need us to note the location.

At this point, no late charge is being applied. We’re treating the extension as a courtesy while we clean up the outstanding checkouts.

If one of the two has already been handed back, that’s fine—just send over the details and I’ll update the list on my end.

Regards,
S. Iqbal
Asset Control Desk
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
From: Lab Asset Desk &lt;labassets@emeraldshorepharma.com&gt;
Subject: Upcoming return dates for shared lab equipment

Hello,

This is a friendly reminder from the Lab Asset Desk at EmeraldShore Pharma about two shared instruments currently out with the Lab group.

Our records show:

- 1 Tablet Hardness Tester checked out on 01.07.2026, due on 09.07.2026
- 1 Analytical Balance Weight Set checked out on 30.06.2026, due on 23.07.2026

Nothing urgent yet, but I wanted to send a note before the dates come up so the return can be planned around bench work. Once finished, please send both items back to the controlled equipment room, or leave them with reception for internal transfer if that is easier.

If the tester and weight set are being used for an ongoing run and timing needs to be coordinated, just reply with a rough estimate. That helps us manage availability for the next team without a lot of back-and-forth.

Thank you,
Rina Patel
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
From: Field Equipment Office &lt;field.equipment@horizonrailsystems.com&gt;
Subject: Return follow-up for rail inspection devices

Dear Petra,

I’m writing from the Field Equipment Office at Horizon Rail Systems regarding two inspection devices still checked out to you from the Track Inspection group.

The current record shows:

- 1 Ultrasonic Rail Flaw Detector, issued on 06.06.2026 and originally due on 20.06.2026
- 1 Track Gauge, issued on 15.06.2026 and originally due on 01.07.2026

Both items are now beyond their original return dates. We have placed an updated return deadline of 14.07.2026 on this checkout. Please return the equipment to the field stores counter, or coordinate with the depot receptionist if you need a same-day handoff logged after hours.

There is also a late charge of EUR 190 attached to this record. Please have that settled by 20.07.2026. If the cost center needs to be confirmed before processing, send me the approver name and I can note it here.

If the detector or gauge has already been returned, please let me know the drop-off date so I can reconcile the file.

Sincerely,
Daniel Mercer
Field Equipment Office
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
