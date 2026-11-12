# Dataset Report

- Cases: **82**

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
| `p_department_involved` | `0.35` |
| `p_cancelled` | `0.08` |
| `p_confirmed_new_time` | `0.7` |
| `p_virtual` | `0.65` |
| `p_link_changed_when_virtual` | `0.25` |
| `max_proposals` | `4` |
| `min_attendees` | `2` |
| `max_attendees` | `4` |
| `p_rsvp_on_confirmed` | `0.65` |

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@northforge.io
From: aisha.khan@northforge.io
Subject: Re: Q3 budget sync moved to 11:15 today

Hi Finance team,

Quick heads-up from Product: I had to push the Q3 budget sync (Ref: MTG-482913) from 09.07.2026 at 10:00 to 09.07.2026 at 11:15. Noah is still on it with me.

This is still on Zoom, same link as before: https://northforge.zoom.us/j/8349201745

Please just respond on the updated invite when you get a sec.

Thanks,
Aisha Khan
Product, NorthForge Labs</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@northforge.io&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthForge Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@northforge.io&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthForge Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-482913</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Q3 budget sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Aisha Khan&quot;,
    &quot;Noah&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://northforge.zoom.us/j/<span style="color:#b5cea8;">8349201745</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lucia.bianchi@solvantahealth.com
From: hiro.tanaka@solvantahealth.com
Subject: Ops handoff review - can we move it?

Hi Lucia,

Sorry, need to reshuffle the Operations handoff review, Ref: cal-7f3a19c2. We had it for 07.07.2026 at 14:30, but that slot&#39;s not going to work on my side.

Could you reply with which of these works best for you and the Clinical Programs side?
- 10.07.2026 at 13:30
- 11.07.2026 at 15:00
- 12.07.2026 at 14:15

If any of those are fine, we&#39;ll keep it in Building C, Room 214. Mateo should still be joining too.

Thanks,
Hiro Tanaka
Operations
Solvanta Health</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@solvantahealth.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Solvanta Health&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Bianchi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.bianchi@solvantahealth.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Clinical Programs&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Solvanta Health&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-7f3a19c2&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Operations handoff review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Hiro Tanaka&quot;,
    &quot;Lucia Bianchi&quot;,
    &quot;Mateo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Building C, Room <span style="color:#b5cea8;">214</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@riverquilltech.com
From: kwame.mensah@riverquilltech.com
Subject: Intern onboarding check-in rescheduled

Hi HR team,

Just flagging that the Intern onboarding check-in, Meeting ID: MEET-2026-1044, has been moved. It was originally set for 15.07.2026 at 09:15, and it&#39;s now scheduled for 17.07.2026 at 09:30.

We&#39;ll still meet in HQ South, Floor 3, Cedar Room. Sara, Owen, and Mina are the same attendees from the Engineering side.

No action needed from Human Resources, just making sure RiverQuill Tech has the updated timing on file.

Best,
Kwame Mensah
Engineering - RiverQuill Tech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Mensah&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kwame.mensah@riverquilltech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RiverQuill Tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@riverquilltech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RiverQuill Tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1044</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Intern onboarding check-in&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Kwame Mensah&quot;,
    &quot;Sara&quot;,
    &quot;Owen&quot;,
    &quot;Mina&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;HQ South, Floor <span style="color:#b5cea8;">3</span>, Cedar Room&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: daniel.brooks@brightharbor.ai
From: elena.petrova@brightharbor.ai
Subject: Forecast model review - new time + new Zoom link

Hi Daniel,

Need to bump our Forecast model review (Meeting ID: MTG-551204) from 13.07.2026 at 16:00 to 13.07.2026 at 17:00. Same day, just an hour later.

Also important: the Zoom link changed, so please use this one and not the old invite details:
https://zoom.us/j/91234567890

Once the updated invite hits, can you accept/decline there? Just want to keep Strategy and Data Science calendars straight at BrightHarbor AI.

Thanks,
Elena Petrova
Data Science
BrightHarbor AI</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Petrova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.petrova@brightharbor.ai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Science&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BrightHarbor AI&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Brooks&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniel.brooks@brightharbor.ai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Strategy&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BrightHarbor AI&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-551204</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Forecast model review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Elena Petrova&quot;,
    &quot;Daniel Brooks&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://zoom.us/j/<span style="color:#b5cea8;">91234567890</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@cedarstoneenergy.com
From: mariana.costa@cedarstoneenergy.com
Subject: Cancelled: Office renovation walkthrough on 08.07

Hi Facilities,

The Office renovation walkthrough is cancelled. Ref: cal-b29d44ef.

This was the one booked for 08.07.2026 at 11:30 at the Annex Building, Lobby. No need to hold the space for me and Leo after all - plans changed last minute, annoyingly.

Please cancel the room/setup on the Facilities side as well.

Thanks,
Mariana Costa
Procurement, CedarStone Energy</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Costa&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.costa@cedarstoneenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarStone Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@cedarstoneenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarStone Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-b29d44ef&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Office renovation walkthrough&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mariana Costa&quot;,
    &quot;Leo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Annex Building, Lobby&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Lauren Hayes &lt;lauren.hayes@mapleforgeindustries.com&gt;
From: Petar Dimitrov &lt;petar.dimitrov@mapleforgeindustries.com&gt;
Subject: Line efficiency review moved to 10:00

Hi Lauren,

Quick heads-up from Operations Excellence: I had to shift the Line efficiency review we had booked for 06.07.2026 at 08:30. It’s now set for 06.07.2026 at 10:00 instead.

We’ll still meet in Plant West, Room 2C with Stefan and Nia from the Manufacturing side joining as planned. Ref: MTG-642305.

Could you just respond on the updated invite when it hits your calendar?

Thanks,
Petar Dimitrov
Operations Excellence
MapleForge Industries</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Petar Dimitrov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;petar.dimitrov@mapleforgeindustries.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations Excellence&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MapleForge Industries&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lauren Hayes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lauren.hayes@mapleforgeindustries.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Manufacturing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MapleForge Industries&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-642305</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Line efficiency review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Petar Dimitrov&quot;,
    &quot;Lauren Hayes&quot;,
    &quot;Stefan&quot;,
    &quot;Nia&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Plant West, Room 2C&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: IT &lt;it@springleafcare.com&gt;
From: Adele Moreau &lt;adele.moreau@springleafcare.com&gt;
Subject: Re: Scheduling system update - time change

Hi IT team,

Need to move the Scheduling system update with Jin from the Care Programs side. It was sitting at 12.07.2026, 09:45, but I’ve pushed it to 11:15 the same day.

Also, please note the Zoom details changed, so use this link for the call:
https://springleafcare.zoom.us/j/8976123405

Meeting ID: MEET-2026-1028. Once the revised invite comes through, please RSVP there.

Thanks,
Adele Moreau
Care Programs
SpringLeaf Care</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Adele Moreau&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;adele.moreau@springleafcare.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Care Programs&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SpringLeaf Care&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@springleafcare.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SpringLeaf Care&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1028</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Scheduling system update&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Adele Moreau&quot;,
    &quot;Jin&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://springleafcare.zoom.us/j/<span style="color:#b5cea8;">8976123405</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Emma Collins &lt;emma.collins@violetmesa.com&gt;
From: Ousmane Diallo &lt;ousmane.diallo@violetmesa.com&gt;
Subject: Market scan debrief - can we pick a new slot?

Hi Emma,

The Market scan debrief we had for 04.07.2026 at 14:15 needs to move, annoyingly. I’m trying to keep Luca on it too, so before I rebook anything for the Strategy and Research teams, can you tell me which of these works best?

- 06.07.2026 at 14:30
- 07.07.2026 at 15:00
- 08.07.2026 at 13:45

We can use the same Zoom room:
https://violetmesa.zoom.us/j/8790342156

Ref: MTG-187554.

Just reply with your preference, or if none of those are workable say so and we’ll sort something else. Thx.

Best,
Ousmane Diallo
Strategy
VioletMesa Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ousmane Diallo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ousmane.diallo@violetmesa.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Strategy&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VioletMesa Advisory&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emma Collins&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.collins@violetmesa.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VioletMesa Advisory&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-187554</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Market scan debrief&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ousmane Diallo&quot;,
    &quot;Emma Collins&quot;,
    &quot;Luca&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://violetmesa.zoom.us/j/<span style="color:#b5cea8;">8790342156</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@cedarglass.com
From: Lucie Bernard &lt;lucie.bernard@cedarglass.com&gt;
Subject: Invoice backlog review moved back a bit

Hi Accounting team,

Small change from Finance: the Invoice backlog review that was down for 11.07.2026 at 13:00 has been moved to 14:15 the same afternoon.

Still in Finance Wing, Room 14. Kai, Monica, and Reza are unchanged on the attendee side. Meeting ID: cal-98d441ab.

No action needed from Accounting, just flagging it so nobody turns up an hour early by mistake.

Regards,
Lucie Bernard
Finance
CedarGlass</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Lucie Bernard&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucie.bernard@cedarglass.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarGlass&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;accounting@cedarglass.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Accounting&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CedarGlass&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-98d441ab&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Invoice backlog review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Lucie Bernard&quot;,
    &quot;Kai&quot;,
    &quot;Monica&quot;,
    &quot;Reza&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Finance Wing, Room <span style="color:#b5cea8;">14</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Dylan Cooper &lt;dylan.cooper@stoneharborlabs.com&gt;
From: Mei Lin &lt;mei.lin@stoneharborlabs.com&gt;
Subject: Re: Experiment readout review

Hi Dylan,

Sorry, need to bump our Experiment readout review. We had it at 12:15 on 08.07.2026, but 13:30 will work better from the Research side.

Still a Zoom meeting, same link below:
https://stoneharborlabs.zoom.us/j/8334701298

Ref: MTG-918230. If Product is okay with the shift, please just accept the updated invite when it comes through. StoneHarbor Labs calendar has been a bit weird today so if it lands twice, ignore the older one.

Thanks,
Mei Lin
Research
StoneHarbor Labs</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mei Lin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@stoneharborlabs.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StoneHarbor Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Cooper&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.cooper@stoneharborlabs.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StoneHarbor Labs&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-918230</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Experiment readout review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mei Lin&quot;,
    &quot;Dylan Cooper&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://stoneharborlabs.zoom.us/j/<span style="color:#b5cea8;">8334701298</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: salesops@auroraplain.com
From: rafael.sousa@auroraplain.com
Subject: territory planning sync moved to 15/07

Hi Sales Operations,

