# Dataset Report

- Cases: **70**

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
| `pWorkFromHome` | `0.3` |
| `pOpenEndedSickness` | `0.3` |
| `pVeryLongAbsence` | `0.1` |
| `pPartialAbsenceDay` | `0.15` |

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@northforgeanalytics.com
From: aisha.khan@northforgeanalytics.com
Subject: Sick leave notification: 05.07.2026 to 07.07.2026

Hello HR team,

I’m writing to let you know that I’m unwell and will need to take sick leave starting on 05.07.2026. At the moment, I expect to be off through 07.07.2026 and plan to return after that, provided I’ve recovered as expected.

I won’t be able to work during this period and will be fully absent from my normal duties. If anything changes with the expected return date, I will update you as soon as possible.

Please record this as sick leave for the dates above. Let me know if you need anything further from me.

Kind regards,
Aisha Khan</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@northforgeanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@northforgeanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emily.carter@lumenharbor.io
From: hiro.tanaka@lumenharbor.io
Subject: Re: Working remotely today due to illness

Hi Emily,

Just a quick note to let you know that I’m not feeling well today, 05/07/2026. I’m planning to stay home and work remotely rather than come into the office.

For now I’m treating this as a one-day situation, but I’m not fully sure yet, so I’ll keep you posted if I need additional time or if anything changes tomorrow. I should still be reachable by email and Slack, and I’ll do my best to keep up with priority items from home.

Thanks for understanding.

Best,
Hiro Tanaka</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@lumenharbor.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emily Carter&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emily.carter@lumenharbor.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@cedarquillmedia.com
From: sofia.petrov@cedarquillmedia.com
Subject: Sick leave for part of the day on 05 Jul

Hello People Ops,

I wanted to let you know that I’m unwell and will need to be out sick for part of today, 05 Jul. I’ll be absent from 08:30 until 12:30, and I expect to be back and available again after that time.

This is only a partial-day absence rather than a full sick day, so please record it for the morning portion only. I don’t currently expect this to continue beyond today.

Please let me know if there’s anything else you need from me.

Thank you,
Sofia Petrov</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Petrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.petrov@cedarquillmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@cedarquillmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: laura.bennett@auroragrid.com
From: kwame.mensah@auroragrid.com
Subject: Sick leave 05.07.2026–10.07.2026

Dear Laura,

I’m writing to inform you that I have been signed off sick and will be absent from work from 05.07.2026 through 10.07.2026. Based on the current guidance, I expect to return after 10.07.2026, assuming recovery goes as planned.

I will not be working during this period, so please mark me as on sick leave for those dates. I have already provided the doctor’s note covering this absence.

I’ll make sure any urgent handover points are covered as best as possible before I fully disconnect, but after that I may not be reachable regularly while I recover. If there are any administrative steps you need me to complete, please let me know and I’ll respond when I’m able.

Thank you for your understanding.

Best regards,
Kwame Mensah</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Mensah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;kwame.mensah@auroragrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Laura Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;laura.bennett@auroragrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@silverpinehealth.com
From: lucia.romano@silverpinehealth.com
Subject: Remote work due to illness, 5th of July to 8th of July

Hello Management team,

I wanted to let you know that I’m currently unwell and, starting 5th of July, I will not be coming into the office. I expect this to continue through 8th of July.

During this period, I will be working remotely rather than taking full time away, as I should still be able to manage my responsibilities from home while recovering. I may be a little slower than usual, but I do expect to remain available online and continue handling priority work.

As the period runs for several days, if any additional documentation is required later, I can provide it once I’ve had a chance to sort it out. For now, I wanted to make sure the dates and work arrangement were communicated clearly.

Please let me know if you need me to notify anyone else directly.

Kind regards,
Lucia Romano</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Romano&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.romano@silverpinehealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@silverpinehealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@skylattice.com
From: Jonas Fischer &lt;jonas.fischer@skylattice.com&gt;
Subject: Sick leave / remote work from 05.07.2026 to 11.07.2026

Hello Management Team,

I’m writing to let you know that I am unwell and will need to be on sick leave starting 05.07.2026. At this stage, I expect the period to run through 11.07.2026.

I will not be coming into the office during these days, but I should still be able to work remotely where possible. I may be a bit slower than usual depending on how I’m feeling, though I will keep an eye on urgent items and respond as I can.

As the period is several days long, I can provide a medical certificate afterward if required by policy.

Please record my absence accordingly for the above dates. If anything changes, especially regarding the expected end date, I’ll send an update.

Thank you for your understanding.

Best regards,
Jonas Fischer
jonas.fischer@skylattice.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Fischer&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.fischer@skylattice.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@skylattice.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ryan.kelly@deepmarble.com
From: Salma Bouraoui &lt;salma.bouraoui@deepmarble.com&gt;
Subject: Out sick today

Hi Ryan,

I wanted to let you know that I’m sick and won’t be able to work starting today, 05/07/2026. I don’t yet know how long I’ll be out, so for now this is open-ended, but I’ll keep you posted as soon as I know more after I’ve had a bit of time to rest and see how things develop.

I won’t be working from home today or during this period. I’ve already attached my doctor’s note so you have it on file from the start.

Sorry for the short notice. If you need anything urgent from my side before I go fully offline, please text me and I’ll try to point you in the right direction if I can.

Thanks,
Salma Bouraoui</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Salma Bouraoui&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;salma.bouraoui@deepmarble.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Kelly&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.kelly@deepmarble.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@bloomforgehealth.com
From: Andrei Ionescu &lt;andrei.ionescu@bloomforgehealth.com&gt;
Subject: Sick leave notice for 5th of July to 7th of July

Hello HR Team,

Please accept this email as notice that I am ill and will be absent from work from 5th of July 2026 through 7th of July 2026 inclusive.

At the moment, I expect to return after that period if my recovery goes as planned. I will not be working during these dates and I do not currently have any additional documentation to submit. Since this is only a short absence, I understand that may be sufficient, but please let me know if you need anything else recorded on my side.

I’ve informed the relevant colleagues about immediate handover points so there should be no outstanding confusion while I’m away.

Many thanks for updating my records.

Kind regards,
Andrei Ionescu
andrei.ionescu@bloomforgehealth.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Andrei Ionescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrei.ionescu@bloomforgehealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@bloomforgehealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: julia.simmons@seabrightventures.com
From: Chinelo Eze &lt;chinelo.eze@seabrightventures.com&gt;
Subject: Re: Sick leave 05.07.2026 - 08.07.2026

Dear Julia,

I’m writing to inform you that I am currently unwell and will need to take sick leave starting on 05.07.2026. My doctor has advised rest, and I expect to be away through 08.07.2026.

I will not be available for work during this period and won’t be logging in from home. To make the process easier, I’ve already provided the doctor’s note covering these dates.

