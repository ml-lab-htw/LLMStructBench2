# Dataset Report

- Cases: **82**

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance@northforge.io
From: aisha.khan@northforge.io
Subject: Rescheduled: Q3 budget sync

Hi Finance team,

I need to move the Q3 budget sync originally set for 09.07.2026 at 10:00. It is now confirmed for 09.07.2026 at 11:15 instead.

This will still be a Zoom meeting, and the same link applies: https://northforge.zoom.us/j/8349201745. Noah is still included from the Product side.

Please respond on the updated invite when you have a moment.

Meeting ID: MTG-482913

Best,
Aisha Khan
Product
NorthForge Labs</pre></div>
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
Subject: Re: Operations handoff review

Hi Lucia,

I need to reschedule our Operations handoff review that was booked for 07.07.2026 at 14:30. Since this involves Clinical Programs and Mateo as well, could you let me know by reply which of the below works best for you?

- 10.07.2026 at 13:30
- 11.07.2026 at 15:00
- 12.07.2026 at 14:15

Once we land on one, I will send the updated invite. We would still meet in person in Building C, Room 214.

Ref: cal-7f3a19c2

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
Subject: Intern onboarding check-in moved to 17 July

Hello HR team,

Just a note that the Intern onboarding check-in has been moved from 15.07.2026 at 09:15 to 17.07.2026 at 09:30.

We will keep it in person at HQ South, Floor 3, Cedar Room. Sara, Owen, and Mina are still expected from the Engineering side.

No action needed from Human Resources on this one, I only wanted to make sure the timing is clear.

Meeting ID: MEET-2026-1044

Regards,
Kwame Mensah
Engineering
RiverQuill Tech</pre></div>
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
Subject: Updated time and link for Forecast model review

Hi Daniel,

Quick update on the Forecast model review: I have moved it from 13.07.2026 at 16:00 to 13.07.2026 at 17:00.

Also, the Zoom link has changed, so please use the new one below for the Data Science and Strategy discussion:
https://zoom.us/j/91234567890

Please accept or decline on the revised calendar invite when it comes through.

Meeting ID: MTG-551204

Best,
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
Subject: Cancellation: Office renovation walkthrough

Hello Facilities team,

Please note that the Office renovation walkthrough scheduled for 08.07.2026 at 11:30 is cancelled.

This was the in-person walkthrough at Annex Building, Lobby with Leo and me from Procurement. If there is any room setup or access arrangement attached to it, please cancel that as well.

Meeting ID: cal-b29d44ef

Thank you,
Mariana Costa
Procurement
CedarStone Energy</pre></div>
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
Subject: Rescheduled: Line efficiency review

Hi Lauren,

I need to move our Line efficiency review for the Manufacturing and Operations Excellence teams. The original slot was 06.07.2026 at 08:30, and I’ve rescheduled it to 06.07.2026 at 10:00.

We’ll still meet in person at Plant West, Room 2C. Stefan and Nia are still included on the invite.

Ref: MTG-642305

Please respond on the updated calendar invite when you have a moment.

Best,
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
Subject: Updated time for Scheduling system update

Hello IT team,

Could you please note the time change for the Scheduling system update session between Care Programs and Jin from your side. It was booked for 12.07.2026 at 09:45, but it has now been moved to 12.07.2026 at 11:15.

This is still a Zoom meeting, and the link has changed. Please use the new link below:
https://springleafcare.zoom.us/j/8976123405

Meeting ID: MEET-2026-1028

Please RSVP on the revised invite.

Kind regards,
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
Subject: Re: Market scan debrief - new options

Hi Emma,

I need to shift our Market scan debrief with you, Luca, and the wider Research/Strategy group. We were set for 04.07.2026 at 14:15, but that slot no longer works on my end.

Could you reply with which of these works best for you?
- 06.07.2026 at 14:30
- 07.07.2026 at 15:00
- 08.07.2026 at 13:45

Once you confirm, I’ll lock it in. We can keep the same Zoom link:
https://violetmesa.zoom.us/j/8790342156

Meeting ID: MTG-187554

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Accounting &lt;accounting@cedarglass.com&gt;
From: Lucie Bernard &lt;lucie.bernard@cedarglass.com&gt;
Subject: Invoice backlog review moved to 14:15

Hello Accounting team,

Just a quick note from Finance that the Invoice backlog review has been pushed back on 11.07.2026. It was originally scheduled for 13:00 and is now set for 14:15.

We’ll keep the same room: Finance Wing, Room 14. Kai, Monica, and Reza are still expected.

Meeting ID: cal-98d441ab

No action needed from your side.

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
Subject: Experiment readout review - updated invite

Hi Dylan,

I’ve moved our Experiment readout review between Research and Product. We were down for 08.07.2026 at 12:15, but the new time is 08.07.2026 at 13:30 instead.

It will stay on Zoom, same link as before:
https://stoneharborlabs.zoom.us/j/8334701298

Meeting ID: MTG-918230

Please accept or decline the updated invite when you get a chance.