Need to shift the Territory planning sync that was on 14.07.2026 at 16:00. It’s now set for 15.07.2026 at 16:30 instead. Same Zoom as before for me, Mira and Evan: https://auroraplain.zoom.us/j/8901452367

Ref: MEET-2026-1107

No action needed from the Sales Operations side, just sending the update through. AuroraPlain

Thanks,
Rafael Sousa
Sales</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Sousa&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rafael.sousa@auroraplain.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraPlain&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;salesops@auroraplain.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraPlain&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1107</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Territory planning sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Rafael Sousa&quot;,
    &quot;Mira&quot;,
    &quot;Evan&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://auroraplain.zoom.us/j/<span style="color:#b5cea8;">8901452367</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nathan.cole@driftwoodmobility.com
From: anika.bose@driftwoodmobility.com
Subject: Re: App navigation review

Hi Nathan,

Sorry, need to move our App navigation review that was sitting on 07.07.2026 at 11:30. I’m trying to keep Design and Product aligned before we pull Rina and Jules back in, but that slot is gone on my side.

Could you reply with which of these works better for you?
- 09.07.2026 at 11:45
- 10.07.2026 at 12:15

If one of those is fine, I’ll lock it in for Nathan Cole, Rina, Jules, and me. Same Zoom link here: https://driftwoodmobility.zoom.us/j/8246135790

Meeting ID: MTG-762501

thx,
Anika Bose
Product
Driftwood Mobility</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Anika Bose&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;anika.bose@driftwoodmobility.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Driftwood Mobility&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nathan Cole&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nathan.cole@driftwoodmobility.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Driftwood Mobility&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-762501</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;App navigation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Anika Bose&quot;,
    &quot;Nathan Cole&quot;,
    &quot;Rina&quot;,
    &quot;Jules&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://driftwoodmobility.zoom.us/j/<span style="color:#b5cea8;">8246135790</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: risk@evercrestbank.com
From: mirela.popescu@evercrestbank.com
Subject: Findings remediation review rescheduled

Hi Risk team,

Quick heads-up from Audit: the Findings remediation review with Sean was originally booked for 05.07.2026 at 10:15, but it has been moved to 06.07.2026 at 10:30.

We’ll still meet in person in Central Office, Risk Room 4. Please respond on the updated calendar invite when you get a sec so the Risk side is covered properly.

Meeting ID: cal-4f88a2d1

Regards,
Mirela Popescu
Audit
EverCrest Bank</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mirela Popescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mirela.popescu@evercrestbank.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Audit&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EverCrest Bank&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;risk@evercrestbank.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Risk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EverCrest Bank&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-4f88a2d1&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Findings remediation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mirela Popescu&quot;,
    &quot;Sean&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Central Office, Risk Room <span style="color:#b5cea8;">4</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: abigail.ross@northharvest.com
From: joon.seo@northharvest.com
Subject: Distribution review pushed back today

Hi Abigail,

The Distribution review for Supply Planning / Operations is sliding later today. We had it at 15.07.2026, 13:15, but it’s now 15.07.2026 at 14:45.

Still in person, same place: Logistics Hub, Room 8. Tariq is still on it too.

Meeting ID: MTG-155620

No need to reply, just didn’t want the old time hanging around. NorthHarvest

- Joon Seo
Operations</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Joon Seo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;joon.seo@northharvest.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthHarvest&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Abigail Ross&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;abigail.ross@northharvest.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Supply Planning&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthHarvest&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-155620</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Distribution review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Joon Seo&quot;,
    &quot;Abigail Ross&quot;,
    &quot;Tariq&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Logistics Hub, Room <span style="color:#b5cea8;">8</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@wavepointmedia.com
From: celine.dubois@wavepointmedia.com
Subject: Campaign budget approval - can we move it?

Hi Finance,

Our Campaign budget approval slot from 10.07.2026 at 09:30 doesn’t work anymore on my side, sorry. Before I send a revised invite around to Marco and Isha, could the Finance team let me know which of these is workable:

- 13.07.2026 at 09:45
- 14.07.2026 at 10:15
- 15.07.2026 at 09:30

We can keep it on Zoom here: https://wavepointmedia.zoom.us/j/8097642315

Please just reply with your preference and I’ll lock the one that gets us over the line fastest. Ref: MEET-2026-1245

Thanks,
Celine Dubois
Media Buying
WavePoint Media</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Celine Dubois&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;celine.dubois@wavepointmedia.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Media Buying&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WavePoint Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@wavepointmedia.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WavePoint Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1245</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Campaign budget approval&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Celine Dubois&quot;,
    &quot;Marco&quot;,
    &quot;Isha&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://wavepointmedia.zoom.us/j/<span style="color:#b5cea8;">8097642315</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Molly Jenkins &lt;molly.jenkins@cinderpath.com&gt;
From: Pedro Carvalho &lt;pedro.carvalho@cinderpath.com&gt;
Subject: Re: Firmware test review moved to 16:30 today

Hi Molly,

Quick heads-up from Engineering: I had to bump our Firmware test review (Meeting ID: MTG-320441) from 09.07.2026 at 15:15 to today, 09.07.2026 at 16:30 instead.

Still a virtual call, same Zoom link as before:
https://cinderpath.zoom.us/j/8412096735

If that still works for QA, please just respond on the updated invite when it lands. Sorry for the shuffle.

Thanks,
Pedro Carvalho
Engineering
CinderPath Robotics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Pedro Carvalho&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;pedro.carvalho@cinderpath.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CinderPath Robotics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Molly Jenkins&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;molly.jenkins@cinderpath.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;QA&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CinderPath Robotics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-320441</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Firmware test review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Pedro Carvalho&quot;,
    &quot;Molly Jenkins&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://cinderpath.zoom.us/j/<span style="color:#b5cea8;">8412096735</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@hollowbrook.com
From: Noura Khalil &lt;noura.khalil@hollowbrook.com&gt;
Subject: Contract exception review - time moved

Hello Management team,

Just noting that the Contract exception review, Ref: cal-d7a109ce, has been pushed back on 16/07/2026. It was set for 11:00 and is now confirmed for 12:30.

We will keep it in Executive Wing, Room 11. Damon, Ari, and Selin already have the updated time from my side, so no action needed unless there is a room conflict.

Sending this over from Legal so your team has the right slot on record.

Regards,
Noura Khalil
Legal
HollowBrook</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Noura Khalil&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;noura.khalil@hollowbrook.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HollowBrook&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@hollowbrook.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HollowBrook&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-d7a109ce&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Contract exception review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Noura Khalil&quot;,
    &quot;Damon&quot;,
    &quot;Ari&quot;,
    &quot;Selin&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Executive Wing, Room <span style="color:#b5cea8;">11</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Julia Evans &lt;julia.evans@silvershoretech.com&gt;
From: Tenzin Dorji &lt;tenzin.dorji@silvershoretech.com&gt;
Subject: Escalation review rescheduled + new Zoom link

Hi Julia,

Need to move the Escalation review (Meeting ID: MTG-884510). The original slot was 04.07.2026 at 08:45, but it’s now rescheduled to 06.07.2026 at 09:00.

Also, important bit: the call link changed. Please use this one for the Support/Engineering review with Omar:
https://silvershoretech.zoom.us/j/8184529031

Can you accept or decline on the updated invite when you get a sec? Thanks, and sorry for the churn.

Best,
Tenzin Dorji
Support
SilverShore Tech</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tenzin Dorji&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tenzin.dorji@silvershoretech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverShore Tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Julia Evans&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;julia.evans@silvershoretech.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverShore Tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-884510</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Escalation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Tenzin Dorji&quot;,
    &quot;Julia Evans&quot;,
    &quot;Omar&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://silvershoretech.zoom.us/j/<span style="color:#b5cea8;">8184529031</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@maplehorizon.com
From: Valentina Rossi &lt;valentina.rossi@maplehorizon.com&gt;
Subject: Workspace allocation review - can we move this?

Hi Facilities,

Need to reschedule the Workspace allocation review, Ref: MEET-2026-1320. We were holding 06.07.2026 at 14:30 in the Main Office, Facilities Desk Meeting Area, but that time no longer works on the Operations side.

Could your team let me know which of these is possible instead?
- 08.07.2026 at 14:45
- 09.07.2026 at 15:15

Noah is flexible on either, I think. Please reply with the slot that works best for Facilities and I’ll confirm it back / update the booking once we settle it.

Thanks,
Valentina Rossi
Operations
Maple Horizon</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Rossi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.rossi@maplehorizon.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Maple Horizon&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@maplehorizon.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Maple Horizon&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1320</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Workspace allocation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Valentina Rossi&quot;,
    &quot;Noah&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Main Office, Facilities Desk Meeting Area&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Lauren Bishop &lt;lauren.bishop@crystalfern.com&gt;
From: Mohamed Said &lt;mohamed.said@crystalfern.com&gt;
Subject: PO reconciliation review moved to 14 July

Hi Lauren,

Accounting had to shift the PO reconciliation review a bit. Meeting ID: MTG-603117 was originally booked for 12.07.2026 at 15:45, and it’s now set for 14.07.2026 at 15:15.

We’ll still meet in person in South Tower, Room 22. Ilan and Suri are included on the updated calendar item as well.

Please RSVP on the revised invite when it comes through so Procurement is covered on numbers.

Thanks,
Mohamed Said
Accounting
CrystalFern</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mohamed Said&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mohamed.said@crystalfern.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Accounting&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrystalFern&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lauren Bishop&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lauren.bishop@crystalfern.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrystalFern&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-603117</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;PO reconciliation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mohamed Said&quot;,
    &quot;Lauren Bishop&quot;,
    &quot;Ilan&quot;,
    &quot;Suri&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;South Tower, Room <span style="color:#b5cea8;">22</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: it@bluecanopyhealth.com
From: ewa.wisniewska@bluecanopyhealth.com
Subject: Portal issue triage moved to 13:15 today

Hi IT team,

Quick heads-up from Clinical Operations: the Portal issue triage that was on 07.07.2026 at 12:00 has been moved to 07.07.2026 at 13:15 instead. Same attendees on our side, incl. Ewa Wisniewska, Lena and Chris.

No other changes, and the Zoom stays the same: https://bluecanopyhealth.zoom.us/j/8369102457
Ref: cal-3a20bc91

Thanks,
Ewa Wisniewska
Clinical Operations
BlueCanopy Health</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ewa Wisniewska&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ewa.wisniewska@bluecanopyhealth.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Clinical Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueCanopy Health&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@bluecanopyhealth.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueCanopy Health&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-3a20bc91&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Portal issue triage&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ewa Wisniewska&quot;,
    &quot;Lena&quot;,
    &quot;Chris&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://bluecanopyhealth.zoom.us/j/<span style="color:#b5cea8;">8369102457</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: brooke.simmons@meadowlink.com