I have done a quick handover of the most immediate items and flagged anything time-sensitive before stepping away, so there should be enough visibility for the team while I’m out. If my recovery takes longer than expected, I will send you an update as soon as possible, but at the moment I’m hoping to be back after the 8th.

Apologies for the inconvenience and thank you for your understanding.

Best,
Chinelo Eze</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Chinelo Eze&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;chinelo.eze@seabrightventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Julia Simmons&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;julia.simmons@seabrightventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@forgehollow.com
From: Takumi Watanabe &lt;takumi.watanabe@forgehollow.com&gt;
Subject: Sick leave notice for 05/07 and 06/07 - working remotely

Hello People Ops,

I wanted to notify you that I’m unwell and will be on sick leave from 05/07/2026 to 06/07/2026.

I will not come into the office on those two days. That said, I expect to remain available remotely and continue working from home during this period as much as my condition reasonably allows. If anything urgent comes up, email is probably the best way to reach me, and I’ll respond as soon as I can.

At this point I’m expecting the absence to end on 06/07, with a return to normal working arrangements after that. As this is a short period, I’m not attaching any additional paperwork right now.

Please update the records accordingly.

Kind regards,
Takumi Watanabe
どうぞよろしくお願いします</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Takumi Watanabe&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;takumi.watanabe@forgehollow.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@forgehollow.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: david.powell@sunmeadowretail.com
From: helena.sousa@sunmeadowretail.com
Subject: Sick leave from 05.07.2026 to 10.07.2026

Dear David,

I’m writing to let you know that I am unwell and will be on sick leave starting 05.07.2026. My doctor has advised me to rest, and I currently expect to be away through 10.07.2026.

I will not be working remotely during this period and won’t be available for normal duties. I have attached my doctor’s note for the absence so the records can be updated accordingly.

If anything changes with my recovery or expected return date, I will let you know as soon as possible. Thank you for your understanding.

Kind regards,
Helena Sousa</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Helena Sousa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.sousa@sunmeadowretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;David Powell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;david.powell@sunmeadowretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@trailspire.com
From: yusuf.demir@trailspire.com
Subject: Sick leave notification

Hello HR team,

I wanted to inform you that I am off sick from 05/07/2026 and expect to return after 07/07/2026, assuming I recover as planned. I’m not fit to work during these days, so I will be fully absent and offline.

At this point I don’t have any additional documentation to send, but I wanted to make sure the absence was reported promptly and recorded correctly.

Please let me know if you need anything further from me once I’m back.

Best regards,
Yusuf Demir</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Yusuf Demir&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;yusuf.demir@trailspire.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@trailspire.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: abigail.cox@larkstoneit.com
From: mina.rahman@larkstoneit.com
Subject: Remote working while unwell - 5th of July to 12th of July

Dear Abigail,

I wanted to let you know that I’m currently unwell, starting from 5th of July, but I expect to be able to continue working remotely during this period rather than come into the office. At the moment, I anticipate this arrangement will continue through 12th of July.

I should still be reachable by email and Teams, and I’ll keep up with priority items from home. I may be a bit slower than usual depending on how I’m feeling, but my plan is to remain available remotely and keep things moving as steadily as I can.

As this runs for more than a few days, I can provide a doctor’s note later if needed.

If my condition changes and I need to step fully away from work, I’ll update you right away.

Best,
Mina Rahman</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Rahman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.rahman@larkstoneit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Abigail Cox&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;abigail.cox@larkstoneit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@cedarbrookworks.com
From: dario.rossi@cedarbrookworks.com
Subject: Absence due to illness

Dear Management team,

Please note that I am unwell and will need to take sick leave beginning on 05.07.2026. Based on how things look right now, I expect to remain absent until 08.07.2026 and return once I’m recovered.

I will not be working from home during this time, as I need to rest properly and won’t be available for meetings, calls, or day-to-day tasks. Since this absence extends beyond a few days, I can submit a doctor’s note afterward if required by company process.

I wanted to inform you as early as possible so the time away can be logged and any immediate coverage can be arranged.

Thank you for your understanding.

Sincerely,
Dario Rossi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Dario Rossi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;dario.rossi@cedarbrookworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@cedarbrookworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: connor.bailey@silverarcdesign.com
From: farah.mahmoud@silverarcdesign.com
Subject: Out sick from 05.07.2026

Dear Connor,

I’m writing to let you know that I’m unwell and will be off sick starting 05.07.2026. At the moment I can’t say exactly when I’ll be well enough to return, so this is open-ended for now, but I’ll keep you updated as soon as I have a clearer idea.

I won’t be working from home while I recover and will need to be fully away from work. If the absence continues for several days, I can send through a doctor’s note once I have it.

Sorry for the short notice, and thank you for understanding.

Kind regards,
Farah Mahmoud</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Mahmoud&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.mahmoud@silverarcdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Connor Bailey&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;connor.bailey@silverarcdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@harborquill.com
From: mateusz.zielinski@harborquill.com
Subject: Sick leave and remote work arrangement (5-9 July)

Hello People Ops,

I’m writing to let you know that I am unwell and will be on sick leave starting 05.07.2026 through 09.07.2026.

Per my doctor’s recommendation, I will not be coming into the office during that period. However, I expect to work from home across these days and remain reachable by email for anything that needs my input. I may be a little slower than usual depending on how I’m feeling, but I should still be able to cover essential items remotely.

I have already obtained the medical note and have attached it for your records.

Please let me know if there is anything else you need from me to log this correctly. I will also keep my team updated if anything changes before 9 July.

Best regards,
Mateusz Zielinski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Zielinski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateusz.zielinski@harborquill.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@harborquill.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lauren.jenkins@granitefieldlabs.com
From: keiko.mori@granitefieldlabs.com
Subject: Out sick on 5-6 July

Hi Lauren,

I wanted to let you know that I’m sick and won’t be able to work on 05.07.2026 and 06.07.2026.

I’m planning to rest fully and won’t be online during those two days. At the moment, I expect to be back after 6 July, assuming things improve as expected. If anything changes, I’ll send a quick update.

I’m sorry for the short notice. Please let me know if you need me to notify anyone else directly, but I’ll keep things as tidy as I can before stepping away today.

Best,
Keiko Mori</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Keiko Mori&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;keiko.mori@granitefieldlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lauren Jenkins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lauren.jenkins@granitefieldlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@blueemberfinance.com
From: omar.khalil@blueemberfinance.com
Subject: Sick leave notification - 05/07 to 07/07

Hello HR team,

Please note that I am unwell and will need to take sick leave from 05/07/2026 until 07/07/2026 inclusive.

I will not be available for work during this time, as I need to rest and recover. At this stage I expect to return on the next working day after 07/07, provided my condition improves as expected.

