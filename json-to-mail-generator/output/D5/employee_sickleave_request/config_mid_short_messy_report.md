# Dataset Report

- Cases: **70**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_short_messy` |
| **tier_name** | |
| `tier_name` | `Mid Short Messy Configuration` |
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
| `e_length` | `2` |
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
From: Aisha Khan &lt;aisha.khan@northforgeanalytics.com&gt;
Subject: Sick leave 05/07 - 07/07

Hi HR team,

Just letting you know I’m unwell and won’t be in from 05/07/2026 through 07/07/2026. I’m not fit to work and won’t be online either during those days.

If anything changes I’ll update you, but right now I expect to be back after the 7th. Sorry for the short notice.

Thanks,
Aisha</pre></div>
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
From: Hiro Tanaka &lt;hiro.tanaka@lumenharbor.io&gt;
Subject: Re: out sick today

Hi Emily,

I woke up feeling pretty rough, so I need to report sick starting today, 05.07.2026. I’m planning to stay home and work remotely for now rather than come into the office. At this point I can’t say yet how long it will last, so consider it open for the moment and I’ll keep you posted tomorrow or as soon as I know more.

Sorry, bit last-minute.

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
From: Sofia Petrov &lt;sofia.petrov@cedarquillmedia.com&gt;
Subject: Sick for part of today

Hello People Ops,

I’m not feeling well this morning and need to log a sick absence for today, 05 July 2026, from 08:30 until 12:30. So I’ll be out for the first half of the day and should be back available after that this afternoon.

Please record it as a partial sick day, not a full day. Thanks.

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
From: Kwame Mensah &lt;kwame.mensah@auroragrid.com&gt;
Subject: Medical leave 5th-10th July

Hi Laura,

Need to let you know I’ve been signed off sick from 05.07.2026 until 10.07.2026, so I won’t be able to work during that period. I’ve attached the doctor’s note already for the records.

Not ideal timing, I know, but I’m supposed to rest properly and stay offline. If there’s anything admin-wise missing just tell me and I’ll sort it when I can.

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
From: Lucia Romano &lt;lucia.romano@silverpinehealth.com&gt;
Subject: Sick leave / remote work 05-08 July

Hello Management,

I wanted to inform you that I’m unwell starting 05/07/2026 and expect this to run through 08/07/2026. I won’t come into the office during these days, but I will be working remotely during the period.

At the moment I should be back to normal after 08 July. If recovery takes longer I’ll send an update, and if any paperwork is needed later I can provide it then. Sorry for the messy note, just sending this quickly before I log off.

Thanks,
Lucia</pre></div>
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
Subject: sick / wfh next week

Hi Management team,

Just letting you know I’m unwell and won’t be coming into the office starting 05.07.2026. At the moment I expect this to run through 11.07.2026.

I should still be able to work remotely during that period, so I’ll stay online from home and keep up with the urgent stuff, but I’m not fit to be onsite. If anything changes I’ll send another note. I don’t have a doctor’s note yet, can provide it later if needed.

Thanks,
Jonas</pre></div>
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

I woke up feeling pretty bad and need to call in sick from 05/07/2026. For now I can’t say yet when I’ll be back, so please treat this as sick leave until further notice and I’ll keep you posted once I know more.

I won’t be working remotely today. I already sent over the doctor’s note / it’s attached here as well, just so you have it on file.

Sorry for the short notice.

Best,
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
Subject: Sick leave 5th-7th July

Hello HR team,

Need to report that I’m off sick from 05.07.2026 and expect to be away until 07.07.2026 inclusive. I’m not in shape to work, so I won’t be available during those days.

Please log the absence accordingly. If my recovery takes longer than expected I’ll update you, but hopefully that should be it.

Regards,
Andrei</pre></div>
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

I need to let you know I’ve been signed off sick starting 05.07.2026. The current note covers me through 08.07.2026, so I expect to be absent until then and won’t be available for work in that time.

I’ve attached the doctor’s note already, so you should have everything needed. If for some reason recovery takes longer, I’ll update you before Thursday ends, but hopefully I’ll be back after that.

Sorry, not ideal timing.

Thanks,
Chinelo</pre></div>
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
Subject: not coming in - 05/07 to 06/07

Hello People Ops,

I’m feeling sick and need to mark 05/07/2026 and 06/07/2026 as sick days. I won’t come into the office on those dates.

That said, I can still work remotely during this period, so I’ll remain reachable online and handle what I can from home. At the moment I expect to be back after 06/07. Thank you, and sorry for the scrappy email.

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
Subject: Out sick 05/07 to 10/07

Hi David,

Just letting you know I’m off sick starting 05/07/2026 and I expect to be away through 10/07/2026. I won’t be working from home during that time. I’ve attached the doctor’s note already so HR should have what they need, but if anything else is missing pls tell me.

Sorry for the short notice.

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
Subject: Sick leave 5th of July

Hello HR team,

I’m writing to report that I’m unwell and need to take sick leave from 05.07.2026 until 07.07.2026. I won’t be available for work during these days.

I expect to return after that if all goes ok. Please record the absence accordingly. thanks.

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
Subject: Sick but working remotely next week

Hi Abigail,

Bit of a rough one — I’m not well enough to come into the office, so from 05/07/2026 through 12/07/2026 I’ll be working remotely instead. I should still be reachable by email and Teams and can keep on top of the main items, I just need to stay home and not drag myself in.

At the moment I don’t have a note to send over. Since this runs more than a couple of days, I’ll arrange that and forward it once I’ve got it.

If anything urgent comes up, send it my way and I’ll pick it up from home.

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
Subject: not coming in - sick

Hi,

I’m sick and won’t be in from 05.07.2026 to 08.07.2026. I won’t be working during that period.

If needed I can send a note later, but right now I’m honestly just trying to rest and get rid of this. Please mark me absent. sorry for the blunt email.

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
Subject: Sick today

Connor,

I’m unwell and need to call in sick from 05 Jul 2026. At this point I can’t say yet when I’ll be back, so consider it open for now and I’ll keep you posted as soon as I know more. I won’t be working from home.

If this drags on I’ll sort out a doctor’s note and send it over later.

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
Subject: Sick leave 05/07-09/07

Hi People Ops,

Just letting you know I’m unwell and won’t be coming into the office from 05.07.2026 through 09.07.2026. My doctor’s note is attached/already submitted.

I should still be able to work remotely during that period, but I won’t be on site. If anything changes I’ll send an update.

Thanks,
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
Subject: Out sick Monday and Tuesday

Hi Lauren,

I woke up feeling pretty rough and need to take sick leave on 05.07.2026 and 06.07.2026. I won’t be available during those two days and won’t be working from home.

Sorry for the short notice. I’m hoping to be back after that, but I’ll let you know if anything shifts.

Best,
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

Please note that I am sick and will be absent from work from 05.07.2026 until 07.07.2026 inclusive. I won’t be available during this time.

At the moment I expect to return on 08.07, assuming I’m feeling better by then. If you need anything else from me, I can send it once I’m back.

Regards,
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
From: Valentina Marino &lt;valentina.marino@pinecrestmobility.com&gt;
Subject: Re: sick leave for next week

Hi Scott,

Just a heads-up, I’ve been advised to stay offsite due to illness from 05.07.2026 through 13.07.2026. I’ve already provided the doctor’s note.

I won’t come into the office during that time, but I do expect to work remotely across the period and stay reachable online for the usual work stuff. If I hit a point where I can’t keep up, I’ll flag it right away. Bit annoying timing, sorry.

Thanks,
Valentina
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
From: Ibrahim Suleiman &lt;ibrahim.suleiman@brightharborfoods.com&gt;
Subject: Off sick 5th-8th July

Hi,

I’m writing to let you know I’m unwell and will need to be off sick from 05.07.2026 to 08.07.2026. I won’t be able to work during those days.

If needed, I can provide a doctor’s note afterward. Right now the expectation is that I’ll be back on 09.07.2026, provided I recover as expected.

Thanks,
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
Subject: out sick this afternoon

Hi Molly,

Just a quick heads-up — I’m not well and need to log off today, 05/07/2026, from 13:00 until 17:00. I was okay-ish this morning but it got worse after lunch, so I won’t be online for the rest of the afternoon.

Sorry for the short notice.

Anastasia</pre></div>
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

Hello HR team,

I’m writing to let you know that I’m unwell and will be off sick starting 05.07.2026 through 10.07.2026 inclusive. I won’t be available during that time.

I’ve already provided the doctor’s note for this absence, so hopefully that covers what you need from me. If anything else is missing, pls let me know and I’ll sort it once I’m back.

Thanks,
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
Subject: Re: working remotely while ill

Hi Aaron,

Wanted to let you know I’m sick as of 5th of July and won’t be coming into the office for now. I do expect to keep working remotely during this period, provided symptoms stay manageable, so I should still be reachable by email and Teams.

There isn’t a clear end date yet, unfortunately, but I’ll keep you posted as soon as I know more. I’ve already sent over the doctor’s note.

Best,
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
Subject: sick 05/07 and 06/07

Hi People Ops,

I need to report sick leave for 05/07/2026 and 06/07/2026. I’m not fit to work and won’t be in or available on those two days.

At the moment I expect to return after that, assuming things settle down a bit. Sorry, bit rough so keeping this brief.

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
Subject: OOO sick until 07.07

Hi Madison,

I’m emailing to say I’m off sick from 05.07.2026 and currently expect to be away until 07.07.2026. I’m not well enough to work, so I won’t be online or coming in over these days.

If I’m still unwell beyond that, I’ll send through an update and can provide a note if needed later. Sorry this is a bit abrupt.

Thanks,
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
Subject: sick this week / working remote

Hi,

Just letting management know I’m unwell and won’t be coming into the office from 05.07.2026 through 09.07.2026. I should still be able to work from home during that period, just keeping things remote so I don’t spread whatever this is.

If it drags on, I can send over a note from the doctor later, but for now I’m expecting to be back after the 9th.

Thanks,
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

I’m writing to let you know I’m off sick starting 05.07.2026 and expect to be away until 08.07.2026. I won’t be working during that time.

I’ve already got the doctor’s note and am sending it along with this email, so that part should be covered. Sorry for the short notice, I was hoping it would pass but no such luck.

Please mark me absent for those days.

Best,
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
Subject: Sick leave for 05.07 and 06.07

Hello HR team,

Need to report that I’m sick and won’t be able to work on 05.07.2026 or 06.07.2026. At this point I expect to return after that, assuming I’m not still feeling awful by Tuesday.

Not much else to add, just wanted to flag it properly instead of disappearing into Teams like a ghost. Please record the two days as sick leave.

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
Subject: Re: sick leave next week

Sean,

Just a heads-up that I’m ill and won’t be in the office from 05.07.2026 until 12.07.2026. I can still work remotely during that period, so I’m planning to stay online from home rather than take the whole week completely offline.

I’ve already got a doctor’s note and can forward it / attach it for the records, no problem. I may be a bit slower than usual depending how the meds hit me, but I should still be reachable by email and for the main priorities.

Sorry, crap timing.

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
Subject: sick today

Hi People Ops,

I’m not well today and need to call in sick for 05.07.2026 only. I don’t expect this to last beyond today, but right now I’m definitely not fit to come in.

Please log today as sickness absence. Sorry for the messy note, sending this quickly before I crawl back to bed.

Thanks,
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
Subject: out sick starting 05/07

Hi Daniel,

Just a quick heads-up — I’m sick and won’t be in starting 05/07/2026. At the moment I can’t say yet when I’ll be back, so please treat it as sick leave until further notice. I’ve already sent over the doctor’s note / attached it here as well in case needed.

Sorry for the short notice.

Mateo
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
Subject: Sick leave 05.07 - 06.07

Hi Jason,

I’m not feeling well and need to call in sick for 05.07.2026 and 06.07.2026. So I won’t be available on Monday and Tuesday. Hopefully I should be back after that, assuming things clear up.

Sorry, bit abrupt, I woke up feeling really rough this morning. I’ll keep you posted if anything changes, but for now please mark me out for those two days.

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
Subject: Medical leave from 5th of July

Hello HR team,

I’m writing to let you know that I have been signed off sick from 5th of July through 17th of July 2026. I will not be able to work during this period. My doctor’s note has already been provided, but if you need me to resend it please let me know and I can do that once I’m able.

Apologies for the plain email, a bit under the weather and trying to get this sent before I log off fully. Please record the absence accordingly.

Kind regards,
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
Subject: WFH today - 05.07

Hi Olivia,

Feeling unwell today, 05.07.2026, so I won’t come into the office. I can still work remotely for the day and will stay reachable by email/Teams, just not in person. Expecting this to be only for today.

Sorry for the late ping.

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
Subject: Sick today, 05 July

Hello People Ops,

I need to report that I’m off sick starting today, 05 July 2026. Right now I don’t know how long I’ll be out, so this is open for now and I’ll send an update as soon as I have a better idea. I won’t be working while I’m off.

If this runs longer I can send through a medical note later, no problem. Sorry this note is a little messy — rough morning.

Thanks,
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
Subject: sick leave 05/07 - 09/07

Hi Megan,

Just letting you know I’m unwell and won’t be able to come in from 05.07.2026 through 09.07.2026. I’m planning to take those days fully off and rest, so I won’t be working from home either.

Since it’s most of the week, if HR needs anything formal I can send it over later once I’ve sorted it. Sorry for the short notice.

Thanks,
Luca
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

I need to log that I’m off sick today, 05/07/2026, from 09:00 until 13:00. Not a full day — I should be back online after 1pm if all goes to plan.

Just wanted to send this through now so it’s recorded properly. Thanks.

Best,
Priya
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

I’m writing to let you know I’m dealing with a health issue starting 05.07.2026 and currently expect this to run until 11.07.2026. I won’t be coming into the office during that period, but I will be working remotely as much as planned for the week, just from home.

I’ve already provided the doctor’s note, so that part should be covered. If anything changes with the dates or if I need to step back more than expected, I’ll update you right away. Sorry, bit of a messy week on my side.

Regards,
Tomasz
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
Subject: Sick leave notice

Hi management team,

I’m not feeling well and need to report sick leave from 5th of July 2026 until 8th of July 2026. I won’t be available for work during these days and won’t be attending onsite.

My doctor’s note has already been submitted/attached for the absence period. Please let me know if anything else is needed from me, though I may reply a bit slowly while recovering.

Kind regards,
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
Subject: Feeling rough - working remotely for now

Hi Sarah,

Quick heads-up: I’m sick starting today, 05.07.2026. I don’t know yet how long this will last, so for now it’s open and I’ll keep you posted once I have a clearer idea.

I won’t come into the office, but I can work remotely during this period. If it gets worse and I need to stop completely, I’ll let you know straight away. Since I don’t have an end date yet, I can send any paperwork later if it turns into a longer absence.

Thanks,
Diego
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
Subject: out sick 05/07 and 06/07

Hi Thomas,

Just a quick note to let you know I’m sick and won’t be in on 05/07/2026 and 06/07/2026. I’m planning to take both days fully off, so I won’t be working from home either.

Sorry for the short notice. I should be back after that if things improve as expected.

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
Subject: Sick leave notification 05.07.2026 - 14.07.2026

Hello Payroll team,

I’m writing to inform you that I am on sick leave starting 05.07.2026, with the current end date given as 14.07.2026. I will be absent from work during this entire period and won’t be available.

The doctor’s note has already been provided / attached for your records. If anything changes with the return date I’ll send an update, but for now please record my absence through 14 July.

Apologies, bit of a rough week and I wanted to make sure this reached the right mailbox.

Best,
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

I’ve come down with something and need to call in sick from 5th July through 7th July. I won’t be online or coming into the studio during those days.

At the moment I’m expecting to return after the 7th, assuming I’m better by then. Sorry, not ideal timing.

Thanks,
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
Subject: Sick today - 05.07.2026

Hi HR team,

I’m unwell today, 05.07.2026, and need to take the day as sick leave. I don’t expect to be available and won’t be working remotely.

I’m hoping it’s just for today and that I’ll be back tomorrow.

Regards,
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
Subject: Re: working remotely while sick

Hi Andrew,

Just letting you know I’m not well starting 05.07.2026. I won’t come into the office for now, but I will be working remotely during this period and will keep up with what I can from home.

I don’t have a firm return-to-office date yet, so consider this open for the moment and I’ll keep you posted once I know more. The doctor’s note has already been submitted, so that part is covered.

Sorry, a bit fuzzy today but wanted to send this early.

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
Subject: sick leave starting 05/07

Hi People Ops,

Just letting you know I’m on sick leave starting 05/07/2026 and my doctor has signed me off through 19.08.2026. I won’t be working during that period and won’t be coming in.

The medical certificate is attached / already provided for your records. If you need anything else from me admin-wise, please email and I’ll reply when I can.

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

I’m not well and need to call out sick from 5 July through 12 July. I won’t be available or online during that time.

If things change I’ll let you know, and if HR needs paperwork later I can sort it once I’m back. Sorry for the short notice.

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
From: leila.benali@hollowbrookretail.com
Subject: Sick but working from home 05-07 July

Hello HR team,

I wanted to let you know I’ve been unwell since 05.07.2026. For the period from 05.07 to 07.07, I will not come into the office, but I can work remotely during those days.

So I’m not taking fully offline time, just switching to home-based work while I recover a bit. I should be back onsite after 07/07 if all goes normally.

Thank you,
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
Subject: Re: sick leave 5th-6th July

Hi Chloe,

Feeling pretty rough, so I need to be off sick on 5th of July and 6th of July. I’m planning to rest and won’t be reachable for work stuff much, maybe not at all tbh.

At the moment I expect to return after the 6th if I’m better. Sorry, bit abrupt.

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
Subject: Sick leave from 05.07 - ongoing

Hello,

I need to report that I’m unwell and will be out sick starting 05.07.2026. At this point I can’t confirm an end date yet, so please treat this as leave until further notice.

I won’t be working from home while I recover. If the absence continues, I can send through a medical note once I’ve had the follow-up appointment and know more. I’ll keep you posted as soon as I have a clearer return date.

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
Subject: Sick leave / working remote 05/07-15/07

Hi Rebecca,

Just letting you know I’m unwell and won’t be coming into the office starting 05/07/2026. At the moment I expect this to run through 15/07/2026.

I can still work remotely during that period, so I’ll stay reachable by email/Teams and keep things moving as best I can, just not onsite. I’ve already sent over the doctor’s note as well.

Sorry for the messy note, bit foggy today.

Thanks,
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
Subject: Out sick 5th of July to 9th of July

Hello People Ops,

I need to report that I’m off sick from 5th of July and expecting to be away until 9th of July. I won’t be working during those days.

If needed I can send any follow-up paperwork once I’ve been seen properly, but for now I just wanted to make sure the absence is logged. Sorry this is brief, feeling pretty rough and a bit all over the place.

Best,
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

I’m not well today and need to take sick leave for 05.07.2026. I’m expecting to be back tomorrow, so this should just be for today only.

I won’t be online much, if at all. Sorry for the short notice.

Cheers,
Oliver</pre></div>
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
Subject: Re: sick leave 05/07 to 08/07

Hi Benjamin,

Quick note to say I’m sick and won’t be in the office from 05/07 until 08/07. I should still be able to work remotely during those days, so I’ll keep up with email and the main priorities, just from home rather than onsite.

If anything changes I’ll let you know, and if I get worse I may need to step back more fully, but right now the plan is remote work through that period. Sorry, wording not great today.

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
Subject: Off sick 05.07 - 06.07

Hi HR team,

I’m writing to let you know I’m unwell and will be off sick on 05.07.2026 and 06.07.2026. At this point I expect to return after that.

I won’t be available for work while I’m out. Please record the absence accordingly. Sorry for sending this a bit bluntly, head is pounding tbh.

Regards,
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

I’m not well and need to call in sick starting 05.07.2026. At this point I can’t say yet when I’ll be back, so please treat it as sick leave until further notice and I’ll update you as soon as I know more.

I’ve already sent over the doctor’s note / attached it here as well. I won’t be working from home.

Sorry for the short notice.

Best,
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

Hello Management,

Just to let you know I’m sick and won’t be able to come in from 05/07/2026 through 07/07/2026. I’m expecting to be back after that if things improve as planned.

I won’t be available for work during those days. If anything urgent comes up, please reassign it for now.

Thanks,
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
Subject: Re: Sick leave / remote work next week

Hi Sophie,

I wanted to let you know I’m unwell from 05.07.2026 and likely through 13.07.2026. I won’t be coming into the office during that period, but I will be working remotely as much as needed and should still be reachable by email and Teams, barring naps/medicine etc.

Since it runs more than a few days, if a medical note is needed I can send that on once I’ve got it sorted. For now please mark me as out sick but working from home during these dates.

Thanks and sorry, bit rough today.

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

Please note that I am on sick leave from 05.07.2026 until 08.07.2026 inclusive. I’m not fit to work and will be absent from the office during this period.

My doctor’s note has already been provided and should be on file; attaching again just in case because email has been weird lately.

Regards,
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
Subject: Off sick 5th-6th July

Hi Mark,

Just letting you know I’m sick and won’t be in on 5th of July and 6th of July 2026. I’m planning to rest properly and should be back after that, assuming no surprises.

I won’t be online or working from home while I recover. Sorry for the inconvenience and the slightly blunt note — not feeling great.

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
Subject: Sick leave 05/07 - 16/07

Hi People Ops,

Just letting you know I&#39;m off sick starting 05.07.2026 and expected back after 16.07.2026. I won&#39;t be coming into the office during that period, but I will be working remotely where possible and keeping an eye on urgent items.

I&#39;ve already attached / submitted the doctor&#39;s note for the leave.

Sorry for the short notice.

Best,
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

I&#39;m not feeling well and need to step away today, 05.07.2026, from 10:00 to 15:00. So I&#39;ll be out for that block and then should be back online after 3pm if things settle down.

Sorry, a bit last minute.

Thanks,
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
Subject: Sick leave notice

Hello HR team,

I wanted to inform you that I&#39;m unwell and will be on sick leave from 05.07.2026 through 10.07.2026. At the moment I don&#39;t expect to be available for work during these days.

If needed, I can send over a medical note once I have it sorted, since the absence runs several days. Please mark me as out for this period.

Apologies for the inconvenience.

Regards,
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
Subject: Working remote while sick

Hi Victoria,

I woke up sick today, 05.07.2026, so I won&#39;t come into the office. For now this is open-ended a bit — I&#39;ll keep you posted depending on how I feel over the next days.

I should still be able to work remotely in the meantime, so I&#39;ll stay reachable on email and Teams and keep moving what I can from home. If it gets worse and I need to stop completely, I&#39;ll let you know asap.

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
Subject: sick leave 5th of July to 7th of July

Hello,

Just a quick note to say I&#39;m sick and won&#39;t be able to work from 05.07.2026 until 07.07.2026. I expect to return on 08.07 if recovery goes normally.

I won&#39;t be available during that time. Sorry for the disruption, esp. with schedules being busy right now.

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
Subject: out sick 05/07 - 09/07

Hi Jacob,

Just letting you know I’m off sick starting 05.07.2026 and I’m expected to be away through 09.07.2026. I won’t be able to work or log in during that period.

I’ve attached the doctor’s note already so you should have what you need on file. Sorry for the short notice.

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
Subject: sick leave / working remote 5-6 July

Hello HR team,

I’m not well and won’t be coming into the office on 05.07.2026 and 06.07.2026. That said, I can still work remotely during those two days and will stay reachable by email and Slack, just maybe a bit slower than usual if I need breaks.

At the moment I expect to be back to normal after 06.07.2026. Please mark this accordingly.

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

I wanted to let you know I’m unwell and need to take sick leave from 05.07.2026 until 08.07.2026 inclusive. I won’t be available for work during these days.

If anything changes I’ll update you, and if the absence needs any paperwork afterward I can send it along then. Sorry, bit rough today so keeping this brief.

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
Subject: sick leave starting 05.07

Hi People Ops,

Writing to report that I’m on sick leave from 05.07.2026 and, based on medical advice, expect to be out until 18.07.2026. I won’t be working during this time.

The doctor’s note has already been provided/attached for the record. If you need anything else from me for payroll or absence tracking, please let me know and I’ll respond when I’m able.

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
Subject: sick today

Hey Ella,

I woke up feeling pretty awful, so I need to call in sick for today, 05.07.2026. I don’t expect it to be more than today, but I’ll message if that changes. I won’t be online or coming in.

Sorry for the inconvenience.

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