From: haruto.mori@meadowlink.com
Subject: Re: Agreement redline review - can we move this?

Hi Brooke,

Need to shift our Agreement redline review with Legal a bit. We were set for 11.07.2026 at 10:45, but that slot no longer works on my side in Partnerships.

Could you reply and let me know which of these is better for you?
- 17.07.2026 at 10:30
- 19.07.2026 at 11:15

Once you pick one, I’ll lock it in. Same Zoom link if we keep it: https://meadowlink.zoom.us/j/8671209345
Meeting ID: MTG-712944

Thanks,
Haruto Mori
Partnerships, MeadowLink</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Haruto Mori&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;haruto.mori@meadowlink.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Partnerships&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MeadowLink&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brooke Simmons&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brooke.simmons@meadowlink.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MeadowLink&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-712944</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Agreement redline review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Haruto Mori&quot;,
    &quot;Brooke Simmons&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://meadowlink.zoom.us/j/<span style="color:#b5cea8;">8671209345</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@verdelane.com
From: laila.hassan@verdelane.com
Subject: Training schedule update rescheduled for 13/07

Hello HR team,

Just sending the corrected time for the Training schedule update. The session was originally booked for 13.07.2026 at 08:30, but Operations has moved it to 13.07.2026 at 09:45.

This is still in person at Training Center, Room 1. Finn and Amina are still expected along with Laila Hassan.

Please note this against Ref: MEET-2026-1414. No action needed from Human Resources beyond the time update.

Best,
Laila Hassan
Operations
VerdeLane</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Laila Hassan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;laila.hassan@verdelane.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VerdeLane&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@verdelane.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VerdeLane&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1414</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Training schedule update&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Laila Hassan&quot;,
    &quot;Finn&quot;,
    &quot;Amina&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Training Center, Room <span style="color:#b5cea8;">1</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: megan.doyle@ironcedar.com
From: thiago.lima@ironcedar.com
Subject: cancelling Sprint scope adjustment

Hi Megan,

We are cancelling the Sprint scope adjustment that was scheduled for 08.07.2026 at 17:00. A conflict came up and it makes more sense to drop this one for now rather than force a rushed call.

Please disregard the Zoom for this booking: https://ironcedar.zoom.us/j/8509123467. Bruno and Kira were on it too, so I’ll let the rest of the Product/Engineering group know separately.

Meeting ID: MTG-260319

Best,
Thiago Lima
Engineering
IronCedar</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Thiago Lima&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;thiago.lima@ironcedar.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronCedar&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Megan Doyle&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;megan.doyle@ironcedar.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronCedar&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-260319</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Sprint scope adjustment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Thiago Lima&quot;,
    &quot;Megan Doyle&quot;,
    &quot;Bruno&quot;,
    &quot;Kira&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://ironcedar.zoom.us/j/<span style="color:#b5cea8;">8509123467</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@opalharbor.com
From: nina.markovic@opalharbor.com
Subject: Service backlog review moved to 10:45

Hi Management team,

Small change for the Service backlog review: the meeting that was on 16.07.2026 at 09:15 has been pushed to 10:45 the same day. This is the one with Nina Markovic and Elias from Customer Experience.

It will still be on Zoom here:
https://opalharbor.zoom.us/j/8765401239
Ref: cal-7ac912ef

Please respond on the updated invite when you get a sec.

Thanks,
Nina Markovic
Customer Experience
OpalHarbor</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nina Markovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nina.markovic@opalharbor.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Experience&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalHarbor&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@opalharbor.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalHarbor&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-7ac912ef&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Service backlog review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Nina Markovic&quot;,
    &quot;Elias&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://opalharbor.zoom.us/j/<span style="color:#b5cea8;">8765401239</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: claire.hudson@rivermint.com
From: youssef.amrani@rivermint.com
Subject: Re: Vendor due diligence review moved to 06.07

Hi Claire,

Quick one from Compliance — I need to move our Vendor due diligence review, Ref: MTG-811047. The slot we had on 03.07.2026 at 11:45 won’t work anymore.

I’ve rescheduled it for 06.07.2026 at 12:15 in Compliance Office, Room 9. Pia is still included.

Could you please respond on the updated invite when you get a sec, so Operations is covered on the headcount side.

Thanks,
Youssef Amrani
Compliance
RiverMint</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Youssef Amrani&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;youssef.amrani@rivermint.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Compliance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RiverMint&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Claire Hudson&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;claire.hudson@rivermint.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RiverMint&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-811047</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Vendor due diligence review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Youssef Amrani&quot;,
    &quot;Claire Hudson&quot;,
    &quot;Pia&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Compliance Office, Room <span style="color:#b5cea8;">9</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: legal@pinecrestadvisory.com
From: greta.muller@pinecrestadvisory.com
Subject: Engagement letter review - can Legal confirm a new slot?

Hi Legal team,

Sorry, need to reshuffle the Engagement letter review (Meeting ID: MEET-2026-1552). The original hold was for 09.07.2026 at 13:30, but that time has fallen apart on the Advisory side.

Could you let me know by reply which of these works best for Legal?
- 15.07.2026 at 13:45
- 16.07.2026 at 14:15
- 17.07.2026 at 13:30

Sam, Lina, and Tobias are meant to stay on this one.

If we keep it online, same Zoom link below:
https://pinecrestadvisory.zoom.us/j/8123456709

Thanks a lot,
Greta Muller
Advisory | PineCrest Advisory</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Greta Muller&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;greta.muller@pinecrestadvisory.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Advisory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PineCrest Advisory&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;legal@pinecrestadvisory.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PineCrest Advisory&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1552</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Engagement letter review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Greta Muller&quot;,
    &quot;Sam&quot;,
    &quot;Lina&quot;,
    &quot;Tobias&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://pinecrestadvisory.zoom.us/j/<span style="color:#b5cea8;">8123456709</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ryan.cooper@bluehollow.com
From: sara.jafari@bluehollow.com
Subject: Webinar planning sync pushed back today

Hi Ryan,

Need to slide our Webinar planning sync a bit. For BlueHollow, the Marketing/Sales catch-up that was set for 06.07.2026 at 16:00 is now moved to 06.07.2026 at 17:30.

Same Zoom link, no other changes:
https://bluehollow.zoom.us/j/8789012456

Just FYI — no need to reply. See you later.

Best,
Sara Jafari
Marketing
BlueHollow</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Jafari&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.jafari@bluehollow.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueHollow&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Cooper&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.cooper@bluehollow.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueHollow&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-433870</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Webinar planning sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Sara Jafari&quot;,
    &quot;Ryan Cooper&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://bluehollow.zoom.us/j/<span style="color:#b5cea8;">8789012456</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: risk@oakriverbank.com
From: tomoko.arai@oakriverbank.com
Subject: Cash forecast review rescheduled for 14/07

Hi Risk team,

Small change from Treasury. The Cash forecast review, Meeting ID cal-b3419a7e, was originally booked for 14.07.2026 at 10:00, but I’ve moved it to 14.07.2026 at 11:15 instead.

We’ll still meet in person in Treasury Floor, Room 5. Dina and Kyle remain on the session.

Please accept or decline on the revised invite when it comes through.

Thanks,
Tomoko Arai
Treasury
OakRiver Bank</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tomoko Arai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomoko.arai@oakriverbank.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Treasury&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OakRiver Bank&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;risk@oakriverbank.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Risk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OakRiver Bank&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-b3419a7e&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Cash forecast review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Tomoko Arai&quot;,
    &quot;Dina&quot;,
    &quot;Kyle&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Treasury Floor, Room <span style="color:#b5cea8;">5</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hannah.price@seabrightlogix.com
From: bilal.qureshi@seabrightlogix.com
Subject: System cutover review - two replacement options

Hi Hannah,

Bit of a mess on the IT side, sorry. We need to move the System cutover review (Ref: MTG-295601) from 11.07.2026 at 15:15.

Can you reply with which of these works better for Operations?
- 18.07.2026 at 15:00
- 19.07.2026 at 15:30

Yuki and Dario should still be able to join once we lock it in. We’ll keep it on Zoom:
https://seabrightlogix.zoom.us/j/8356712094

Just send back your preference and I’ll update the hold from there.

Thanks,
Bilal Qureshi
IT
SeaBright Logix</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Bilal Qureshi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;bilal.qureshi@seabrightlogix.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SeaBright Logix&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hannah Price&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.price@seabrightlogix.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SeaBright Logix&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-295601</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;System cutover review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Bilal Qureshi&quot;,
    &quot;Hannah Price&quot;,
    &quot;Yuki&quot;,
    &quot;Dario&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://seabrightlogix.zoom.us/j/<span style="color:#b5cea8;">8356712094</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@sunfieldworks.com
From: katarina.jovic@sunfieldworks.com
Subject: Re: Benefits enrollment review moved to 11:00 today

Hi Human Resources team,

Quick one from People Operations — I had to shift the Benefits enrollment review (Meeting ID: MEET-2026-1667) that was sitting on 08.07.2026 at 09:45. It is now set for 08.07.2026 at 11:00 instead, same attendees on my side incl. Milo.

Please note the Zoom details changed, so use the new link below for the Sunfield Works call:
https://sunfieldworks.zoom.us/j/8892301456

Could you please respond on the updated invite when you get a sec.

Thanks,
Katarina Jovic
People Operations
Sunfield Works</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Katarina Jovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;katarina.jovic@sunfieldworks.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;People Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Sunfield Works&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@sunfieldworks.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Sunfield Works&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1667</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Benefits enrollment review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Katarina Jovic&quot;,
    &quot;Milo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://sunfieldworks.zoom.us/j/<span style="color:#b5cea8;">8892301456</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: david.nguyen@lakeshorefoods.com
From: amina.yusuf@lakeshorefoods.com
Subject: Ingredient supply review - time change

Hi David,

Need to bump our Ingredient supply review a bit. The one we had for 05.07.2026 at 13:15 is being moved to 06.07.2026 at 13:30.

Still in person in Operations Annex, Room 10. Marta should be fine with the change too, I already let her know loosely. Since this is mainly for Procurement and Operations alignment at LakeShore Foods, I’ve just updated my calendar and am treating this as the new slot.

Ref: MTG-548310.