I wanted to inform you promptly so the absence can be recorded correctly. If you need any further information from me once I am back, I can provide it then.

Thank you for your understanding.

Kind regards,
Omar Khalil</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Khalil&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.khalil@blueemberfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@blueemberfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: scott.phillips@pinecrestmobility.com
From: valentina.marino@pinecrestmobility.com
Subject: Medical leave / remote availability through 13 July

Hi Scott,

I’m writing to let you know that I’ve been advised to take sick leave beginning 05.07.2026, and at this point I expect the period to run through 13.07.2026.

I won’t be coming into the office during that time. That said, I should still be able to work from home during the period, so I plan to stay on top of urgent priorities remotely and remain reachable by email. I may need to pace things a bit more than usual, but I do expect to be available and productive from home rather than fully offline.

I’ve already provided the doctor’s note, so that part should be covered. If there’s any additional paperwork or anything else you need from me, just let me know and I’ll send it over.

I’ll also keep you updated if my expected return date changes, but for now I’m planning around being back after 13 July.

Thanks for understanding.

Best,
Valentina Marino</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Marino&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.marino@pinecrestmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Scott Phillips&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;scott.phillips@pinecrestmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@brightharborfoods.com
From: ibrahim.suleiman@brightharborfoods.com
Subject: Sick leave notice from 5th to 8th of July

Hello Management team,

I am writing to inform you that I am unwell and will be absent on sick leave from 05.07.2026 through 08.07.2026.

Unfortunately, I will not be able to work during these days and need to take the time to recover properly. As things stand, I expect this absence to cover 5th, 6th, 7th, and 8th of July, with a return after that if my condition improves as expected.

Since this is a slightly longer absence, if any supporting documentation is required afterward, I can arrange to submit it once I am in a position to do so.

Please record this accordingly, and let me know if there is anything further needed from my side.

Kind regards,
Ibrahim Suleiman</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ibrahim Suleiman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ibrahim.suleiman@brightharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@brightharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: molly.edwards@oakshorecapital.com
From: anastasia.georgiou@oakshorecapital.com
Subject: Sick leave this afternoon - 05/07

Hi Molly,

I wanted to let you know that I’m not feeling well today and will need to log off sick for part of the day.

I was planning to work this morning, but I need to be away from 13:00 until 17:00 on 05/07/2026. I don’t expect this to continue beyond today, so at the moment it should only affect this afternoon.

I’ll make sure anything urgent is handed over before I sign off, and I’ll pick things back up tomorrow if I’m back to normal by then.

Thanks for understanding.

Best,
Anastasia Georgiou</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Anastasia Georgiou&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;anastasia.georgiou@oakshorecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Molly Edwards&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;molly.edwards@oakshorecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@cobaltgrove.com
From: thiago.lima@cobaltgrove.com
Subject: Sick leave notification: 05.07.2026 to 10.07.2026

Hello HR team,

I’m writing to formally notify you that I will be on sick leave starting 05.07.2026 and expect to be absent through 10.07.2026 inclusive.

I’ve been advised to rest and will not be working during this period. A doctor’s note has already been provided and should be on file, but please let me know if you need me to resend it or submit anything further.

I have informed the relevant colleagues about my absence so immediate priorities can be covered while I’m away. If there are any administrative steps I still need to complete once I’m back, I’m happy to do that then.

Thank you for your help.

Kind regards,
Thiago Lima</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Thiago Lima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;thiago.lima@cobaltgrove.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@cobaltgrove.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aaron.foster@meadowpeakventures.com
From: nadine.chukwu@meadowpeakventures.com
Subject: Working remotely while unwell

Hi Aaron,

Just a quick note to let you know that I’m unwell as of 05 July 2026. I won’t be coming into the office, but I will be working remotely for now while I recover.

At this stage I can’t say exactly how long it will last, so I’d treat this as open-ended until I have a clearer picture. I’ll keep you posted if anything changes or if I need to step fully away.

I’ve already arranged the doctor’s note and can forward it again if needed, though I believe it has been submitted. I should still be reachable by email and Teams during normal hours, and I’ll continue handling priority items from home.

Thanks for understanding.

Best regards,
Nadine Chukwu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Nadine Chukwu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadine.chukwu@meadowpeakventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aaron Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aaron.foster@meadowpeakventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@ivorydocklogistics.com
From: sven.larsson@ivorydocklogistics.com
Subject: Absence due to illness - 5th of July to 6th of July

Hello People Ops,

I’m writing to let you know that I am off sick from 5th of July 2026 and currently expect to return after 6th of July 2026.

At the moment, I anticipate being absent for those two days only, and I won’t be available for work during that time. If my recovery takes longer than expected, I will send an update as soon as possible.

Please record this as sick leave for 05.07.2026 and 06.07.2026. If you need any additional information from me once I’m back, feel free to let me know.

Many thanks.

Regards,
Sven Larsson</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sven Larsson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sven.larsson@ivorydocklogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@ivorydocklogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: madison.bryant@horizonquill.com
From: layla.farouk@horizonquill.com
Subject: Sick leave notice

Hi Madison,

I wanted to inform you that I’m unwell and need to take sick leave starting on 05.07.2026. Based on how things look right now, I expect to be out until 07.07.2026 and return after that, assuming I’m feeling better.

I won’t be able to work from home during this period, so please consider me fully unavailable while I recover. I’ve done a quick handover on the items that were most time-sensitive, and anything else will need to wait until I’m back unless the team decides to reassign it.

If my condition changes and I need more time, I’ll send another note as soon as I know. Since this may run beyond a few days, I can provide a doctor’s note afterward if required.

Thanks for your understanding.

Kind regards,
Layla Farouk</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Layla Farouk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;layla.farouk@horizonquill.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Madison Bryant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;madison.bryant@horizonquill.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@everbranchtech.com
From: bojan.petric@everbranchtech.com
Subject: Sick leave and remote work from 05.07.2026 to 09.07.2026

Hello Management Team,

I am writing to let you know that I am unwell and will be on sick leave starting 05.07.2026 through 09.07.2026.

I will not be coming into the office during this period. However, I expect to be able to work remotely from home while recovering, so I should still be reachable by email and Teams for anything essential. I may be a bit slower than usual, but I will do my best to stay on top of urgent matters and keep things moving where possible.

At this point I am planning to return as normal after 09.07.2026, assuming there is no change in my condition. Since this is expected to run several days, I can provide any additional documentation later if needed.

Please record this accordingly, and let me know if there is anything else you need from me.

Kind regards,
Bojan Petric</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Bojan Petric&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;bojan.petric@everbranchtech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@everbranchtech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: dylan.gray@whitestoneaero.com
From: rina.das@whitestoneaero.com
Subject: Medical leave notice