Best,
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
Subject: Rescheduled: Territory planning sync

Hi Sales Operations team,

Please note that the Territory planning sync originally set for 14.07.2026 at 16:00 has been moved to 15.07.2026 at 16:30.

This will remain a Zoom meeting for me, Mira, Evan, and the rest of the group. The link is unchanged:
https://auroraplain.zoom.us/j/8901452367

Ref: MEET-2026-1107

Thanks,
Rafael Sousa
Sales
AuroraPlain</pre></div>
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

I need to move our App navigation review that was on 07.07.2026 at 11:30.

Could you let me know by reply which of these works best for you and the Design side?
- 09.07.2026 at 11:45
- 10.07.2026 at 12:15

Rina and Jules are still expected to join as well. If either slot works, we can keep the same Zoom:
https://driftwoodmobility.zoom.us/j/8246135790

Meeting ID: MTG-762501

Thanks,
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
Subject: Findings remediation review moved to 06.07

Hello Risk team,

Please update the Findings remediation review previously scheduled for 05.07.2026 at 10:15.

The meeting is now confirmed for 06.07.2026 at 10:30, in person at Central Office, Risk Room 4. Sean and I will attend from the Audit side.

Please have the updated calendar invite accepted/declined through the usual process.

Meeting ID: cal-4f88a2d1

Kind regards,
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
Subject: Distribution review time change

Hi Abigail,

Small schedule change on the Distribution review. The session we had booked for 15.07.2026 at 13:15 has been moved later the same day, to 14:45.

We’ll still meet in person at Logistics Hub, Room 8. Tariq is still on for it, and nothing else changes from the Operations side. Just sending this over so Supply Planning has the updated time.

Ref: MTG-155620

Best,
Joon Seo
Operations
NorthHarvest</pre></div>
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
Subject: New options for Campaign budget approval

Hello Finance team,

I need to reschedule the Campaign budget approval meeting that was originally set for 10.07.2026 at 09:30.

Could you reply with the slot that works best from the Finance side?
- 13.07.2026 at 09:45
- 14.07.2026 at 10:15
- 15.07.2026 at 09:30

Marco and Isha are still included, and once I hear back I’ll lock the final time. We can use the same Zoom link:
https://wavepointmedia.zoom.us/j/8097642315

Meeting ID: MEET-2026-1245

Best regards,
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
Subject: Rescheduled: Firmware test review

Hi Molly,

I need to move our Firmware test review for the Engineering and QA follow-up. It was originally set for 09.07.2026 at 15:15, and I’ve now shifted it to 09.07.2026 at 16:30.

This will still be on Zoom, and the link is the same:
https://cinderpath.zoom.us/j/8412096735

Meeting ID: MTG-320441

Please RSVP on the updated invite when you get a chance.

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
Subject: Contract exception review moved to 12:30

Hello Management team,

A quick note from Legal: the Contract exception review previously booked for 16.07.2026 at 11:00 has been moved to 12:30 the same day.

We’ll meet in person in Executive Wing, Room 11. Damon, Ari, and Selin are still expected to join.

Ref: cal-d7a109ce

No action needed from the Management side; I just wanted to make sure HollowBrook has the updated time reflected.

Best,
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
Subject: Re: Escalation review rescheduled

Hi Julia,

Support had to move the Escalation review with you and Omar. It was on the calendar for 04.07.2026 at 08:45, but the new time is 06.07.2026 at 09:00.

Please note the Zoom link has changed for this one. New link below:
https://silvershoretech.zoom.us/j/8184529031

Meeting ID: MTG-884510

Can you please respond on the updated invite from the Engineering side when it lands?

Thanks,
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
Subject: New time options for Workspace allocation review

Hello Facilities team,

I need to move the Workspace allocation review I had penciled in with Noah for 06.07.2026 at 14:30. Rather than keep that slot, could you let me know which of these works best for the Facilities side at the Main Office, Facilities Desk Meeting Area?

- 08.07.2026 at 14:45
- 09.07.2026 at 15:15

This is for the Operations review on seating allocation.

Meeting ID: MEET-2026-1320

Please reply with your preferred option, and I’ll send the final confirmation once I hear back.

Thank you,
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
Subject: PO reconciliation review - new meeting time

Hi Lauren,

I’m rescheduling the PO reconciliation review between Accounting and Procurement. The original time was 12.07.2026 at 15:45, and the new slot is 14.07.2026 at 15:15.

We’ll keep it in person in South Tower, Room 22. Ilan and Suri are still included.

Meeting ID: MTG-603117

Please accept or decline on the updated calendar invite when it comes through.

Regards,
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
Subject: Rescheduled: Portal issue triage

Hi IT team,

Please note that the Portal issue triage session originally scheduled for 07.07.2026 at 12:00 has been moved to 07.07.2026 at 13:15.

This is the same virtual meeting for Ewa Wisniewska, Lena, and Chris, and the Zoom details remain unchanged:
https://bluecanopyhealth.zoom.us/j/8369102457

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
Subject: Re: Agreement redline review