Thanks,
Amina Yusuf
Procurement
LakeShore Foods</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amina Yusuf&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.yusuf@lakeshorefoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;LakeShore Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;David Nguyen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;david.nguyen@lakeshorefoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;LakeShore Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-548310</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Ingredient supply review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Amina Yusuf&quot;,
    &quot;David Nguyen&quot;,
    &quot;Marta&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Operations Annex, Room <span style="color:#b5cea8;">10</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@ivyquartz.com
From: renata.silva@ivyquartz.com
Subject: Re: Portfolio status review pushed back today

Hello Management team,

Small reshuffle from the Program Office side: the Portfolio status review (Meeting ID: cal-efa32044), originally booked for 15.07.2026 at 14:00, has been moved to 15.07.2026 at 15:30.

No room change to worry about since it stays on Zoom. Cole and Aya are still expected on the call. Link is the same as before:
https://ivyquartz.zoom.us/j/8456789012

Please accept/decline on the refreshed invite when it lands. IvyQuartz calendar has been updated, more or less just a timing fix.

Best,
Renata Silva
Program Office
IvyQuartz</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Renata Silva&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;renata.silva@ivyquartz.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Program Office&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IvyQuartz&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@ivyquartz.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IvyQuartz&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-efa32044&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Portfolio status review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Renata Silva&quot;,
    &quot;Cole&quot;,
    &quot;Aya&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://ivyquartz.zoom.us/j/<span style="color:#b5cea8;">8456789012</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophia.lane@northbeamenergy.com
From: omar.farouk@northbeamenergy.com
Subject: Maintenance outage planning - need a new slot

Hi Sophia,

The Maintenance outage planning meeting we had down for 07.07.2026 at 08:15 won’t work anymore, sorry. Rather than force it, can we move it to one of these for the Engineering / Project Controls group?

- 10.07.2026 at 08:30
- 11.07.2026 at 09:00
- 12.07.2026 at 08:45

Still planning to hold it in Engineering Block, Room 4, with Rami and Jade joining as well.

Can you reply and tell me which of those works best for you? Once you confirm, I’ll lock it in. Ref: MTG-681024. NorthBeam Energy calendar is a mess this week tbh.

Thanks,
Omar Farouk
Engineering
NorthBeam Energy</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Farouk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.farouk@northbeamenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthBeam Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophia Lane&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophia.lane@northbeamenergy.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Project Controls&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthBeam Energy&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-681024</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Maintenance outage planning&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Omar Farouk&quot;,
    &quot;Sophia Lane&quot;,
    &quot;Rami&quot;,
    &quot;Jade&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Engineering Block, Room <span style="color:#b5cea8;">4</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@clearwaterops.com
From: milica.stojanovic@clearwaterops.com
Subject: Floor plan review moved to 12:45

Hi Facilities team,

Just updating you that the Floor plan review (Meeting ID: MEET-2026-1733) is no longer at 11:30 on 12.07.2026. We’ve moved it to 12:45 on the same day.

The meeting is still in person in Operations Hub, Room 3B. This is the small review with Nico from the Operations side, so no other setup changes from what I know.

No action needed back to me — just wanted ClearWater Ops Facilities to have the right time on file.

Regards,
Milica Stojanovic
Operations
ClearWater Ops</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Milica Stojanovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;milica.stojanovic@clearwaterops.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearWater Ops&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@clearwaterops.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearWater Ops&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1733</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Floor plan review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Milica Stojanovic&quot;,
    &quot;Nico&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Operations Hub, Room 3B&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: luke.parker@wintermap.com
From: hana.kim@wintermap.com
Subject: Re: Roadmap priority review moved today

Hi Luke,

Need to bump the Roadmap priority review we had at 12:45 on 10.07.2026. Ari is still in, but I pushed it to 14:00 the same day instead. It’ll stay on Zoom for Product + Engineering, same link as before: https://wintermap.zoom.us/j/8145092367

Meeting ID: MTG-770552

Please just RSVP on the updated invite when you get a sec.

Thanks,
Hana Kim
Product, WinterMap</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@wintermap.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WinterMap&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Luke Parker&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;luke.parker@wintermap.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WinterMap&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-770552</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Roadmap priority review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Hana Kim&quot;,
    &quot;Luke Parker&quot;,
    &quot;Ari&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://wintermap.zoom.us/j/<span style="color:#b5cea8;">8145092367</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: legal@stonepineventures.com
From: adriana.lopes@stonepineventures.com
Subject: Investment memo review - can Legal do one of these?

Hi Legal team,

Sorry, need to move the Investment memo review that was sitting on 16.07.2026 at 16:15. Finance is still trying to keep Finn, Naomi, and Olek aligned, but that original slot is dead for us.

Could someone from Legal reply with which of these works better:
- 20.07.2026 at 16:00
- 22.07.2026 at 15:30

We’re keeping this as a Zoom meeting either way:
https://stonepineventures.zoom.us/j/8523401976

Ref: cal-441ad2e8

A quick reply is enough, no fancy thing needed.

Thanks,
Adriana Lopes
Finance
StonePine Ventures</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Adriana Lopes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;adriana.lopes@stonepineventures.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StonePine Ventures&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;legal@stonepineventures.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StonePine Ventures&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-441ad2e8&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Investment memo review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Adriana Lopes&quot;,
    &quot;Finn&quot;,
    &quot;Naomi&quot;,
    &quot;Olek&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://stonepineventures.zoom.us/j/<span style="color:#b5cea8;">8523401976</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emma.walsh@orchidstream.com
From: karim.belkacem@orchidstream.com
Subject: Identity access review pushed back a bit

Emma,

Quick one — for the Identity access review, the 06.07.2026 11:15 slot no longer works on my side. Can we do 12:45 instead, same day?

Still in person in Security Office, Meeting Room 2. Just us from Security and IT, no call link.

Meeting ID: MTG-905661

Please accept the updated invite when it lands.

Karim Belkacem
Security, OrchidStream</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Karim Belkacem&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;karim.belkacem@orchidstream.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Security&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OrchidStream&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emma Walsh&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.walsh@orchidstream.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OrchidStream&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-905661</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Identity access review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Karim Belkacem&quot;,
    &quot;Emma Walsh&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Security Office, Meeting Room <span style="color:#b5cea8;">2</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@crestlighthr.com
From: elif.demir@crestlighthr.com
Subject: Policy rollout update moved to later today

Hello Management team,

Small schedule change from People Operations: the Policy rollout update that was planned for 09.07.2026 at 15:45 has been moved to 17:15 on the same day. Tara and Ivo are still on it, nothing else changes.

We’ll keep it on Zoom here:
https://crestlighthr.zoom.us/j/8667012453

Meeting ID: MEET-2026-1889

No action needed from Management, just sharing so the timing is clear.

Regards,
Elif Demir
People Operations
CrestLight HR</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elif Demir&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elif.demir@crestlighthr.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;People Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrestLight HR&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@crestlighthr.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrestLight HR&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1889</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Policy rollout update&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Elif Demir&quot;,
    &quot;Tara&quot;,
    &quot;Ivo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://crestlighthr.zoom.us/j/<span style="color:#b5cea8;">8667012453</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: claire.martin@amberfield.com
From: miguel.santos@amberfield.com
Subject: Cost center review - need to rebook

Hi Claire,

The Cost center review we had for 04.07.2026 at 10:30 needs to be moved. Ops side got squeezed, and I don’t want to lose Pavel/Nina from the discussion with Finance.

Could you reply and tell me which of these works better for you?
- 06.07.2026 at 10:45
- 07.07.2026 at 11:15

If either works, we’ll meet in Main Building, Room 204 as planned. Still in person.

Meeting ID: MTG-117402

Thanks,
Miguel Santos
Operations, AmberField</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Miguel Santos&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;miguel.santos@amberfield.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AmberField&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Claire Martin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;claire.martin@amberfield.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AmberField&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-117402</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Cost center review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Miguel Santos&quot;,
    &quot;Claire Martin&quot;,
    &quot;Pavel&quot;,
    &quot;Nina&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Main Building, Room <span style="color:#b5cea8;">204</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: marketing@glowridge.com
From: rika.matsumoto@glowridge.com
Subject: Re: Creative asset review moved to 12:15 today

Hi Marketing team,

Quick heads-up from Design: I had to bump the Creative asset review with Elena from 14.07.2026 at 11:00 to 12:15 on 14.07.2026 instead. Same Zoom, so no other change there: https://glowridge.zoom.us/j/8045123796

Ref: cal-f0a51d62

Could you please just respond on the updated invite when you get a sec.

Thanks,
Rika Matsumoto
Design, GlowRidge</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rika Matsumoto&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rika.matsumoto@glowridge.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GlowRidge&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;marketing@glowridge.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GlowRidge&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-f0a51d62&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Creative asset review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Rika Matsumoto&quot;,
    &quot;Elena&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://glowridge.zoom.us/j/<span style="color:#b5cea8;">8045123796</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: laura.king@brooklinenexus.com
From: ziad.rahman@brooklinenexus.com
Subject: ERP rollout check-in - moved to 16:15

Hi Laura,

Need to shift our ERP rollout check-in a bit. The Finance / Business Systems catch-up that was on 07.07.2026 at 14:45 is now set for 16:15 the same day. Hugo is still on it too.

Important: the Zoom link changed, so please use the new one below and not the earlier invite copy:
https://brooklinenexus.zoom.us/j/8823419056

Meeting ID: MTG-556901

No action needed from your side, just wanted to make sure you had the correct time and link for Brookline Nexus.

thx,
Ziad Rahman
Business Systems
Brookline Nexus</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ziad Rahman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ziad.rahman@brooklinenexus.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Systems&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Brookline Nexus&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Laura King&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;laura.king@brooklinenexus.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Brookline Nexus&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-556901</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;ERP rollout check-in&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ziad Rahman&quot;,
    &quot;Laura King&quot;,
    &quot;Hugo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://brooklinenexus.zoom.us/j/<span style="color:#b5cea8;">8823419056</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Priya Nair &lt;priya.nair@lumenpathsystems.com&gt;
From: Sven Larsen &lt;sven.larsen@lumenpathsystems.com&gt;
Subject: Re: Access control update - need to move this

Hi Priya,

Need to push our Access control update call that was sitting on 06.07.2026 at 09:00. Something on the IT side blew up this morning, sorry. Can you and the Security team let me know by reply which of these works better for you, Jonas and Amira:
- 08.07.2026 at 09:30
- 09.07.2026 at 10:00

Same Zoom once we lock it in: https://lumenpathsystems.zoom.us/j/8451102936
Ref: MTG-773018