Hi Dylan,

I wanted to inform you that I am sick and won’t be able to work from 05/07/2026 through 08/07/2026. I’ve been advised to take a few days to recover, so I will be fully off during that time and not available for work.

I have already provided the doctor’s note for this absence. If you need me to resend it or upload it somewhere else, please let me know and I can do that once I am able.

For the time being, please mark me absent through 8 July. I expect to return after that if recovery goes as planned, and I will update you right away if anything changes.

Sorry for the short notice, and thank you for understanding.

Best regards,
Rina Das</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rina Das&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rina.das@whitestoneaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Gray&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.gray@whitestoneaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@springforgelegal.com
From: emilio.navarro@springforgelegal.com
Subject: Sick leave for 5 and 6 July

Dear HR Team,

Please note that I am unwell and need to report sick leave for 05.07.2026 and 06.07.2026. I will not be working on those two days.

At the moment, I expect this to be limited to those dates and should be back after 06.07.2026 if I’m feeling better as expected. I just wanted to make sure the absence is logged properly in the system and that the team is informed on time.

If there are any forms or follow-up steps required from my side, please let me know and I will take care of them once I am back.

Thank you for your help.

Sincerely,
Emilio Navarro</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Emilio Navarro&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;emilio.navarro@springforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@springforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sean.watson@cloudharvest.com
From: adele.laurent@cloudharvest.com
Subject: Sick leave notification - 05.07.2026 to 12.07.2026

Dear Sean,

I’m writing to let you know that I am currently unwell and will need to be on sick leave from 05.07.2026 through 12.07.2026.

I will not be coming into the office during that period, but I do expect to be able to work remotely from home to some extent throughout the week. My plan is to remain available online for priority items, email communication, and anything that needs my direct input, while avoiding in-person attendance until I have fully recovered. If my condition worsens and I am unable to continue working remotely, I will update you as soon as possible.

I have already provided the medical certificate covering this absence.

Please go ahead and record the leave through 12 July for now. I am hoping to resume normal work arrangements after that date, provided recovery stays on track. If there is anything specific you’d like me to hand over or monitor remotely in the meantime, feel free to send it across and I’ll manage what I can from home.

Thank you for your understanding.

Kind regards,
Adele Laurent</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Adele Laurent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;adele.laurent@cloudharvest.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sean Watson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sean.watson@cloudharvest.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@willowridgecare.com
From: moussa.diallo@willowridgecare.com
Subject: Sick day notification for 05.07.2026

Hello People Ops,

I’m writing to let you know that I am sick and will be absent on 05.07.2026. At this stage, I expect it to be just for today, and I am planning to return to work on the next scheduled day if I am feeling better.

I won’t be available during the day, so please mark this as a sick day. I wanted to send this through as early as possible so the absence can be noted properly.

Please let me know if you need anything further from me.

Best,
Moussa Diallo</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Moussa Diallo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;moussa.diallo@willowridgecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@willowridgecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: daniel.brooks@brightcaskstudios.com
From: mateo.alvarez@brightcaskstudios.com
Subject: Sick leave starting 05.07.2026

Hi Daniel,

I wanted to let you know that I am unwell and will be out sick starting 05.07.2026. At this point I am not able to confirm when I will be fit to return, so for now the leave is open-ended. I will send an update as soon as I know more.

I won’t be working from home during this time, as I need to rest properly. I have already provided the medical certificate for the absence.

If there is anything administrative you need from me in the meantime, please let me know by email and I will respond when I can.

Thank you for your understanding.

Best regards,
Mateo Alvarez</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@brightcaskstudios.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniel.brooks@brightcaskstudios.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jason.reed@orbitnestlabs.com
From: anika.muller@orbitnestlabs.com
Subject: Sick leave for 05/07 and 06/07

Hello Jason,

I’m writing to inform you that I am sick and will be unable to work on 05/07/2026 and 06/07/2026. I have been advised to take the two days to recover, so I will not be available and I won’t be working remotely during that period.

At the moment, I expect to be back after 06/07 if things improve as expected. If my recovery takes longer than planned, I will let you know as soon as possible so that the team can plan accordingly.

Please feel free to mark me absent for those dates. I will check messages only once I am back.

Thank you for your understanding.

Kind regards,
Anika M fcller</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Anika Müller&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;anika.muller@orbitnestlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jason Reed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jason.reed@orbitnestlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@glassriverlogistics.com
From: nia.okafor@glassriverlogistics.com
Subject: Medical leave notification

Dear HR Team,

Please accept this email as formal notice that I am on sick leave beginning 05.07.2026 and, based on my doctor’s guidance, I am currently expected to remain absent through 17.07.2026.

I will not be able to work during this period and will be away from my duties in order to recover. A doctor’s note has already been provided to cover the absence.

If there are any additional documents, internal forms, or reporting steps required on my side for payroll or attendance purposes, please let me know and I will take care of them as soon as I am able. If my expected return date changes for any reason, I will inform HR promptly.

Thank you for your support and understanding.

Sincerely,
Nia Okafor</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Nia Okafor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;nia.okafor@glassriverlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@glassriverlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: olivia.hayes@maplecrestenergy.com
From: kenji.sato@maplecrestenergy.com
Subject: Working remotely on 05.07.2026 due to illness

Hi Olivia,

I wanted to let you know that I’m not feeling well today, 05.07.2026. I should still be able to work, but I will not come into the office and will instead work remotely for the day so I can manage things a bit more carefully.

At this stage I only expect this to apply for today, 05.07.2026. I do not currently anticipate needing additional days away, but I will let you know if anything changes.

I plan to remain reachable by email and Teams during normal working hours and will keep on top of my priorities from home.

Best regards,
Kenji Sato</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Sato&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.sato@maplecrestenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Olivia Hayes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;olivia.hayes@maplecrestenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@frostmeadowtech.com
From: zara.elmasri@frostmeadowtech.com
Subject: Out sick from 5 July

Hello People Ops,

I’m writing to let you know that I am unwell and will be taking sick leave starting 5 July 2026. At the moment I’m not able to confirm an end date, so this is open for now, and I’ll keep you updated once I know when I can return.

I will not be working during this time, as I need to fully rest and recover. Since I don’t yet know how long this will last, I can provide a medical note later if it becomes necessary.

Please record my absence from 5 July onward until I send a further update. If there is anything else you need from me in the meantime, feel free to email me and I’ll reply when I’m able.

Thank you very much.

Kind regards,
Zara El Masri</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Zara El Masri&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;zara.elmasri@frostmeadowtech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@frostmeadowtech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: megan.foster@redbayventures.com
From: luca.bianchi@redbayventures.com
Subject: Sick leave notification 05.07.2026–09.07.2026

Hi Megan,