Hi Brooke,

I need to move our Agreement redline review that was on the calendar for 11.07.2026 at 10:45.

Could you let me know by reply if either of these works for you?
- 17.07.2026 at 10:30
- 19.07.2026 at 11:15

If one of those is good, I’ll lock it in. Same Zoom link for the Partnerships/Legal review:
https://meadowlink.zoom.us/j/8671209345

Meeting ID: MTG-712944

Best,
Haruto Mori
Partnerships
MeadowLink</pre></div>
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
Subject: Training schedule update moved to 09:45

Hello HR team,

A quick note from Operations: the Training schedule update with Laila Hassan, Finn, and Amina has been rescheduled on 13/07/2026 from 08:30 to 09:45.

We are still meeting in person at Training Center, Room 1.

For reference, the booking is under MEET-2026-1414.

Thank you,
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
Subject: Cancellation: Sprint scope adjustment

Hi Megan,

We are cancelling the Sprint scope adjustment meeting that was set for 08.07.2026 at 17:00.

No need to hold the time for Bruno or Kira anymore. The Zoom room below can be ignored since this session is cancelled:
https://ironcedar.zoom.us/j/8509123467

Meeting ID: MTG-260319

Regards,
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
Subject: Updated time for Service backlog review

Hello Management team,

The Service backlog review has been moved from 16.07.2026 at 09:15 to 16.07.2026 at 10:45.

This will still be held over Zoom with Nina Markovic and Elias. Link below for convenience:
https://opalharbor.zoom.us/j/8765401239

Please respond on the updated invite when you have a moment.

Ref: cal-7ac912ef

Best regards,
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
Subject: Rescheduled: Vendor due diligence review

Hi Claire,

I need to move our Vendor due diligence review that was set for 03.07.2026 at 11:45. I have rescheduled it to 06.07.2026 at 12:15.

We’ll keep it in person in the Compliance Office, Room 9. Pia is still included, along with the rest of the group. For reference, Meeting ID: MTG-811047.

Could you please respond on the updated calendar invite when you have a moment? That will help both Compliance and Operations keep the timing locked in.

Best,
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
Subject: Re: Engagement letter review - new time options

Hello Legal team,

I’m writing from Advisory to move the Engagement letter review we had penciled in for 09.07.2026 at 13:30.

Could you let me know by reply which of the below works best for Legal?
- 15.07.2026 at 13:45
- 16.07.2026 at 14:15
- 17.07.2026 at 13:30

Nothing is final yet; I’ll send the calendar update once you confirm a slot. Sam, Lina, and Tobias are the main attendees from our side.

We can keep the same Zoom for whichever option is chosen:
https://pinecrestadvisory.zoom.us/j/8123456709

Ref: MEET-2026-1552

Thanks,
Greta Muller
Advisory
PineCrest Advisory</pre></div>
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
Subject: Webinar planning sync moved to 17:30

Hi Ryan,

Quick heads-up from Marketing: I’ve shifted our Webinar planning sync today, 06.07.2026, from 16:00 to 17:30.

Same Zoom link as before:
https://bluehollow.zoom.us/j/8789012456

Just wanted to make sure Sales has the updated time. Meeting ID: MTG-433870.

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
Subject: Cash forecast review rescheduled for 14 July

Hello Risk team,

Please note that the Cash forecast review originally booked for 14.07.2026 at 10:00 has been moved to 14.07.2026 at 11:15.

The meeting will still be in person on the Treasury Floor, Room 5. Dina and Kyle remain on the invite from the Treasury side. For tracking, Meeting ID: cal-b3419a7e.

Please accept or decline via the updated invite when convenient so Treasury and Risk are aligned on the revised slot.

Kind regards,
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
Subject: Re: System cutover review - can we move it?

Hi Hannah,

I need to reschedule the System cutover review we had set for 11.07.2026 at 15:15.

From the IT side, these are the two options that work for us:
- 18.07.2026 at 15:00
- 19.07.2026 at 15:30

Could you reply with your preference, or let me know if either slot works for Operations? Yuki and Dario should be able to make either option.

If we go ahead, we’ll use the same Zoom link:
https://seabrightlogix.zoom.us/j/8356712094

Reference: MTG-295601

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
Subject: Rescheduled: Benefits enrollment review (Ref: MEET-2026-1667)

Hello Human Resources team,

I need to move the Benefits enrollment review that was scheduled for 08.07.2026 at 09:45. It is now confirmed for 08.07.2026 at 11:00 instead.

This will still be a Zoom meeting for Milo and me, but please note the link has changed. The new link is:
https://sunfieldworks.zoom.us/j/8892301456

Please respond on the updated calendar invite when you have a moment.

Thank you,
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
Subject: Re: Ingredient supply review moved to 6 July

Hi David,

Quick heads-up from Procurement: I’ve moved our Ingredient supply review with you and Marta from 05.07.2026 at 13:15 to 06.07.2026 at 13:30.