Please just reply with your pref, even a quick &quot;1&quot; or &quot;2&quot; is fine.

Thanks,
Sven Larsen
IT
LumenPath Systems</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sven Larsen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sven.larsen@lumenpathsystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;LumenPath Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@lumenpathsystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Security&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;LumenPath Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-773018</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Access control update&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Sven Larsen&quot;,
    &quot;Priya Nair&quot;,
    &quot;Jonas&quot;,
    &quot;Amira&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://lumenpathsystems.zoom.us/j/<span style="color:#b5cea8;">8451102936</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@marblecirrus.com
From: Nadia El-Sayed &lt;nadia.el-sayed@marblecirrus.com&gt;
Subject: Team offsite planning moved to 16:30 today

Hi People Operations team,

Quick one from Marketing: the Team offsite planning meeting originally set for 14.07.2026 at 15:15 has been moved to today, 14.07.2026 at 16:30 instead. Clara and Ben are still on it.

It&#39;s still on Zoom: https://zoom.us/j/8712345678
Meeting ID: MEET-2026-1189

When the updated invite lands, please RSVP there rather than replying here.

Thanks,
Nadia El-Sayed
Marketing
MarbleCirrus Media</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia El-Sayed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.el-sayed@marblecirrus.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MarbleCirrus Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@marblecirrus.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;People Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MarbleCirrus Media&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-1189</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Team offsite planning&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Nadia El-Sayed&quot;,
    &quot;Clara&quot;,
    &quot;Ben&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://zoom.us/j/<span style="color:#b5cea8;">8712345678</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Michael Reed &lt;michael.reed@oakmeridian.com&gt;
From: Ji-eun Park &lt;ji-eun.park@oakmeridian.com&gt;
Subject: Quarterly spend review rescheduled

Michael,

Just flagging that our Quarterly spend review, which had been booked for 04.07.2026 at 13:00, has been moved to 07.07.2026 at 13:45.

We&#39;ll still meet in person - Main Tower, 8th Floor, Aspen Room. Ref: MTG-620441.

No action needed from the Executive Office side; I just wanted to make sure you had the updated time. Oak Meridian Group Finance will bring the revised numbers pack.

Regards,
Ji-eun Park
Finance
Oak Meridian Group</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ji-eun Park&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ji-eun.park@oakmeridian.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Oak Meridian Group&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Michael Reed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;michael.reed@oakmeridian.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Executive Office&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Oak Meridian Group&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-620441</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Quarterly spend review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ji-eun Park&quot;,
    &quot;Michael Reed&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Main Tower, 8th Floor, Aspen Room&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@auroragrid.com
From: Thabo Dlamini &lt;thabo.dlamini@auroragrid.com&gt;
Subject: Site readiness briefing - can we rebook?

Hi Management team,

The Site readiness briefing that was on for 10.07.2026 at 08:45 needs to move. Field Operations is still waiting on a couple of site inputs, so no point forcing it. Could you reply with which of these works best for management, and I&#39;ll lock the room with Ethan, Lebo and Rina after that:
- 16.07.2026, 09:00
- 19.07.2026, 08:30
- 22.07.2026, 09:15

Location would remain Operations Center, Room 12.
Meeting ID: cal-c903ad11

A quick reply is enough, thx.

Regards,
Thabo Dlamini
Field Operations
AuroraGrid Power</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Dlamini&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;thabo.dlamini@auroragrid.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Field Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraGrid Power&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@auroragrid.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;AuroraGrid Power&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-c903ad11&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Site readiness briefing&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Thabo Dlamini&quot;,
    &quot;Ethan&quot;,
    &quot;Lebo&quot;,
    &quot;Rina&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Operations Center, Room <span style="color:#b5cea8;">12</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Omar Haddad &lt;omar.haddad@verdepulse.co&gt;
From: Camila Rojas &lt;camila.rojas@verdepulse.co&gt;
Subject: Re: Client renewal prep moved to 20 July

Hi Omar,

Moving our Client renewal prep session with you and Tessa. It was booked for 12.07.2026 at 10:45, but I&#39;ve shifted it to 20.07.2026 at 11:00.

Still virtual, same Zoom link: https://verdepulse.zoom.us/j/8021945671
Ref: MTG-118560

Please accept/decline on the updated invite when you get a sec. Sales and Customer Success both need the final attendance right, otherwise it gets messy.

Thanks,
Camila Rojas
Customer Success
VerdePulse</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Rojas&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.rojas@verdepulse.co&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VerdePulse&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.haddad@verdepulse.co&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;VerdePulse&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-118560</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Client renewal prep&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Camila Rojas&quot;,
    &quot;Omar Haddad&quot;,
    &quot;Tessa&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://verdepulse.zoom.us/j/<span style="color:#b5cea8;">8021945671</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: it@stonebrookanalytics.com
From: yuki.sato@stonebrookanalytics.com
Subject: Re: Dashboard migration review moved to 16:15 today

Hi IT team,

Quick heads-up from Analytics: the &quot;Dashboard migration review&quot; has been pushed from 05.07.2026 at 15:00 to 05.07.2026 at 16:15 instead. Felix and I will use Zoom, and the link has changed, so please use the new one below.

Meeting ID: MEET-2026-2051
New Zoom link: https://zoom.us/j/9456781234

No action needed on your side, just wanted the StoneBrook Analytics IT mailbox to have the right details. Sorry for the shuffle.

Thanks,
Yuki Sato
Analytics
StoneBrook Analytics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Sato&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.sato@stonebrookanalytics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Analytics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StoneBrook Analytics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@stonebrookanalytics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;StoneBrook Analytics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-2051</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Dashboard migration review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Yuki Sato&quot;,
    &quot;Felix&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://zoom.us/j/<span style="color:#b5cea8;">9456781234</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emily.carter@silverpinebio.com
From: rohan.mehta@silverpinebio.com
Subject: Trial documentation review - time changed

Hi Emily,

Need to move our Trial documentation review with Regulatory and Research a bit later the same day. It was booked for 11/07/2026 at 13:15, but the updated time is now 14:45 on 11/07/2026.

We’re still meeting in person in Lab Building 2, Conference Room B. Nina and Arjun are still included as well.

Ref: MTG-309774

Could you please respond on the updated calendar invite when you get a sec so I know the new time still works on the Regulatory side.

Best,
Rohan Mehta
Research
SilverPine Bio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rohan Mehta&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rohan.mehta@silverpinebio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverPine Bio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emily Carter&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emily.carter@silverpinebio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Regulatory&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverPine Bio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-309774</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Trial documentation review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Rohan Mehta&quot;,
    &quot;Emily Carter&quot;,
    &quot;Nina&quot;,
    &quot;Arjun&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Lab Building <span style="color:#b5cea8;">2</span>, Conference Room B&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: procurement@glacierroute.com
From: fatima.zahra@glacierroute.com
Subject: carrier contract discussion - need a new slot

Hi Procurement team,

The Carrier contract discussion that was on 03.07.2026 at 10:30 needs to be moved. I couldn&#39;t keep that original time, sorry.

Could you reply with which of these works best for Procurement?
- 07.07.2026 at 11:00
- 08.07.2026 at 10:45

It&#39;ll stay on Zoom for me, Liam, and Yara:
https://glacierroute.zoom.us/j/8734412095

Meeting ID: cal-48de2f91

Once you confirm by reply, I’ll lock it in. Thanks,
Fatima Zahra
Logistics
GlacierRoute Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@glacierroute.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Logistics&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GlacierRoute Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;procurement@glacierroute.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GlacierRoute Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-48de2f91&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Carrier contract discussion&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Fatima Zahra&quot;,
    &quot;Liam&quot;,
    &quot;Yara&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://glacierroute.zoom.us/j/<span style="color:#b5cea8;">8734412095</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jacob.miller@suncrestretail.com
From: anya.volkov@suncrestretail.com
Subject: Re: Seasonal assortment review

Hi Jacob,

Small change on the Seasonal assortment review between Merchandising and Planning: I’ve moved it from 16.07.2026, 12:00 to 16.07.2026 at 13:30.

Still a Zoom meeting, same link below:
https://zoom.us/j/8219056734

Meeting ID: MTG-664280

Please accept/decline on the updated invite when it comes through. thx.

Best,
Anya Volkov
Merchandising
Suncrest Retail</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Anya Volkov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;anya.volkov@suncrestretail.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Merchandising&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Suncrest Retail&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jacob Miller&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jacob.miller@suncrestretail.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Planning&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Suncrest Retail&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-664280</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Seasonal assortment review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Anya Volkov&quot;,
    &quot;Jacob Miller&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://zoom.us/j/<span style="color:#b5cea8;">8219056734</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: legal@clearbaysecurity.com
From: diego.alvarez@clearbaysecurity.com
Subject: Policy exception review rescheduled

Hi Legal team,

Just updating you from Compliance that the Policy exception review has been moved. The original slot was 06.07.2026 at 17:00, but we’ll meet instead on 07.07.2026 at 10:15.

Location is still in person: North Wing, Room 5A. Maya and Tom are planning to join as before.

Meeting ID: MEET-2026-3330

No reply needed; this is just so ClearBay Security Legal has the correct timing.

Regards,
Diego Alvarez
Compliance
ClearBay Security</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Alvarez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.alvarez@clearbaysecurity.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Compliance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearBay Security&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;legal@clearbaysecurity.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearBay Security&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-3330</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Policy exception review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Diego Alvarez&quot;,
    &quot;Maya&quot;,
    &quot;Tom&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;North Wing, Room 5A&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Ethan Walker &lt;ethan.walker@pixelcrafthouse.com&gt;
From: Leila Rahimi &lt;leila.rahimi@pixelcrafthouse.com&gt;
Subject: Re: Prototype feedback session - can we move it?

Hi Ethan,

Need to bump our Prototype feedback session that was on 15.07.2026 at 14:00. Ref: MTG-841992.

Engineering-wise I still want your input, plus Sofia and Kenji, but I can&#39;t make the original slot anymore. Could you reply with which of these works best for you from the Engineering side?
- 18.07.2026 at 14:15
- 19.07.2026 at 13:45
- 20.07.2026 at 15:00
- 21.07.2026 at 14:30

It&#39;ll stay on Zoom, same link as before:
https://pixelcrafthouse.zoom.us/j/8965401123

Thanks,
Leila Rahimi
Design, PixelCraft House</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Rahimi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.rahimi@pixelcrafthouse.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PixelCraft House&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Walker&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.walker@pixelcrafthouse.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PixelCraft House&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-841992</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Prototype feedback session&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Leila Rahimi&quot;,
    &quot;Ethan Walker&quot;,
    &quot;Sofia&quot;,
    &quot;Kenji&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://pixelcrafthouse.zoom.us/j/<span style="color:#b5cea8;">8965401123</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@harborlynx.com
