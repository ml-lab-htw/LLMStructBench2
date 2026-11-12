# Dataset Report

- Cases: **82**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_long_messy` |
| **tier_name** | |
| `tier_name` | `Mid Long Messy Configuration` |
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
| `e_length` | `4` |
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

Quick heads-up from Product: I had to push our Q3 budget sync (Ref: MTG-482913) from 09.07.2026 at 10:00 to 09.07.2026 at 11:15. Noah is still on it with me, no other changes.

This is still a Zoom meeting, and the same link applies:
https://northforge.zoom.us/j/8349201745

Please just respond on the updated invite when it hits your inbox. Sorry for the last-minute shuffle — my morning got a bit sideways.

Thanks,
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
Subject: Ops handoff review - can we move it?

Hi Lucia,

Sorry, need to move the Operations handoff review, Ref: cal-7f3a19c2. We were set for 07.07.2026 at 14:30, but I can&#39;t make that slot anymore. Since this one needs both Operations and Clinical Programs in the room, plus Mateo, can you reply with which of these works best on your side?

- 10.07.2026 at 13:30
- 11.07.2026 at 15:00
- 12.07.2026 at 14:15

Location would still be Building C, Room 214.

If none of the above work for Clinical Programs, send me another time and I&#39;ll try to juggle things around. A bit annoying, I know. Sorry about that.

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

Just sending this over so Human Resources has the right timing on file. The Intern onboarding check-in, Meeting ID MEET-2026-1044, was originally booked for 15.07.2026 at 09:15 and has now been moved to 17.07.2026 at 09:30.

We&#39;ll still meet in person in HQ South, Floor 3, Cedar Room. Attendees remain Kwame Mensah, Sara, Owen, and Mina.

No action needed from your side — this is mainly so Engineering and HR stay aligned and nobody shows up at the wrong time, which has happened before tbh.

Best,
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
Subject: Forecast model review - updated time and new link

Hi Daniel,

Need to shift our Forecast model review a little later today. The original slot was 13.07.2026 at 16:00, but I&#39;ve moved it to 13.07.2026 at 17:00 instead.

Also, important: the Zoom details changed, so please use the new link below for the session. Ref: MTG-551204.
https://zoom.us/j/91234567890

This should give me enough time to finish the last Data Science runs before we walk through the numbers with Strategy. If the updated invite has not refreshed yet on your side, it should in a minute or two.

Please RSVP on the revised calendar invite when you can.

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
Subject: Cancellation - Office renovation walkthrough

Hi Facilities,

The Office renovation walkthrough is cancelled.

For your records, this was the walkthrough scheduled for 08.07.2026 at 11:30 at the Annex Building, Lobby. Reference cal-b29d44ef. It was just Leo and me on the walkthrough from Procurement, and we need to drop it rather than move it for now.

Please cancel any room or site setup tied to it on the Facilities side. No replacement time yet — we&#39;ll come back once the vendor timeline is less messy, because right now it&#39;s all a bit up in the air.

Thanks,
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
Subject: Re: Line efficiency review moved to 10:00

Hi Lauren,

Quick heads-up from Operations Excellence — I had to shift our Line efficiency review that was sitting at 08:30 on 06.07.2026. It’s now rebooked for 10:00 the same day.

We’ll still meet in person in Plant West, Room 2C. Stefan and Nia are still on it as well, so the group stays the same, more or less. Ref: MTG-642305.

Sorry for the bump around in timing; Manufacturing has enough moving parts already and I didn’t want you turning up at the wrong hour. Please just respond on the updated calendar invite when it lands and we’ll take it from there.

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
Subject: scheduling system update - time changed + new Zoom

Hi IT team,

Need to move the Scheduling system update with Jin. We had it at 09:45 on 12.07.2026, but it’s now set for 11:15 that same morning.

Important bit: the Zoom details changed, so please use the new link below and ignore any older invite link that may still be floating around in inboxes:
https://springleafcare.zoom.us/j/8976123405

This is for the Care Programs side, but I’m sending to IT since you’re the ones I needed aligned with on the update. Meeting ID: MEET-2026-1028.

When the revised invite comes through, could you RSVP there rather than replying here? Thanks — a couple of calendar collisions popped up and this was the cleanest fix.

Best,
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

Sorry, I need to move the Market scan debrief we had on the books for 04.07.2026 at 14:15. Luca is still included, but that original slot no longer works on my side.

Could you reply with which of these is best for Research?
- 06.07.2026 at 14:30
- 07.07.2026 at 15:00
- 08.07.2026 at 13:45

Nothing is final yet — I’ll lock the time once I hear back from you. We can keep it on Zoom using the same link as before:
https://violetmesa.zoom.us/j/8790342156

Ref: MTG-187554.

I know Strategy has been bouncing a few things around this week, so apologies for adding one more moving piece. If none of the three options work for you and Emma Collins has another window that’s easier for the Research team, send it over and I’ll try to make it fit.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: accounting@cedarglass.com
From: Lucie Bernard &lt;lucie.bernard@cedarglass.com&gt;
Subject: Invoice backlog review moved to 14:15

Hello Accounting team,

Just moving the Invoice backlog review a bit later. It was planned for 11.07.2026 at 13:00 and is now set for 14:15 on the same day.

We’ll keep it in person in Finance Wing, Room 14. Kai, Monica and Reza should already have the revised hold, so this is mainly so Accounting has the same timing from my side too. Ref: cal-98d441ab.

No need to reply or update me separately — this is just an FYI from Finance so nobody walks over at 1 by habit. CedarGlass

Best,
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
Subject: Re: Experiment readout review - shifted to 13:30

Hi Dylan,

Need to push our Experiment readout review a little. It was at 12:15 on 08.07.2026, but I’ve moved it to 13:30 instead.

Still a Zoom call, same link:
https://stoneharborlabs.zoom.us/j/8334701298

Ref: MTG-918230.

I know Product has a packed midday block, so apologies for the nudge. This should give me enough room to finish pulling the last Research notes together before we talk. When you get the updated invite, can you just accept/decline there? That’ll keep the calendar straight at StoneHarbor Labs.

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
Subject: Re: Territory planning sync moved to 15/07

Hi Sales Operations team,

Need to move the territory planning sync we had sitting on 14.07.2026 at 16:00. I’ve shifted it to 15.07.2026 at 16:30 instead.

This one is still on Zoom, same link as before, nothing else changed there:
https://auroraplain.zoom.us/j/8901452367

Meeting ID: MEET-2026-1107

Mira and Evan are still expected, and I’ll let the rest of the Sales side know if needed, but no action required from you on this note. Just wanted Sales Operations to have the updated slot on record.

Sorry for the shuffle - calendar got a bit ugly this afternoon.

Thanks,
Rafael Sousa
Sales
AuroraPlain
rafael.sousa@auroraplain.com</pre></div>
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
Subject: app navigation review - can we move it?

Hi Nathan,

Need to reschedule the App navigation review we had for 07.07.2026 at 11:30. A couple things shifted on the Product side, and I don’t want to rush the discussion with Design if we can avoid it.

Could you let me know by reply which of these works better for you?
- 09.07.2026 at 11:45
- 10.07.2026 at 12:15

Rina and Jules are part of it too, so once you pick I’ll lock it and send the note around. We’d keep it on Zoom using the same room:
https://driftwoodmobility.zoom.us/j/8246135790

Meeting ID: MTG-762501

If neither slot works, send me something close and I’ll try to make it fit. Sorry for the back-and-forth, bit of a messy week here at Driftwood Mobility.

Thanks,
Anika Bose
Product
Driftwood Mobility
anika.bose@driftwoodmobility.com</pre></div>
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

Hello Risk team,

Please note the Findings remediation review originally booked for 05.07.2026 at 10:15 has been moved.

The updated meeting time is 06.07.2026 at 10:30, and we’ll still meet in person in Central Office, Risk Room 4.

Meeting ID: cal-4f88a2d1

This is the review with Sean and me from Audit, so the attendee list stays small. Could you please respond on the updated calendar invite when it comes through, just so attendance is clear on both the Risk and Audit sides at EverCrest Bank.

Apologies for the slight shift. Nothing else should change besides the start time/date and the room remains the same.

Best,
Mirela Popescu
Audit
EverCrest Bank
mirela.popescu@evercrestbank.com</pre></div>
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
Subject: Re: Distribution review time change

Hi Abigail,

Quick heads-up before this gets buried in calendars: the Distribution review we had set for 15.07.2026 at 13:15 is now at 14:45 the same day.

Still in person, still at Logistics Hub, Room 8.

Meeting ID: MTG-155620

Tariq is still on it with us, and I don’t need anything back from you - just didn’t want the Supply Planning side to show up at the old time because that would be annoying for everybody, honestly. I’ve already adjusted my Operations calendar and the room timing should line up fine.

NorthHarvest remains the same circus, just a different hour.

Thanks,
Joon Seo
Operations
NorthHarvest
joon.seo@northharvest.com</pre></div>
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
Subject: campaign budget approval - new time options

Hi Finance team,

The Campaign budget approval session that was on 10.07.2026 at 09:30 needs to be moved. Media Buying is still pulling a few final numbers together, and I’d rather not spend half the meeting correcting sheets live.

Could you reply with the option that works best on your side?

- 13.07.2026 at 09:45
- 14.07.2026 at 10:15
- 15.07.2026 at 09:30

Once I hear back, I’ll confirm one slot for Marco, Isha, and the rest. It will stay on Zoom:
https://wavepointmedia.zoom.us/j/8097642315

Meeting ID: MEET-2026-1245

If all three are bad for Finance, send me the nearest alternative and I’ll see what I can do from the Media Buying side. Sorry this is a little clunky - timing got knocked around after another internal review at WavePoint Media ran long.

Best,
Celine Dubois
Media Buying
WavePoint Media
celine.dubois@wavepointmedia.com</pre></div>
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

Quick heads-up from Engineering — I had to push our Firmware test review a bit later. The one we had for 09.07.2026 at 15:15 is now set for 09.07.2026 at 16:30 instead.

Still keeping it on Zoom, same link as before:
https://cinderpath.zoom.us/j/8412096735

Meeting ID: MTG-320441

I’ve already updated the calendar item. When you get a sec, can you respond on the updated invite so QA is covered on the attendee side. Just us on this one, so hopefully the shift doesn’t cause too much trouble.

Sorry for the late move.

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
Subject: Contract exception review rescheduled for 16/07

Hi Management team,

Just noting a time change for the Contract exception review. The meeting that was booked for 16.07.2026 at 11:00 has been moved to 12:30 on the same day.

We’ll still meet in person in Executive Wing, Room 11. Damon, Ari, Selin and I will use the same room plan, only the start time is changing.

Reference: cal-d7a109ce

No action needed from Management on this one, I just wanted the updated time to be clear in case anyone is tracking room use or schedules from the distribution side.

Thanks,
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
Subject: Escalation review moved + new Zoom link

Hi Julia,

Need to shift the Escalation review. The original slot was 04.07.2026 at 08:45, but that won’t work now, so I’ve moved it to 06.07.2026 at 09:00.

Important bit: the Zoom details changed too, so please use the new link below and not the old one.
https://silvershoretech.zoom.us/j/8184529031

Meeting ID: MTG-884510

This is the same review with you, me, and Omar from the Support/Engineering side, just on the new day and with the updated call link. If you can, please accept or decline via the revised calendar invite when it hits your inbox.

Thanks — sorry, bit of a scramble this morning.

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
Subject: Need to move workspace allocation review - two options

Hi Facilities team,

I need to move the Workspace allocation review that was on the books for 06.07.2026 at 14:30. Noah and I can’t make that original time anymore, so I’m trying to rebook the discussion at the Main Office, Facilities Desk Meeting Area if one of these works on your side.

Possible replacements:
- 08.07.2026 at 14:45
- 09.07.2026 at 15:15

Ref: MEET-2026-1320

This is not final yet. Could you please reply and let me know which of those two slots the Facilities side can support? If both are open, I’ll take the earlier one; if neither is good, send me the nearest alternative and we’ll adjust. Operations is mainly just trying to keep this moving without losing the room.

Thanks a lot,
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
Subject: Re: PO reconciliation review rescheduled to 14 July

Hi Lauren,

A conflict came up on the Accounting side, so I’ve moved our PO reconciliation review. It was originally scheduled for 12.07.2026 at 15:45, and the new time is 14.07.2026 at 15:15.

We’ll keep it in person in South Tower, Room 22. Ilan and Suri are still included, so the group stays the same, just the slot changes.

Meeting ID: MTG-603117

When the updated invite comes through, please RSVP there so Procurement has the revised time locked in. If anything looks odd in the room booking when you open it, tell me and I’ll fix it — calendar did something slightly weird earlier, but I think it’s sorted now.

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
Subject: Re: Portal issue triage moved to 13:15 today

Hi IT team,

Quick heads-up from Clinical Operations at BlueCanopy Health: the &quot;Portal issue triage&quot; session that was on 07.07.2026 at 12:00 has been pushed back a bit and is now set for 07.07.2026 at 13:15 instead.

Lena, Chris, and I will join at the new time. Same Zoom as before, nothing else changed:
https://bluecanopyhealth.zoom.us/j/8369102457

For reference, Meeting ID: cal-3a20bc91.

Sorry for the shuffle, bit of overlap on my side this lunchtime.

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
Subject: Agreement redline review - can we move it?

Hi Brooke,

Sorry, need to move our Agreement redline review that was on 11.07.2026 at 10:45. Something else landed on top of it on the Partnerships side, and I don&#39;t want to rush through the legal points.

Would either of these work for you?
- 17.07.2026 at 10:30
- 19.07.2026 at 11:15

If one of those works, can you just reply and say which you prefer? Once you confirm, I’ll lock it in. Same Zoom link should be fine:
https://meadowlink.zoom.us/j/8671209345

Just us for this one, Haruto Mori and Brooke Simmons, unless someone from Legal needs to be pulled in after we go through the latest redlines.

Ref: MTG-712944

Thanks — and sorry for the back-and-forth.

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
Subject: Training schedule update rescheduled for 13 July

Hi HR team,

Just flagging a timing change for the Training schedule update session. We had it booked for 13.07.2026 at 08:30, but it has now been moved to 13.07.2026 at 09:45 instead.

This is the same in-person session for Finn, Amina, and me from Operations, and the location remains Training Center, Room 1. No other changes from my side.

Could you please make sure the updated timing is reflected on your end for the Human Resources schedule/admin view? I don&#39;t need a reply — just sending it through so there isn&#39;t confusion on the morning.

Meeting ID: MEET-2026-1414

Thanks a lot,
Laila Hassan
Operations
VerdeLane

Sent from VerdeLane</pre></div>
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
Subject: Cancelling sprint scope adjustment today

Hi Megan,

I’m cancelling the Sprint scope adjustment meeting that was scheduled for 08.07.2026 at 17:00.

No new slot yet — better to drop it for now and regroup once the engineering changes are clearer. Please ignore the Zoom hold below / on the calendar:
https://ironcedar.zoom.us/j/8509123467

Bruno and Kira were included as well, so I’ll let the rest of the group know separately if needed. Just wanted Product to have the note directly. Ref: MTG-260319.

Sorry for the late change, a couple things moved around kind of fast this afternoon.

Thanks,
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
Subject: Service backlog review moved to 10:45 on 16/07

Hi Management team,

A quick note from Customer Experience: the Service backlog review originally planned for 16.07.2026 at 09:15 has been moved to 16.07.2026 at 10:45.

It’s still the same virtual meeting with Elias and me, and we’ll use the existing Zoom room:
https://opalharbor.zoom.us/j/8765401239

Reference: cal-7ac912ef

When the updated invite comes through, please respond there so we know the revised time is captured properly on calendars.

Thanks, and sorry for the shift — the earlier slot ended up being tighter than expected.

Best,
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

Quick one from Compliance — I need to shift our Vendor due diligence review with you and Pia.

The slot we had on 03.07.2026 at 11:45 won’t work anymore, so I’ve moved it to 06.07.2026 at 12:15 instead.

We’ll still meet in person in Compliance Office, Room 9. Meeting ID: MTG-811047.

Could you please respond on the updated invite when you get a sec, just so Operations has the calendar straight on its side too.

Sorry for the move, a couple things stacked up on my end and it pushed this around more than I wanted.

Thanks,
Youssef Amrani
Compliance
RiverMint

cc note: Claire Hudson / Pia</pre></div>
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
Subject: Need new time for Engagement letter review

Hi Legal team,

Sorry, I need to move the Engagement letter review we had penciled in for 09.07.2026 at 13:30.

Nothing is final yet. From the Advisory side, the options that currently work for me — and should also cover Sam, Lina, and Tobias — are:
- 15.07.2026 at 13:45
- 16.07.2026 at 14:15
- 17.07.2026 at 13:30

If one of those works for Legal, please just reply and I’ll lock it in. We’ll keep it on Zoom, same link below:
https://pinecrestadvisory.zoom.us/j/8123456709

Ref: MEET-2026-1552

I know this is a bit annoying to re-juggle, but I’d rather move it than rush the review and miss comments that matter. PineCrest Advisory still needs this turned fairly quickly, so if there’s a better nearby slot on your side feel free to say so too.

Thanks,
Greta Muller
Advisory
PineCrest Advisory

Greta</pre></div>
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
Subject: Webinar planning sync - pushed back a bit

Hi Ryan,

Just moving our Webinar planning sync later the same day. Instead of 06.07.2026 at 16:00, let’s do 06.07.2026 at 17:30.

Same Zoom details, no other changes:
https://bluehollow.zoom.us/j/8789012456

Meeting ID: MTG-433870

I figured this was easier than trying to squeeze it in between the Marketing review and the Sales pipeline call. BlueHollow calendar has been... not cute this week.

No action needed from you, I just wanted to make sure Ryan Cooper sees it before the reminder fires.

Best,
Sara Jafari
Marketing, BlueHollow</pre></div>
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

Hello Risk team,

I’m writing from Treasury to shift today’s Cash forecast review. The original booking was for 14.07.2026 at 10:00, but that now needs to move to 14.07.2026 at 11:15.

The location stays the same: Treasury Floor, Room 5.

Meeting ID: cal-b3419a7e

Dina and Kyle are still expected to join from our side. Please accept or decline the revised invite when it comes through so OakRiver Bank has the attendance updated correctly. I know same-day room changes are a bit messy, sorry about that.

Thanks,
Tomoko Arai
Treasury
OakRiver Bank

sent a little quickly, but details above should be right.</pre></div>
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
Subject: System cutover review - can we rebook?

Hi Hannah,

Need to move the System cutover review we had set for 11.07.2026 at 15:15.

I’m not locking a new time yet because I want to make sure Operations is okay with it before I send a fresh hold to everyone. From IT, the two workable options I have are:

- 18.07.2026 at 15:00
- 19.07.2026 at 15:30

If you can, reply with which one works best for you. Yuki and Dario should be able to make either, but I’d rather have your call before I finalize anything.

We’ll keep it on Zoom:
https://seabrightlogix.zoom.us/j/8356712094

Meeting ID: MTG-295601

Sorry for the shuffle — a dependency review ran long and kind of blew up the original slot. SeaBright Logix has a few moving pieces around cutover right now, so I’m trying not to create another collision.

Thanks,
Bilal Qureshi
IT
SeaBright Logix

Bilal</pre></div>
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

Quick note from People Operations — I need to shift the Benefits enrollment review for me and Milo. It was on 08.07.2026 at 09:45, but I’ve moved it to today, 08.07.2026, at 11:00 instead.

Please note the updated invite has a new Zoom link, so don’t use the earlier one. New link below:
https://sunfieldworks.zoom.us/j/8892301456

Ref: MEET-2026-1667

If you can, please respond on the updated calendar invite so I know it landed correctly on your side. Sorry for the shuffle this morning — bit of a moving target over here.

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
Subject: Ingredient supply review - rescheduled

Hi David,

Need to move our Ingredient supply review with you and Marta. The original slot was 05.07.2026 at 13:15, and that’s no longer going to work from the Procurement side.

I’ve rescheduled it to 06.07.2026 at 13:30.

We’ll still meet in person in Operations Annex, Room 10, same general setup as planned. Since this touches both Procurement and Operations, I wanted to send a direct note as well and not rely only on the calendar change. Hopefully this one sticks — the supplier update came in later than expected and threw my afternoon around a bit.

Meeting ID: MTG-548310

No action needed from you, just wanted to make sure it was clear before tomorrow. Thanks.

Best,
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
Subject: Re: Portfolio status review time change for 15.07

Hi Management team,

Just flagging a same-day move on the Portfolio status review. We had it scheduled for 15.07.2026 at 14:00, but I’ve pushed it back to 15:30 so Cole, Aya, and I have a little more room to close out the earlier prep items from the Program Office side.

This is still a Zoom meeting and the link remains the same:
https://ivyquartz.zoom.us/j/8456789012

Ref: cal-efa32044

Could you please accept or update your response on the revised invite when it comes through? That’ll help me make sure the Management calendar reflects the final slot correctly. Sorry for the nudge on the day of — not ideal, I know, but it should make the discussion cleaner.

Thanks,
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
Subject: Maintenance outage planning - need to pick a new slot

Hi Sophia,

I need to reschedule the Maintenance outage planning meeting we had down for 07.07.2026 at 08:15. That time has slipped on the Engineering side, and I don’t want to lock something in before checking with Project Controls.

Could you reply and let me know which of these works best for you? Rami and Jade are also meant to join.

- 10.07.2026 at 08:30
- 11.07.2026 at 09:00
- 12.07.2026 at 08:45

We’d still hold it in person in Engineering Block, Room 4.

Meeting ID: MTG-681024

If one of the above is fine, just reply with your preference, or say if none of them work and we’ll figure out another slot. Sorry, a bit messy this week and I’d rather move it properly than have everyone show up half-prepped.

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
Subject: Floor plan review moved to 12:45 on 12.07

Hi Facilities team,

Just sending this over so the room timing can be adjusted on your end. The Floor plan review that Nico and I had scheduled for 12.07.2026 at 11:30 has been moved later the same day.

New time is 12:45 on 12.07.2026.
Location stays the same: Operations Hub, Room 3B.

Ref: MEET-2026-1733

This is only a time change, not a cancellation. If you’re tracking room support for Operations meetings, please update it for the revised start. Sorry for the last-minute-ish note; a site walk ran longer than expected and pushed everything a bit.

Thanks much,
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

Quick heads-up from Product — I had to push our Roadmap priority review that was sitting on 10.07.2026 at 12:45. Ari is still in, and I didn’t want the Engineering side to join the wrong slot.

New time is today, 10.07.2026 at 14:00.

Same Zoom, no changes there:
https://wintermap.zoom.us/j/8145092367

Please just respond on the updated invite when you get a sec.

Ref: MTG-770552

Thanks — sorry for the shuffle, bit of a messy afternoon here.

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
Subject: Investment memo review - need new time

Hi Legal team,

Writing from Finance at StonePine Ventures about the Investment memo review we had penciled in for 16.07.2026 at 16:15. I need to move it — Finn, Naomi, and Olek all still need to be part of it, so I’d rather shift once than do three side calls after.

Could your team let me know by reply which of these works better?

- 20.07.2026 at 16:00
- 22.07.2026 at 15:30

We’d keep it on Zoom here:
https://stonepineventures.zoom.us/j/8523401976

Nothing is final yet, I’m just trying to land on the least painful slot for Legal and the rest of the group. A simple “20th works” or “22nd is better” is enough.

Meeting ID: cal-441ad2e8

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
Subject: Identity access review pushed to 12:45

Emma,

Need to move our Identity access review from 06.07.2026 at 11:15 to 12:45 the same day. Kept it in person so we can go through the access list together without doing the screen-share dance again.

Location stays: Security Office, Meeting Room 2.

Since this touches both Security and IT, I’ve already updated the calendar item. Please accept/decline on that invite when it lands.

Ref: MTG-905661

Sorry, bit of a collision on my side this morning.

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
Subject: Policy rollout update moved to later today

Hi Management team,

Just sending the revised timing for the Policy rollout update. The session we had set for 09.07.2026 at 15:45 has been moved back to 17:15 today.

Tara and Ivo are still on it from the People Operations side, and the Zoom details remain the same:
https://crestlighthr.zoom.us/j/8667012453

No action needed from Management — this is only so nobody joins at the old time by accident. I know the shift is a little annoying, sorry about that.

Meeting ID: MEET-2026-1889

Best,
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
Subject: Cost center review - can we pick a new slot?

Hi Claire,

I need to reschedule the Cost center review we had booked for 04.07.2026 at 10:30. Rather than force something half-baked, I’d prefer to move it and keep Pavel and Nina in the room as planned.

Two options that should work on the Operations side:
- 06.07.2026 at 10:45
- 07.07.2026 at 11:15

Still in person, same place: Main Building, Room 204.

Can you reply and tell me which one works better for Finance? Once I hear back, I’ll lock it and update everyone. If neither works, say so and we’ll sort another slot, though I’m hoping one of these does because calendars are getting ugly fast.

Meeting ID: MTG-117402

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
Subject: Re: Creative asset review moved to 12:15 today

Hi Marketing team,

Quick heads-up from Design — I need to shift the Creative asset review that was on 14.07.2026 at 11:00.

I’ve moved it to the same day, 14.07.2026, at 12:15 instead. Elena should already see the update along with the rest of the group.

We’re still meeting on Zoom, and the link is the same as before:
https://glowridge.zoom.us/j/8045123796

Please just respond on the updated calendar invite when you get a sec.

Ref: cal-f0a51d62

Sorry for the bump in timing — late change on the Design side.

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
Subject: ERP rollout check-in - moved, pls note new Zoom

Hi Laura,

Need to move our ERP rollout check-in from 07.07.2026 at 14:45. Something ran over on the Business Systems side and Hugo also had a squeeze, so I pushed it later rather than chop the meeting in half.

New time is 07.07.2026 at 16:15.

Important bit: the Zoom link has changed, so please use this one and not the earlier invite link:
https://brooklinenexus.zoom.us/j/8823419056

No action needed from you, just wanted to make sure Finance has the correct slot and the correct call details. If Outlook does anything weird, ignore the older join info.

Meeting ID: MTG-556901

Sorry for the last-minute shuffle.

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
Subject: Re: Access control update / need to move it

Hi Priya,

Need to push our Access control update meeting a bit. The one we had sitting on 06.07.2026 at 09:00 won’t work from the IT side anymore — got pulled into another issue first thing, sorry.

Could you let me know by reply which of these works best for Security?
- 08.07.2026 at 09:30
- 09.07.2026 at 10:00

Same Zoom as before, no change there:
https://lumenpathsystems.zoom.us/j/8451102936

Jonas and Amira are still expected to join once we land on a slot. Ref: MTG-773018.

If neither option works for you/Priya Nair and the Security team, send me something nearby and I’ll try to make it fit. Bit annoying to move this, I know.

Thanks,
Sven Larsen
IT
LumenPath Systems
sven.larsen@lumenpathsystems.com</pre></div>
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

Quick one from Marketing: could you note that the Team offsite planning meeting originally set for 14.07.2026 at 15:15 has been moved later the same day.

The updated time is 14.07.2026 at 16:30. We’re keeping it on Zoom, same link as before:
https://zoom.us/j/8712345678

Attendees are still Nadia El-Sayed, Clara and Ben. Reference: MEET-2026-1189.

Please use the updated calendar invite to track responses from your side if needed; I’ve already shifted it and the group should accept/decline there rather than by email. I mainly wanted People Operations to have the corrected slot because a few offsite logistics notes are tied to this one.

Sorry for the same-day bump.

Best,
Nadia El-Sayed
Marketing
MarbleCirrus Media
nadia.el-sayed@marblecirrus.com</pre></div>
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

Michael Reed,

Just flagging that I’ve moved our Quarterly spend review from 04.07.2026 at 13:00.

New time is 07.07.2026 at 13:45, and we’ll still meet in person in Main Tower, 8th Floor, Aspen Room. Since this is for Finance with the Executive Office, I kept the room booking simple and left everything else as-is.

Ref: MTG-620441.

No action needed on your end. I only wanted to make sure the time change didn’t get buried in your calendar, especially with the other budget items we’ve been juggling. If anything changes again I’ll send a separate note, but this one should hold. A little awkward moving it so close, but I’d rather do that than rush the prep materials.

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
Subject: Site readiness briefing - need a new slot

Hi Management team,

I need to move the Site readiness briefing that was booked for 10.07.2026 at 08:45. Field Operations has a timing clash on site prep, and if we keep the original time the update will be half-baked, which is not super useful for anyone.

Could you reply with which of the below works best for Management?
- 16.07.2026 at 09:00
- 19.07.2026 at 08:30
- 22.07.2026 at 09:15

We’d still hold it in person in Operations Center, Room 12.

Ethan, Lebo and Rina should remain on the session once the date is locked. Ref: cal-c903ad11.

If none of those fit, send me the closest alternative and I’ll rework it from the Field Operations side. Sorry, this one has moved more than I’d like already and I know the Management calendar is packed.

Thanks,
Thabo Dlamini
Field Operations
AuroraGrid Power
thabo.dlamini@auroragrid.com</pre></div>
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

Moving our Client renewal prep session out from 12.07.2026 at 10:45. I’ve rescheduled it to 20.07.2026 at 11:00 instead so Customer Success has a bit more room to pull the account notes together before Sales jumps in with the final renewal angle.

It’s still on Zoom and the link stays the same:
https://verdepulse.zoom.us/j/8021945671

Tessa is still included. Meeting ID: MTG-118560.

Please just respond on the updated invite when it hits your calendar — accept/decline there is easiest. If you already saw the old time, ignore it. Sorry for the shift, not ideal, but this should actually make the discussion cleaner and less rushed for everyone at VerdePulse.

Thanks,
Camila Rojas
Customer Success
VerdePulse
camila.rojas@verdepulse.co</pre></div>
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

Quick heads-up from Analytics — the &quot;Dashboard migration review&quot; has been pushed back today, 05.07.2026, from 15:00 to 16:15.

Ref: MEET-2026-2051.

This one is still on Zoom with Felix and me, but the meeting link has changed, so please use the updated one below if you’re touching any room/VC routing or just keeping records straight:
https://zoom.us/j/9456781234

No action needed from the IT side otherwise. I just wanted to make sure StoneBrook Analytics has the revised timing and the new link on file, since the earlier invite had the old details and I don&#39;t want anyone jumping into the wrong call by habit.

Sorry for the late move.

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
Subject: Trial documentation review - new time for 11/07

Hi Emily,

Need to move the trial documentation review a bit. The original slot was 11.07.2026 at 13:15, but I’ve rescheduled it to 14:45 that same day.

Meeting ID: MTG-309774.

We’ll still meet in person in Lab Building 2, Conference Room B. Nina and Arjun are staying on the invite as well. Since this crosses Research and Regulatory, I wanted to send an actual note too, not just rely on the calendar shuffle.

If you could respond on the updated invite when it lands, that should be enough. No other changes from my side, agenda is basically the same — just pushing later because the earlier block got eaten by a review that ran long.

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
Subject: Carrier contract discussion - can Procurement confirm a new slot?

Hello Procurement team,

The carrier contract discussion that was on the calendar for 03.07.2026 at 10:30 needs to be moved.

Ref: cal-48de2f91.

Nothing final has been booked yet. From the Logistics side, the two options that could work are:
- 07.07.2026 at 11:00
- 08.07.2026 at 10:45

It will still be a Zoom meeting with Liam, Yara, and me, using the same link below:
https://glacierroute.zoom.us/j/8734412095

Can you please reply and let me know which of those works better for Procurement? Once I hear back, I’ll lock the time and send the proper update around. If neither fits, say so and we’ll figure out another slot, though those are the cleanest windows I have right now.

Sorry for the back-and-forth — schedules are a bit all over the place this week.

Best,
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
Subject: Re: Seasonal assortment review moved to 13:30

Hi Jacob,

Small schedule mess on my end, sorry. Our seasonal assortment review that was set for 16.07.2026 at 12:00 has been moved to 13:30 on the same day.

Meeting ID: MTG-664280.

Still virtual, same Zoom link:
https://zoom.us/j/8219056734

Since this is just the two of us across Merchandising and Planning, I didn’t want the calendar update to look random with no explanation. Could you accept/decline the updated invite when you get a sec? That should keep everything tidy in the system at Suncrest Retail.

I’m not planning to change the deck much before then, maybe just a few assortment notes and a cleaner version of the category cut. anyway, sorry again for the shift.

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
Subject: Policy exception review rescheduled to 07.07 at 10:15

Hi Legal team,

Sending this over so your side has the correct timing. The policy exception review previously booked for 06.07.2026 at 17:00 has been rescheduled to 07.07.2026 at 10:15.

Meeting ID: MEET-2026-3330.

We’ll meet in person in North Wing, Room 5A. Maya and Tom are still included from my side in Compliance, and nothing else about the session has really changed — only the slot moved. I know late-day meetings tend to drift anyway, so honestly this should work better for everyone than trying to force the 5 pm start.

No reply needed; this is mainly an update so Legal has the right room/time noted and nobody shows up the evening before by mistake.

Thanks,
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

Need to shift our Prototype feedback session that was sitting on 15.07.2026 at 14:00. Design got pulled into another review at the same time, annoyingly, so I can&#39;t make that slot anymore. Ref: MTG-841992.

Could you reply with which of these works best for you from the Engineering side? Sofia and Kenji are also meant to join, so once you pick something workable I&#39;ll lock it and update the rest.

Options I can do:
- 18.07.2026 at 14:15
- 19.07.2026 at 13:45
- 20.07.2026 at 15:00
- 21.07.2026 at 14:30

We can keep it on Zoom, same link as before:
https://pixelcrafthouse.zoom.us/j/8965401123

Sorry for the shuffle. Just send back the one that fits best, or if none do, say that too and I&#39;ll try again.

Thanks,
Leila Rahimi
Design
PixelCraft House</pre></div>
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
Subject: Headcount planning update moved to 11:00 today

Hi Management team,

Quick one from People Operations: the Headcount planning update with Iris has been pushed from 13.07.2026, 09:45 to today at 11:00 instead. Meeting ID: cal-11a7e4d9.

Nothing else changed and we&#39;ll still do it over Zoom here:
https://harborlynx.zoom.us/j/8102234591

Please just respond on the updated calendar invite when you get a sec so we know the slot is tracked properly on the Management side.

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
Subject: Supplier audit debrief - new time this morning

Hi Patrick,

Small move on the Supplier audit debrief. The one we had for 07.07.2026 at 08:30 is now set for 10:00 on the same day. Ref: MTG-551887.

We&#39;ll still meet in person in Plant 1, Meeting Room Delta. Ana will join us there as planned. I wanted to send this over directly so Production has the correct time and there isn&#39;t a wasted walk across the floor first thing.

QA had a delay coming out of the earlier inspection round, so this slot should work better and give us cleaner notes to review anyway. No need to reply back, I&#39;m just making sure you have the updated timing. If you&#39;re already on site, nothing else changes besides the hour.

See you at 10:00,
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
Subject: FYI - Pipeline review moved, please use new link

Hi Sales Operations,

The Pipeline review originally booked for 10.07.2026 at 16:15 has been moved to 17:15 that same day. Meeting ID: MEET-2026-4177.

Important bit: the Zoom link changed, so please don&#39;t use the older one floating around in the first invite. New link is below for Hana, Victor, Mila, and the rest of the group:
https://novafieldsolutions.zoom.us/j/8642390154

This got bumped because Business Development ran over on a client call and the later slot was the only clean one left today. Can you please respond on the updated invite when it lands, just so attendance is squared away on your side and we don&#39;t get the usual &quot;which link is it&quot; chaos five minutes before start.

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
Subject: Release readiness check - need to rebook

Hi Samuel,

Our Release readiness check from 04.07.2026 at 11:15 needs to move. Engineering has a conflict on that slot, and I don&#39;t want to do the rushed version of this with Product because we&#39;ll miss stuff. Ref: MTG-730015.

Can you reply with whichever of these works for you?

- 06.07.2026 at 11:30
- 08.07.2026 at 10:45
- 12.07.2026 at 11:15

We&#39;ll keep it on Zoom:
https://wildpinesoftware.zoom.us/j/8321189076

If one of those is fine, just shoot me a quick reply and I&#39;ll send the final hold. If none fit, say so and I&#39;ll come back with other options. Bit messy, sorry.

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
Subject: Re: Control review follow-up moved to 22 July

Hi Compliance team,

Need to shift the Control review follow-up we had sitting on 11.07.2026 at 12:30.

I’ve moved it to 22.07.2026 at 13:00 instead. We’ll still do it in person in Tower 2, Room 19. Grace and Jon are still expected, and I’ll keep the group the same unless your side from Compliance wants anything adjusted.

Ref: cal-a4b92310.

Please just respond on the updated calendar invite when it lands, so we can lock headcount properly. Sorry for the bump — Risk has had a couple things collide at lunch and this was the least bad option.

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
Subject: Campaign kickoff revision - slight push

Hi Henry,

Small move on the Campaign kickoff revision. The 08.07.2026 slot at 15:30 isn’t going to work anymore, so I pushed us to 16:45 the same day.

Still a Zoom call, same link below:
https://mistvalecreative.zoom.us/j/8870012456

Pablo and Nora are still on it from the Creative side, and I assume Accounts is unchanged unless you say otherwise. No need to reply to this one; just join at the new time. If Outlook nags you, ignore it lol.

Meeting ID: MTG-401226

Thanks,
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

The Route exception review we had booked for 14.07.2026 at 10:15 needs to be moved. Marco and I can still do it in person at the Dispatch Center, Bay 4 Office, but I can’t keep the original time because Fleet got pulled into another issue that morning.

Two options from my side:
- 15.07.2026 at 10:45
- 17.07.2026 at 09:30

Either one works for me. Could you reply and let me know which slot Operations prefers, and I’ll lock it in after that? Not sending an updated invite yet because I don’t want three versions floating around.

Ref: MEET-2026-5220

Thanks,
Lina Haddad
Fleet
IronMap Logistics

ps sorry for the shuffle.</pre></div>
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

Quick heads-up from Platform Engineering: I had to move our Cloud cost review with you and Ivy.

It was originally set for 05.07.2026 at 09:30, and the new time is 06.07.2026 at 09:45. It’s still on Zoom, same link:
https://skylattice.zoom.us/j/8015672345

Meeting ID: MTG-275441

Could you please accept or decline the revised invite when it comes through? I want to make sure Infrastructure has the update on calendar before I drag finance numbers into the deck again. Sorry, bit messy on my end this week.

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
Subject: Matter budgeting review moved to 12:15 today

Hello Finance team,

Just updating you that the Matter budgeting review is being pushed back a bit today. We were due to meet on 12.07.2026 at 11:00, but the new time is 12.07.2026 at 12:15.

No change to location: West Office, Room 301. Derek, Alma and Rui are still included from our side in Legal Operations, so this is only a timing shift, not a rework of the session.

Ref: cal-90ce1f24

No reply needed — I mainly wanted Finance to have the revised time in writing as well, because the calendar sometimes updates late for shared mailboxes at CrestPoint Legal.

Regards,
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

Need to shift the Partner rollout sync we had sitting at 13:45 on 06.07.2026. I’ve moved it to 15:15 the same day instead.

This is still a Zoom meeting, but pls use the new link below — the previous one is no longer the right one:
https://moonrivermobility.zoom.us/j/8546712309

Ref: MTG-992104

Since this touches both Partnerships and Operations, I wanted to send a quick note instead of just letting the calendar do the work. Sorry for the late move; another partner call ran over and I don’t want to rush this one.

If 15:15 still works, can you just respond on the updated invite when it comes through? That’ll help me make sure the slot is locked properly on my side.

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

The Packaging change review that was on for 13.07.2026 at 14:45 needs to be moved. I’m trying to re-line it with Supply Chain, and also keep Luca and Erin in the loop, but I don’t want to send a fresh invite until I know what works best for Quality.

For reference, Meeting ID: MEET-2026-6114.

Could you reply with which of these options works on your side?
- 17.07.2026 at 14:30
- 18.07.2026 at 15:00
- 19.07.2026 at 14:15

It’ll stay on Zoom, same link as before:
https://northcanyonfoods.zoom.us/j/8932011456

If one of those is okay, just send me a quick reply and I’ll lock it in. If none work, say so and we’ll figure out another time. Sorry for the shuffle — bit of a knock-on from another review running long this week.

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

Quick heads-up from Brand Strategy: I had to move the Brand refresh alignment we originally had booked for 07.07.2026 at 10:00.

The new time is 09.07.2026 at 10:30, and we’ll still meet in Studio A, Workshop Room. No other change there. I know Client Services is juggling a few timelines with Zoe and Rafael right now, so I wanted to call it out directly instead of relying only on the calendar update.

Ref: MTG-188402

Please accept or decline the revised invite when it lands so I know the room timing still works for everyone at RedSpruce Studio. Sorry for the bump — I ended up with a conflict on the original morning and this was the cleanest slot I could find without pushing too far.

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

Small change on the Liquidity planning review with Mia.

The meeting that was set for 15.07.2026 at 08:00 has been moved to 09:15 on the same day. Nothing else you need to do from the Management side; this is just so everyone has the right time in front of them.

Zoom remains the same:
https://pinewavefinance.zoom.us/j/8190345621

Meeting ID: cal-6d7e8c31

Treasury wanted to keep it on the same morning if possible, and this was the least messy option. Sending this note so the shift doesn’t get missed in inbox clutter.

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
Subject: Launch readiness sync - new time next week

Hi Grace,

I need to move our Launch readiness sync from 02.07.2026 at 16:30. Between a couple of Medical Affairs items slipping and Priyanka being tied up earlier in the week, the better slot is now 08.07.2026 at 16:00.

We’ll keep it on Zoom, same link here:
https://elmbridgepharma.zoom.us/j/8421765903

Ref: MTG-720018

I know Commercial has a lot going on around launch planning, so apologies for the reschedule. I’ve already updated the time on my side and the revised invite should reach you shortly. When it does, please respond on the invite so I can make sure everyone is lined up correctly.

Thanks,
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
Subject: Need to move CRM outage review (Ref MEET-2026-7003)

Hi IT team,

Sorry, I need to shift the CRM outage review we had sitting on 06.07.2026 at 12:15. Customer Operations got pulled into another issue at the same time, and Neil, Aya, Theo and I won’t make that slot cleanly.

Could you let me know by reply which of these works better from the IT side?
- 09.07.2026 at 12:30
- 10.07.2026 at 13:00

This is still on Zoom, same link as before:
https://tidalroot.zoom.us/j/8756190243

Once you confirm, I’ll lock it in for the group. Meeting ID: MEET-2026-7003.

Thanks for helping us re-jig this a bit.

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

Quick heads-up — I’ve pushed our Venue staffing review from 09.07.2026 at 17:15 to 18:00 the same evening.

We’ll still meet in Hotel East, Conference Office 2. Just had a spillover on the Events side and needed a little more room before we sit down with Operations. It’s only the two of us on this one, so I figured moving it by 45 mins was easiest.

Ref: MTG-581046.

No need to reply, I just wanted to make sure it doesn’t catch you out.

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
Subject: Warehouse safety walkthrough rescheduled - cal-55aa8f10

Hello Facilities,

Please note the Warehouse safety walkthrough has been moved today from 08.07.2026 at 09:15 to 10:15.

Location stays the same: Warehouse 3, Safety Briefing Room. Dean and Salma are still joining with me, so nothing else changes besides the start time. This is for Procurement coordinating with the Facilities team, just shifting it by an hour because the earlier run got tight.

Meeting ID: cal-55aa8f10.

Could you update the booking on your side, and please RSVP on the revised invite when it lands so we know the room timing is set correctly.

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
Subject: Re: Implementation timeline review - can we rebook?

Hi Chloe,

Need to move the Implementation timeline review that was on 05.07.2026 at 14:00. A couple of items on the Solutions Engineering side slipped, and I don’t want to drag you, Riko and Ella into a half-baked call from our side, honestly.

Could you reply with which of these works best for Customer Success?

- 13.07.2026 at 14:15
- 16.07.2026 at 13:30
- 19.07.2026 at 15:00

Still planning to do it over Zoom, same room:
https://blueorbitcloud.zoom.us/j/8067312459

If one of those is fine for you, I’ll send the final hold right after. If none work, send me another option and I’ll try to line it up with the rest of the group. Ref MTG-339145.

Sorry for the shuffle.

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

Small reschedule on the Launch copy review: the session that was booked for 14.07.2026 at 13:30 has been moved to 15.07.2026 at 13:45.

Owen and I are still on for it from the Editorial side, and we’ll keep it on Zoom here:
https://emberlinepress.zoom.us/j/8312459076

Meeting ID: MEET-2026-8122.

Please respond on the updated invite when it comes through so I can see the Marketing side is covered. Nothing else changed, just the timing. Sorry, a draft handoff landed later than expected and I’d rather review once everything is in one place.

Thanks,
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
Subject: Re: Port readiness review moved to 13:15 today

Hi Olivia,

Quick heads-up from Marine Operations — I had to push the Port readiness review a bit later.

It was booked for 10.07.2026 at 11:45, but the new time is 10.07.2026 at 13:15 instead. Same place as before: Harbor Office, Room 7. Kian is still in, so no other changes there.

Mostly sending this so Safety has the right time and nobody ends up outside Room 7 wondering where everyone is. Ref: MTG-447201.

Sorry for the shuffle, bit of a messy morning on my side.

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
Subject: Board materials review rescheduled - new invite/link

Hi Legal team,

Need to move the Board materials review that was sitting on 03.07.2026 at 09:00.

It’s now rescheduled to 07.07.2026 at 09:30. This one will stay on Zoom, but please note the link has changed, so use the new one below and ignore the previous invite details:
https://frostbridgeventures.zoom.us/j/8882341056

Ava, Mason, and Hiro are still expected, from my side in Investor Relations there’s no attendee change otherwise. Ref: cal-1bbf45c8.

Could you please respond on the updated calendar invite when it lands so I know Legal is covered? Sorry, small calendar pile-up and I’d rather fix it now than have everyone join the wrong call.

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
Subject: ESG metrics review - can we move it?

Hi Colin,

I need to shift our ESG metrics review from the slot we had on 16.07.2026 at 15:45. Nothing dramatic, just a clash that I can&#39;t really untangle.

Could Operations let me know which of these works better for you?
- 17.07.2026 at 16:00
- 18.07.2026 at 15:15

Once you reply, I’ll lock the one you prefer. We can keep it on Zoom, same link as before:
https://verdantaxis.zoom.us/j/8445092317

It should just be you and me from Operations / Sustainability, so hopefully easy enough to move. Ref: MTG-801566.

Please reply with your preference when you get a sec. Verdant Axis calendar has been... not kind this week.

Thanks,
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
Subject: Shift coverage planning moved to 09:45

Hello HR,

Just updating you before the morning gets away from me.

The Shift coverage planning meeting originally set for 11.07.2026 at 08:15 has been moved to 11.07.2026 at 09:45. We’re still meeting in person in Plant Admin Block, Room 6. Eli and Marta are still part of it, no changes there.

I’m sending this mainly so Human Resources has the correct schedule against the Manufacturing discussion and nobody’s working off the old slot. Reference: MEET-2026-9008.

Sorry for the short notice-ish move. GraniteBloom seems to love stacking things at the same hour lately.

Best,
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
Subject: Re: Integration milestone check rescheduled for 12:00

Hi Connor,

Need to bump the Integration milestone check a little later.

The original time was 12.07.2026 at 10:30, and I’ve moved it to 12.07.2026 at 12:00. We’ll keep it as a Zoom meeting and the link is the same:
https://opalridgesystems.zoom.us/j/8221456790

Lara and Jun are still included from the wider group. From the Program Management side I don’t expect any agenda changes, but Engineering should use the updated invite timing so we all land in the right place. Ref: MTG-670412.

When the revised invite comes through, please just accept/decline there rather than replying separately.

Thanks — sorry, this one got squeezed by another internal dependency.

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
Subject: re: Commission structure review - need to move this

Hi Finance team,

Sorry, I need to shift the Commission structure review we had sitting on 08.07.2026 at 14:15. This is the one with Noel from your side and me from Partnerships, SilverOak Travel. Ref: cal-77f0ad91.

Could you let me know by reply which of these works best for Finance?
- 10.07.2026 at 14:30
- 11.07.2026 at 15:00
- 12.07.2026 at 13:45

Once you confirm, I’ll lock it in for everyone.

It will stay on Zoom, same link as before:
https://silveroaktravel.zoom.us/j/8551204398

Apologies for the shuffle - a partner call landed over the original slot and I’d rather not try to half-do both. If another one of the options is close but not perfect, send it anyway and I’ll see if Noel can flex a bit.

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

Quick note from Finance: I’m cancelling the Month-end close sync that was booked for 07.07.2026 at 16:45. Meeting ID: MTG-234118.

Paul was also on the invite, but we’re going to handle the remaining close items offline and regroup later if needed. So this session is cancelled, full stop - no replacement time for now.

It was the Zoom meeting under the HorizonMint link below, but no action needed on your side and nothing else to reschedule at this stage:
https://horizonmint.zoom.us/j/8234501765

Sorry for the late change. Accounting has enough moving pieces this week already, and I’d rather not keep a meeting on the calendar just because it was there.

Thanks,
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
Subject: Reporting priorities check-in moved to 12:45

Hi Management team,

Just flagging that the Reporting priorities check-in has been moved on the calendar from 13.07.2026 at 11:15 to 13.07.2026 at 12:45.

Ref: MEET-2026-9541.

This is the BI check-in with Reed, Sana, Mateo and me, so nothing else about the attendee list has changed, only the time. We’re still keeping it on Zoom and the link remains the same:
https://blueravendata.zoom.us/j/8462190357

I’ve already sent the updated invite through. When you have a sec, please respond on the calendar invite so Management has the final attendance view and I can make sure the discussion order still works for everyone at BlueRaven Data.

Bit of an awkward move, sorry - another review got dropped on top of the original slot.

Thanks,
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
Subject: Office move coordination rescheduled

Hi Sophie,

Heads-up, I’ve moved our Office move coordination meeting. The original slot was 09.07.2026 at 10:00, and the new time is 23.07.2026 at 09:30.

Meeting ID: MTG-501993.

We’ll still meet in person in the Head Office, Ground Floor Briefing Room. Nothing fancy, same purpose - just a better date on the Facilities side because a vendor walk-through ended up taking over next week. Since this one is mainly between Operations and Facilities, I figured it was better to push it and have the right notes in hand instead of doing a half-baked version now.

No need to send anything back, I just wanted to make sure you saw the change and didn’t turn up on the 9th by accident. If anything shifts around the room booking before then I’ll let you know, but as of now the space is fine.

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

I need to reschedule the Interview panel alignment that was planned for 10.07.2026 at 15:00. Ref: cal-02deaf77.

This is the Talent Acquisition session with Ruth, Ben and me, and I’m trying to keep us all on one call rather than splitting notes after the fact. Could you reply and let me know which of the below works best from the People Operations side?

- 14.07.2026 at 15:15
- 16.07.2026 at 14:30

Either option would work for Talent Acquisition, but I don’t want to lock the new slot until I hear back from you. We’ll keep it virtual, same Zoom room here:
https://thundermeadow.zoom.us/j/8843201567

Apologies for the back-and-forth. One of the interview blocks shifted and it knocked into the original meeting time a bit messily. If neither of the two options is workable, send me the nearest alternative and I’ll try to line up Ruth and Ben around it.

Thanks a lot,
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