We’ll keep it in person in Operations Annex, Room 10. No other changes on my side.

Including the reference here for tracking: MTG-548310.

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
Subject: Portfolio status review rescheduled today - cal-efa32044

Hello Management team,

From the Program Office side, I’ve rescheduled the Portfolio status review with Cole and Aya. The original time was 15.07.2026 at 14:00, and the updated start is 15.07.2026 at 15:30.

The session remains on Zoom, using the same link below:
https://ivyquartz.zoom.us/j/8456789012

Please accept or decline on the revised invite when convenient.

Ref: cal-efa32044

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
Subject: Need your pick for Maintenance outage planning (MTG-681024)

Hi Sophia,

I need to reschedule the Maintenance outage planning session we had set for 07.07.2026 at 08:15. I’m coordinating from Engineering, and before I move anything with the wider group in Project Controls, could you let me know which of these works best for you, Rami, and Jade?

- 10.07.2026 at 08:30
- 11.07.2026 at 09:00
- 12.07.2026 at 08:45

We’d still meet in person in Engineering Block, Room 4.

Please reply with your preferred option, and I’ll lock it in once I hear back.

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
Subject: Floor plan review moved to 12:45 on 12.07.2026

Hi Facilities team,

Just noting a time change from Operations for the Floor plan review. The meeting with Nico that was booked for 12.07.2026 at 11:30 has been moved to 12.07.2026 at 12:45.

The room stays the same: Operations Hub, Room 3B.

Reference: MEET-2026-1733.

Best regards,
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
Subject: Re: Roadmap priority review moved to 14:00 today

Hi Luke,

Quick heads-up from Product: I’ve moved our Roadmap priority review (with you, me, and Ari) from 10.07.2026 at 12:45 to 10.07.2026 at 14:00.

This is still on Zoom, and the link is the same:
https://wintermap.zoom.us/j/8145092367

Please respond on the updated invite when you get a chance. Engineering is the main group I needed to realign with for this one.

Meeting ID: MTG-770552

Best,
Hana Kim
Product
WinterMap</pre></div>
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
Subject: Investment memo review - can Legal confirm a new slot?

Hello Legal team,

I need to move the Investment memo review that was on the calendar for 16.07.2026 at 16:15. Finance is trying to lock a new time that also works for Finn, Naomi, and Olek.

Could the Legal team let me know by reply which of these works better?
- 20.07.2026 at 16:00
- 22.07.2026 at 15:30

We’ll keep it on Zoom once confirmed:
https://stonepineventures.zoom.us/j/8523401976

Please reply with your preference and I’ll send the final hold after that.

Ref: cal-441ad2e8

Regards,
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
Subject: Identity access review rescheduled for today

Hi Emma,

A conflict came up on the Security side, so I’ve pushed our Identity access review from 06.07.2026 at 11:15 to 06.07.2026 at 12:45.

We’ll still meet in person in Security Office, Meeting Room 2. Since this touches both Security and IT, I wanted to send the update directly rather than let the calendar note do all the work.

Please accept the revised invite when you have a moment.

Meeting ID: MTG-905661

Thanks,
Karim Belkacem
Security
OrchidStream</pre></div>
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
Subject: Policy rollout update moved to 17:15 on 09.07

Hello Management team,

Just confirming that the Policy rollout update has been moved from 09.07.2026 at 15:45 to 09.07.2026 at 17:15.

This remains a Zoom meeting for the Management group and People Operations attendees, including Tara and Ivo. Link is below:
https://crestlighthr.zoom.us/j/8667012453

No action needed from your side; I only wanted to make sure the revised timing was visible.

Meeting ID: MEET-2026-1889

Kind regards,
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
Subject: Cost center review - alternative times

Hi Claire,

I need to reschedule the Cost center review we had set for 04.07.2026 at 10:30. Operations is trying to find a slot that works for Finance as well as Pavel and Nina.

Would either of these work for you?
- 06.07.2026 at 10:45
- 07.07.2026 at 11:15

It would still be in person in Main Building, Room 204.

Please reply with your preferred option and I’ll update the meeting once we have a match.

Ref: MTG-117402

Thanks,
Miguel Santos
Operations
AmberField</pre></div>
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
Subject: Re: Creative asset review moved to 12:15

Hi Marketing team,

I need to move the Creative asset review that was on 14.07.2026 at 11:00. I’ve rescheduled it for the same day, 14.07.2026, at 12:15 instead.

This will still be a Zoom meeting, and the link remains the same:
https://glowridge.zoom.us/j/8045123796

Elena and I will join from the Design side. Please respond on the updated invite when you have a moment.

Meeting ID: cal-f0a51d62

Thanks,
Rika Matsumoto
Design
GlowRidge</pre></div>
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
Subject: ERP rollout check-in rescheduled

Hi Laura,

Quick note from Business Systems: I’ve moved our ERP rollout check-in with you and Hugo from 07.07.2026 at 14:45 to 07.07.2026 at 16:15.

Please note that the Zoom details have changed, so use the new link below for this one:
https://brooklinenexus.zoom.us/j/8823419056