From: Mpho Nkosi &lt;mpho.nkosi@harborlynx.com&gt;
Subject: Headcount planning update moved to 11:00

Hi Management team,

Quick one from People Operations: the Headcount planning update with Iris that was booked for 13.07.2026 at 09:45 has been moved to 11:00 the same day.

Meeting ID: cal-11a7e4d9
Zoom is unchanged: https://harborlynx.zoom.us/j/8102234591

Please respond on the updated invite when you get a sec.

Thanks,
Mpho Nkosi
People Operations
HarborLynx</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mpho Nkosi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mpho.nkosi@harborlynx.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;People Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HarborLynx&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@harborlynx.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HarborLynx&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-11a7e4d9&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Headcount planning update&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mpho Nkosi&quot;,
    &quot;Iris&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://harborlynx.zoom.us/j/<span style="color:#b5cea8;">8102234591</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Patrick O&#39;Neill &lt;patrick.o&#39;neill@evergrovefoods.com&gt;
From: Luciana Ferreira &lt;luciana.ferreira@evergrovefoods.com&gt;
Subject: Supplier audit debrief - time change

Hi Patrick,

Just flagging that the Supplier audit debrief we had for 07.07.2026 at 08:30 is now set for 10:00 instead. Meeting ID: MTG-551887.

We&#39;ll still meet in person in Plant 1, Meeting Room Delta. I assume Production is fine with that, and Ana is still expected too. QA had a clash first thing, so this was the easiest move.

No action needed from your side.

Regards,
Luciana Ferreira
Quality Assurance
EverGrove Foods</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Ferreira&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;luciana.ferreira@evergrovefoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Quality Assurance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EverGrove Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Patrick O&#<span style="color:#b5cea8;">39</span>;Neill&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;patrick.o&#<span style="color:#b5cea8;">39</span>;neill@evergrovefoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Production&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EverGrove Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-551887</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Supplier audit debrief&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Luciana Ferreira&quot;,
    &quot;Patrick O&#<span style="color:#b5cea8;">39</span>;Neill&quot;,
    &quot;Ana&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Plant <span style="color:#b5cea8;">1</span>, Meeting Room Delta&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: salesops@novafieldsolutions.com
From: Tariq Mahmood &lt;tariq.mahmood@novafieldsolutions.com&gt;
Subject: Pipeline review moved + new Zoom link

Hi Sales Operations,

The Pipeline review originally set for 10.07.2026 at 16:15 has been pushed back to 17:15 that same day. Ref: MEET-2026-4177.

Important bit: the Zoom link changed, so please use the new one below for me, Hana, Victor and Mila:
https://novafieldsolutions.zoom.us/j/8642390154

Sorry, bit messy on my side. If you can, please update your response on the revised invite rather than the old one.

Thanks,
Tariq Mahmood
Business Development
NovaField Solutions</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Mahmood&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.mahmood@novafieldsolutions.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NovaField Solutions&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;salesops@novafieldsolutions.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NovaField Solutions&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-4177</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Pipeline review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Tariq Mahmood&quot;,
    &quot;Hana&quot;,
    &quot;Victor&quot;,
    &quot;Mila&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://novafieldsolutions.zoom.us/j/<span style="color:#b5cea8;">8642390154</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Samuel Lee &lt;samuel.lee@wildpinesoftware.com&gt;
From: Ines Duarte &lt;ines.duarte@wildpinesoftware.com&gt;
Subject: Release readiness check - pick a new slot pls

Hey Samuel,

Our Release readiness check from 04.07.2026 at 11:15 needs to move. Ref MTG-730015.

From the Engineering side I&#39;m flexible, but I need Product to tell me what actually works. Options I can do are:
- 06.07.2026, 11:30
- 08.07.2026, 10:45
- 12.07.2026, 11:15

If one of those is ok, just reply and I&#39;ll lock it in. Still Zoom, same room/link:
https://wildpinesoftware.zoom.us/j/8321189076

Thanks,
Ines Duarte
Engineering
WildPine Software</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Duarte&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.duarte@wildpinesoftware.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WildPine Software&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Lee&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.lee@wildpinesoftware.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;WildPine Software&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-730015</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Release readiness check&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ines Duarte&quot;,
    &quot;Samuel Lee&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://wildpinesoftware.zoom.us/j/<span style="color:#b5cea8;">8321189076</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: compliance@cobaltshore.com
From: ahmed.benali@cobaltshore.com
Subject: Re: Control review follow-up moved

Hi Compliance team,

Need to shift the Control review follow-up we had booked for 11.07.2026 at 12:30. I’ve rebooked it for 22.07.2026 at 13:00 instead, same place: Tower 2, Room 19.

Grace and Jon are still on it with me. Ref: cal-a4b92310.

Please just respond on the updated calendar invite when you get a sec.

Thanks,
Ahmed Benali
Risk
CobaltShore Capital</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ahmed Benali&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ahmed.benali@cobaltshore.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Risk&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CobaltShore Capital&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;compliance@cobaltshore.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Compliance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CobaltShore Capital&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-a4b92310&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Control review follow-up&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ahmed Benali&quot;,
    &quot;Grace&quot;,
    &quot;Jon&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Tower <span style="color:#b5cea8;">2</span>, Room <span style="color:#b5cea8;">19</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: henry.collins@mistvalecreative.com
From: sakura.ito@mistvalecreative.com
Subject: Campaign kickoff revision - slight time change

Hi Henry,

Quick one from Creative — I had to bump our Campaign kickoff revision today from 08.07.2026, 15:30 to 16:45. Same Zoom, no other changes: https://mistvalecreative.zoom.us/j/8870012456

Pablo and Nora are still included, and Accounts should have the updated invite already. Meeting ID: MTG-401226.

Sorry for the shuffle.

Sakura Ito
Creative
MistVale Creative</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sakura Ito&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sakura.ito@mistvalecreative.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Creative&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MistVale Creative&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Henry Collins&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;henry.collins@mistvalecreative.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Accounts&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MistVale Creative&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-401226</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Campaign kickoff revision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Sakura Ito&quot;,
    &quot;Henry Collins&quot;,
    &quot;Pablo&quot;,
    &quot;Nora&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://mistvalecreative.zoom.us/j/<span style="color:#b5cea8;">8870012456</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: operations@ironmaplogistics.com
From: lina.haddad@ironmaplogistics.com
Subject: Route exception review - can Operations confirm a new slot?

Hi Operations,

The Route exception review that Marco and I had set for 14.07.2026 at 10:15 needs to move.

Could the Operations team let me know by reply which of these works for the in-person meeting at Dispatch Center, Bay 4 Office?
- 15.07.2026 at 10:45
- 17.07.2026 at 09:30

Nothing final yet, just trying to land a time that works. Ref: MEET-2026-5220.

Thanks,
Lina Haddad
Fleet
IronMap Logistics</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.haddad@ironmaplogistics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Fleet&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronMap Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;operations@ironmaplogistics.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IronMap Logistics&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-5220</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Route exception review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Lina Haddad&quot;,
    &quot;Marco&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Dispatch Center, Bay <span style="color:#b5cea8;">4</span> Office&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rachel.adams@skylattice.com
From: mateusz.kowalski@skylattice.com
Subject: Re: Cloud cost review rescheduled

Hi Rachel,

Had to move the Cloud cost review from 05.07.2026 at 09:30 to 06.07.2026 at 09:45. It’ll stay on Zoom for the Platform Engineering / Infrastructure catch-up, with Ivy joining as well.

Link is the same:
https://skylattice.zoom.us/j/8015672345

Meeting ID: MTG-275441.

Please accept or decline on the updated invite when it lands.

Best,
Mateusz Kowalski
Platform Engineering
SkyLattice</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Kowalski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateusz.kowalski@skylattice.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Platform Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SkyLattice&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rachel Adams&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rachel.adams@skylattice.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Infrastructure&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SkyLattice&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-275441</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Cloud cost review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Mateusz Kowalski&quot;,
    &quot;Rachel Adams&quot;,
    &quot;Ivy&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://skylattice.zoom.us/j/<span style="color:#b5cea8;">8015672345</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@crestpointlegal.com
From: noemi.silva@crestpointlegal.com
Subject: Matter budgeting review pushed back a bit

Hi Finance team,

Just flagging that the Matter budgeting review is being moved later the same day. It was scheduled for 12.07.2026 at 11:00 and is now set for 12.07.2026 at 12:15.

We’ll still meet in West Office, Room 301. Derek, Alma and Rui are still included from my side in Legal Operations. Ref: cal-90ce1f24.

No action needed from Finance, just wanted to make sure CrestPoint Legal has the timing straight.

Thanks,
Noemi Silva
Legal Operations
CrestPoint Legal</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Noemi Silva&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;noemi.silva@crestpointlegal.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrestPoint Legal&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@crestpointlegal.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;CrestPoint Legal&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-90ce1f24&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Matter budgeting review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Noemi Silva&quot;,
    &quot;Derek&quot;,
    &quot;Alma&quot;,
    &quot;Rui&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;West Office, Room <span style="color:#b5cea8;">301</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Isabella Moore &lt;isabella.moore@moonrivermobility.com&gt;
From: Kenji Watanabe &lt;kenji.watanabe@moonrivermobility.com&gt;
Subject: Re: Partner rollout sync moved to 15:15 today

Hi Isabella,

Need to push our Partner rollout sync from 06.07.2026 at 13:45 to today, 06.07.2026 at 15:15 instead. This is the updated time for the Partnerships / Operations check-in. Also, the Zoom link changed, so please use the new one below and not the earlier invite.

New link: https://moonrivermobility.zoom.us/j/8546712309
Ref: MTG-992104

Can you just RSVP on the updated invite when you get a sec?

Thanks,
Kenji Watanabe
Partnerships
MoonRiver Mobility</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Watanabe&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.watanabe@moonrivermobility.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Partnerships&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MoonRiver Mobility&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Moore&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.moore@moonrivermobility.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;MoonRiver Mobility&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-992104</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Partner rollout sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Kenji Watanabe&quot;,
    &quot;Isabella Moore&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://moonrivermobility.zoom.us/j/<span style="color:#b5cea8;">8546712309</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: quality@northcanyonfoods.com
From: Amaka Okafor &lt;amaka.okafor@northcanyonfoods.com&gt;
Subject: Packaging change review - can Quality confirm a new slot?