I’m writing to let you know that I’m unwell and will need to take sick leave starting on 05.07.2026. At this stage, I expect to be away through 09.07.2026 and plan to return on the following working day if I’ve recovered as expected.

I won’t be available for work during this period and will not be working remotely. I’ll make sure any urgent items are handed over as needed, and if anything changes with my recovery timeline, I’ll update you as soon as possible.

As the absence is likely to run several days, I can provide any further documentation if required.

Thank you for your understanding.

Best regards,
Luca Bianchi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Luca Bianchi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.bianchi@redbayventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Megan Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;megan.foster@redbayventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@wildferndigital.com
From: priya.nair@wildferndigital.com
Subject: Sick leave for part of the day - 05/07

Hello HR team,

Just letting you know that I’m not well this morning and need to take sick leave for part of the day on 05/07. I expect to be away from 09:00 until 13:00, and I should be back online after that if I’m feeling better.

This is only a partial-day absence rather than a full sick day. I’m not planning to work during those morning hours, but I’ll pick things up again this afternoon once I’m back.

Please record the absence for the period from 9:00 to 1:00 pm only. If you need anything else from me for the record, please let me know.

Thanks very much.

Best,
Priya Nair</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@wildferndigital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@wildferndigital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rachel.morgan@sunvaultsystems.com
From: tomasz.kowalski@sunvaultsystems.com
Subject: Re: Sick leave and remote working arrangement

Hi Rachel,

I wanted to inform you that I’ve been advised to take sick leave starting 05.07.2026. The current expectation is that this will run until 11.07.2026.

I should add that I will not be coming into the office during this period, but I am able to work remotely while recovering. So although I’m logging this as a sickness-related absence, I will remain available from home and can continue handling priority tasks online within reasonable limits.

I’ve already provided the doctor’s note to cover the period, so that part should be in order. If HR or payroll needs the document again, I can resend it without any problem.

Please let the team know I’ll be reachable by email and chat, just not onsite. If my condition changes and I need to step back fully, I’ll let you know straight away.

Thank you for your understanding.

Kind regards,
Tomasz Kowalski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Kowalski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.kowalski@sunvaultsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rachel Morgan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rachel.morgan@sunvaultsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@oakstrandfoods.com
From: mei.lin@oakstrandfoods.com
Subject: Medical leave notice

Dear Management team,

Please accept this email as notice that I am unwell and will be on sick leave from 05.07.2026 through 08.07.2026 inclusive. Based on current guidance, I expect to return after that period, provided my recovery continues as anticipated.

I will not be available to work during these days and will be taking the time fully away from my duties in order to recover. I have already submitted the doctor’s note covering the absence.

If any internal process requires an additional copy or further confirmation, please let me know and I can arrange it once convenient. I would also appreciate it if this could be recorded accordingly.

Thank you for your understanding and support.

Sincerely,
Mei Lin</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mei Lin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@oakstrandfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@oakstrandfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sarah.collins@ivorypeaklegal.com
From: diego.ferreira@ivorypeaklegal.com
Subject: Out sick from 5th of July

Hi Sarah,

I wanted to let you know that I’m sick and need to report an absence starting on 5th of July. I don’t yet know exactly how long this will last, so for now it’s open-ended, but I’ll keep you posted as soon as I have a clearer idea.

I won’t be able to come into the office, however I can work remotely during this period and will stay available online where possible. My plan is to keep up with urgent matters from home while I recover, rather than be onsite.

Since I don’t yet have a confirmed end date, if the absence extends further and any supporting paperwork is needed, I can send that along later.

Apologies for the short notice, and thank you for your understanding.

Best,
Diego Ferreira</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Ferreira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.ferreira@ivorypeaklegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sarah Collins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sarah.collins@ivorypeaklegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: thomas.green@novacircuitworks.com
From: yara.haddad@novacircuitworks.com
Subject: Sick leave for 05/07 and 06/07

Hi Thomas,

I wanted to let you know that I am unwell and will need to take sick leave starting 05/07/2026. I expect to be absent on 5 and 6 July, and my current plan is to return on 07/07 if I am feeling better by then.

I will not be available online during this time and will not be working from home. I have already sent a quick note to the team so they are aware that I will be out for those two days, and I will catch up on anything urgent once I am back in the office.

If anything changes and I need additional time, I will update you as soon as possible. Thank you for your understanding.

Best regards,
Yara Haddad</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.haddad@novacircuitworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Thomas Green&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;thomas.green@novacircuitworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: payroll@evertidefinance.com
From: marek.nowak@evertidefinance.com
Subject: Medical leave notification - 5 July to 14 July 2026

Hello Payroll Team,

Please accept this email as formal notice that I am on sick leave from 05.07.2026 through 14.07.2026 inclusive. My doctor has advised that I take the full period off to recover, so I will not be available for work and I will not be working remotely during these dates.

The medical certificate has already been provided and should be on file, but if you need me to resend it or submit it to a different mailbox, please let me know and I will do that when possible.

At this stage, I expect to return after 14 July, assuming recovery continues as expected. If the situation changes and the leave needs to be extended, I will send an update as soon as I can.

Please let me know if there is anything else needed from my side for payroll records or absence registration.

Kind regards,
Marek Nowak</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Marek Nowak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;marek.nowak@evertidefinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;payroll@evertidefinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nathan.price@pinewharfdesign.com
From: amara.ndlovu@pinewharfdesign.com
Subject: Out sick 5th-7th July

Hi Nathan,

I’m writing to let you know that I’m not well and need to take sick leave from 5th of July through 7th of July. At the moment I expect to be back on 8 July, provided I’ve recovered by then.

I won’t be able to work during this period, so please consider me fully out of office for those three days. I’ve kept this message brief, but I wanted to make sure you had the dates clearly from the start so planning is a little easier on your side.

I’ve also made a note to catch up on open items once I’m back. If anything changes and I need longer than currently expected, I’ll send you an update right away.

Thanks very much for understanding.

Best,
Amara Ndlovu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Amara Ndlovu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;amara.ndlovu@pinewharfdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nathan Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nathan.price@pinewharfdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@clearhorizonaviation.com
From: riku.yamamoto@clearhorizonaviation.com
Subject: Sick leave notification for 05 July

Hello HR Team,

I would like to inform you that I am unwell today, 05 July 2026, and need to take a sick day. At this point I expect the absence to be limited to today only, and I am hoping to return tomorrow if I am feeling better.

I will not be available for work today and will not be working remotely. I wanted to send this through promptly so the absence can be recorded correctly.

Please let me know if you need anything further from me in connection with today’s leave.

Kind regards,
Riku Yamamoto</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Riku Yamamoto&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;riku.yamamoto@clearhorizonaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@clearhorizonaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: andrew.scott@stonefieldpartners.com
From: isabella.costa@stonefieldpartners.com
Subject: Working remotely while unwell

