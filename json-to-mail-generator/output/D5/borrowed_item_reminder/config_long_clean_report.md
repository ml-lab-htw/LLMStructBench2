# Dataset Report

- Cases: **80**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_long_clean` |
| **tier_name** | |
| `tier_name` | `Long Clean Configuration` |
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
| `e_length` | `5` |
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

I’m following up from Equipment Control at LumenForge Robotics regarding a couple of items still checked out to you for the Field Engineering team.

Our log shows:
- 1 Thermal Imaging Camera, checked out on 18.06.2026, originally due back on 03.07.2026
- 1 Calibration Toolkit, checked out on 20.06.2026, originally due back on 01.07.2026

Both items are now past their original return dates. We’ve updated the return deadline to 14.07.2026 so you still have a short extension window to bring everything back without any confusion on the record.

Please return the camera and toolkit to the equipment room on the ground floor when you’re back on site. If someone from your crew is dropping them off on your behalf, that’s fine too—just ask them to note your name so we can close the checkout correctly.

Also, there is a late-use charge currently pending on this record: USD 86, due by 17.07.2026. Once the items are returned, we’ll finalize the file from our side, but the charge remains payable by that date unless Finance tells us otherwise.

If the equipment is already in transit or if there’s a field job keeping it out a little longer, please reply today with a quick update so we can note it before the extension date lapses.

Best regards,
Marina Cole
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
Subject: Quick reminder: dock and badge return dates coming up

Hello Hiro,

Just a friendly note from the IT Asset Desk at NorthQuarry Systems before the return dates come up for two items assigned to you in IT Operations.

Here’s what we have on file:
- 1 Laptop Docking Station, collected on 29.06.2026, due on 05.07.2026
- 1 Spare Access Badge, collected on 27.06.2026, due on 12.07.2026

Nothing urgent beyond the normal reminder—we’re simply trying to keep shared equipment moving and make sure the badge inventory stays accurate.

When you’re finished with the docking station, please bring it back to the IT desk on Level 2. The spare badge can be returned at the same counter, and we’ll pass it back to Security from there, so you don’t need to make a separate stop.

If you still need either item through the listed dates, send us a quick reply before the due day and we can check whether an internal extension is possible. Otherwise, returning them on or before the dates above will keep the checkout clean and closed out without any extra follow-up.

Thanks for taking a look.

Best,
Nadia Brooks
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
From: Lab Equipment Coordination &lt;equipment@verdantaxislabs.com&gt;
Subject: Follow-up on analyzer and antenna return

Hello,

I’m writing from Lab Equipment Coordination at Verdant Axis Labs about shared gear still checked out under the Logistics group.

The current record shows:
- 1 Portable Spectrum Analyzer, signed out on 06.06.2026, original return date 18.06.2026
- 2 RF Test Antennas, signed out on 09.06.2026, original return date 29.06.2026

These return dates have now passed, so this is a follow-up rather than a first reminder. We’ve placed an extension on the record and updated the return deadline to 11.07.2026.

Please have the items brought back to the lab intake shelf beside the test room, or sent over through internal courier if that’s easier for your team. If the analyzer case or the antenna kit has been split across separate work areas, no problem—just let us know what is returning first so we can note partial receipt and avoid unnecessary chasing.

At the moment, no charge is being applied. We’re treating this as a courtesy extension while we wait for the equipment to come back in. That said, we do need a clear handoff by 11.07.2026 so the next booking can go ahead.

If someone specific in Logistics is handling the return, a quick reply with their name and estimated drop-off time would help a lot.

Thank you,
R. Mercer
Lab Equipment Coordination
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
From: Production Equipment Room &lt;gearroom@cobaltreefmedia.com&gt;
Subject: Re: upcoming return dates for audio/light kit

Hi Sofía,

Just sending a quick heads-up from the Production Equipment Room at Cobalt Reef Media so the return dates don’t sneak up on you.

You currently have the following checked out for the Production team:
- 2 Wireless Microphone Kits, picked up on 01.07.2026, due on 06.07.2026
- 1 Portable LED Light Panel, picked up on 30.06.2026, due on 09.07.2026

Please bring everything back to the gear room after wrap, ideally with cables, batteries, and cases packed together so intake goes faster. If the microphones and light panel are finishing on different shoots, that’s completely fine—you can return them separately as long as each item comes back by its listed date.

This is only a pre-due reminder; there’s nothing wrong with the checkout. We’re reaching out now because a few of the same kits are reserved again soon, and getting them back on time helps us turn them around for the next crew without a scramble.

If you expect to need the equipment beyond those dates, reply before the return day and we’ll see whether stock allows an extension.

Thanks a lot,
Janel Ruiz
Production Equipment Room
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
From: Tools &amp; Safety Stores &lt;stores@auroragridenergy.com&gt;
Subject: Action needed: outstanding return of maintenance and safety gear

Dear Luca,

This is a formal follow-up from Tools &amp; Safety Stores at AuroraGrid Energy concerning equipment still checked out under your name for work in Grid Maintenance.

According to our records, the following company items remain outstanding:
- 1 Voltage Tester, issued on 14.06.2026, originally due back on 28.06.2026
- 1 Arc Flash Face Shield, issued on 16.06.2026, originally due back on 04.07.2026
- 1 Insulated Tool Set, issued on 15.06.2026, originally due back on 22.06.2026

As all three return dates have now passed, the file has been marked for follow-up. An updated return deadline of 23.07.2026 has been entered to allow the items to be returned and reprocessed through stores.

Please arrange drop-off at the maintenance stores counter, or have a supervisor return the items on your behalf if you are currently assigned off-site. If anything is damaged, incomplete, or still in use for a live job, let us know in advance rather than waiting until the final day; that helps us keep the safety inventory accurate.

There is also a conditional late-use fee now pending on this checkout in the amount of EUR 41.50. Payment is due by 19.07.2026. This note is administrative only, but it does need to stay attached to the record until settled.

If the tester, face shield, or insulated set has already been handed in, please reply with the date and location of return so we can trace the intake and correct the log.

Kind regards,
Elaine Foster
Tools &amp; Safety Stores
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
Subject: Friendly reminder on studio equipment return dates

Hi Diego,

Just a quick note from the equipment desk at Lakeside Print Media to help keep our checkout log current for the Studio Operations team.

We still have the following items signed out under your name:

- 1 Photo Light Meter, checked out on 27.06.2026, scheduled to come back on 10.07.2026
- 1 Large Format Printer Key, checked out on 29.06.2026, scheduled to come back on 16.07.2026

No issue on our side at the moment, this is simply a return reminder ahead of the listed dates. If you&#39;re finished with either item earlier, you can drop them off at the studio equipment room any time during regular shift hours and we’ll log them back in.

If you still need the meter or the printer key beyond the dates above, please reply before the return date so we can check availability and avoid conflicts with other bookings.

Thanks for helping us keep the shared gear moving.

Best regards,
Marta Ellis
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
From: Building Services Admin &lt;buildingservices@copperleafresidences.com&gt;
Subject: Follow-up: return of facilities access items

Hello,

I’m following up on two items still out with the Facilities group at CopperLeaf Residences.

According to our log, the following have not yet been returned:

- 1 Boiler Room Access Key, collected on 18.06.2026, originally due back on 26.06.2026
- 1 Thermostat Programmer, collected on 21.06.2026, originally due back on 04.07.2026

Both are now outstanding, so we’ve updated the return deadline to 20.07.2026. Please make arrangements to drop them back with the building services office or leave them at the main reception desk in a sealed envelope marked for asset control if that is easier.

Please also note that an administrative late charge of $35 is now pending on this checkout record. That amount should be settled by 08.07.2026. If the items have already been handed back, send over a quick reply with the handoff details and we’ll verify before closing anything out.

We know the Facilities team is often moving between urgent jobs, so this is just to keep access tools properly tracked.

Thank you,
Renee Walsh
Building Services Administration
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
From: Field Tools Control &lt;tools@silversprucetelecom.com&gt;
Subject: Re: upcoming return dates for field equipment

Hi Arjun,

Sending a quick advance reminder from Field Tools Control at SilverSpruce Telecom regarding equipment currently assigned to you for the Network Deployment team.

Our records show:

- 1 Splicing Tool Kit, signed out on 03.07.2026, with return due on 14.07.2026
- 1 Optical Power Meter, signed out on 01.07.2026, with return due on 26.07.2026

Nothing needs immediate action other than making sure both items come back by their listed dates, or letting us know beforehand if the job schedule has shifted. The tool kit and meter can be returned to the field equipment counter on the ground floor, and if you’re coming in after hours, security can log the handoff for us.

If one item is finished before the other, feel free to return them separately rather than holding both.

Appreciate it,
Jonah Price
Field Tools Control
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
From: Operations Support &lt;ops.support@crystalforgeglass.com&gt;
Subject: Updated return date for checked-out kiln safety equipment

Hi Noura,

I’m reaching out from Operations Support at CrystalForge Glass about two items still checked out on your side for work in Kiln Operations.

The current list shows:

- 1 Heat-Resistant Face Shield, borrowed on 14.06.2026, with the original return date of 24.06.2026
- 1 Annealing Temperature Logger, borrowed on 16.06.2026, with the original return date of 02.07.2026

Both items are now beyond the original dates, but we’ve noted an extension and updated the return deadline to 19.07.2026. Please return them to the equipment cage when you’re done, or leave them with the shift supervisor for check-in if you’re rotating off before stores opens.

At this point we are not adding any charge for the extra time. We’re treating this as a courtesy extension, mainly because the logger tends to be requested across several production runs and we need to know when it will be available again.

If either item has already been handed back, just reply with when and to whom, and I’ll correct the record.

Thanks for taking care of it.

Kind regards,
Elise Moran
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
From: Campus Office Support &lt;office.support@harborvieweducation.org&gt;
Subject: Reminder before AV/access items are due back

Hello,

This is a quick reminder from Campus Office Support at HarborView Education for the Administration office.

We currently have two items still checked out:

- 1 Lecture Hall Microphone, taken on 04.07.2026, due on 06.07.2026
- 1 Tablet Charging Cabinet Key, taken on 02.07.2026, due on 12.07.2026

Please return each item to reception or the campus admin desk by its listed date so we can make it available for the next booking. If the microphone is still being used for a scheduled session, that’s fine, just send us a short note before the due date and we can advise on next steps.

The key in particular is requested fairly often, so an on-time drop-off helps a lot.

Many thanks,
Claire Morton
Campus Office Support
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
Subject: Return reminder for checked-out dock equipment

Hi Tariq,

I’m following up from Equipment Control at Obsidian Freight regarding two items still assigned to you in Cross-Dock Operations.

Our log shows:
- 1 Forklift Battery Tester, checked out on 12.06.2026, originally due back on 18.06.2026
- 1 Dock Door Remote, checked out on 22.06.2026, originally due back on 30.06.2026

Both items are now outstanding beyond their original return dates. Per the extension already noted on our side, please make sure they are returned no later than 18.07.2026.

There is also an administrative late charge currently pending in the amount of USD 64.50. That amount is due by 24.07.2026. If the equipment has already been dropped off and the desk has not yet updated the record, send me a quick reply and I’ll have it checked before anything else is processed.

Please return the tester and remote to the equipment room beside the dock supervisor office, or hand them to the receiving window if you are finishing on a late shift. If either item is still actively needed for a live issue, let us know today so we can note it properly rather than keep chasing it.

Thanks for sorting this out.

Regards,
Marina Cole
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
From: Field Equipment Desk &lt;field.equipment@greenhollowagri.com&gt;
Subject: Quick reminder on your research gear return dates

Hello Mila,

Just a friendly note from the Field Equipment Desk at GreenHollow Agri so the Field Research team has the dates in one place.

You currently have the following items signed out:
- 2 Soil Moisture Sensors, collected on 28.06.2026, with return due on 07.07.2026
- 1 Handheld Weather Station, collected on 29.06.2026, with return due on 20.07.2026

Nothing urgent on our side yet, but we’re doing a mid-cycle check because these pieces move around a lot during field runs. Please plan to bring the two sensors back by 07.07.2026, and the weather station by 20.07.2026. If you expect the schedule to shift because of sampling or site access, let us know before the dates come up and we can usually work something out.

Drop-off is easiest at the field stores counter in the main shed, though reception can also take the weather station if you’re coming in after stores closes. For the sensors, please make sure the carrying cases come back with them.

Appreciate it, and thanks for keeping the gear moving.

Best,
Aimee R.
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
Subject: Follow-up on exhibit access items still out

Hello,

I’m writing from Collections Support at White Lantern Museums with a quick follow-up for the Operations team regarding two items that are still showing as checked out.

Here is what we have on record:
- 1 Exhibit Case Key, taken on 19.06.2026, originally scheduled back on 27.06.2026
- 1 Portable Humidity Meter, taken on 20.06.2026, originally scheduled back on 01.07.2026

Since both dates have now passed, we’ve added a short extension on our end. Please return both items by 10.07.2026. At the moment, no charge is being applied; we’re treating this as a courtesy extension so the team has a little time to close the loop.

If the key is still being used for a gallery change or the meter is needed for a temporary room check, just reply here so we can note the location. Otherwise, please leave the key with Security at the staff entrance and bring the humidity meter back to the collections workroom shelf, labeled for returns.

A quick confirmation by email would help, even if someone from the team has already dropped them off and the log just hasn’t been updated yet.

Thank you,
Eleanor Pike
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
From: Workplace Services &lt;workplace.services@sterlingwavecapital.com&gt;
Subject: Re: Meeting room tablet return date

Hi Ren,

Just sending a reminder from Workplace Services at SterlingWave Capital about the meeting room tablet currently assigned to you for the Workplace Services group.

Our checkout record shows:
- 1 Meeting Room Tablet, picked up on 01.07.2026
- scheduled return date: 11.07.2026

No action needed before then other than planning the hand-back, but we wanted to flag it early since those tablets tend to get rebooked quickly for conference room setups. When you’re done with it, please return it to the front facilities desk on Level 2, or leave it with reception if you’re in after hours and they’ll pass it along the next morning.

If you think you’ll still need it beyond 11.07.2026, send us a note ahead of time and we’ll check availability before confirming anything.

Thanks very much.

Best regards,
Sonia Patel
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
From: Safety Equipment Office &lt;safety.equipment@ironrootmining.com&gt;
Subject: Immediate follow-up: outstanding safety equipment return

Hello Gabriela,

This is a follow-up from the Safety Equipment Office at IronRoot Mining regarding several items still signed out under your name for the Safety team.

According to the register, the following remain unreturned:
- 1 Gas Detector, issued on 10.06.2026, originally due back on 16.06.2026
- 1 Cap Lamp Charger, issued on 18.06.2026, originally due back on 29.06.2026
- 1 Blast Area Radio, issued on 20.06.2026, originally due back on 04.07.2026

All three pieces are now beyond the original return dates. We have extended the deadline once on the admin side, and the updated final date for return is 15.07.2026.

Please also note that a late-use charge is currently pending: EUR 88.80, payable by 09.07.2026. This is being handled as a standard equipment control matter, not a disciplinary issue. If any of the items were returned recently but not scanned back in, reply with the handoff details so we can reconcile the record before finance follows up.

For return, please bring the gas detector, charger, and radio to the safety cage before end of shift, or leave them with central stores if the cage is closed. If any unit is still in field use for an active inspection or restricted-area check, we need that location documented today.

Thanks for dealing with this promptly.

Regards,
Colin Mercer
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

Just a quick note to the Engineering team at VioletPeak Software about a couple of items that are still signed out and coming up for return.

Our records show the following:

- 1 Test Device Kit, checked out on 30.06.2026, with a return date of 06.07.2026
- 2 Portable SSDs, checked out on 01.07.2026, with a return date of 17.07.2026

Nothing urgent yet, but we wanted to send the reminder early so the dates do not sneak up on anyone in the middle of a sprint. If the kit and SSDs are still in active use, that is fine for the moment; we just ask that whoever has them plan for drop-off by the listed dates, or let us know ahead of time if there is a scheduling conflict.

Please return the equipment to the IT desk on the 3rd floor during regular support hours. If it is easier, you can also reply here and we can note who currently has the devices on hand.

Thanks for keeping the checkout log tidy.

Best,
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
From: Lab Equipment Coordination &lt;equipment@redmesaarchaeology.org&gt;
Subject: Re: return follow-up for Field Lab equipment

Hi Hana,

I’m following up on two items checked out through the Field Lab inventory at RedMesa Archaeology that are still outstanding.

Here’s what I have on file:

- 1 Artifact Photography Light, borrowed on 13.06.2026, originally scheduled back on 21.06.2026
- 1 Portable Microscope, borrowed on 17.06.2026, originally scheduled back on 03.07.2026

Since both return dates have now passed, we’ve updated the return deadline to 12.07.2026. Please make sure both items are brought back to the lab equipment room by that date, or send me a note if transport from the field site is causing a delay and we need to document it.

Also, there is a late charge currently pending in the amount of USD 142.20. That payment is due by 19.07.2026. This is just the standard administrative charge attached to extended holds beyond the original dates, not a disciplinary issue or anything dramatic.

If the equipment has already been handed off, feel free to reply with the drop-off time so I can clear the log on my end. Otherwise, please return both items at the Field Lab reception bench and we’ll check them back in there.

Thank you,
Mara Ellis
Lab Equipment Coordination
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
From: Marine Systems Checkout &lt;support@seabrightfisheries.com&gt;
Subject: Upcoming return dates for vessel equipment

Dear Amir,

This is a friendly reminder regarding equipment currently checked out for your work with the Vessel Support group at SeaBright Fisheries.

We have the following items listed:

- 1 Sonar Display Unit, borrowed on 29.06.2026, due on 18.07.2026
- 1 Deck Radio, borrowed on 01.07.2026, due on 23.07.2026

Both dates are still ahead, so this is simply an advance reminder to help with planning around dock schedules and handoff times. If the equipment will be returned separately, that’s perfectly fine — just please make sure each item comes back by its own listed date.

Returns can be made through the marine equipment room at the harbor office. If you expect either item to stay out longer because of vessel turnaround, reply before the due date and we can review availability.

Appreciate your help keeping the checkout inventory current.

Kind regards,
Nate Collins
Marine Systems Checkout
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
Subject: Follow-up on overdue maintenance equipment return

Hello,

I’m writing to follow up on two items still checked out to the Maintenance team at BronzeBridge Hotels.

Current record shows:

- 1 Plumbing Inspection Camera, borrowed on 11.06.2026, originally due back on 22.06.2026
- 1 Master Utility Key, borrowed on 14.06.2026, originally due back on 28.06.2026

Both items are now outstanding beyond their original return dates. We’ve put in an extension and updated the new deadline to 17.07.2026 so there is a clear handback date on file.

Please return both items to the facilities office key cabinet/reception point no later than 17.07.2026. If the inspection camera is still being used for an active room or line issue, just send a brief reply so we can note the reason internally.

At this stage, no late charge is being added. We’re treating this as a courtesy extension so the team has time to wrap up the related work and get everything back through the proper check-in process.

Once the camera and the key are returned, we’ll close the loan record right away.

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
Subject: Friendly reminder on recorder and scanner return dates

Hi Olivia,

Sending a quick equipment reminder for Research Operations at Pioneer Atlas Research.

I have two items still checked out under your name:

- 1 Digital Voice Recorder, borrowed on 04.07.2026, due on 07.07.2026
- 1 Portable Scanner, borrowed on 02.07.2026, due on 15.07.2026

This is only a heads-up before the dates come around. If you’re finished with the recorder first, feel free to return that one separately rather than waiting to bring both items back together.

Please drop the equipment at the Operations equipment desk on the main floor when convenient, making sure it arrives by each listed date. If you need us to confirm desk hours before you stop by, just reply and I’ll send them over.

Thanks very much for helping us keep the shared research gear moving.

Best,
Clare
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
Subject: Reminder: return of QA instruments and updated deadline

Hi Kofi,

I’m following up from the QA equipment desk at Monarch BeverageWorks regarding two instruments still checked out under your name for the Quality Assurance team.

Our log shows:
- 1 CO2 Pressure Gauge, collected on 09.06.2026, originally due back on 17.06.2026
- 1 Brix Refractometer, collected on 16.06.2026, originally due back on 04.07.2026

Both items are now outstanding past their original return dates. Per the extension already noted on our side, please have both items returned no later than 08.07.2026.

There is also a late charge currently pending in the amount of $52. Please arrange settlement of that charge by 22.07.2026. If the instruments have already been dropped off, just reply with the date and location so I can reconcile the record before finance continues with the charge.

Please return the gauge and refractometer to the QA equipment room, or leave them with reception if you’re finishing late and send us a quick note after.

Thanks for taking care of this.

Best,
Marina Osei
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
From: Central Facilities Admin &lt;assets@northstarresorts.com&gt;
Subject: Upcoming return dates for shared Facilities gear

Hello,

Just sending a quick reminder for the Facilities group at NorthStar Resorts about two shared items that are still signed out.

Current checkout record:
- 1 Snowcat Radio, picked up on 03.07.2026, due on 09.07.2026
- 1 Lift Maintenance Key, picked up on 01.07.2026, due on 27.07.2026

No action needed today unless plans have changed, but please make sure both items come back by their listed dates so we can keep the rotation moving for the rest of the team. The radio can be dropped at the maintenance office front counter, and the lift key should be handed directly to the key cabinet desk so it can be logged back in properly.

If either item needs to stay out a bit longer, send us a note before the due date and we’ll update the schedule.

Thank you,
Aaron Bell
Central Facilities Admin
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
From: Studio Assets Coordinator &lt;equipment@echobridgeaudio.com&gt;
Subject: Re: studio gear still out - updated return by 09.07.2026

Hi Salma,

Hope you’re well. I’m checking in about a few items still signed out to you from the Audio Engineering side at EchoBridge Audio.

I have the following on file:
- 1 Reference Microphone, taken on 08.06.2026, first due back on 19.06.2026
- 1 Audio Interface, taken on 15.06.2026, first due back on 01.07.2026
- 1 Studio Headphone Amp, taken on 17.06.2026, first due back on 03.07.2026

These are all now beyond the original return dates. We’ve noted the extended return window on our end, so please return the full set by 09.07.2026.

At this point we are not adding any late charge; we’re treating this as a courtesy extension so the kit can come back in one handoff. If something from the setup is still in use for a session wrap or bench check, just let me know today and I can make a note, but I still need a firm timing update.

Please bring the microphone, interface, and headphone amp back to the studio equipment room, or leave them with front reception if you’re coming in after the desk closes. If you do that, send a quick reply so I can make sure the check-in is completed correctly.

Thanks,
Nina Park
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
From: Program Support Office &lt;equipment@elmstonecivics.org&gt;
Subject: Portable headset set due on 12 July

Hello Tomáš,

A quick reminder from Program Support at ElmStone Civics: the Portable Translation Headset Set currently with you for the Community Programs workstream is due back on 12.07.2026.

For reference, the set was checked out on 30.06.2026. When you’re done with it, please return the full case to the equipment cupboard at reception so we can prep it for the next event booking. If any pieces are being packed separately, it helps if you mention that at drop-off.

If your schedule changes and you need someone to receive it after hours, reply here and we’ll coordinate with the front desk.

Best regards,
Lea Havel
Program Support Office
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
From: Field Equipment Room &lt;gear@highridgeecology.com&gt;
Subject: Return reminder for field equipment, extension on file, fee pending

Hello team,

This is a follow-up from the Field Equipment Room at HighRidge Ecology about gear still signed out to the Field Team.

According to our checkout sheet, the following items remain out:
- 2 Trail Camera units, issued on 07.06.2026, originally due back on 20.06.2026
- 1 GPS Beacon, issued on 12.06.2026, originally due back on 02.07.2026

These items are now beyond the initial return dates. We have already recorded an updated return deadline of 13.07.2026, so please make sure the full kit is back with us by then. If one of the trail cameras is being returned separately from the rest of the field pack, please note that in your reply so we can check each serialised unit correctly.

A late charge is also pending on this checkout: USD 126.30, payable by 16.07.2026. This is just the current administrative balance tied to the delayed return record. If the equipment has already been handed back, send over the handoff details and we’ll review the account before anything further is processed.

Please return the cameras and beacon to the equipment room at base, or leave them with reception in a labelled case if you arrive after close. We’d appreciate a quick email confirmation either way.

Thanks for sorting this out.

Regards,
Megan Cole
Field Equipment Room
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
From: Equipment Desk &lt;equipmentdesk@auroravaleinteriors.com&gt;
Subject: Reminder: upcoming return dates for borrowed tools

Hi Aya,

Just a quick note from the Equipment Desk at AuroraVale Interiors regarding a couple of tools still signed out to you for the Installation team.

Our log shows:
- 1 Laser Level, checked out on 29.06.2026, with a return date of 08.07.2026
- 1 Stud Finder, checked out on 01.07.2026, with a return date of 18.07.2026

Nothing urgent on our side yet, but we wanted to send a reminder before those dates come up so the tools can be turned around for the next field jobs. If you’re finished with either item earlier, please feel free to drop it back sooner.

Returns can be left with the equipment room on the ground floor between 8:30 and 5:00, or handed to Facilities reception if the room is closed and we’ll collect it from there. If one of the tools is still needed on an active install, just reply and let us know roughly when it can come back so we can update the schedule.

Please make sure both items are returned with their cases or accessories, if applicable.

Thanks for your help.

Best regards,
Marta Ellis
Equipment Desk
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
From: Asset Control &lt;assetcontrol@cinderpathbrewery.com&gt;
Subject: Follow-up on overdue equipment return and fee record

Hello Rosa,

I’m following up from Asset Control at CinderPath Brewery about two pieces of equipment currently still assigned to you in Cellar Operations.

We have the following on record:
- 1 Temperature Data Logger, taken on 10.06.2026, originally due back 25.06.2026
- 1 Keg Tracking Scanner, taken on 18.06.2026, originally due back 04.07.2026

Both items are now beyond the original return dates. Per the extension already noted on our side, the updated deadline to return them is 22.07.2026.

There is also a late charge currently pending in the amount of EUR 31.20. Please arrange payment by 18.07.2026. This is just the administrative fee attached to the delayed return record; once the equipment is checked back in, we’ll close the file from our side.

If the logger or scanner is still being used for cellar checks or keg movement and you expect any issue meeting 22.07.2026, please reply before then so we can review it. Otherwise, please return both items to the operations stores counter near receiving, or leave them with the front office if you’re dropping them off after your shift and send us a quick note.

If accessories, charging cables, or any dock/strap came with the scanner, please include those as well.

Thank you,
Liam Foster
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
From: Facilities Coordination &lt;facilities@opalhavenbank.com&gt;
Subject: Return reminder for shared front-desk equipment

Hello,

This is a reminder from Facilities Coordination at OpalHaven Bank regarding two shared devices currently checked out to the Services group.

According to our register, the following items are still out:
- 1 Visitor Badge Printer, collected on 02.07.2026, due back on 10.07.2026
- 1 Portable Document Camera, collected on 01.07.2026, due back on 14.07.2026

Just sending this ahead of time so the team can plan the handoff before the return dates come up. These are both part of the shared equipment pool for branch support and reception cover, so we’d appreciate them coming back promptly once they’re no longer needed.

Please return the badge printer and document camera to the facilities counter on Level 1. If someone from Services is already passing reception, they can also leave the items there in a labeled bag and we will log them back in. A short reply with the expected drop-off day is always helpful, especially if different people are holding the devices.

Please also include any power adapter, cable set, or print supplies that were issued alongside the equipment.

Many thanks,
Clare Bennett
Facilities Coordination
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
From: Site Assets Office &lt;siteassets@verdantforgeenergy.com&gt;
Subject: Re: extended deadline for outstanding maintenance equipment

Dear Tendai,

I’m writing from the Site Assets Office at VerdantForge Energy regarding several items still signed out under your name for Plant Maintenance.

Our records show:
- 1 Vibration Analyzer, issued on 15.06.2026, originally due 23.06.2026
- 1 Infrared Inspection Camera, issued on 17.06.2026, originally due 30.06.2026
- 1 Control Room Access Card, issued on 19.06.2026, originally due 02.07.2026

All three are now outstanding beyond the initial return dates. We have recorded an extension on this set, and the revised date for return is 26.07.2026.

At this stage, no late charge is being applied. We’re treating the extension as a courtesy while the maintenance work is wrapped up, but we do need the equipment and access card back by the updated date so the next allocation can go ahead without disruption.

Please return the analyzer, camera, and access card to the site equipment room next to the maintenance stores window. If you are off shift when you bring them back, Security can accept the access card and sealed equipment case at the main gate and notify us for collection.

If any of the tools are tied to an open inspection ticket, just send a brief reply with the expected handback timing. That helps us avoid chasing your team again unnecessarily.

Appreciate your cooperation.

Regards,
Nadia Pike
Site Assets Office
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
From: Tools &amp; Field Assets &lt;tools@meadowcircuithomes.com&gt;
Subject: Quick reminder on checked-out install tools

Hi Sven,

A quick reminder from Tools &amp; Field Assets at MeadowCircuit Homes about two items currently out with you for Smart Home Installations.

We have:
- 1 Network Crimping Tool, signed out on 03.07.2026, due on 06.07.2026
- 1 Signal Strength Meter, signed out on 30.06.2026, due on 21.07.2026

Just flagging these so they’re on your radar before the due dates. If the crimping tool is no longer needed after your current visit, please drop it back to the field equipment cabinet. The signal meter can be returned there as well, or left with reception in a marked case if you’re coming in after hours.

If you need either item through the rest of an install run, reply with the job reference and expected handback date and we’ll take a look at availability.

Thanks,
Elena Ward
Tools &amp; Field Assets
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
Subject: Return reminder for warehouse equipment checkout

Hello,

I’m following up from Equipment Control at BlueStone Lab Supply regarding two items still checked out for the Warehouse team. Our log shows the following:

- 1 Forklift Key, borrowed on 21.06.2026, originally due back on 29.06.2026
- 1 Pallet Scanner, borrowed on 22.06.2026, originally due back on 03.07.2026

Both items are now outstanding beyond the original return dates. We’ve updated the return deadline to 12.07.2026, so please make sure they are sent back or dropped off by then.

There is also a late charge currently attached to this checkout in the amount of $18, with payment due by 07.07.2026. If the equipment has already been returned, please reply with the handoff details so we can reconcile the record on our side.

For return, you can leave both items with the central equipment window next to receiving, or have them routed directly to Equipment Control if that is easier for your Warehouse team.

Thanks for taking care of this promptly.

Best,
Marta Ellis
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
Subject: Friendly reminder: lab equipment due this month

Hi Inês,

Just a quick note from the Lab Assets Desk at GoldenReef Biotech to help keep the checkout list current for Lab Automation.

You currently have:

- 1 Plate Reader Calibration Kit, collected on 01.07.2026, due on 08.07.2026
- 1 Electronic Pipette Charger, collected on 02.07.2026, due on 19.07.2026

Nothing urgent beyond the normal schedule here, but we wanted to send the reminder before those dates come up. If you’re finished with the calibration kit before 08.07.2026, feel free to send it back early. The charger can come back any time on or before 19.07.2026.

Please return both items to the lab equipment room on level 2, or leave them with the front bench if you’re moving between runs and need us to log them in later that day. If your team still needs either item for active work, just let us know so we can keep the internal tracker accurate.

Appreciate it, and thanks for helping us keep shared gear circulating smoothly.

Kind regards,
Nora Mendonça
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
From: Fleet Device Administration &lt;devices@pineharborlogistics.com&gt;
Subject: Re: outstanding Route Control equipment return

Hello Farid,

I’m writing from Fleet Device Administration at PineHarbor Logistics about two items still assigned to you for the Route Control group.

According to our equipment register, the following are still out:

- 1 Dispatch Tablet, borrowed on 16.06.2026, with an original return date of 24.06.2026
- 1 Trailer Seal Cutter, borrowed on 18.06.2026, with an original return date of 01.07.2026

As of today, both entries remain open past their original deadlines. We have recorded an updated return-by date of 16.07.2026. Please arrange to bring both items back to the fleet counter no later than that date, or reply to this message if they are currently in transit between sites.

Please also note that an administrative late charge of USD 79 is pending on this checkout record. That amount is due on 17.07.2026. If there is context we should know about—for example, reassignment during route coverage or an unlogged handoff—send the details and we’ll review before final reconciliation.

For the return itself, the tablet and cutter can be dropped at the dispatch support window near operations reception. If it helps, we can also have someone from Fleet Device Administration coordinate collection from your floor.

Thank you for sorting this out as soon as possible.

Regards,
Alicia Moore
Fleet Device Administration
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
From: Studio Asset Coordination &lt;assets@starfieldanimation.com&gt;
Subject: Upcoming return dates for shared production equipment

Hi there,

A quick reminder from Studio Asset Coordination at Starfield Animation for the Production team about two shared items currently checked out.

Here’s what we have on file:

- 1 Motion Capture Sensor Kit, signed out on 29.06.2026, due on 11.07.2026
- 1 Render Node Access Key, signed out on 01.07.2026, due on 24.07.2026

This is just a standard heads-up before the due dates arrive. If the motion capture kit is no longer needed after the current session block, please return it by 11.07.2026 so we can prep it for the next booking. The render node access key remains scheduled for return on 24.07.2026.

Items can be brought back to the equipment room on stage level, or left with reception in a labeled envelope if someone from Production is wrapping late and cannot catch the desk while it’s staffed. If another artist or coordinator is holding either item now, just reply with the name so we can update the record and avoid confusion later.

Thanks a lot for keeping shared gear moving.

Best,
Claire Ho
Studio Asset Coordination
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
From: Workshop Tools &amp; Assets &lt;tools@coppertrailmotors.com&gt;
Subject: Extended return date for diagnostic equipment

Dear Lindiwe,

I’m reaching out from Workshop Tools &amp; Assets at CopperTrail Motors regarding two diagnostic items still checked out under your name for Service Diagnostics.

Our records show:

- 1 OBD-II Scanner, borrowed on 11.06.2026, originally due back on 22.06.2026
- 1 Battery Load Tester, borrowed on 18.06.2026, originally due back on 04.07.2026

Both items remain outstanding beyond the original dates above. We’ve placed an extension on the return and updated the deadline to 23.07.2026.

At this stage, no additional charge is being applied. We’re treating the extension as a courtesy so your team has time to close out the current work and return the equipment properly. Please do make sure both items come back by 23.07.2026, though, as we need them available for the next round of bookings.

You can return the scanner and load tester to the service tools cage, or hand them to the front workshop coordinator if you’re finishing a job outside regular tool-room hours. If either item has already been passed to another technician, please send over the details so we can update the internal log.

Thanks for your help with this.

Sincerely,
Trevor Naidoo
Workshop Tools &amp; Assets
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
From: Equipment Control &lt;equipment.control@riverglassmedia.com&gt;
Subject: Reminder: upcoming return dates for RiverGlass Media gear

Hi Kenji,

Just a quick note from Equipment Control at RiverGlass Media regarding a couple of items still signed out to you for the Broadcast Operations team.

Our log shows the following:

- 1 Field Mixer, checked out on 03.07.2026, due back on 07.07.2026
- 1 Camera Lens Case, checked out on 02.07.2026, due back on 18.07.2026

Nothing urgent beyond keeping the dates in view, but we’re sending reminders ahead of time so gear rotation stays smooth for everyone using the pool. If you’re finished with the Field Mixer before 07.07.2026, feel free to return it early. The Camera Lens Case can come back any time before its due date as well.

Please drop both items at the media equipment room on the 2nd floor, or hand them over at reception if you’re coming in after hours and let the front desk know they’re for Equipment Control. If either item is still needed for an active shoot, reply back before the due date and we can check whether an extension is possible.

Also, when returning the mixer, please make sure any cables or standard accessories that went out with it are packed together. That just helps us turn it around faster for the next booking.

Thanks for staying on top of it.

Best,
Maya Ellison
Equipment Control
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
From: Tool Crib &amp; Asset Admin &lt;assets@northfieldautomation.com&gt;
Subject: Follow-up on overdue Engineering equipment return

Hello,

I’m following up from Tool Crib &amp; Asset Admin at NorthField Automation about several items currently still out with the Engineering group. These items are now beyond their original return dates, so I wanted to send a clear summary and confirm the revised deadline already placed on the record.

Items still checked out:

- 1 PLC Programming Cable, borrowed on 08.06.2026, originally due 16.06.2026
- 1 HMI Test Panel, borrowed on 14.06.2026, originally due 26.06.2026
- 1 Lockout Key Set, borrowed on 17.06.2026, originally due 02.07.2026

Per the extension noted with our desk, the updated return date for all three items is 11.07.2026.

Please arrange to bring them back to the engineering tool room no later than 11.07.2026, or send a quick reply if one of the items is still tied to an active bench setup and needs separate handling. If anything has already been returned, let us know what was dropped off and when, and we’ll re-check the intake log.

There is also a pending late charge of USD 163.90 associated with this checkout. Finance asked that it be settled by 21.07.2026. We’re noting that here for completeness so there’s no surprise later; this isn’t meant as a warning, just an administrative follow-through on the overdue hold.

If helpful, we can separate the fee line once the equipment is back in and verified.

Thank you,
Rachel Dunn
Tool Crib &amp; Asset Admin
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
From: Inspection Equipment Desk &lt;equipmentdesk@seacliffrenewables.com&gt;
Subject: Re: return dates coming up for inspection gear

Hi Alina,

Hope all is going smoothly out there. I’m sending a reminder from the Inspection Equipment Desk at SeaCliff Renewables about the equipment currently assigned to you in the Turbine Inspection team.

Here’s what we have on file:

- 1 Blade Inspection Camera, taken on 30.06.2026, due on 09.07.2026
- 1 Harness Inspection Tagger, taken on 01.07.2026, due on 20.07.2026

At the moment this is simply a heads-up before the due dates come around. The Blade Inspection Camera is the earlier one to keep an eye on, with the Harness Inspection Tagger scheduled a bit later. If your site work wraps early, you can return either item sooner; that always helps us prep kits for the next team heading out.

Please bring the gear back to the inspection stores counter when you’re on site, or leave it with main reception in a labeled hard case or sealed handoff bag if you arrive outside stores hours. A short reply is appreciated if weather delays, offshore access, or a schedule shift means you may need additional time, so we can plan availability properly.

When the camera comes back, please include any charger or protective fittings that were packed with it. No issue if they’re in a separate pouch—just make sure they travel together.

Thanks very much.

Kind regards,
Nina Brooks
Inspection Equipment Desk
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
Subject: Overdue return follow-up and fee notice for lab equipment

Dear Mohamed,

I’m writing from the Lab Assets Office at TerraCore Geology regarding several items still checked out under your name for work in Core Analysis. We’ve held off sending a stronger chaser because a revised return window was approved, but the original deadlines have already passed and we need to keep the record current.

The outstanding items are:

- 1 Core Sample Scanner, borrowed on 09.06.2026, originally due back 18.06.2026
- 1 Rock Hardness Tester, borrowed on 15.06.2026, originally due back 28.06.2026
- 1 Field GPS Tablet, borrowed on 20.06.2026, originally due back 03.07.2026

The updated deadline now on file for the full set is 24.07.2026.

Please return the equipment to the lab intake room by 24.07.2026, or, if the scanner, tester, and tablet are split across field and lab locations, send us a quick breakdown so we can note partial returns correctly. Even a short reply helps avoid extra back-and-forth.

There is also a late charge pending on this checkout: EUR 97.25. That amount is due by 15.07.2026. This notice is administrative only, and once the equipment has been received and checked in, we can confirm the file is complete from our side.

If any of the items were handed over informally to another team member, please let us know who has them now. We can’t transfer custody in the system without a quick email trail.

Appreciate your help getting this cleared up.

Regards,
Helen Mercer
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
From: Campus Technology Desk &lt;campustech@springvalecharter.org&gt;
Subject: Friendly reminder on upcoming returns for loaned tech

Hello,

This is a quick reminder from the Campus Technology Desk at SpringVale Charter about two items still on loan with the IT team.

Current checkout details show:

- 1 Classroom Router, collected on 02.07.2026, due on 06.07.2026
- 1 Tablet Sync Cable Set, collected on 01.07.2026, due on 16.07.2026

Just sending this before the dates come up so the return can be planned around classroom setup work. The Classroom Router is the first item scheduled back, and the cable set remains assigned a bit longer.

Please return both items to the IT service desk when they are no longer needed, or leave them with front reception in a labeled pouch or crate for tech pickup if the desk is unattended. If the router is still being used for a room test or device rollout, a short reply before 06.07.2026 is enough for us to review availability.

When the cable set comes back, please make sure the full set is bundled together so pieces don’t get separated during intake.

Many thanks,
Jordan Pike
Campus Technology Desk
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
Subject: Return reminder for navigation gear checked out this month

Hello,

Just a quick note from Equipment Control for the Operations team at Solstice Marine Tech. We are reviewing the current sign-out log and noticed two field items are still checked out under your mailbox.

The items on record are:
- 1 Handheld GPS Unit, checked out on 23.06.2026, due back on 08.07.2026
- 1 Marine Radio, checked out on 25.06.2026, due back on 19.07.2026

Nothing urgent beyond the listed dates, but we wanted to send the reminder before those return points come up. If both items are still in active use, that is fine for now as long as they are returned on or before the dates above.

When ready, please send them back to the equipment room on the ground floor, or leave them with reception if the room is closed and we will log them in the next morning. If the radio is being returned after hours, please make sure it is labeled so it does not get mixed in with incoming vessel kits.

If someone else in Operations is currently holding either item, a quick reply letting us know who has it would help keep the register accurate.

Thank you,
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
From: Fleet Assets Desk &lt;fleetassets@oakroutelogistics.com&gt;
Subject: Follow-up on outstanding equipment return and fee notice

Hi Priya,

I am writing from the Fleet Assets Desk regarding a few items still signed out to you in Fleet Support at OakRoute Logistics. According to our register, the following company property has not yet been returned:

- 1 Vehicle Diagnostic Scanner, collected on 10.06.2026, originally due back 17.06.2026
- 1 Fuel Card Reader, collected on 12.06.2026, originally due back 24.06.2026
- 1 Depot Gate Key, collected on 20.06.2026, originally due back 02.07.2026

All three are now outstanding beyond their original return dates. We have recorded an extension, and the updated deadline for returning the full set is 20.07.2026.

Please return the scanner, card reader, and gate key to the fleet counter at the main depot, or hand them to reception in a sealed envelope marked for Fleet Assets if you are arriving outside desk hours. If any one of the items has already been passed back informally to another team member, please let us know so we can trace it correctly.

There is also a late charge currently pending in the amount of USD 122, with payment due by 16.07.2026. This is an administrative charge attached to the delayed return record, not a disciplinary notice. If the items are returned and there is supporting context we should review, we can note that on the file, but for now the charge remains open until cleared.

Please send a short reply today if you need us to confirm the drop-off point or if the extension date needs clarification.

Regards,
Helen Brooks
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

Hope all is well. This is a friendly reminder from Lab Asset Coordination at HelixHarvest Bio for the Lab Services group.

We currently show the following equipment checked out to you:
- 1 Centrifuge Rotor, signed out on 28.06.2026, with return due on 10.07.2026
- 1 Pipette Set, signed out on 30.06.2026, with return due on 14.07.2026

This note is simply to help keep the shared lab pool moving smoothly before those dates arrive. If your work is finishing up sooner, you are welcome to return either item early, but there is no issue as long as they come back by the dates listed.

Please drop them at the lab equipment window on level 2, or leave them with the service bench technician if the window is unattended. For the rotor, please return it in its case and let the bench know if it needs inspection before being reissued. The pipette set can be handed over separately if that one is ready first.

If another person in Lab Services is using either piece under your checkout, just reply with their name so we can update our tracking notes.

Best regards,
Nadia Coetzee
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
Subject: Master key fob still outstanding - extension to 18.07.2026

Hello,

I am following up from the Facilities Office at Silver Pine Security regarding one access item still showing as checked out to the Administration side.

Our log shows:
- 1 Master Key Fob, collected on 17.06.2026, originally due back on 25.06.2026

As of today, the fob has not yet been logged back in, so it is currently outstanding. We have placed a short extension on the return and updated the deadline to 18.07.2026.

Please return the key fob directly to Facilities reception, rather than leaving it in a general tray, as master access devices need to be signed back in by hand. If nobody from Administration can bring it over during office hours, reply to this message and we can arrange a handoff point with the duty supervisor.

At this stage, no late charge is being applied. We are treating the revised date as a courtesy extension so the item can be returned and the access record closed properly.

If the fob has already been passed to another manager or is temporarily with site control, please let us know where it is currently held. That will help us avoid deactivating the wrong unit.

Regards,
Daniel Mercer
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
From: Studio Equipment Desk &lt;studioequipment@redcanopydesign.com&gt;
Subject: Re: upcoming return dates for studio equipment

Hi Mei,

Just sending a quick but complete reminder from the Studio Equipment Desk at Red Canopy Design for your team in Creative Technology.

We still have two items signed out under your name:

- 1 Drawing Tablet — checked out on 22.06.2026, due on 05.07.2026
- 1 Color Calibration Device — checked out on 24.06.2026, due on 18.07.2026

No action is needed today unless you are finished with them early, but please keep those return dates in mind. The tablet comes up first on 05.07.2026, while the calibration unit is scheduled a bit later on 18.07.2026.

When you&#39;re done, you can bring both items to the equipment shelf beside the edit suite, or leave them at front reception with your name on a note and we’ll check them back in from there. If the stylus, cable, or case for the tablet are being stored separately, please send those back together so the set stays complete for the next booking.

Also, if the calibration device is still moving between workstations, no problem, just make sure it makes its way back before the listed date.

Thanks a lot,
Jonah Reyes
Studio Equipment Desk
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
Subject: Return follow-up for rack toolkit and fiber tester

Hi Jakub,

I’m following up from the equipment desk regarding two company tools still checked out to you for the Data Center Operations team at GlacierPath Analytics.

Our records show:
- 1 Rack Mount Toolkit, checked out on 13.06.2026, originally due back on 21.06.2026
- 1 Fiber Optic Tester, checked out on 18.06.2026, originally due back on 04.07.2026

Both items are now outstanding beyond their original return dates. We’ve updated the return deadline to 07.07.2026 so there is still a short window to drop them off without any confusion on the schedule.

Please return both items to the Data Center equipment room, or if that’s easier, leave them with reception marked for Equipment Desk pickup. If either item is still actively needed for a live task, just reply with a quick note and we can confirm status before the new deadline.

Because the original due dates were missed, an administrative late charge is currently pending in the amount of USD 67. This is due by 15.07.2026. If the equipment has already been returned and the log has not yet been updated on our side, send me the handoff details and I’ll get it corrected.

Thanks for taking care of this as soon as you can.

Best regards,
Marta Zielinska
Equipment Coordinator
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
From: Flight Gear Control &lt;gear.control@blueorbitaviation.com&gt;
Subject: Reminder: upcoming return dates for borrowed flight equipment

Hello Valentina,

Just a quick reminder from Flight Gear Control at BlueOrbit Aviation regarding the equipment currently assigned to you for Flight Operations.

At the moment we still have the following on loan:
- 1 Noise-Canceling Headset, collected on 26.06.2026, due on 07.07.2026
- 1 Portable Weather Meter, collected on 27.06.2026, due on 20.07.2026

This is only a courtesy note ahead of the return dates so the handoff does not get missed in the middle of roster changes and prep work. When you’re finished with them, please bring the items back to the operations equipment counter on level 2, or leave them with the dispatch desk if you’re coming in between shifts.

If the headset is being used for a scheduled leg close to 07.07.2026, or if the weather meter is still needed for a field check, feel free to reply and we can note that on the log. Otherwise, no action is needed right away beyond planning the return by each listed date.

Many thanks,
Elena Marino
Flight Gear Control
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
From: Lab Assets Office &lt;labassets@cedarcrestphotonics.com&gt;
Subject: Follow-up on outstanding lab equipment return

Hello,

I’m writing on behalf of the Lab Assets Office at CedarCrest Photonics regarding several shared instruments currently still checked out by the Research group.

According to the checkout log, the following items remain unreturned:
- 1 Laser Power Meter, signed out on 11.06.2026, original return date 20.06.2026
- 1 Optical Bench Clamp Set, signed out on 15.06.2026, original return date 30.06.2026
- 1 Beam Alignment Goggles, signed out on 16.06.2026, original return date 03.07.2026

All three items are now beyond their initial due dates. We have recorded an updated return deadline of 15.07.2026. Please make arrangements to bring the equipment back to the optics equipment room by that date, or leave it at the main lab reception desk with a note for Lab Assets if a direct drop-off is inconvenient.

As this has moved into an overdue administrative status, a late charge of EUR 154.75 is currently pending. Payment is due by 21.07.2026. If the instruments were returned recently and this message crossed with the physical check-in, just send the handoff date and who received them so we can reconcile the record before finance closes the file.

If any of the items are tied up in an active bench setup and cannot reasonably be moved before 15.07.2026, please reply today with a short update. We mainly need visibility so other teams can plan around availability.

Thank you for your help.

Kind regards,
Sophie Barrett
Lab Assets Office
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
From: Clinical Equipment Services &lt;equipment@brightshorehealth.com&gt;
Subject: Reminder before return date - Portable Ultrasound Probe

Dear Nadia,

This is a friendly reminder from Clinical Equipment Services at BrightShore Health about one device currently checked out for use in Clinical Operations.

We have on file:
- 1 Portable Ultrasound Probe, picked up on 29.06.2026, with a scheduled return date of 11.07.2026

No immediate action is needed today, but please plan to send it back by 11.07.2026 once your team is finished with it. The easiest option is to return the probe to the clinical equipment window on the ground floor; if you are moving between rooms and cannot stop there directly, reception can also accept it in a labeled case for our staff to collect.

If there is an ongoing patient-use requirement that runs close to the return date, a quick reply is appreciated so we can note availability and avoid double-booking.

Thank you very much.

Sincerely,
Amina Rahal
Clinical Equipment Services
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
From: Maintenance Stores &lt;stores@ironweavefab.com&gt;
Subject: Extended return date for borrowed tools

Hi Carlos,

I’m reaching out from Maintenance Stores at IronWeave Fabrication about two tools still signed out under your name for the Maintenance team.

Current checkout record shows:
- 1 Torque Wrench Set, taken on 08.06.2026, originally due back on 26.06.2026
- 1 Laser Distance Meter, taken on 19.06.2026, originally due back on 02.07.2026

Both items are now beyond the original return dates, so I wanted to send a clear follow-up rather than let it sit in the system. We’ve added a return extension through 19.07.2026. Please have both tools brought back to the maintenance tool crib by then. If you’re on an off-shift, security at the south entrance can accept the case and log it for morning intake.

At this stage there is no late charge being applied. We’re treating this as a courtesy extension, mainly so inventory stays accurate and other crews can reserve the same tools if needed. If either item is still in use on a live repair or plant-floor check, just reply with a rough handback date and we’ll note it.

Appreciate your help getting this closed out.

Regards,
Tara Wilkes
Maintenance Stores Coordinator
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
Subject: Friendly reminder: upcoming return dates for conference equipment

Hi Yuki,

Just a quick note from Office Services at Riverstone LegalTech to remind you about two company items currently checked out under your name for the Office Services team.

According to our log, you borrowed the Conference Room Projector (1 unit) on 04.07.2026, and its return date is 06.07.2026. You also borrowed the Visitor Access Tablet (1 unit) on 02.07.2026, with a scheduled return date of 21.07.2026.

When you have a moment, could you please make arrangements to bring both items back by their listed dates? If the projector is still needed for internal meetings, that’s completely fine—just let us know before 06.07.2026 so we can update the equipment calendar and avoid any booking confusion for other teams.

For the tablet, there’s still some time before it needs to come back, but we wanted to send the reminder now since it is a shared front-desk device and tends to be reissued quickly.

Items can be dropped off at the Office Services counter on level 2, or handed to reception if you’re returning them outside the main desk hours. If anything has changed on your side, just reply here and we’ll sort it out.

Best regards,
Mina Clarke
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
From: Tools &amp; Site Assets &lt;assets@novaspaninfrastructure.com&gt;
Subject: Re: return follow-up for shared Engineering equipment

Hello,

I’m following up on several shared items still checked out to the Engineering group at NovaSpan Infrastructure. Our records show they have gone beyond the original return dates, so I wanted to send one consolidated note with the current return deadline and the admin charge attached.

The items are:

- Survey Laser Level, quantity 1 — borrowed on 07.06.2026, originally due back on 16.06.2026
- Site Access Key Set, quantity 1 — borrowed on 10.06.2026, originally due back on 27.06.2026
- Concrete Moisture Meter, quantity 1 — borrowed on 14.06.2026, originally due back on 01.07.2026

We’ve extended the return window for all three items until 24.07.2026. Please make sure they are brought back to the site equipment room, or handed to Facilities reception if no one from the assets desk is available when your runner arrives.

A late-use charge of USD 95 is currently pending on this checkout, with payment due by 12.07.2026. This is just the standard administrative fee applied to overdue shared tools and access hardware; no further action is needed beyond returning the items and routing the fee through the usual internal process.

If any of the above has already been sent back, please reply with the handoff details so we can reconcile the log. If one of the tools is still required on an active project, let us know as soon as possible and we can review availability.

Regards,
Caleb Dunn
Tools &amp; Site Assets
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
From: Production Equipment Room &lt;gearroom@wildfernstudios.com&gt;
Subject: Shotgun mic and charger return reminder

Hi Anika,

Hope your week’s going smoothly. I’m sending a quick equipment reminder from WildFern Studios regarding two items currently signed out for Media Production use.

Here’s what we have on file:

- Shotgun Microphone, 1 unit — checked out on 03.07.2026, due on 05.07.2026
- Camera Battery Charger, 1 unit — checked out on 01.07.2026, due on 16.07.2026

Could you please return each item by its listed date to the production equipment room? If you’re wrapping a shoot and can only get it back after studio hours, reception can hold the drop-off for us as long as the items are clearly labeled.

Mainly flagging the mic because it’s part of a shared audio kit and may be needed for another booking soon. The charger still has a bit more runway, but we wanted to include it in the same note so nothing gets missed.

If either piece is still needed for an active project, just reply before the due date and we’ll check whether we can keep it assigned a bit longer.

Thanks a lot,
Nora Bell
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
From: Lab Asset Control &lt;labassets@purelatticechem.com&gt;
Subject: Follow-up on outstanding lab items and revised return date

Dear Kwame,

I’m reaching out from Lab Asset Control at PureLattice Chem regarding two items still checked out for Quality Control. Both are now beyond their original return dates, so this message is to confirm the updated deadline and the associated charge on the account.

The outstanding items are as follows:

- Digital pH Meter, quantity 1 — borrowed on 18.06.2026, originally due on 23.06.2026
- Sample Transport Case, quantity 1 — borrowed on 19.06.2026, originally due on 04.07.2026

We have extended the return deadline to 26.07.2026. Please return both items to the lab issue window, or leave them with main reception in a sealed handoff bag if you are returning them after standard lab support hours.

There is also a pending late charge of EUR 58.25 connected with this checkout. Payment is due by 20.07.2026. This is being handled as a routine administrative matter for retained shared equipment, especially for calibrated and trackable lab assets.

If the pH meter is currently in use for an open testing run, or if the transport case is tied to sample movement that has not yet closed out, please reply with a short status update. That will help us coordinate inventory and avoid duplicate follow-ups.

Thank you for taking care of this.

Kind regards,
Leah Morgan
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
Subject: Reminder before boardroom speakerphone return date

Hi Elena,

This is a friendly reminder from Corporate Services at CloudHarbor Finance about the Boardroom Speakerphone currently signed out on your side.

Our checkout record shows 1 Boardroom Speakerphone borrowed on 28.06.2026, with its return date set for 13.07.2026. As this is shared meeting equipment used across executive spaces, please arrange to return it to the Corporate Services desk by that date, or leave it with reception if you’re between meetings and need a quicker handoff.

I’m sending this a little ahead of time because the unit is frequently rebooked for internal calls and board prep sessions, and we try to keep turnaround clean for the next team using it.

If you still need it beyond 13.07.2026, please let us know before then and we’ll check availability.

Many thanks,
Jordan Hale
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
From: Equipment Control &lt;equipmentdesk@tundrasignalnetworks.com&gt;
Subject: Return reminder for network tools currently checked out

Hello,

I’m following up from the equipment desk at Tundra Signal Networks regarding a few items still signed out to the Support team.

Our records show the following company equipment remains out:
- 1 Network Cable Tester, checked out on 09.06.2026, originally due back on 22.06.2026
- 1 Portable Router, checked out on 12.06.2026, originally due back on 25.06.2026
- 1 Fiber Cleaning Kit, checked out on 21.06.2026, originally due back on 03.07.2026

As of today these return dates have been missed, so I wanted to send a quick reminder and confirm the revised return deadline we have on file: 13.07.2026.

Please have the items dropped off with the equipment room on or before that date. If someone on the Support side is still actively using them for a field issue or rack work, that’s okay, just send us a short reply so we can note it properly and avoid unnecessary follow-ups.

At the moment, no late fee is being applied. We’ve treated the 13.07.2026 date as a courtesy extension so the team has time to wrap up whatever work is still open.

If the gear has already been returned, there’s a chance the handoff just hasn’t been logged yet. In that case, please let us know roughly when it was dropped off and to whom, and we’ll reconcile it here.

Thanks for taking care of this.

Best,
Lena Morris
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
Subject: Quick reminder: AV items due back this month

Hi Ravi,

Just a friendly note from the AV/assets side at EverGlen Hospitality about two items currently checked out for the Events team.

Here’s what I have listed:
- 1 Portable PA Speaker, taken on 02.07.2026, due on 08.07.2026
- 1 Wireless Presentation Clicker, taken on 01.07.2026, due on 19.07.2026

If you’re finished with the speaker first, feel free to return that separately rather than waiting to bring both back together. The easiest drop-off point is reception on the ground floor, and they’ll route it to us, or you can bring the equipment directly to the AV cupboard if you’re already in the building.

No action needed beyond returning each item by its date, but I wanted to send the reminder now so it doesn’t get buried once event setup starts moving fast. If either piece is tied to a scheduled function that runs right up to the due day, just reply and let me know.

Thanks for helping us keep the shared kit moving.

Best regards,
Clare Jennings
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
From: Field Equipment Coordinator &lt;equipment@opalridgearchitects.com&gt;
Subject: Re: laser measuring device return and admin charge

Hello Mariana,

I’m writing with a follow-up from the field equipment side at OpalRidge Architects regarding the Laser Measuring Device currently assigned to you in the Site Planning group.

The log shows:
- 1 Laser Measuring Device checked out on 17.06.2026
- original return date: 29.06.2026

Because the original date has now passed, the file was updated with an extended return deadline of 10.07.2026. Please make sure the device is returned to the equipment room by that date, or handed to reception in a padded case if you are coming back from site and can’t get to us before close.

There is also an administrative late charge on the record for this checkout in the amount of USD 133. Payment is due by 22.07.2026. This is just the standard charge generated for equipment kept beyond the initial loan window; no additional action is needed beyond arranging the return and clearing that balance by the due date.

If the device has already been dropped off, please reply with the handoff date so I can verify the intake entry. We occasionally see a delay between reception receiving field gear and the actual scan-in on our side.

Also, if there was an active site survey or measurement run that required the extension, a short note back is helpful for our records.

Thank you,
Evan Rowe
Field Equipment Coordinator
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
Subject: Upcoming return dates for shared field equipment

Hello,

Sending a quick reminder from Tools &amp; Fleet Support at SunVault Solar for the Operations group about two shared items that are still on loan.

Current checkout details:
- 1 Clamp Meter, signed out on 25.06.2026, due on 09.07.2026
- 1 Panel Inspection Drone, signed out on 26.06.2026, due on 24.07.2026

Nothing urgent beyond normal return planning, but we like to flag these ahead of time so crews can coordinate handoff between site visits and avoid a last-minute scramble. If the Clamp Meter finishes its run before the drone does, please return it separately rather than holding both items until the later date.

For returns, the easiest option is the equipment cage at the main yard. If someone is coming in after hours, reception can also accept the case and battery set for the drone as long as everything is labeled.

Please make sure all accessories come back with each unit, especially charger leads and protective cases where applicable. If the drone is still being used for array checks close to 24.07.2026, just reply to this mailbox and let us know the plan.

Appreciate the help.

Regards,
Marta Ellis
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
From: Warehouse Tech Checkout &lt;assetcontrol@granitemaplogistics.com&gt;
Subject: Reminder: outstanding scanner/tablet return and fee notice

Hi Fatima,

I’m following up from Warehouse Tech Checkout at GraniteMap Logistics about a few devices still signed out under your name for work in Warehouse Systems.

According to the checkout log, the following items are still out:
- 2 Barcode Scanners, checked out on 20.06.2026, originally due back on 28.06.2026
- 1 Inventory Tablet, checked out on 21.06.2026, originally due back on 04.07.2026

Those original return dates have now been missed, and the revised deadline on the record is 17.07.2026. Please return the equipment to the warehouse tech window by that date. If you’re on a shift where that’s awkward, security at reception can accept the devices in a labeled tote and we’ll collect them first thing the next morning.

There is also a late charge currently open for this checkout: $28, with payment due by 10.07.2026. This is just the standard admin fee attached to extended equipment holds. If Finance has already processed it, no problem—just send over a quick note and we’ll confirm.

If one or both scanners have already been passed back to another lead or left at a packing station, please let me know where they landed so I can track them down before the record is escalated again. Same goes for the tablet.

Thanks in advance for sorting it out.

Best,
Jordan Hale
Warehouse Tech Checkout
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
From: Equipment Control &lt;equipment.control@polarstreamlabs.com&gt;
Subject: Reminder: upcoming return dates for lab equipment

Hi Marek,

Just a quick note from Equipment Control at PolarStream Labs regarding the items currently signed out to you for the Prototype Testing team.

Our records show the following:
- 1 Environmental Data Logger, checked out on 30.06.2026, with a return date of 15.07.2026
- 1 Precision Scale, checked out on 01.07.2026, with a return date of 22.07.2026

Nothing urgent yet, but we wanted to send a reminder ahead of the return dates so the handoff does not get missed in the middle of test work. If you are finished with either item earlier, feel free to bring it back sooner.

Please return both items to the lab equipment room on the ground floor, or hand them to the equipment desk if the room is closed when you stop by. If either tool is still needed beyond the dates above, send us a quick reply before the due date and we can check availability.

Thanks for helping us keep shared gear moving between teams.

Best regards,
Equipment Control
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
From: Office Equipment Desk &lt;equipmentdesk@vertexlaneconsulting.com&gt;
Subject: Re: return of projector and webcam

Hello Lucía,

I’m following up from the Office Equipment Desk at VertexLane Consulting about two items still out with the Training group.

We have:
- 1 Training Room Projector, collected on 18.06.2026, originally due back on 27.06.2026
- 1 HD Webcam, collected on 22.06.2026, originally due back on 01.07.2026

Both items are now beyond the original return dates. We’ve noted an extension and can hold the file open until 08.07.2026, so please return them by then to reception or directly to the A/V cabinet on level 2. As a courtesy, no charge is being applied at this time.

If the projector or webcam has already been dropped off, just ignore this message and we’ll update the log on our side. If not, a quick reply with the expected drop-off time would really help us plan the next booking.

Thanks in advance,
Office Equipment Desk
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
From: Property Access Administration &lt;access.admin@mistyharborhotels.com&gt;
Subject: Reminder to return key programmer

Hello,

This is a friendly reminder from Property Access Administration at Misty Harbor Hotels regarding the Master Room Key Programmer currently checked out within the Facilities team.

According to our log, 1 Master Room Key Programmer was taken on 24.06.2026 and is scheduled to be returned on 06.07.2026. Since that date is coming up, please make arrangements to send it back to the main maintenance office or leave it with front desk management in a sealed case if that is easier for your shift coverage.

We are sending these notices a little ahead of time because the programmer is shared across several properties and usually gets requested quickly. If someone on your side still needs it after 06.07.2026, please let us know before then so we can coordinate usage.

Many thanks,
Property Access Administration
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
From: Tooling &amp; Asset Coordination &lt;asset.coordination@quantummillmanufacturing.com&gt;
Subject: Follow-up on outstanding metrology tools and applied late fee

Dear Chen,

I’m writing from Tooling &amp; Asset Coordination at QuantumMill Manufacturing regarding two metrology items issued for use by the Production Engineering team that remain unreturned.

The outstanding equipment is listed below:
- 1 Digital Caliper Set, checked out on 16.06.2026, originally due on 19.06.2026
- 1 Surface Roughness Tester, checked out on 18.06.2026, originally due on 02.07.2026

Both items are now beyond their original return dates. Per the latest update on the equipment log, the revised deadline for return is 12.07.2026. Please arrange to bring both items back to the central tool crib as soon as possible, or hand them to the metrology counter if that is more convenient during your shift.

Please also note that a late charge has now been posted in the amount of EUR 177.40. Payment is due by 18.07.2026. This charge is tied to the delayed return status already recorded on the account and will be cleared or adjusted only if there is an internal correction needed in the checkout history.

If the tools have already been returned, reply with the drop-off date and who received them so we can reconcile the record quickly. Otherwise, please confirm when we should expect them back.

Regards,
Tooling &amp; Asset Coordination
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
From: Biomedical Asset Office &lt;assetoffice@harborlinemedical.com&gt;
Subject: Upcoming return reminder for test equipment

Hi Isabella,

Sending a quick advance reminder from the Biomedical Asset Office at HarborLine Medical for a couple of items currently assigned to you in Biomedical Engineering.

Here’s what we have on file:
- 1 ECG Monitor Cable Set, signed out on 27.06.2026, due back on 17.07.2026
- 1 Infusion Pump Tester, signed out on 29.06.2026, due back on 20.07.2026

Both return dates are still coming up, so there’s nothing else needed right now apart from planning the hand-back by those dates. When ready, you can drop the equipment at the device support bench in the clinical engineering area, or leave it with reception in a labeled case if you are moving between sites.

If your validation work will continue past 17.07.2026 or 20.07.2026, please let us know before the relevant date so we can check whether an extension is possible without affecting other bookings.

Appreciate it,
Biomedical Asset Office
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
Subject: Return reminder for maintenance tools currently checked out

Hi Samuel,

I’m following up from Equipment Control at Aether PrintWorks regarding a few items still signed out to you for the Press Maintenance team.

Our log shows the following:
- Color Densitometer, qty 1 — checked out on 12.06.2026, originally due back on 26.06.2026
- Plate Alignment Tool, qty 1 — checked out on 15.06.2026, originally due back on 30.06.2026
- Maintenance Access Key, qty 1 — checked out on 19.06.2026, originally due back on 03.07.2026

These return dates have now passed, so I wanted to send a quick reminder and confirm the updated return deadline we have on file: 22.07.2026.

Please drop all three items back to the maintenance equipment room when you’re finished with them, or let us know if any of them need to stay in use a little longer for an active press job. At the moment, we’ve noted this as an extension and no late charge is being added for now.

If the access key has already been handed back separately, just reply and I’ll update the record on my end.

Thanks for taking a look at this when you have a moment.

Best,
Marta Ezenwa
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
Subject: Friendly reminder: a couple of shared items due back soon

Hello,

Just sending a quick note from the IT Asset Desk at Brookfield Learning for the IT group mailbox about two shared items that are still out and coming up for return.

According to our checkout sheet, these are the items:
- Chromebook Charger Cart Key, qty 1 — picked up on 01.07.2026 and due back on 10.07.2026
- Classroom Projector Remote, qty 1 — picked up on 03.07.2026 and due back on 18.07.2026

When they’re no longer needed, please return them to the IT desk at the main office so we can put them back into circulation for classroom use. If someone on the team has them in a drawer or has already passed them to another staff member, a quick reply is enough and we can update the tracker.

No action needed beyond returning them by the listed dates, but I wanted to give you a heads-up before those dates come up.

Thank you,
Nina Cho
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
From: Flight Assets Office &lt;assets@skyquarrydrones.com&gt;
Subject: Re: return of battery packs and balancing kit

Hi Noah,

I’m writing from the Flight Assets Office at SkyQuarry Drones with a follow-up on equipment still checked out to you from the Flight Testing side.

We currently show:
- Drone Battery Pack, qty 2 — checked out on 11.06.2026, with the original return date of 20.06.2026
- Propeller Balancing Kit, qty 1 — checked out on 14.06.2026, with the original return date of 24.06.2026

Both return dates are now behind us. Per the extension already noted in our log, the revised deadline to bring everything back is 09.07.2026.

Please return the battery packs and balancing kit to the equipment cage in the test hangar by that date. If one of the battery packs has been moved into another bench set or reassigned during a test cycle, just let me know so we can sort the location out before we close the record.

Also, an administrative late charge is currently attached to this checkout: USD 49.99, payable by 11.07.2026. This is simply to keep our asset records aligned; no further action is needed beyond returning the equipment and routing the payment through the normal internal process.

If you expect a delay, reply before the 9th and we’ll review it.

Regards,
Elena Park
Flight Assets Office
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

Hope you’re well. I’m sending a quick reminder from Office Services at AmberRoute Legal about two items currently checked out for use within Office Administration.

Our record shows:
- Document Scanner, qty 1 — collected on 28.06.2026, due on 05.07.2026
- Portable Monitor, qty 1 — collected on 30.06.2026, due on 25.07.2026

There’s nothing urgent here; this is just a courtesy note so the dates don’t sneak up on anyone. When you’re done with the scanner, please bring it back to reception, and the monitor can be returned there as well once it’s no longer needed.

If either item is still being used for an active matter close to its return date, feel free to message us before the date listed and we can check availability on our side. For now, we just wanted to make sure the schedule was visible.

Many thanks,
Clare Benson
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
From: Field Equipment Desk &lt;equipment@cedartrailgeoservices.com&gt;
Subject: Return follow-up for field gear and associated charge

Hello,

This is a follow-up from the Field Equipment Desk at CedarTrail GeoServices regarding gear currently still out under the Field Operations team mailbox.

We have the following items listed as not yet returned:
- Soil Sampling Auger, qty 1 — checked out on 08.06.2026, original due date 23.06.2026
- Handheld GIS Receiver, qty 1 — checked out on 13.06.2026, original due date 02.07.2026
- Survey Tripod, qty 1 — checked out on 14.06.2026, original due date 27.06.2026

Since those dates have passed, the file has been updated with an extended return deadline of 16.07.2026. Please have the auger, GIS receiver, and tripod brought back to the field equipment room by that date, cleaned down as usual if they came back from an active site.

Please also note that a late-use charge of $111 is currently open on this checkout and should be settled by 14.07.2026. This is a standard administrative charge tied to the delayed return window, nothing unusual, but we do need it cleared in the normal timeframe.

If any of the items are already back in the yard, with calibration, or sitting in a truck assigned to another crew, reply with that detail and we’ll verify before making further updates.

Appreciate your help.

Kind regards,
Tessa Rowe
Field Equipment Desk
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
Subject: Reminder: upcoming return dates for test equipment

Hi Mateo,

Just sending a quick reminder from ClearBrook RetailTech about two items still checked out for the Store Systems team.

According to our log, you collected the POS Terminal Tester on 02.07.2026, and that unit is due back on 07.07.2026. You also signed out one Barcode Printer on 29.06.2026, with a return date of 13.07.2026.

Could you please make sure both are returned by their respective due dates? If you still need one of them for store validation work, let us know before the date comes up and we can check availability on our side.

For return, you can drop the equipment at the Retail Systems equipment desk on level 2, or leave it with the front reception team if you’re coming by after hours. If anything has already been handed back and our list just hasn’t caught up yet, feel free to ignore this note.

A quick summary below, just to keep it easy:
- POS Terminal Tester — borrowed 02.07.2026 — due 07.07.2026
- Barcode Printer — borrowed 29.06.2026 — due 13.07.2026

Thanks for helping us keep the shared kit moving.

Best,
Nina Foster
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

I’m following up regarding the Frostline Biologics equipment currently still out with the Sample Management group.

Our records show the Cryogenic Sample Rack was taken on 10.06.2026 and was originally scheduled back on 21.06.2026. The Temperature Probe was checked out on 12.06.2026 and its original return date was 04.07.2026. Since both dates have now passed, I’ve updated the return window on our side.

Please have both items returned no later than 25.07.2026.

At the moment, we are not adding any charge for the delay; this is being treated as an extension so the equipment can be closed out cleanly. If there is an issue meeting 25.07.2026, please reply before then so we can note the reason and avoid the usual back-and-forth with inventory reconciliation.

For drop-off, you can bring the rack and probe back to Lab Asset Control in the support room beside cold storage, or leave them with the main lab reception team if you are returning them outside the core handover window.

For clarity, the items are:
- 1 Cryogenic Sample Rack — borrowed 10.06.2026 — original due date 21.06.2026
- 1 Temperature Probe — borrowed 12.06.2026 — original due date 04.07.2026

Thanks for taking care of this. Much appreciated.

Kind regards,
Elena Brooks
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
From: Ground Equipment Control &lt;equipment.control@maplecrestaviation.com&gt;
Subject: Upcoming return reminder for airside equipment

Hello,

This is a reminder from MapleCrest Aviation about a couple of shared items currently signed out for the Operations team.

We have one Ramp Radio listed as collected on 26.06.2026, with its return due on 08.07.2026. We also have one Aircraft Towbar Pin Set recorded as taken on 27.06.2026, and that set is due back on 19.07.2026.

Neither item needs immediate action today if still in active use, but please plan to send them back by the dates above so we can keep the airside pool available for the next shift rotations and maintenance requests. If the radio or pin set is being passed between crews, a quick reply with the current holder would also help us keep our register accurate.

Returns can be made directly to Ground Equipment Control at the operations cage, or left with dispatch at reception for logging if someone is dropping them off after the main desk closes.

Summary for convenience:
- Ramp Radio — borrowed 26.06.2026 — due 08.07.2026
- Aircraft Towbar Pin Set — borrowed 27.06.2026 — due 19.07.2026

Thanks in advance for your help keeping track of shared equipment.

Regards,
Lewis Grant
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
From: Plant &amp; Tools Administration &lt;toolsadmin@bricklanecivils.com&gt;
Subject: Follow-up: outstanding site equipment return and admin fee

Dear Zanele,

I’m writing from BrickLane Civils regarding two items still checked out under Site Operations that have not yet been returned.

The first is a Rebar Locator, borrowed on 09.06.2026, which was originally due back on 18.06.2026. The second is a Site Radio Charger, borrowed on 11.06.2026, originally due on 01.07.2026. As both return dates have now passed, we have extended the hand-in deadline to 21.07.2026 to allow time for return and booking back into stores.

Please arrange for both items to be sent back to the tools room by 21.07.2026. If returning from site, they can also be left with depot reception for same-day intake, provided they are clearly marked with your name.

Please also note that an administrative late charge of USD 73.60 is now showing against this checkout. Payment is due by 23.07.2026. This is simply the standard shared-equipment charge applied after the original due dates lapse; it is not a disciplinary matter. Once the items are back, we will close the equipment record, but the fee will still need to be settled by the due date listed above.

For ease of reference:
- Rebar Locator — borrowed 09.06.2026 — original due 18.06.2026
- Site Radio Charger — borrowed 11.06.2026 — original due 01.07.2026
- Revised hand-in deadline for both items: 21.07.2026
- Admin fee due: USD 73.60 by 23.07.2026

If anything here needs correcting, please reply and we’ll review it.

Kind regards,
Marisa Cole
Plant &amp; Tools Administration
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
Subject: Reminder before upcoming gear return dates

Hi Jin,

A note from TidalWave Events on a few AV items currently signed out for the AV Services team.

We have one Wireless Receiver Rack recorded as collected on 03.07.2026, and that unit is due on 06.07.2026. We also have two Stage Intercom Beltpacks checked out on 02.07.2026, with return due on 15.07.2026.

When you’re finished with the show pack, please send everything back to the AV cage so we can prep it for the next booking. If it’s easier, reception can accept the handoff and we’ll collect it from there, just please make sure the beltpacks are labeled as a pair.

For convenience:
- 1 Wireless Receiver Rack — borrowed 03.07.2026 — due 06.07.2026
- 2 Stage Intercom Beltpacks — borrowed 02.07.2026 — due 15.07.2026

If one of these dates needs adjusting because of an event turnaround, let me know before the return date arrives and I’ll see what we can do.

Thanks,
Rhea Collins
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
Subject: Return reminder and updated deadline for checked-out maintenance tools

Hello,

I’m following up from Tool Crib &amp; Facilities at StoneBranch Foundry regarding a few items still checked out by the Maintenance team. Our log shows the following company equipment has not yet been returned:

- 1 Infrared Thermometer, borrowed on 07.06.2026, originally due back on 19.06.2026
- 1 Bearing Puller Set, borrowed on 13.06.2026, originally due back on 28.06.2026
- 1 Lockout Tagout Kit, borrowed on 16.06.2026, originally due back on 04.07.2026

All three are now beyond the original return dates. Per the extension already noted on our side, please arrange to return the full set no later than 11.07.2026.

Because the items remained out past the scheduled dates, an administrative late charge is currently pending in the amount of USD 144. That amount is due by 13.07.2026. If the equipment has already been dropped off and our register simply hasn’t been updated yet, please reply and let us know so we can correct it before anything further is processed.

Please return the items to the equipment room next to the maintenance stores counter during regular shift hours. If anything is still in active use for a shutdown, inspection, or urgent repair job, just send a quick note back today so we can document it properly and avoid confusion.

Thank you for taking care of this.

Regards,
Marta Ellis
Tool Crib &amp; Facilities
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
From: Office Services &lt;avdesk@ivorypeakconsulting.com&gt;
Subject: Quick reminder: projector return on 07.07.2026

Hi Camila,

Just a quick note from Office Services at IvoryPeak Consulting for the Client Services team.

We have one Portable Projector still checked out under your name. Our record shows it was picked up on 04.07.2026 and is due back on 07.07.2026. If you’re finished with it sooner, feel free to drop it off earlier, but otherwise please return it by the due date so we can release it for the next booking.

You can leave it with reception on the 2nd floor or bring it directly to the AV cabinet beside the main meeting rooms. If the projector is being used for a client session that runs close to end of day, a short reply is enough so we know when to expect it back.

Thanks for helping us keep the shared equipment moving.

Best,
Nina Cole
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
Subject: Re: updated return date for terminal equipment

Dear Omar,

I’m writing from Asset Control at Nebula CargoTech regarding two items still assigned to you in Terminal Systems.

According to our checkout records, the following equipment remains out:

- 1 Container Seal Reader, borrowed on 17.06.2026, with an original return date of 22.06.2026
- 1 Yard Access Transponder, borrowed on 20.06.2026, with an original return date of 03.07.2026

Both items are now beyond their initial due dates. We have recorded an extension on this case, and the revised deadline for returning both items is 24.07.2026.

At the moment, no late charge is being applied. This extension is being treated as a courtesy while the equipment is still needed operationally, so please try to have both pieces returned by the updated date or let us know before then if there is a continued site requirement.

Return can be made to the terminal equipment cage at the south operations desk. If the transponder is still attached to an active yard vehicle or the seal reader is being used on a current shift handover, a brief reply with timing is perfectly fine.

Please also make sure the items come back with any associated case, charger, or tag issued at pickup, if applicable.

Thanks in advance for closing this out.

Kind regards,
Elena Price
Asset Control Coordinator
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
From: Lab Asset Control &lt;equipment.control@emeraldshorepharma.com&gt;
Subject: Upcoming return dates for shared lab equipment

Hello,

A quick reminder from Lab Asset Control at EmeraldShore Pharma for the Lab group about two shared instruments currently checked out.

Our records show:

- 1 Tablet Hardness Tester, borrowed on 01.07.2026, due on 09.07.2026
- 1 Analytical Balance Weight Set, borrowed on 30.06.2026, due on 23.07.2026

Nothing urgent at this stage, but we wanted to send the note ahead of time so the return dates are visible and there’s time to plan around bench work or validation schedules. Please return each item to the controlled equipment room once it is no longer needed, and in any case by the date listed for that item.

For the weight set, please make sure all pieces are back in the labeled case before drop-off. For the hardness tester, if it was moved between rooms, a quick heads-up on where it was last used is always helpful for intake.

You can bring both items to the receiving counter inside the lab equipment room during standard working hours. If one of the dates needs to be reviewed because the instrument is tied to an ongoing run, just reply before the due date and we can look at availability.

Many thanks,
Sophie Green
Lab Asset Control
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
From: Field Equipment Office &lt;fieldassets@horizonrailsystems.com&gt;
Subject: FW: return of inspection equipment and outstanding charge

Dear Petra,

I’m reaching out from the Field Equipment Office at Horizon Rail Systems regarding two items still on loan to you for Track Inspection work.

The current record shows:

- 1 Ultrasonic Rail Flaw Detector, borrowed on 06.06.2026, originally due back on 20.06.2026
- 1 Track Gauge, borrowed on 15.06.2026, originally due back on 01.07.2026

Both items are now beyond the original scheduled return dates. An updated deadline has been placed on the loan, and we need both items returned by 14.07.2026.

Please also note that a late charge of EUR 190 has been applied to this case in line with equipment retention rules for high-demand field instruments. The amount is payable by 20.07.2026. If the gear has already been handed back but has not yet been booked in by our side, please send a quick confirmation so we can review the charge before the due date.

When returning the equipment, please drop it at the field equipment room at the depot and make sure the flaw detector case, accessories, and the gauge are all included together. If either item is still out on an active line check, reply with the site and expected handover time as soon as possible.

Appreciate your help getting this closed.

Sincerely,
Martin Hale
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