No action needed from Finance on this email — just wanted to make sure the updated time and link were in front of you.

Ref: MTG-556901

Best,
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
Subject: Re: Access control update | MTG-773018

Hi Priya,

I need to move our Access control update session that was set for 06.07.2026 at 09:00. Jonas and Amira are still expected to join, but I have a scheduling conflict on the original slot.

Could the Security team do either of these instead?
- 08.07.2026 at 09:30
- 09.07.2026 at 10:00

It will remain on Zoom, same link as before:
https://lumenpathsystems.zoom.us/j/8451102936

Please reply with the option that works best for you.

Meeting ID: MTG-773018

Best regards,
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
Subject: Team offsite planning moved to 14/07 at 16:30

Hello People Operations team,

Please note that the Team offsite planning meeting originally booked for 14.07.2026 at 15:15 has been moved later the same day to 16:30.

This is for Nadia El-Sayed, Clara, and Ben. We are keeping it virtual, and the Zoom details remain the same:
https://zoom.us/j/8712345678

Could you please update the calendar accordingly for the Marketing side? I’ve also sent the revised invite, so the group can respond there.

Ref: MEET-2026-1189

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
Subject: Rescheduled: Quarterly spend review (MTG-620441)

Hi Michael,

Just to confirm, I’ve moved our Quarterly spend review from 04.07.2026 at 13:00 to 07.07.2026 at 13:45.

We’ll still meet in person in the Aspen Room, Main Tower, 8th Floor. Since this is for Finance and the Executive Office only, I kept the rest of the details unchanged.

Meeting ID: MTG-620441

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
Subject: Site readiness briefing - new date options | cal-c903ad11

Hello Management team,

I need to reschedule the Site readiness briefing that was planned for 10.07.2026 at 08:45. Ethan, Lebo, and Rina are still part of the session, but the original timing no longer works from the Field Operations side.

Could you let me know by reply which of the following in-person options is best?
- 16.07.2026 at 09:00
- 19.07.2026 at 08:30
- 22.07.2026 at 09:15

If we move ahead, I’ll keep the same room: Operations Center, Room 12.

Meeting ID: cal-c903ad11

Kind regards,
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
Subject: Client renewal prep rescheduled to 20 July

Hi Omar,

Quick update: I’ve moved our Client renewal prep meeting from 12.07.2026 at 10:45 to 20.07.2026 at 11:00 so Tessa can join without overlap.

We’ll keep it as a Zoom call for the Customer Success and Sales teams. Link is below and unchanged:
https://verdepulse.zoom.us/j/8021945671

Please accept or decline the updated invite when you have a moment.

Meeting ID: MTG-118560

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
Subject: Updated time for Dashboard migration review

Hi IT team,

I’ve moved the &quot;Dashboard migration review&quot; meeting (Meeting ID: MEET-2026-2051) from 05.07.2026 at 15:00 to 05.07.2026 at 16:15.

This will still be a virtual session for Felix and me, but please note the Zoom link has been updated. New link: https://zoom.us/j/9456781234

No action needed from the IT team on this one, just sharing the change for tracking on the Analytics side.

Best,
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
Subject: Re: Trial documentation review moved to 14:45

Hi Emily,

Quick note from Research: I’ve had to shift our &quot;Trial documentation review&quot; (Meeting ID: MTG-309774) from 11.07.2026 at 13:15 to 11.07.2026 at 14:45.

We’ll keep it in person in Lab Building 2, Conference Room B. Nina and Arjun are still included.

Since Regulatory is part of the review, could you please respond on the updated calendar invite when you get a chance so I know the new time still works on your side?

Thanks,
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
Subject: Rescheduling options for Carrier contract discussion

Hello Procurement team,

I need to move the &quot;Carrier contract discussion&quot; we had on the calendar for 03.07.2026 at 10:30. Ref: cal-48de2f91.

Could you let me know by reply which of these would work best for Procurement?
- 07.07.2026 at 11:00
- 08.07.2026 at 10:45

Liam and Yara are copied into the broader discussion, and we’ll keep the meeting on Zoom once the slot is confirmed:
https://glacierroute.zoom.us/j/8734412095

Once I hear back, I’ll lock the time and send the update.

Regards,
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
Subject: Re: Seasonal assortment review time change

Hi Jacob,

Just flagging that our &quot;Seasonal assortment review&quot; has been pushed from 16.07.2026 at 12:00 to 16.07.2026 at 13:30. Meeting ID: MTG-664280.

Merchandising is fine with the later slot, and we’ll still meet over Zoom:
https://zoom.us/j/8219056734

When you see the updated invite, please accept/decline from the Planning side so we can keep the calendar current.

Thanks,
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
Subject: Policy exception review moved to 07.07

Hi Legal team,

For the policy exception review, we’ve rescheduled the meeting from 06.07.2026 at 17:00 to 07.07.2026 at 10:15.

Ref: MEET-2026-3330. We’ll meet in person in North Wing, Room 5A. Maya and Tom are still expected from the Compliance side.