Hi Andrew,

I wanted to let you know that I’m unwell as of 05.07.2026. For now I’m planning to remain out of the office until further notice, but I will be working remotely during this period rather than coming in.

I’ve already provided the doctor’s note, so that part should be covered. At the moment I can continue handling my work from home, although I may need to keep things a bit quieter than usual while I recover. I’ll stay reachable by email and on the usual channels and will keep you updated on how things are going.

Since I don’t yet know exactly when I’ll be fully back on site, I didn’t want to put an end date in too early. I’ll send another note as soon as I have a clearer idea of when I can return to the office.

Thank you for understanding.

Best regards,
Isabella Costa</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Costa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.costa@stonefieldpartners.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Andrew Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrew.scott@stonefieldpartners.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@moonbridgelearning.com
From: Fatima Zahra &lt;fatima.zahra@moonbridgelearning.com&gt;
Subject: Sick leave notification and medical certificate

Hello People Ops,

I am writing to let you know that I am currently unwell and will need to be on sick leave starting 05.07.2026. Based on my doctors assessment, I am expected to be away from work through 19.08.2026.

I have attached my doctors note for your records. At this stage, I will not be able to work during this period and will be fully absent until I am cleared to return.

Please let me know if you need any additional documentation from me or if there are any internal forms I should complete. I will keep an eye on my email occasionally in case there is anything administrative that requires a quick response, but I wont be available for work matters otherwise.

Thank you for your understanding.

Best regards,
Fatima Zahra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@moonbridgelearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@moonbridgelearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: grace.turner@coppertrailmotors.com
From: Noah Wilson &lt;noah.wilson@coppertrailmotors.com&gt;
Subject: Sick leave from 05/07 to 12/07

Hi Grace,

I wanted to let you know that Im unwell and wont be able to come in from 05/07/2026. At the moment, I expect to be off through 12/07/2026 and then return after that, assuming things improve as expected.

I wont be working remotely during this time, as I need to properly rest and recover. Since this is going to be more than just a couple of days, I can send over a doctors note if needed once I have it sorted.

Ive already started handing over anything urgent that I can, and if there is something specific you need me to flag before I log off fully, please let me know today. Otherwise, Ill plan to be out for the week and will update you if anything changes with the timing.

Thanks for understanding.

Best,
Noah Wilson</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Wilson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.wilson@coppertrailmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.turner@coppertrailmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@hollowbrookretail.com
From: Leila Benali &lt;leila.benali@hollowbrookretail.com&gt;
Subject: Working remotely due to illness, 5th7th July

Hello HR team,

Im writing to inform you that Im not feeling well and should not come into the office for the next few days, starting 05.07.2026. I expect this to continue until 07.07.2026.

That said, I am still able to work, so I will be working remotely during this period rather than taking complete time off. I plan to remain available online and can continue with my tasks from home while I recover. I just want to avoid being onsite and potentially making things worse or passing anything on.

At this point I do not expect any changes to my schedule beyond being home-based until 07.07.2026. If my condition changes and I need to switch to full sick leave instead, I will let you know promptly.

Please record this accordingly, and let me know if there is anything else you need from me.

Kind regards,
Leila Benali</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Benali&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.benali@hollowbrookretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@hollowbrookretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chloe.adams@verdantspark.com
From: Jin Woo Park &lt;jin.woo.park@verdantspark.com&gt;
Subject: Out sick on 0506 July

Dear Chloe,

I wanted to let you know that I am unwell and will need to take sick leave starting on 05.07.2026. I currently expect to be absent on 05 and 06 July, and I should be back after that if recovery goes as planned.

I will not be available to work from home during these two days, so please consider me fully out of office for that period. As it is only a short absence, I am hoping rest will be enough and that I can return without any further delay.

If anything changes, I will update you as soon as possible. In the meantime, thank you for your understanding.

Best regards,
Jin Woo Park</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Jin Woo Park&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;jin.woo.park@verdantspark.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Adams&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.adams@verdantspark.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@driftstonecapital.com
From: Elena Popescu &lt;elena.popescu@driftstonecapital.com&gt;
Subject: Sick leave starting 05.07.2026

Hello,

I am writing to inform you that I am unwell and will be unable to work starting 05.07.2026. At this point I do not yet know how long I will need to be off, so for now please treat this as sick leave until further notice.

I wont be working from home while I recover. I am planning to rest fully and will send an update as soon as I have a clearer idea of when I can return. If my absence continues for longer than expected, I can provide a doctors note once I have been seen and the paperwork is issued.

I understand the uncertainty is not ideal, and I appreciate your patience. I will make sure to keep you informed as things develop rather than leave the status open without follow-up.

Thank you for your understanding.

Sincerely,
Elena Popescu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Popescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.popescu@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rebecca.long@amberdockshipping.com
From: carlos.mendes@amberdockshipping.com
Subject: Sick leave notice and remote working arrangement

Hi Rebecca,

I wanted to let you know that I have been signed off sick starting 05.07.2026 and currently expect this to run through 15.07.2026.

Per my doctor’s advice, I should not come into the office during this period. However, I am well enough to continue working remotely, so I will be online from home and reachable by email and Teams as needed. I may be a little slower than usual depending on how the symptoms are on a given day, but I do expect to remain available and keep essential work moving.

I have already provided the medical certificate for this period.

Please record the dates accordingly, and let me know if you need anything else from my side. I’ll also keep you updated if there is any change to my expected return date.

Best regards,
Carlos Mendes</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;carlos.mendes@amberdockshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rebecca Long&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rebecca.long@amberdockshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@starlineloft.com
From: amina.yusuf@starlineloft.com
Subject: Sick leave from 05/07 to 09/07

Hello People Ops,

I’m writing to inform you that I am unwell and will need to take sick leave starting on 05/07/2026. At this stage, I expect to be away through 09/07/2026 and I will not be working during that time.

As this is a several-day absence, I wanted to flag that I do not have a doctor’s note attached right now, but I can send one through afterward if required.

I have already informed my team that I will be out, and I’ll check back in if the situation changes or if I am able to return earlier than expected. Otherwise, please treat those dates as my current absence period.

Thank you for your understanding.

Kind regards,
Amina Yusuf</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Amina Yusuf&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.yusuf@starlineloft.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@starlineloft.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hannah.ward@bluehollowbio.com
From: oliver.smith@bluehollowbio.com
Subject: Out sick today

Hi Hannah,

Just a quick note to let you know I’m not well and will be off sick today, 05.07.2026. At the moment I expect this to be for today only, so I’m planning to be back tomorrow if all is fine.

I won’t be available online during the day, so if anything urgent comes up please feel free to redirect it within the team.