Hi Quality team,

I need to move the Packaging change review we had down for 13.07.2026 at 14:45. Luca and Erin are still expected to join from our side in Supply Chain, but I need to lock a new time with the Quality group before I resend anything.

Possible options are:
- 17.07.2026 at 14:30
- 18.07.2026 at 15:00
- 19.07.2026 at 14:15

Same Zoom for whichever slot works: https://northcanyonfoods.zoom.us/j/8932011456
Ref: MEET-2026-6114

Please reply with the option that works best for Quality, or say if none of these do and we’ll sort something else out.

Thanks,
Amaka Okafor
Supply Chain
NorthCanyon Foods</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amaka Okafor&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amaka.okafor@northcanyonfoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Supply Chain&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthCanyon Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;quality@northcanyonfoods.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Quality&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;NorthCanyon Foods&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-6114</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Packaging change review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Amaka Okafor&quot;,
    &quot;Luca&quot;,
    &quot;Erin&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://northcanyonfoods.zoom.us/j/<span style="color:#b5cea8;">8932011456</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Brandon Scott &lt;brandon.scott@redsprucestudio.com&gt;
From: Helena Novak &lt;helena.novak@redsprucestudio.com&gt;
Subject: Re: Brand refresh alignment rescheduled

Hi Brandon,

Small shuffle on the Brand refresh alignment meeting: the 07.07.2026 10:00 slot no longer works, so I’ve moved it to 09.07.2026 at 10:30.

We’ll keep it in person in Studio A, Workshop Room. Zoe and Rafael should still be there, assuming nothing else breaks between now and then.

Ref: MTG-188402

Can you accept the updated invite when it lands? Want to make sure Client Services and Brand Strategy are synced before we go into the next round.

Thanks,
Helena Novak
Brand Strategy
RedSpruce Studio</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Helena Novak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.novak@redsprucestudio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Brand Strategy&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RedSpruce Studio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brandon Scott&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brandon.scott@redsprucestudio.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Client Services&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;RedSpruce Studio&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-188402</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Brand refresh alignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Helena Novak&quot;,
    &quot;Brandon Scott&quot;,
    &quot;Zoe&quot;,
    &quot;Rafael&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Studio A, Workshop Room&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@pinewavefinance.com
From: Carlos Mendes &lt;carlos.mendes@pinewavefinance.com&gt;
Subject: Liquidity planning review moved to 09:15

Hi Management team,

Just a heads-up that the Liquidity planning review with Mia has been shifted on 15.07.2026 from 08:00 to 09:15. Treasury needed the extra buffer this morning, sorry about the bounce.

It’s still on Zoom, same link:
https://pinewavefinance.zoom.us/j/8190345621

Meeting ID: cal-6d7e8c31

No action needed from Management, this is just so PineWave Finance has the correct time on record.

Best,
Carlos Mendes
Treasury
PineWave Finance</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;carlos.mendes@pinewavefinance.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Treasury&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PineWave Finance&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@pinewavefinance.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;PineWave Finance&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-6d7e8c31&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Liquidity planning review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Carlos Mendes&quot;,
    &quot;Mia&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://pinewavefinance.zoom.us/j/<span style="color:#b5cea8;">8190345621</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Grace Turner &lt;grace.turner@elmbridgepharma.com&gt;
From: Aarav Sharma &lt;aarav.sharma@elmbridgepharma.com&gt;
Subject: Launch readiness sync - updated invite coming

Hi Grace,

Need to reschedule our Launch readiness sync with you and Priyanka. The original slot was 02.07.2026 at 16:30, but I’ve now moved it to 08.07.2026 at 16:00 instead.

This is still a Zoom meeting for the Medical Affairs / Commercial catch-up:
https://elmbridgepharma.zoom.us/j/8421765903

Meeting ID: MTG-720018

Please RSVP on the updated calendar invite when it comes through. If it gets buried, ping me - inboxes are a mess lately.

Regards,
Aarav Sharma
Medical Affairs
ElmBridge Pharma</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aarav Sharma&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aarav.sharma@elmbridgepharma.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Medical Affairs&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ElmBridge Pharma&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Turner&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.turner@elmbridgepharma.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Commercial&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ElmBridge Pharma&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-720018</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Launch readiness sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Aarav Sharma&quot;,
    &quot;Grace Turner&quot;,
    &quot;Priyanka&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://elmbridgepharma.zoom.us/j/<span style="color:#b5cea8;">8421765903</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: it@tidalroot.com
From: zanele.mokoena@tidalroot.com
Subject: CRM outage review - need to move it

Hi IT team,

Need to shift the CRM outage review we had sitting on 06.07.2026 at 12:15. Ref: MEET-2026-7003. Neil, Aya and Theo are part of it as well from the Customer Operations side.

Could you let me know by reply which of these works better:
- 09.07.2026 at 12:30
- 10.07.2026 at 13:00

Still on Zoom, same link below:
https://tidalroot.zoom.us/j/8756190243

Please just reply with your pick so I can lock it in. Thanks,

Zanele Mokoena
Customer Operations
TidalRoot Services</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Zanele Mokoena&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;zanele.mokoena@tidalroot.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;TidalRoot Services&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;it@tidalroot.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;TidalRoot Services&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-7003</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;CRM outage review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Zanele Mokoena&quot;,
    &quot;Neil&quot;,
    &quot;Aya&quot;,
    &quot;Theo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://tidalroot.zoom.us/j/<span style="color:#b5cea8;">8756190243</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: julian.price@clearhearthospitality.com
From: marta.zielinska@clearhearthospitality.com
Subject: Re: Venue staffing review moved to 18:00

Hi Julian,

Just moving our Venue staffing review from 09.07.2026, 17:15 to 18:00 same day. Meeting ID: MTG-581046.

We&#39;ll still meet in person at Hotel East, Conference Office 2. No action needed from you, I just wanted Operations to have the updated time and keep it aligned with Events.

See you then,
Marta Zielinska
Events
ClearHeart Hospitality</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Marta Zielinska&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;marta.zielinska@clearhearthospitality.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Events&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearHeart Hospitality&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Julian Price&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;julian.price@clearhearthospitality.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ClearHeart Hospitality&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-581046</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Venue staffing review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Marta Zielinska&quot;,
    &quot;Julian Price&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Hotel East, Conference Office <span style="color:#b5cea8;">2</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: facilities@quarryleaf.com
From: farah.alami@quarryleaf.com
Subject: Warehouse safety walkthrough rescheduled this morning

Hello Facilities,

Quick heads-up from Procurement: the Warehouse safety walkthrough that was booked for 08/07/2026 at 09:15 has been pushed back by an hour. Ref: cal-55aa8f10. Dean and Salma are still joining with me.

New time is 08/07/2026 at 10:15, same place: Warehouse 3, Safety Briefing Room.

Please update the booking on your side, and if you can, have the team RSVP on the revised invite when it lands.

Thanks,
Farah Alami
Procurement
QuarryLeaf Manufacturing</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Alami&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.alami@quarryleaf.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;QuarryLeaf Manufacturing&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;facilities@quarryleaf.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;QuarryLeaf Manufacturing&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-55aa8f10&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse safety walkthrough&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Farah Alami&quot;,
    &quot;Dean&quot;,
    &quot;Salma&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse <span style="color:#b5cea8;">3</span>, Safety Briefing Room&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chloe.bennett@blueorbitcloud.com
From: ivan.petrov@blueorbitcloud.com
Subject: timeline review - can we rebook?

Hi Chloe,

Sorry, need to move the Implementation timeline review we had on 05.07.2026 at 14:00. Meeting ID: MTG-339145. Riko and Ella should still be able to make it, but I didn&#39;t want to send a new hold before checking with Customer Success first.

Could you reply with which of these works best for you?
- 13.07.2026 at 14:15
- 16.07.2026 at 13:30
- 19.07.2026 at 15:00

If one of those is fine, I&#39;ll lock it and update the rest of the Solutions Engineering group after. Zoom stays the same:
https://blueorbitcloud.zoom.us/j/8067312459

Thanks,
Ivan Petrov
Solutions Engineering
BlueOrbit Cloud</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ivan Petrov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ivan.petrov@blueorbitcloud.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Solutions Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueOrbit Cloud&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Bennett&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.bennett@blueorbitcloud.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueOrbit Cloud&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-339145</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Implementation timeline review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ivan Petrov&quot;,
    &quot;Chloe Bennett&quot;,
    &quot;Riko&quot;,
    &quot;Ella&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://blueorbitcloud.zoom.us/j/<span style="color:#b5cea8;">8067312459</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: marketing@emberlinepress.com
From: sofia.marin@emberlinepress.com
Subject: Launch copy review moved to 15 July

Hi Marketing team,

Small change from Editorial side: the Launch copy review that was on 14.07.2026 at 13:30 has been rescheduled to 15.07.2026 at 13:45. Meeting ID: MEET-2026-8122. It&#39;ll just be Owen and me on the call.

Still virtual, same Zoom link:
https://emberlinepress.zoom.us/j/8312459076

Please respond on the updated invite when you get a sec.

Best,
Sofia Marin
Editorial
EmberLine Press</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Marin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.marin@emberlinepress.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Editorial&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EmberLine Press&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;marketing@emberlinepress.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;EmberLine Press&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-8122</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Launch copy review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Sofia Marin&quot;,
    &quot;Owen&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://emberlinepress.zoom.us/j/<span style="color:#b5cea8;">8312459076</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Olivia Harris &lt;olivia.harris@goldcrestmarine.com&gt;
From: Nikos Papadopoulos &lt;nikos.papadopoulos@goldcrestmarine.com&gt;
Subject: Port readiness review moved to 13:15

Hi Olivia,

Quick heads-up from Marine Operations — I had to push the Port readiness review that was sitting at 11:45 on 10.07.2026. It’s now moved to 13:15 the same day.

We’ll still meet in Harbor Office, Room 7. Kian is still in, nothing else changed as far as I know.

Ref: MTG-447201

Thanks,
Nikos Papadopoulos
Marine Operations
Goldcrest Marine

PS: if Safety has already blocked the earlier slot somewhere, pls ignore that one.</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nikos Papadopoulos&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nikos.papadopoulos@goldcrestmarine.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marine Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Goldcrest Marine&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Olivia Harris&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;olivia.harris@goldcrestmarine.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Safety&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Goldcrest Marine&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-447201</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Port readiness review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Nikos Papadopoulos&quot;,
    &quot;Olivia Harris&quot;,
    &quot;Kian&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Harbor Office, Room <span style="color:#b5cea8;">7</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: legal@frostbridgeventures.com