No reply needed; I just wanted Legal to have the updated time and room.

Best regards,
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
Subject: Rescheduling prototype feedback session

Hi Ethan,

I need to move our Prototype feedback session that was set for 15.07.2026 at 14:00. Sofia and Kenji are still part of it, but I have a conflict on the Design side and wanted to check what works best for Engineering before I send an updated hold.

Ref: MTG-841992

Could you please reply with the best option from these?
- 18.07.2026 at 14:15
- 19.07.2026 at 13:45
- 20.07.2026 at 15:00
- 21.07.2026 at 14:30

We can keep the same Zoom link:
https://pixelcrafthouse.zoom.us/j/8965401123

Thanks,
Leila Rahimi
Design | PixelCraft House</pre></div>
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
Subject: Updated time: Headcount planning update

Hello Management team,

Please note that the Headcount planning update with Iris has been moved from 13.07.2026 at 09:45 to 13.07.2026 at 11:00.

Meeting ID: cal-11a7e4d9

This remains a Zoom meeting for the Management group and People Operations, and the link is unchanged:
https://harborlynx.zoom.us/j/8102234591

When you have a moment, please respond on the updated calendar invite.

Best regards,
Mpho Nkosi
People Operations | HarborLynx</pre></div>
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
Subject: Supplier audit debrief moved to 10:00

Hi Patrick,

A quick update from Quality Assurance: I’ve moved the Supplier audit debrief from 07.07.2026 at 08:30 to 07.07.2026 at 10:00 instead. Ana is still included.

Meeting ID: MTG-551887

We’ll meet in person at Plant 1, Meeting Room Delta. That should work a bit better for the Production side after the early floor checks.

No action needed from you; I just wanted to make sure the change was clear.

Regards,
Luciana Ferreira
Quality Assurance | EverGrove Foods</pre></div>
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
Subject: Revised invite for pipeline review

Hello Sales Operations,

Please update the Pipeline review for our Business Development group. The meeting originally scheduled for 10.07.2026 at 16:15 has been rescheduled to 10.07.2026 at 17:15.

Meeting ID: MEET-2026-4177

Important: the Zoom details have changed for this one. Hana, Victor, and Mila should use the new link below:
https://novafieldsolutions.zoom.us/j/8642390154

If you could make sure the updated invite is reflected correctly, that would help. Please RSVP on the revised calendar item when convenient.

Thank you,
Tariq Mahmood
Business Development | NovaField Solutions</pre></div>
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
Subject: Re: release readiness check - new options

Hi Samuel,

Can we move our Release readiness check from 04.07.2026 at 11:15? Something shifted on the Engineering side, so I want to find another time that still works for Product.

Ref: MTG-730015

The options I can do are:
- 06.07.2026 at 11:30
- 08.07.2026 at 10:45
- 12.07.2026 at 11:15

If one of those works, just reply and I’ll lock it in. We can use the same Zoom room:
https://wildpinesoftware.zoom.us/j/8321189076

Thanks,
Ines Duarte
Engineering | WildPine Software</pre></div>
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
Subject: Rescheduled: Control review follow-up

Hello Compliance team,

I need to move the Control review follow-up that was set for 11.07.2026 at 12:30. It has now been rescheduled to 22.07.2026 at 13:00.

We will still meet in person in Tower 2, Room 19. Grace and Jon are still included on the invite with me.

For tracking, Meeting ID: cal-a4b92310.
Please RSVP on the updated calendar invite when you have a moment.

Best regards,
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
Subject: Re: Campaign kickoff revision moved to 16:45

Hi Henry,

Quick note from the Creative side: I’ve shifted our Campaign kickoff revision today, 08.07.2026, from 15:30 to 16:45.

Pablo and Nora are still on it as well. We’ll keep it on Zoom using the same link:
https://mistvalecreative.zoom.us/j/8870012456

Ref: MTG-401226.

No action needed from Accounts on this one, I just wanted to make sure you saw the time change.

Best,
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

Hi Operations team,

Could we move the Route exception review that was booked for 14.07.2026 at 10:15?

I can make either of these instead:
- 15.07.2026 at 10:45
- 17.07.2026 at 09:30

This would still be in person at the Dispatch Center, Bay 4 Office. It’s just Marco and me, so either slot should work from the Fleet side.

Meeting ID: MEET-2026-5220.

Please reply and let me know which option works best for Operations, and I’ll lock it in.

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

I’m moving the Cloud cost review from 05.07.2026 at 09:30 to 06.07.2026 at 09:45.

This stays as a Zoom meeting for the Infrastructure and Platform Engineering teams, with Ivy joining as planned. Link below:
https://skylattice.zoom.us/j/8015672345

Meeting ID: MTG-275441.
Please respond on the updated invite when you get a chance.

Regards,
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
Subject: Matter budgeting review time change

Hello Finance team,

Just letting you know the Matter budgeting review has been pushed back slightly on 12.07.2026, from 11:00 to 12:15.