Thanks for understanding.

Best,
Oliver Smith</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Oliver Smith&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;oliver.smith@bluehollowbio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hannah Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.ward@bluehollowbio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: benjamin.ross@quartzmeadow.com
From: ines.duarte@quartzmeadow.com
Subject: Sick leave update for 5th of July to 8th of July

Hello Benjamin,

I wanted to inform you that I am currently unwell and need to report sick leave from 5th of July 2026 through 8th of July 2026.

I will not be coming into the office during these days, but I am able to work remotely for the period and will remain reachable by email and chat. I expect to keep up with priority items from home, although I may need a bit more flexibility than usual while recovering.

At this point I am expecting to return after 08.07.2026, provided things improve as planned. Since the absence is only for these few days, I’m just sending this note to make sure the dates are formally captured and that you are aware I’ll be remote rather than onsite.

Please let me know if there is anything specific you need me to hand over or update while I’m away from the office.

Kind regards,
Ines Duarte</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Duarte&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.duarte@quartzmeadow.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Benjamin Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;benjamin.ross@quartzmeadow.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@cloudreefsolutions.com
From: samuel.brown@cloudreefsolutions.com
Subject: Sick leave notification

Dear HR,

Please note that I am unwell and will be taking sick leave on 05.07.2026 and 06.07.2026.

I do not expect to be available for work during these two days. At the moment, I am planning to return on the following working day if my condition improves as expected.

I am sending this message so the absence can be recorded correctly in the system. If you need any further information from me once I am back, I will provide it then.

Thank you for your understanding.

Sincerely,
Samuel Brown</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Brown&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.brown@cloudreefsolutions.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@cloudreefsolutions.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peter.hughes@elmforgeworks.com
From: noura.saleh@elmforgeworks.com
Subject: Sick leave starting 05.07.2026

Dear Peter,

I wanted to let you know that I am unwell and will be off sick starting 05.07.2026. At the moment I do not have a confirmed return date yet, so I will need to treat this as open-ended for now and keep you updated once I know more.

I will not be working from home during this period, as I need time to recover properly. I have already obtained the medical certificate and have attached it with this email for your records.

If there is anything specific you need from me for the absence reporting, please let me know and I will respond when I am able. Otherwise, I will send a follow-up note as soon as I have clearer guidance on how long I am expected to be away.

Thank you for your understanding.

Kind regards,
Noura Saleh</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Noura Saleh&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;noura.saleh@elmforgeworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Peter Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.hughes@elmforgeworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@radiantquarry.com
From: gabriel.silva@radiantquarry.com
Subject: Medical leave notice 05/07 to 07/07

Hello Management Team,

Please accept this as notice that I am unable to work due to illness and will be absent from 05/07/2026 through 07/07/2026. I am expecting to return after that period, provided I recover as expected.

I will not be available to work remotely while I am out. I have tried to make sure anything urgent is covered before stepping away, but if there is an immediate issue that needs reassignment, please feel free to handle it directly.

At this stage I do not have any medical paperwork to submit, as the absence is limited to these three days. If my condition changes and the leave needs to be extended, I will inform you as soon as possible.

Thank you for your understanding.

Best regards,
Gabriel Silva</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriel Silva&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriel.silva@radiantquarry.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@radiantquarry.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.bennett@mistwoodtravel.com
From: aya.nakamura@mistwoodtravel.com
Subject: Re: Sick leave / remote work from 5th of July to 13th of July

Dear Sophie,

I wanted to inform you that I am currently unwell and, starting 5th of July 2026, I will not be coming into the office through 13th of July 2026. That said, I do expect to remain able to work remotely during this period, so I plan to continue handling my tasks from home as much as possible in a normal working pattern, just not onsite.

I may be a little slower than usual depending on how I feel day to day, but I should still be reachable by email and chat for anything important. If there are meetings where my attendance is needed, I can join online rather than in person.

As of now I do not have a doctor’s note to send over. If anything changes or if the absence needs to be extended beyond 13th of July, I will let you know promptly and provide any documentation required.

Thank you very much for your understanding.

Kind regards,
Aya Nakamura</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Aya Nakamura&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;aya.nakamura@mistwoodtravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophie Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.bennett@mistwoodtravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@crystalharbortech.com
From: petar.ivanov@crystalharbortech.com
Subject: Sick leave notification: 05.07.2026 - 08.07.2026

Dear HR Team,

I am writing to formally notify you that I am on sick leave from 05.07.2026 until 08.07.2026 inclusive. I am currently not fit to work and will therefore be fully absent during those dates.

I will not be working remotely while I recover. To support the leave record, I have already provided the doctor’s note and can resend it if needed, though I believe it should already be available for processing.

At the moment, I expect to return to work after 08.07.2026, assuming my recovery continues as planned. If there is any change to this timeline, I will inform you without delay.

Please let me know if you need any additional information from my side in order to register the absence correctly.

Sincerely,
Petar Ivanov</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Petar Ivanov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;petar.ivanov@crystalharbortech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@crystalharbortech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mark.ellis@riveroakpharma.com
From: thandiwe.dlamini@riveroakpharma.com
Subject: Sick leave for 05.07.2026 and 06.07.2026

Dear Mark,

I’m writing to let you know that I am sick and will need to be off work on 05.07.2026 and 06.07.2026. At this point I expect to be back after 06.07.2026, provided I’m feeling better by then.

I won’t be available to work from home during these two days, so please consider me fully absent. I wanted to send this through as early as possible so there is enough notice for any immediate planning or coverage that may be needed.

Since this is currently only a short absence, I do not have any medical note to share at the moment. If things change and I end up needing more time away, I’ll update you straight away.

Thank you for your understanding.

Best,
Thandiwe Dlamini</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Thandiwe Dlamini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;thandiwe.dlamini@riveroakpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mark Ellis&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mark.ellis@riveroakpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@stonewaveconsulting.com
From: Julien Moreau &lt;julien.moreau@stonewaveconsulting.com&gt;
Subject: Sick leave from 05/07 to 16/07

Hello People Ops,

I’m writing to let you know that I have been signed off sick starting 05/07/2026, with the current expected end date being 16/07/2026.

Per my doctor’s advice, I will not be coming into the office during this period. I should, however, be able to continue working remotely, so I will remain reachable by email and Teams and will do my best to keep on top of priority items while I recover.

I have attached the medical certificate for the full period so the records are complete on your side.

Please let me know if you need anything else from me for the leave to be recorded correctly. I’ll also keep my manager informed if anything changes regarding the return date.

Best regards,
Julien Moreau</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Julien Moreau&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;julien.moreau@stonewaveconsulting.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@stonewaveconsulting.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ethan.cooper@harborleafinteriors.com
From: Camila Rojas &lt;camila.rojas@harborleafinteriors.com&gt;
Subject: Out sick for part of today