From: Linh Nguyen &lt;linh.nguyen@frostbridgeventures.com&gt;
Subject: Re: Board materials review - rescheduled

Hi Legal team,

Need to move the Board materials review. It was set for 03.07.2026 at 09:00, but it’s now confirmed for 07.07.2026 at 09:30.

Please note the call link has changed, so use the updated one below and not the older invite if it’s still floating around:
https://frostbridgeventures.zoom.us/j/8882341056

Ava, Mason and Hiro are still expected.
Ref: cal-1bbf45c8

Please accept/decline on the updated calendar invite when you get a sec.

Thanks,
Linh Nguyen
Investor Relations
FrostBridge Ventures</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Linh Nguyen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;linh.nguyen@frostbridgeventures.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Investor Relations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;FrostBridge Ventures&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;legal@frostbridgeventures.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;FrostBridge Ventures&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-1bbf45c8&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Board materials review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Linh Nguyen&quot;,
    &quot;Ava&quot;,
    &quot;Mason&quot;,
    &quot;Hiro&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://frostbridgeventures.zoom.us/j/<span style="color:#b5cea8;">8882341056</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Colin Wright &lt;colin.wright@verdantaxis.com&gt;
From: Rania Haddouchi &lt;rania.haddouchi@verdantaxis.com&gt;
Subject: ESG metrics review - can we shift it?

Hi Colin,

Sorry, need to move our ESG metrics review from 16.07.2026 at 15:45.

Could you reply with which of these works better for Operations?
- 17.07.2026 at 16:00
- 18.07.2026 at 15:15

Nothing is final yet, I’ll lock it once I hear back from you. We can keep it on Zoom here:
https://verdantaxis.zoom.us/j/8445092317

Ref: MTG-801566

Thanks,
Rania Haddouchi
Sustainability
Verdant Axis

bit of a squeeze on my side this week, sorry again.</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rania Haddouchi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rania.haddouchi@verdantaxis.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sustainability&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Verdant Axis&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Colin Wright&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;colin.wright@verdantaxis.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;Verdant Axis&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-801566</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;ESG metrics review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Rania Haddouchi&quot;,
    &quot;Colin Wright&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://verdantaxis.zoom.us/j/<span style="color:#b5cea8;">8445092317</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@granitebloom.com
From: Tomasz Nowak &lt;tomasz.nowak@granitebloom.com&gt;
Subject: Shift coverage planning moved this morning

Hi HR,

Just moving the Shift coverage planning meeting from 11.07.2026 08:15 to 09:45 the same morning.

We’ll still use Plant Admin Block, Room 6. Eli and Marta are staying on the meeting, no extra changes.

Ref: MEET-2026-9008

Regards,
Tomasz Nowak
Manufacturing
GraniteBloom

If Human Resources already noted the first time anywhere, the later one is the right one.</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Nowak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.nowak@granitebloom.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Manufacturing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GraniteBloom&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@granitebloom.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;GraniteBloom&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-9008</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Shift coverage planning&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Tomasz Nowak&quot;,
    &quot;Eli&quot;,
    &quot;Marta&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Plant Admin Block, Room <span style="color:#b5cea8;">6</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Connor Bailey &lt;connor.bailey@opalridgesystems.com&gt;
From: Priyanka Desai &lt;priyanka.desai@opalridgesystems.com&gt;
Subject: Integration milestone check rescheduled

Hi Connor,

Need to bump the Integration milestone check a little. The original time was 12.07.2026 at 10:30, and the updated slot is 12.07.2026 at 12:00.

Still a Zoom meeting, same link as before:
https://opalridgesystems.zoom.us/j/8221456790

Lara and Jun are still included from my side in Program Management, and I assume Engineering is fine with the shift.

Ref: MTG-670412

Please respond on the updated invite when it lands.

Thanks,
Priyanka Desai
Program Management
OpalRidge Systems</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Priyanka Desai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;priyanka.desai@opalridgesystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Program Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalRidge Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Connor Bailey&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;connor.bailey@opalridgesystems.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;OpalRidge Systems&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-670412</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Integration milestone check&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Priyanka Desai&quot;,
    &quot;Connor Bailey&quot;,
    &quot;Lara&quot;,
    &quot;Jun&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://opalridgesystems.zoom.us/j/<span style="color:#b5cea8;">8221456790</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@silveroaktravel.com
From: yara.nasser@silveroaktravel.com
Subject: Need to move commission structure review (Ref cal-77f0ad91)

Hi Finance team,

Need to shift our Commission structure review that was sitting on 08.07.2026 at 14:15. Noel and I can still do it, just not at that time.

Could someone in Finance reply with which of these works best?
- 10.07.2026 at 14:30
- 11.07.2026 at 15:00
- 12.07.2026 at 13:45

We’ll keep it on Zoom, same link as before:
https://silveroaktravel.zoom.us/j/8551204398

Meeting ID: cal-77f0ad91

Thanks,
Yara Nasser
Partnerships
SilverOak Travel</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Nasser&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.nasser@silveroaktravel.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Partnerships&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverOak Travel&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;finance@silveroaktravel.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;SilverOak Travel&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-77f0ad91&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Commission structure review&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Yara Nasser&quot;,
    &quot;Noel&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://silveroaktravel.zoom.us/j/<span style="color:#b5cea8;">8551204398</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: megan.foster@horizonmint.com
From: bogdan.ionescu@horizonmint.com
Subject: Month-end close sync cancelled - MTG-234118

Hi Megan,

Quick note from Finance: we are cancelling the Month-end close sync that was booked for 07.07.2026 at 16:45. Please treat the session as cancelled for Accounting as well; Paul was included, but we’ll regroup separately once the close items settle down a bit.

The Zoom booking won’t be needed.

Meeting ID: MTG-234118

Sorry for the late change.

Bogdan Ionescu
Finance
HorizonMint</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Bogdan Ionescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;bogdan.ionescu@horizonmint.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HorizonMint&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Megan Foster&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;megan.foster@horizonmint.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Accounting&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;HorizonMint&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-234118</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Month-end close sync&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Bogdan Ionescu&quot;,
    &quot;Megan Foster&quot;,
    &quot;Paul&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://horizonmint.zoom.us/j/<span style="color:#b5cea8;">8234501765</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@blueravendata.com
From: ayumi.kato@blueravendata.com
Subject: Re: Reporting priorities check-in moved to 12:45 on 13/07

Hello Management team,

Just updating the Reporting priorities check-in for Management and the BI side. The original slot was 13.07.2026 at 11:15, but it has now been moved to 13.07.2026 at 12:45 instead.

Reed, Sana and Mateo are still on it.

Please respond on the updated calendar invite when you have a sec.
Zoom remains the same:
https://blueravendata.zoom.us/j/8462190357

Meeting ID: MEET-2026-9541

Best,
Ayumi Kato
Business Intelligence
BlueRaven Data</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ayumi Kato&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ayumi.kato@blueravendata.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Intelligence&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueRaven Data&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@blueravendata.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;BlueRaven Data&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MEET<span style="color:#b5cea8;">-2026</span><span style="color:#b5cea8;">-9541</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Reporting priorities check-in&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Ayumi Kato&quot;,
    &quot;Reed&quot;,
    &quot;Sana&quot;,
    &quot;Mateo&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://blueravendata.zoom.us/j/<span style="color:#b5cea8;">8462190357</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;rsvp_on_invite&quot;</span>
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 81</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.bennett@ivorypeak.com
From: javier.morales@ivorypeak.com
Subject: Office move coordination rescheduled - MTG-501993

Hi Sophie,

Facilities had to push our Office move coordination meeting. Instead of 09.07.2026 at 10:00, I’ve moved it to 23.07.2026 at 09:30.

We’ll still do it in person with just you and me, in the Head Office, Ground Floor Briefing Room. Sharing here so Operations has the updated time in one place.

Meeting ID: MTG-501993

Thanks,
Javier Morales
Facilities
IvoryPeak Holdings</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Javier Morales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;javier.morales@ivorypeak.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Facilities&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IvoryPeak Holdings&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophie Bennett&quot;</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.bennett@ivorypeak.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;IvoryPeak Holdings&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;MTG<span style="color:#b5cea8;">-501993</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Office move coordination&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Javier Morales&quot;,
    &quot;Sophie Bennett&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;confirmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#ce9178;">&quot;Head Office, Ground Floor Briefing Room&quot;</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;none&quot;</span>
}</pre></div>
</div>
</div>

</details>

---

<details >
<summary><strong>Example Case 82</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@thundermeadow.com
From: salma.idrissi@thundermeadow.com
Subject: Interview panel alignment - can we move it? Ref cal-02deaf77

Hi People Operations,

Sorry, need to reschedule the Interview panel alignment we had on 10.07.2026 at 15:00. Ruth, Ben and I are trying to keep it the same week if possible.

Could you reply and let me know which of these works better from the People Operations side?
- 14.07.2026 at 15:15
- 16.07.2026 at 14:30

Still a Zoom meeting, same link below:
https://thundermeadow.zoom.us/j/8843201567

Meeting ID: cal-02deaf77

Thanks,
Salma Idrissi
Talent Acquisition
ThunderMeadow</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sentFrom&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Salma Idrissi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;salma.idrissi@thundermeadow.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Talent Acquisition&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ThunderMeadow&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;sentTo&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
    <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peopleops@thundermeadow.com&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;People Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;company&quot;</span>: <span style="color:#ce9178;">&quot;ThunderMeadow&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;meetingId&quot;</span>: <span style="color:#ce9178;">&quot;cal-02deaf77&quot;</span>,
  <span style="color:#9cdcfe;">&quot;meetingTitle&quot;</span>: <span style="color:#ce9178;">&quot;Interview panel alignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;attendees&quot;</span>: [
    &quot;Salma Idrissi&quot;,
    &quot;Ruth&quot;,
    &quot;Ben&quot;
  ],
  <span style="color:#9cdcfe;">&quot;oldStart&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
    <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;isCancelled&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;newDateStatus&quot;</span>: <span style="color:#ce9178;">&quot;proposed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;newStart&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;proposedStarts&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;time&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;isVirtual&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;physicalLocation&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;zoomLink&quot;</span>: <span style="color:#ce9178;">&quot;https://thundermeadow.zoom.us/j/<span style="color:#b5cea8;">8843201567</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;linkChanged&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;recipientAction&quot;</span>: <span style="color:#ce9178;">&quot;confirm_by_reply&quot;</span>
}</pre></div>
</div>
</div>

</details>