We’ll still meet in person in West Office, Room 301. Derek, Alma, and Rui remain included, and Legal Operations will be there from our side.

For reference: cal-90ce1f24.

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
Subject: Rescheduled: Partner rollout sync

Hi Isabella,

I need to move our Partner rollout sync originally set for 06.07.2026 at 13:45. I have rescheduled it to 06.07.2026 at 15:15.

Please note the Zoom details have been updated as well, so please use the new link below for the Partnerships / Operations check-in at MoonRiver Mobility:
https://moonrivermobility.zoom.us/j/8546712309

Meeting ID: MTG-992104

Please respond on the updated calendar invite when you have a moment.

Best,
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
Subject: Packaging change review - request to reschedule

Hello Quality team,

I’m writing from Supply Chain to move the Packaging change review that was on 13.07.2026 at 14:45. Luca, Erin, and I can still make it, but we need to shift the session and wanted to check what works best on the Quality side before I send anything new.

Possible times are:
- 17.07.2026 at 14:30
- 18.07.2026 at 15:00
- 19.07.2026 at 14:15

If one of those works, please reply and let me know your preference. We can keep the same Zoom link:
https://northcanyonfoods.zoom.us/j/8932011456

Ref: MEET-2026-6114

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
Subject: Re: Brand refresh alignment

Hi Brandon,

A quick note from Brand Strategy: I’ve moved the Brand refresh alignment that was scheduled for 07.07.2026 at 10:00.

The new time is 09.07.2026 at 10:30, and we’ll still meet in Studio A, Workshop Room. That should work better for Zoe and Rafael as well, and keeps the Client Services side looped in before the next round.

Meeting ID: MTG-188402

Please accept the updated invite when you get a chance.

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

Hello Management team,

Just an FYI from Treasury that the Liquidity planning review with Mia has been pushed later the same morning. It was booked for 15.07.2026 at 08:00 and is now set for 15.07.2026 at 09:15.

We’ll keep it on Zoom using the same link:
https://pinewavefinance.zoom.us/j/8190345621

Meeting ID: cal-6d7e8c31

Regards,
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
Subject: Updated invite: Launch readiness sync

Hi Grace,

I need to reschedule our Launch readiness sync. The meeting was originally planned for 02.07.2026 at 16:30, but I’ve now moved it to 08.07.2026 at 16:00.

This is still a Zoom meeting for the Medical Affairs and Commercial teams, with Priyanka included on the invite. You can join here:
https://elmbridgepharma.zoom.us/j/8421765903

Meeting ID: MTG-720018

Please RSVP on the updated invite when convenient.

Best regards,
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
Subject: Reschedule request - CRM outage review

Hello IT team,

Could we please move the CRM outage review originally set for 06.07.2026 at 12:15? I need to shift the session with Neil, Aya, Theo and the rest of the group.

The Customer Operations side can do either of these instead:
- 09.07.2026 at 12:30
- 10.07.2026 at 13:00

This will stay on Zoom, using the same link:
https://tidalroot.zoom.us/j/8756190243

Please reply with which option works for IT. Ref: MEET-2026-7003.

Regards,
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

Just a quick note that I have moved our Venue staffing review from 09.07.2026 at 17:15 to 09.07.2026 at 18:00.

We will still meet in person at Hotel East, Conference Office 2. Since this is between Events and Operations, I wanted to send the update directly so it does not get missed.

Meeting ID: MTG-581046.

Thanks,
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
Subject: Warehouse safety walkthrough - time updated

Hello Facilities team,

Please note the Warehouse safety walkthrough has been moved from 08.07.2026 at 09:15 to 08.07.2026 at 10:15.

The meeting will still take place in Warehouse 3, Safety Briefing Room, with Dean and Salma joining me. Could you please update the booking on your side for the Facilities team schedule as well.

Please accept or decline on the revised invite when it comes through. Meeting ID: cal-55aa8f10.

Best,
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
Subject: Re: Implementation timeline review - new options

Hi Chloe,

I need to reschedule the Implementation timeline review we had on the calendar for 05.07.2026 at 14:00. Riko and Ella are still included, but I could not keep the original slot.

From the Solutions Engineering side, these are the options I can offer for Customer Success:
- 13.07.2026 at 14:15
- 16.07.2026 at 13:30
- 19.07.2026 at 15:00

It will remain a Zoom meeting, same link below:
https://blueorbitcloud.zoom.us/j/8067312459

Please reply with the option that works best for you and I will lock it in for everyone.

Meeting ID: MTG-339145

Best regards,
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
Subject: Launch copy review rescheduled

Hi Marketing team,

I have moved the Launch copy review from 14.07.2026 at 13:30 to 15.07.2026 at 13:45.

This is still a Zoom meeting for Owen and me, and the link is below:
https://emberlinepress.zoom.us/j/8312459076

Please respond on the updated invite when you have a moment so Editorial can finalize the slot on our side.

Ref: MEET-2026-8122

Kind regards,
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
Subject: Port readiness review moved to 13:15 on 10.07.2026

