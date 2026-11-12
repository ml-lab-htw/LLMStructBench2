# Dataset Report

- Cases: **70**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_short_messy` |
| **tier_name** | |
| `tier_name` | `Short Messy Configuration` |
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
| `e_tone` | `4` |
| `e_length` | `1` |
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@northforgeanalytics.com
From: aisha.khan@northforgeanalytics.com
Subject: Sick leave 05/07 - 07/07

Hi HR team,

Just letting you know I’m unwell and won’t be able to work from 05.07.2026 through 07.07.2026. I expect to be back after that if all goes ok. Sorry for the short notice.

Thanks,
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
Subject: Re: Out sick today

Hi Emily,

I woke up feeling pretty rough, so I’m calling in sick starting 05.07.2026. I’m planning to stay home and work remotely as much as needed for now, rather than come into the office. I’m not sure yet if this is just today or longer, but I’ll keep you posted tomorrow.

Best,
Hiro</pre></div>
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
Subject: sick this morning

Hello People Ops,

I’m not feeling well and need to log a sick absence for 05.07.2026, from 08:30 to 12:30 only. I should be back online after lunch and available again in the afternoon.

Thanks,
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
Subject: Medical leave 5th of July to 10th of July

Laura,

I need to let you know I’ll be off sick from 05.07.2026 until 10.07.2026. I won’t be working during this period. I’ve already provided the doctor’s note / medical certificate with this, so that part should be covered.

Regards,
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
Subject: Working from home due to illness

Hi,

I’m sick and won’t be coming into the office from 05.07.2026 to 08.07.2026. I should still be able to work remotely during those days, so please mark me as home-based for that period. If anything changes I’ll send another note, but hopefully that won’t be needed.

Thanks,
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
Subject: Sick leave / working remote this week

Hi management team,

I’m unwell and need to report sick from 05.07.2026 through 11.07.2026. I won’t be coming into the office, but I will work remotely during that period as far as possible.

Since it’s the full week, I can send over a doctor’s note later if needed — I don’t have one attached right now. Sorry for the short notice.

Best,
Jonas Fischer</pre></div>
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

I’m writing to let you know I’m sick and won’t be able to work starting 05/07/2026. At the moment I can’t say yet when I’ll be back, but I’ll keep you posted as soon as I know more.

I’ve already provided the doctor’s note.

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
Subject: Sick leave 5–7 July

Hello HR team,

Just letting you know I’m off sick from 05.07.2026 until 07.07.2026. I won’t be available during these days.

If anything else is needed from my side, pls let me know when I’m back.

Regards,
Andrei Ionescu</pre></div>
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
Subject: Re: sick leave notice

Hi Julia,

I’m not feeling well and need to be out sick from 05.07.2026 to 08.07.2026. I won’t be logging in during that time.

My doctor’s note is already provided/attached. Sorry, bit rough this morning so keeping this short.

Kind regards,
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
Subject: Sick on 5th and 6th July

Hello People Ops,

I need to report that I’m sick on 05.07.2026 and 06.07.2026. I won’t come into the office, though I will be working remotely during these two days.

No attachment from a doctor at this stage. Thank you.

Best,
Takumi Watanabe</pre></div>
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
Subject: Sick leave 05/07 - 10/07

Hi David,

Just letting you know I’m off sick from 05/07/2026 through 10/07/2026 and won’t be able to work or come in. I’ve attached the doctor’s note already.

Sorry for the short msg. I’ll catch up once I’m back.

Thanks,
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
Subject: Out sick 5th of July

Hello HR team,

I’m unwell and need to report sick leave starting 5th of July. I expect to be away until 07.07.2026, so I won’t be available during those days.

Please mark this in the system, thanks. If anything changes I’ll send an update.

Regards,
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
Subject: Re: sick / remote for next week

Hi Abigail,

Bit rough today, so I need to let you know I’m on sick leave from 05.07.2026 until 12.07.2026. I won’t be coming into the office during that period, but I can work remotely and stay reachable online for anything urgent.

Since it runs more than a couple days, I can send over a doctor’s note later if needed once I’ve sorted the appointment/admin side of it. Not super elegant timing, sorry.

I’ll keep an eye on messages and do what I can from home.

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
Subject: sick leave notice

Hi management team,

I’m writing to report that I’m sick and will be absent from 05/07/2026 until 08/07/2026. I won’t be able to work in this time.

If needed I can send any paperwork later, but for now I just wanted to notify you asap. Sorry, not much more to add rn.

Thanks,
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
Subject: Off sick today

Hi Connor,

I’m not well and need to call in sick from 05.07.2026, starting today. I’m not sure yet how long this will last, so for now I’m out until further notice and won’t be working.

I’ll update you as soon as I know more. Sorry for the hassle.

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
From: Mateusz Zielinski &lt;mateusz.zielinski@harborquill.com&gt;
Subject: Sick leave + working from home 05/07-09/07

Hi People Ops,

Just letting you know I’m unwell and won’t be in the office from 05/07/2026 through 09/07/2026. I will work from home during that period as much as planned, just not onsite. Doctor’s note is attached/already submitted.

Sorry for the short notice.

Mateusz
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
From: Keiko Mori &lt;keiko.mori@granitefieldlabs.com&gt;
Subject: Out sick 5-6 July

Hi Lauren,

I woke up feeling pretty awful, so I need to call out sick for 05.07.2026 and 06.07.2026. I won’t be working from home and will be fully offline those two days.

I should be back after that if things clear up. Sorry, bit abrupt.

Keiko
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
From: Omar Khalil &lt;omar.khalil@blueemberfinance.com&gt;
Subject: Sick leave notice

Hello HR team,

I’m writing to let you know I’m sick and will be absent from work from 05.07.2026 until 07.07.2026. I won’t be available during this time.

Please record this accordingly. Thanks,

Omar Khalil
Omar</pre></div>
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
From: Valentina Marino &lt;valentina.marino@pinecrestmobility.com&gt;
Subject: Re: sick leave / remote work next week

Hi Scott,

Quick heads-up: I’ve been advised to stay home due to illness starting 05.07.2026, and at this point the period runs through 13.07.2026. I won’t come into the office, but I will be working remotely during these days.

I’ve already provided the doctor’s note, so that part should be covered. If anything changes before 13 July I’ll update you, but for now please treat those dates as the plan.

Sorry, not ideal timing.

Valentina Marino
Valentina</pre></div>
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
From: Ibrahim Suleiman &lt;ibrahim.suleiman@brightharborfoods.com&gt;
Subject: sick leave 05/07 to 08/07

Hello,

I need to report that I’m unwell and will be off sick from 05/07/2026 to 08/07/2026. I won’t be able to work during that period. If needed, I can send through a doctor’s note later once I’ve seen the clinic properly.

Apologies for the inconvenience.

Ibrahim Suleiman
Ibrahim</pre></div>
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
Subject: Out sick this afternoon

Hi Molly,

Just a quick note — I’m not well and need to log off today, 05/07/2026, from 13:00 until 17:00. I was fine-ish this morning but it’s gotten worse, so I won’t be available this afternoon.

Sorry for the short notice.

Thanks,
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
Subject: Sick leave 05.07 - 10.07

Hi HR team,

I’m writing to let you know I’ve been signed off sick from 05.07.2026 through 10.07.2026 and won’t be able to work during that period. Doctor&#39;s note is already provided / attached for the leave.

Please record the absence accordingly. I’ll return once I’m cleared, hopefully on 11 July.

Best,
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

Just letting you know I’m unwell starting today, 05.07.2026. I won’t be coming into the office, but I will be working remotely for now and staying reachable by email/Teams as needed. I don’t yet know how long this will last, so I’ll keep you posted once I know more.

I’ve already sent over the doctor’s note.

Thanks,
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
Subject: sick leave 5/7 and 6/7

Hello People Ops,

Need to report that I’m off sick on 05.07.2026 and 06.07.2026. I won’t be available for work on those two days. If anything changes I’ll update, but right now I expect to be back after that.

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
Subject: Re: Sick leave notice

Hi Madison,

I’m emailing to let you know I’m sick and won’t be in from 05.07.2026 to 07.07.2026. I’m not in shape to work from home either, so I’ll be fully out those days.

If I’m still unwell after the 7th, I’ll send through a doctor’s note then. Sorry, bit rough today.

Best,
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
Subject: Sick leave / remote this week

Hi,
I’m not well and won’t be in the office from 05.07.2026 through 09.07.2026. I can still work from home during those days, so I’ll stay reachable by mail/Teams, just a bit slower than usual maybe.

If anything changes I’ll update you. I don’t have a note yet.

Bojan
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
Subject: Out sick 5/7 to 8/7

Hi Dylan,
Just letting you know I’m sick and will be off from 05.07.2026 to 08.07.2026, so I won’t be available during that period. I’ve attached the doctor’s note already.

Sorry for the short notice. Please mark me out and I’ll pick things up once I’m back.

Thanks,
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
Subject: sick leave 05.07 - 06.07

Hello HR team,
I need to report sick leave for 05.07.2026 and 06.07.2026. I’m not fit to work and will be absent both days.

I expect to return after that if things settle down. Thanks for recording it.

Regards,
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
Subject: Re: sick leave and remote work next week

Sean,
I’ve been told to stay home for a bit, so from 05.07.2026 until 12.07.2026 I won’t be coming into the office. I should still be able to work remotely during that period, though not 100%, depends a little on how the days go.

The doctor’s note is already provided/attached. If you need me to hand anything over I can do that by email. Sorry, awkward timing.

Adele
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
Subject: Off sick today

Hi People Ops,
I’m unwell today, 05.07.2026, and need to take the day as sick leave. I’m expecting this to be just for today and should be back tomorrow.

Please log it for me. Thanks.

Moussa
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
Subject: out sick today

Hi Daniel,

Just letting you know I’m sick and won’t be in starting 05.07.2026. I don’t know yet how long I’ll be out, so for now please mark me absent until I update you. I’ve attached the doctor’s note already.

Sorry for the short notice.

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
Subject: Sick leave 05/07 - 06/07

Hi Jason,

I woke up feeling pretty rough, so I need to call in sick for 05/07 and also tomorrow, 06/07. I’m not fit to work and won’t be online. If I recover quicker than expected I’ll let you know, but right now I should plan on being out both days.

Sorry, bit abrupt.

Best,
Anika Müller</pre></div>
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
Subject: Medical leave notice

Hello HR team,

Please note that I am on sick leave starting 05.07.2026 and my doctor has signed me off through 17.07.2026. I won’t be able to work during that period. The medical certificate has already been provided / attached for your records.

Let me know if anything else is needed from me, though replies may be a little slow.

Regards,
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
Subject: Working from home today - 05.07.2026

Hi Olivia,

Not feeling great today, so I won’t come into the office on 05.07.2026. I can still work remotely today and will stay reachable by email/Teams, just a little slower than usual maybe.

Thanks,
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
Subject: sick leave - starting today

Hello People Ops,

I’m writing to report that I’m unwell and need to take sick leave from 5th of July 2026. At the moment I can’t say yet when I’ll be back, so please treat this as open for now and I’ll send an update as soon as I know more. I won’t be working meanwhile.

If needed, I can send any paperwork later.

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
Subject: Sick leave 05/07 - 09/07

Hi Megan,

Just letting you know I’m unwell and won’t be in from 05/07/2026 through 09/07/2026. I’m planning to fully rest, so I won’t be working from home during those days.

If needed, I can send over a doctor’s note later.

Sorry for the short notice,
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
Subject: Out sick for part of today

Hello HR team,

I’m not feeling well this morning and need to log sick time today, 05.07.2026, from 09:00 to 13:00 only. I should be back online after 1pm if all goes okay.

Thanks,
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
Subject: Re: sick leave / remote work this week

Hi Rachel,

Quick note — I’m sick and won’t be coming into the office from 05.07.2026 until 11.07.2026. I can still work remotely during that period, just not onsite.

Doctor’s note is already provided/attached. I may be a bit slower than usual, but I’ll keep things moving from home.

Best,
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

Hi management team,

I need to report that I’m off sick starting 05.07.2026 and expect to be away until 08.07.2026. I won’t be available for work during this time.

My doctor’s note has already been submitted (or attached here).

Regards,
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
Subject: Sick today - working remote for now

Hi Sarah,

I woke up feeling pretty rough, so I need to report sick starting 05.07.2026. I don’t know yet when I’ll be fully back in the office, so for now it’s open-ended and I’ll keep you posted.

I won’t come in, but I can work remotely during this period as needed. If this runs longer, I’ll send any paperwork later.

Thanks,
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
Subject: out sick 5-6 July

Hi Thomas,

Just letting you know I’m sick and won’t be in on 05.07.2026 or 06.07.2026. I’m not able to work from home either, so I’ll be fully off those two days.

Sorry for the short notice. I should be back after that if all goes normally.

Thanks,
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
Subject: Sick leave notification

Hello Payroll team,

I need to report sick leave starting 05/07/2026 through 14/07/2026. I’ve seen a doctor and the medical note has already been provided.

I will be absent for the full period and won’t be working during these dates. If anything else is needed for records, please let me know, though I may reply a bit slow.

Regards,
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
Subject: sick leave - 5th to 7th July

Hi Nathan,

I’m feeling quite unwell and need to take sick leave from 5th July to 7th July. I won’t be able to come in, and I also won’t be available online during that time.

If things change I’ll update you, but for now please plan on me being out through the 7th. Sorry, a bit rough today.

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
Subject: Absent today sick

Hi HR team,

I’m unwell today, 05.07.2026, and need to log a sick day for today only. I won’t be coming in and won’t be available for work.

I expect this to be just the one day, hopefully.

Thanks,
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
Subject: working remotely due to illness

Hi Andrew,

I’m not well enough to come into the office starting 05.07.2026. For now the timing is a bit uncertain, so please treat this as ongoing until I confirm I’m fully back on site.

I will be working remotely during this period and should remain reachable by email and Teams. Also, my doctor’s note has already been provided.

I’ll keep you posted if anything changes.

Thanks,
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
From: fatima.zahra@moonbridgelearning.com
Subject: Sick leave notice

Hi People Ops,

I need to let you know I’m off sick starting 05.07.2026 and my doctor signed me off through 19.08.2026. I won’t be working from home during that time. The medical certificate is attached / already submitted.

Sorry for the long stretch, not ideal.

Thanks,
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
From: noah.wilson@coppertrailmotors.com
Subject: Out sick this week

Hi Grace,

Just a heads up, I’m sick and won’t be in from 05/07 until 12/07. I’m planning to fully rest, so I won’t be online or working from home. If it drags on any longer I’ll send over a note from the doctor, but hopefully not.

Sorry for the hassle.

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
From: leila.benali@hollowbrookretail.com
Subject: Sick leave / working remotely

Hello HR team,

I’m not well and need to report sick from 05.07.2026 to 07.07.2026. I won’t come into the office, but I will be working remotely during those days and should still be reachable by email if something urgent comes up.

Hopefully I’m back to normal after that.

Best,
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
From: jin.woo.park@verdantspark.com
Subject: Sick days 5-6 July

Hi Chloe,

I’m unwell and need to take sick leave on 5th of July and 6th of July. I won’t be available those two days and I’m not able to work from home either. Should be back after that if all goes normally.

Thanks,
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
From: elena.popescu@driftstonecapital.com
Subject: Sick today

Hello,

I’m writing to let you know I’m sick from 05.07.2026 and will be out for now until further notice. I’m not in a state to work remotely today or over the next days, and I’ll send an update once I know more. If needed, I can provide a doctor’s note later.

Regards,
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
Subject: Sick leave / working remote 05.07-15.07

Hi Rebecca,

Just to let you know I’m unwell and won’t be coming into the office from 05.07.2026 through 15.07.2026. I can still work remotely during this period, but I need to stay home and avoid being onsite. Doctor&#39;s note is attached/already submitted.

Sorry for the short heads-up.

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
Subject: Out sick 05/07 to 09/07

Hello People Ops,

I’m writing to report that I’m sick and will be off from 05/07/2026 until 09/07/2026. I won’t be available to work during those days. If needed, I can send through a medical note later once I’ve got it sorted.

Thanks,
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
Subject: Sick today

Hi Hannah,

Not feeling great this morning, so I need to call in sick for 05.07.2026. I expect to be back tomorrow, but for today I’ll be offline.

Sorry, bit last minute.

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
Subject: Re: sick leave this week

Hi Benjamin,

I’m sick and won’t be able to come into the office from 5th of July until 8th of July. I should still be able to work remotely during those days, just not onsite. If anything changes I’ll let you know, but for now please mark me as out sick and remote.

Thanks,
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
Subject: Off sick 05.07 and 06.07

Hi HR team,

Quick note - I’m ill and need to take sick leave on 05.07.2026 and 06.07.2026. I won’t be working on either day. Hopefully back right after, assuming this clears up.

Cheers,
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
Subject: Sick today

Hi Peter,

Just letting you know I’m unwell and won’t be in starting 05.07.2026. I don’t know yet how long I’ll be out, so for now please mark it as sick leave until further notice. I’ve attached the doctor’s note already.

Sorry for the short notice, I woke up feeling pretty bad.

Thanks,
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
Subject: Out sick 05/07 to 07/07

Hello Management team,

I’m writing to let you know I’m sick and will need to be off work from 05/07/2026 through 07/07/2026. I’m not fit to come in and won’t be available during that time.

I expect to return after that if I’m better. Sorry, bit rough this morning so keeping this brief.

Regards,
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
Subject: Re: sick leave / remote work next week

Hi Sophie,

Just a quick note — I’m not well, so from 05.07.2026 until 13.07.2026 I won’t be coming into the office. I should still be able to work remotely during that period, though maybe a little slower than usual while I recover.

If needed, I can send a doctor’s note later, but for now I wanted to make sure you had the dates. Sorry this is a bit abrupt.

Best,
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
Subject: Sick leave notice

Hi HR team,

Please note that I am on sick leave starting 5th of July 2026 and currently expect to be absent until 08.07.2026 inclusive. I will not be working during these days.

Doctor’s note has already been provided/attached for the record. Sorry for the plain email, I’m not feeling great and wanted to send this before logging off.

Thanks,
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
Subject: off sick 05-06 July

Hi Mark,

I’m sick and need to take leave for 05.07.2026 and 06.07.2026. I won’t be able to come in either day.

I should be back after that if all goes ok. Sorry for the late-ish message, I was hoping it would pass overnight but nope.

Thanks,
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
Subject: Sick leave / working remote 05/07-16/07

Hi People Ops,

Just letting you know I’m unwell and won’t be coming into the office starting 05.07.2026 through 16.07.2026. I will work remotely during that period as far as planned, just not on site. Doctor&#39;s note is attached/already submitted.

Sorry for the short note.

Julien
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
Subject: out sick today for a few hours

Hi Ethan,

Not feeling great today, so I need to step away sick from 10:00 to 15:00 on 05/07. I should be back online after that and this is only for part of the day, not the whole day.

Sorry, bit last minute.

Camila
Camila Rojas</pre></div>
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
Subject: Sick leave notice

Hello HR team,

I’m writing to report that I’m off sick from 05.07.2026 and currently expect to be absent until 10.07.2026. I won’t be available during these days. If needed, I can send over a medical note once I’ve got it sorted, since this runs more than a couple of days.

Thanks,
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
Subject: sick today - remote for now

Hi Victoria,

I woke up feeling pretty rough, so from 05.07.2026 I won’t come into the office for now. I can still work remotely while I recover, but I don&#39;t yet know when I&#39;ll be fully back on site, so I’ll keep you posted. If this drags on I can send whatever paperwork is needed later.

Thanks,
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
Subject: Out sick 5th-7th July

Hello,

I need to report sick leave from 05.07.2026 through 07.07.2026. I’m not well enough to work and won’t be available during that time. I expect to return after the 7th if all goes ok.

Regards,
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
Subject: Out sick 05/07-09/07

Hi Jacob,

Just letting you know I’m off sick starting 05/07 and expecting to be away through 09/07. I won’t be able to work during that time. I’ve attached the doctor’s note already so you should have what you need.

Sorry for the short notice.

Thanks,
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
Subject: Sick leave / working from home

Hello HR team,

I’m not well and need to report sick for 5th and 6th July. I won’t be coming into the office, but I can work remotely during those two days and will stay reachable by email if anything urgent pops up.

Hopefully that should be enough and I’ll be back properly after.

Best,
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
Subject: Sick leave notice

Hi Liam,

Quick note — I’m sick and won’t be in from 05.07.2026 through 08.07.2026. At the moment I’m expecting to return after that, assuming things settle down a bit. Since I’m not up for it, I won’t be available for work meanwhile.

Sorry, bit abrupt.

Regards,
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
Subject: Sick leave from 5 July

Hi People Ops,

I need to notify you that I’m on sick leave starting 5 July and currently expect to be out until 18 July. I won’t be working during this period. My doctor’s note has already been provided / attached for the absence.

If anything else is needed from my side, please let me know once I’m back.

Thanks,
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

I’m feeling pretty rough today and need to take sick leave for 05.07 only. I won’t be able to come in or work today. Should be back tomorrow if all good.

Sorry for the late heads-up.

Thanks,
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