Hi Ethan,

Just a quick note to let you know I’m not feeling well today, 05.07.2026, and I need to step away sick from 10:00 until 15:00.

I’m planning to be offline during that window and then check back in afterward if I’m feeling better. Since it’s only for part of the day, I wanted to make sure you had the timing clearly rather than mark it as a full day out.

I’ll keep an eye on anything urgent once I’m back online later this afternoon, but I may be a bit slower than usual.

Thanks for understanding.

Best,
Camila</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Rojas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.rojas@harborleafinteriors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.cooper@harborleafinteriors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@opalridgefoods.com
From: Milan Jovanovic &lt;milan.jovanovic@opalridgefoods.com&gt;
Subject: Sick leave notice 5th of July to 10th of July

Hello HR team,

I’m writing to inform you that I am unwell and will be on sick leave starting 5th of July 2026. At the moment, I expect to be absent through 10th of July.

I won’t be available for work during these days and will be away from my regular duties until I am fit to return. If my recovery goes faster or if the dates need to be adjusted, I will update you as soon as possible.

As this is a several-day absence, I understand supporting documentation may be needed. I do not have it ready yet, but I can send the doctor’s note as soon as I receive it.

Please record this leave accordingly, and let me know if there is anything else you need from me in the meantime.

Kind regards,
Milan Jovanovic</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Milan Jovanovic&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;milan.jovanovic@opalridgefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@opalridgefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: victoria.bell@ironmeadowsystems.com
From: Lina Chen &lt;lina.chen@ironmeadowsystems.com&gt;
Subject: Sick today - working remotely for now

Hi Victoria,

I wanted to let you know that I’m unwell as of 05.07.2026. I’m not able to come into the office, but I should still be able to work remotely for now.

At this stage I can’t give a firm end date, so I’m treating this as open for the moment and I’ll keep you posted depending on how I’m feeling over the next couple of days. I expect to stay available online, attend essential calls if needed, and continue with priority tasks from home, but I may need to keep things a bit lighter than usual while I recover.

If this continues longer than expected, I can provide any follow-up information that may be required.

Thanks for your understanding.

Kind regards,
Lina Chen</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Chen&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.chen@ironmeadowsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Victoria Bell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;victoria.bell@ironmeadowsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@echovistaevents.com
From: Rafael Ortega &lt;rafael.ortega@echovistaevents.com&gt;
Subject: Sick leave notice 05.07.2026 to 07.07.2026

Hello Management Team,

Please note that I am sick and will need to be absent from work from 05.07.2026 through 07.07.2026.

I am not in a condition to work during this time, so I will be fully offline and away from event duties until I am back. At present I expect to return after 07.07.2026, assuming things improve as expected.

I wanted to send this early so coverage can be arranged where needed. If my condition changes and I need any additional time, I will inform you promptly.

Thank you for your understanding.

Best regards,
Rafael Ortega</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Ortega&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rafael.ortega@echovistaevents.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@echovistaevents.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jacob.murphy@willowcrown.com
From: sana.siddiqui@willowcrown.com
Subject: Sick leave notification 05/07/2026 - 09/07/2026

Hi Jacob,

I wanted to let you know that I am unwell and will need to take sick leave starting 05/07/2026. Based on my doctors advice, I expect to be away through 09/07/2026 and I will not be working during that period.

I have already provided the medical certificate for these dates. If there is anything further you need from me for the absence record, please let me know and I can send it over once I am able.

I have also informed the relevant colleagues about any immediate items that may need coverage while I am out.

Kind regards,
Sana Siddiqui</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sana Siddiqui&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sana.siddiqui@willowcrown.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jacob Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jacob.murphy@willowcrown.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@greenfablemedia.com
From: tariq.hassan@greenfablemedia.com
Subject: Sick leave / working remotely on 5-6 July

Hello HR team,

I am writing to inform you that I am currently unwell and will not be coming into the office on 05.07.2026 and 06.07.2026.

That said, I do expect to remain available remotely during these two days and plan to work from home as much as my condition allows. I wanted to make sure this is recorded correctly since I am not fit to attend in person, but I should still be reachable by email and Teams for anything essential.

At this stage, I expect to return as normal after 06.07.2026.

Please let me know if you need anything else from me.

Best regards,
Tariq Hassan</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Hassan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.hassan@greenfablemedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@greenfablemedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: liam.parker@brookstoneengineering.com
From: eva.novak@brookstoneengineering.com
Subject: Absence due to illness

Dear Liam,

I wanted to notify you that I am sick and will be absent from work from 05.07.2026 until 08.07.2026 inclusive.

At the moment I do not expect to be available during this time, so please consider me fully out of office until I am well enough to return. I have shared a brief handover with the team for anything that cannot wait, and I will catch up on outstanding items once I am back.

If the illness continues beyond 8 July, I will send an update as soon as possible. Should a certificate be required later, I can arrange to submit it.

Thank you for your understanding.

Best,
Eva Novak</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Eva Novak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;eva.novak@brookstoneengineering.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Liam Parker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.parker@brookstoneengineering.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@northcoveanalytics.com
From: arjun.patel@northcoveanalytics.com
Subject: Medical leave notification - 05.07.2026 to 18.07.2026

Hello People Ops,

I am writing to formally notify you that I will be on sick leave from 05.07.2026 through 18.07.2026.

Unfortunately, I am not in a condition to work during this period, so I will be fully absent and offline rather than working remotely. I have already informed my manager and made sure any urgent items are flagged appropriately before stepping away.

A doctors note has already been provided for this leave period. If you need it resent, or if there are any internal forms or additional steps I should complete once I am back, please let me know.

At present, my expected return date is after 18.07.2026, assuming recovery continues as planned. If anything changes before then, I will send an update as soon as I am able.

Thank you for your understanding.

Kind regards,
Arjun Patel</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Patel&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;arjun.patel@northcoveanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@northcoveanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ella.richardson@cindergrove.com
From: maya.haddad@cindergrove.com
Subject: Out sick today

Hi Ella,

Just a quick note to let you know that I am unwell and will be taking today, 05.07.2026, as a sick day.

I do not expect to be available during the day, but since it should only be for today, I am hoping to be back tomorrow as normal. I have already sent a short message to the team so they are aware I will be out.

Please let me know if you need me to log this anywhere else once I return.

Best regards,
Maya Haddad</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Maya Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;maya.haddad@cindergrove.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ella Richardson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ella.richardson@cindergrove.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;firstSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;lastSickDay&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;doctorNoteProvided&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;workFromHome&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceDay&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceStartTime&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;partialAbsenceEndTime&quot;</span>: <span style="color:#dcdcaa;">null</span>
}</pre></div>
</div>
</div>

</details>