Hi Olivia,

Quick note from Marine Operations: I’ve moved our Port readiness review with you and Kian from 10.07.2026 at 11:45 to 10.07.2026 at 13:15.

We’ll keep it in person in Harbor Office, Room 7. No other changes from my side.

For reference: Meeting ID MTG-447201.

Thanks,
Nikos Papadopoulos
Marine Operations
Goldcrest Marine</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Legal &lt;legal@frostbridgeventures.com&gt;
From: Linh Nguyen &lt;linh.nguyen@frostbridgeventures.com&gt;
Subject: Updated invite: Board materials review

Hello Legal team,

I’m rescheduling the Board materials review from 03.07.2026 at 09:00 to 07.07.2026 at 09:30. This is for the Investor Relations review session with Ava, Mason, Hiro and me.

Please note the meeting link has changed, so kindly use the updated Zoom below:
https://frostbridgeventures.zoom.us/j/8882341056

Ref: cal-1bbf45c8.

Could you please respond on the revised calendar invite when convenient.

Best regards,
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
Subject: Re: ESG metrics review - can we move it?

Hi Colin,

I need to move our ESG metrics review that was set for 16.07.2026 at 15:45. Rather than locking a new time without checking with Operations first, could you let me know which of these works better for you?

- 17.07.2026 at 16:00
- 18.07.2026 at 15:15

If either slot works, we can keep the same Zoom:
https://verdantaxis.zoom.us/j/8445092317

Meeting ID: MTG-801566.

A quick reply is enough. Thanks for coordinating with Sustainability on this.

Best,
Rania Haddouchi
Sustainability
Verdant Axis</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Human Resources &lt;hr@granitebloom.com&gt;
From: Tomasz Nowak &lt;tomasz.nowak@granitebloom.com&gt;
Subject: Shift coverage planning rescheduled for this morning

Hello Human Resources,

Please note the Shift coverage planning meeting has been pushed from 11.07.2026 at 08:15 to 11.07.2026 at 09:45.

We’ll still meet in Plant Admin Block, Room 6. Eli and Marta are already aware from the Manufacturing side, so this is just to keep the HR calendar aligned.

Reference: MEET-2026-9008.

Regards,
Tomasz Nowak
Manufacturing
GraniteBloom</pre></div>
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
Subject: Integration milestone check moved to 12:00

Hi Connor,

I’ve shifted the Integration milestone check from 12.07.2026 at 10:30 to 12.07.2026 at 12:00 so Engineering has a bit more room before we meet with Lara and Jun.

The session will stay on Zoom, same link as before:
https://opalridgesystems.zoom.us/j/8221456790

Meeting ID: MTG-670412.

Please accept or decline the updated invite when you get a chance.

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
Subject: Rescheduling commission structure review

Hi Finance team,

Could we move the Commission structure review that was set for 08.07.2026 at 14:15? I need to shift the timing on the Partnerships side, and Noel is still expected to join.

Possible new slots are:
- 10.07.2026 at 14:30
- 11.07.2026 at 15:00
- 12.07.2026 at 13:45

If one of those works for Finance, please reply and I’ll update the booking. We’ll keep the same Zoom link: https://silveroaktravel.zoom.us/j/8551204398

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
Subject: Month-end close sync cancelled

Hi Megan,

Just a quick note that we are cancelling the Month-end close sync that was on 07.07.2026 at 16:45. Paul was included as well, but a conflict came up on the Finance side and we’ll regroup separately with Accounting.

Please disregard the Zoom meeting for this one: https://horizonmint.zoom.us/j/8234501765

Meeting ID: MTG-234118

Best,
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
Subject: Updated time for Reporting priorities check-in

Hello Management team,

The Reporting priorities check-in has been moved from 13.07.2026 at 11:15 to 13.07.2026 at 12:45. This is now confirmed. Reed, Sana, and Mateo are still on the meeting from the Business Intelligence side.

The Zoom details remain the same:
https://blueravendata.zoom.us/j/8462190357

Please respond on the updated calendar invite when you have a moment.

Meeting ID: MEET-2026-9541

Regards,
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
Subject: Re: Office move coordination

Hi Sophie,

I’ve rescheduled our Office move coordination meeting with Operations. Instead of 09.07.2026 at 10:00, we’ll meet on 23.07.2026 at 09:30.

We’ll keep this in person at Head Office, Ground Floor Briefing Room. No other action needed from your side; I just wanted to make sure you had the updated time from Facilities.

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
Subject: Interview panel alignment - can we move it?

Hi People Operations team,

I need to reschedule the Interview panel alignment that was booked for 10.07.2026 at 15:00. Ruth and Ben are still part of the panel from the Talent Acquisition side, but the original slot no longer works.

Could you let me know by reply if either of these is workable?
- 14.07.2026 at 15:15
- 16.07.2026 at 14:30

Once we settle on one, I’ll send the final update. The Zoom link stays the same: https://thundermeadow.zoom.us/j/8843201567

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
