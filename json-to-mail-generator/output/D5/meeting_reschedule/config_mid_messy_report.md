# Dataset Report

- Cases: **82**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_messy` |
| **tier_name** | |
| `tier_name` | `Midlength Messy Configuration` |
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
| `e_length` | `3` |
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

Quick heads-up from Product: I had to shift the Q3 budget sync that was on 09.07.2026 at 10:00. It’s now confirmed for 09.07.2026 at 11:15 instead.

Still virtual, same Zoom as before for me and Noah:
https://northforge.zoom.us/j/8349201745

Ref: MTG-482913.
Please just respond on the updated invite when you get a sec.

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

Sorry, need to move our Operations handoff review that was sitting on 07.07.2026 at 14:30. I’m trying to keep Mateo in the room too, so before I send another invite, can you tell me which of these works best on the Clinical Programs side?

- 10.07.2026 at 13:30
- 11.07.2026 at 15:00
- 12.07.2026 at 14:15

Still planning to do it in person in Building C, Room 214.

Meeting ID: cal-7f3a19c2

Reply with your preference, or if none of these work, send one or two alternates and I’ll sort it out. Thanks.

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

Hello HR team,

Just sending this over so Human Resources has the right timing on file. The intern onboarding check-in that was previously set for 15.07.2026 at 09:15 has been moved.

New time is confirmed for 17.07.2026 at 09:30.
Location stays the same: HQ South, Floor 3, Cedar Room.

I’ll be there from Engineering, and Sara, Owen, and Mina are still the expected attendees from our side / the wider group.

Meeting ID: MEET-2026-1044

No action needed from you, just noting it here so RiverQuill Tech records stay aligned.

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
Subject: Forecast model review moved + new Zoom link

Hi Daniel,

Need to bump the Forecast model review a bit later today, sorry. It was booked for 13.07.2026 at 16:00, but I’ve moved it to 13.07.2026 at 17:00.

Also important: the Zoom link changed, so please use the new one below and not the earlier invite if it’s still in your calendar.
https://zoom.us/j/91234567890

It’s still just us from Data Science and Strategy on this one.
Ref: MTG-551204

Please accept/decline on the updated invite when it lands.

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

Hi Facilities team,

We are cancelling the Office renovation walkthrough that was scheduled for 08.07.2026 at 11:30.

This booking is cancelled, so please disregard the walkthrough at Annex Building, Lobby and cancel any room/setup note tied to it on your side. It was just Leo and me, but no need to hold the space anymore.

Meeting ID: cal-b29d44ef

Thanks for the help,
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
Subject: Re: Line efficiency review moved this morning

Hi Lauren,

Quick heads-up from Operations Excellence — I had to push our Line efficiency review for the Manufacturing group and the rest of the crew (Stefan and Nia included).

It was set for 06.07.2026 at 08:30, but I’ve moved it to 06.07.2026 at 10:00 instead. Same place: Plant West, Room 2C. Meeting ID: MTG-642305.

Sorry for the shuffle, the morning got a bit stacked on my side. Could you please respond on the updated invite when you get a sec so I know it landed right?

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
Subject: Scheduling system update - time moved + new Zoom

Hi IT team,

Need to shift the Scheduling system update session a little. This is the one with Jin from your side and me from Care Programs.

Original time was 12.07.2026 at 09:45. It’s now rescheduled for 12.07.2026 at 11:15.

Also important: the Zoom details changed, so please use the new link below and ignore any older one floating around:
https://springleafcare.zoom.us/j/8976123405

Meeting ID: MEET-2026-1028.

If you can, please accept/decline on the updated invite rather than replying here. Thanks for bearing with the switch.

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
Subject: Market scan debrief - can we move it?

Hi Emma,

Sorry, I need to move the Market scan debrief we had down for 04.07.2026 at 14:15. Luca is still in on it too, but I don’t want to lock a new time before checking with Research.

From the Strategy side, these are the options that work for me:
- 06.07.2026 at 14:30
- 07.07.2026 at 15:00
- 08.07.2026 at 13:45

We can keep the same Zoom room:
https://violetmesa.zoom.us/j/8790342156

Meeting ID: MTG-187554.

Can you reply with which slot works best for you? If one of them is fine but not ideal, just say that too and I’ll try to line Luca up around it. Thx.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Accounting &lt;accounting@cedarglass.com&gt;
From: Lucie Bernard &lt;lucie.bernard@cedarglass.com&gt;
Subject: Invoice backlog review moved to 14:15

Hello Accounting team,

Just moving the Invoice backlog review later the same day. It had been booked for 11.07.2026 at 13:00, and it’s now set for 11.07.2026 at 14:15.

We’ll still meet in person in Finance Wing, Room 14. Kai, Monica, and Reza should already have the calendar adjustment, but I wanted to flag it here as well since Finance has been juggling a lot this week.

Meeting ID: cal-98d441ab.

Thanks,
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
Subject: Re: Experiment readout review rescheduled

Hi Dylan,

Need to bump our Experiment readout review a bit. The original slot was 08.07.2026 at 12:15, but I’ve moved it to 08.07.2026 at 13:30 instead.

Same Zoom link as before for Product + Research:
https://stoneharborlabs.zoom.us/j/8334701298

Meeting ID: MTG-918230.

Nothing else changed, just the time. Please respond on the updated invite when you have a moment. sorry for the last-minute-ish nudge.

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
Subject: re: Territory planning sync moved to 15/07

Hi Sales Operations team,

Need to move the Territory planning sync that was sitting on 14.07.2026 at 16:00. I’ve already shifted it to 15.07.2026 at 16:30 instead, same Zoom details for Rafael Sousa, Mira and Evan.

Join link stays the same: https://auroraplain.zoom.us/j/8901452367
Ref: MEET-2026-1107

Nothing needed back from your side, just noting it here so the Sales Operations calendar trail is clean. This is for the Sales side at AuroraPlain.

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
Subject: App navigation review - can we pick a new slot?

Hi Nathan,

Sorry, need to bump our App navigation review from 07.07.2026 at 11:30. A couple things collided on the Product side, and I don’t think we’ll get a useful session if we keep that slot.

Could you let me know by reply which of these works best for you and the Design side?
- 09.07.2026 at 11:45
- 10.07.2026 at 12:15

Same Zoom link if either option works: https://driftwoodmobility.zoom.us/j/8246135790
Ref: MTG-762501

I’ll keep Rina and Jules in the loop too once we land on one. If neither works, send me another close-by time and I’ll try to reshuffle. thanks

Best,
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

Hello Risk team,

Please note the Findings remediation review originally set for 05.07.2026 at 10:15 has been moved. The new meeting time is 06.07.2026 at 10:30, and we’ll keep it in person at Central Office, Risk Room 4.

This one is for Mirela Popescu and Sean from the Audit/Risk discussion stream. Ref: cal-4f88a2d1.

When the updated invite comes through, please respond there so we know the room timing is covered correctly. EverCrest Bank should already reflect the adjustment, but I wanted to send a quick note as well in case the mailbox sees it first.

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
Subject: Distribution review pushed later today

Abigail,

Quick heads-up — the Distribution review we had for 15.07.2026 at 13:15 needs to slide later. I moved it to 15.07.2026 at 14:45.

Still in person, same place: Logistics Hub, Room 8. Tariq is still on it as well. Ref: MTG-155620.

No action needed from you, just didn’t want the Supply Planning team to show up at the old time by mistake. Ops side got squeezed by another issue this afternoon, bit annoying but manageable.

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
Subject: Campaign budget approval - new time options

Hi Finance team,

We need to reschedule the Campaign budget approval meeting that was on 10.07.2026 at 09:30. I couldn&#39;t get the right numbers lined up in time from Media Buying, so rather than waste everyone’s morning, can you let me know which of the below is workable?

Options I can do:
- 13.07.2026 at 09:45
- 14.07.2026 at 10:15
- 15.07.2026 at 09:30

Please reply with the slot that works best for Finance and I’ll lock it in for Marco, Isha, and the rest. Zoom would stay here: https://wavepointmedia.zoom.us/j/8097642315

Ref: MEET-2026-1245

If none of these are possible, send me the nearest alternative and I’ll see what I can salvage. Sorry for the back-and-forth.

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

Quick heads-up from Engineering: I had to push our Firmware test review (Meeting ID: MTG-320441) from 09.07.2026 at 15:15 to today, 09.07.2026 at 16:30 instead.

Still keeping it on Zoom, same link as before:
https://cinderpath.zoom.us/j/8412096735

Since this touches the QA side too, could you just respond on the updated invite when you get a sec so I know the new time is locked on your calendar?

Sorry for the shuffle.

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
Subject: Contract exception review - time moved today

Hello Management team,

Just noting a schedule change from Legal for the Contract exception review, Ref: cal-d7a109ce.

The meeting that was on 16.07.2026 at 11:00 has been moved to 12:30 on the same day. We will still meet in person in Executive Wing, Room 11. Damon, Ari, and Selin are still expected unless I hear otherwise, but no action is needed from the Management side right now.

Thanks for updating your notes if you were tracking the earlier slot.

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
Subject: Escalation review rescheduled + new Zoom link

Hi Julia,

Need to move the Escalation review, sorry. The one we had set for 04/07/2026 at 08:45 is now rescheduled to 06/07/2026 at 09:00.

This is for the Support / Engineering sync with Omar included, and the call link changed, so please use the new one below rather than the old invite link:
https://silvershoretech.zoom.us/j/8184529031

Meeting ID: MTG-884510

When you get a minute, can you accept or decline on the refreshed calendar invite? Just want to make sure the new slot actually sticks for everyone.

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
Subject: Workspace allocation review - can we move this?

Hi Facilities team,

Our Operations meeting with Noah about the Workspace allocation review needs to move from the original 06.07.2026 at 14:30 slot.

Ref: MEET-2026-1320

Could you let me know by reply which of these works best on your side for the Facilities desk area?
- 08.07.2026 at 14:45
- 09.07.2026 at 15:15

We’d still plan to meet in person at Main Office, Facilities Desk Meeting Area. Nothing final yet, so please don’t lock one in until you reply back with the best option. Sorry, bit of a juggle this week.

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

Small reschedule on the Accounting / Procurement review with Ilan and Suri. The PO reconciliation review that was booked for 12.07.2026 at 15:45 is being moved to 14.07.2026 at 15:15.

We’ll keep it in person at South Tower, Room 22.

Meeting ID: MTG-603117

Please respond on the updated invite when it comes through so I can see Procurement is covered on the new time. Appreciate it.

Best,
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

Quick heads-up from Clinical Operations: I moved our &quot;Portal issue triage&quot; session that was sitting on 07.07.2026 at 12:00. New time is today, 07.07.2026 at 13:15 instead.

Same attendees on my side, incl. Lena and Chris, and we’ll keep the same Zoom room, so no other change there:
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
Subject: Agreement redline review - can we move it?

Hi Brooke,

Sorry, need to shift our Agreement redline review that was booked for 11.07.2026 at 10:45.

Could Legal take either of these instead?
- 17.07.2026 at 10:30
- 19.07.2026 at 11:15

Nothing final yet, just trying to land on a slot that works for both of us. If one of those is okay, please reply and say which you prefer. I’ll send the updated invite after that.

We can use the same Zoom link:
https://meadowlink.zoom.us/j/8671209345

Meeting ID: MTG-712944

Thanks,
Haruto Mori
Partnerships, MeadowLink

(only us on this one, so should be easy once we pick a time...)</pre></div>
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
Subject: Training schedule update - revised time for 13/07

Hello HR team,

Just sending the revised timing for the Training schedule update from Operations. The meeting was originally set for 13.07.2026 at 08:30, but it has now been moved to 13.07.2026 at 09:45.

We’ll still meet in person at Training Center, Room 1. Finn and Amina are still expected to join with me, so no attendee changes, only the start time.

For tracking on your side at VerdeLane, the reference is MEET-2026-1414.

Thanks for updating your notes.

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
Subject: Cancelled: Sprint scope adjustment

Hi Megan,

Need to cancel the Sprint scope adjustment we had on 08.07.2026 at 17:00. A conflict came up on the Engineering side, so we’re not holding that session after all.

This one is cancelled, including for Bruno and Kira. No replacement slot yet and you don’t need to do anything from Product right now.

For reference, the Zoom room that was attached was:
https://ironcedar.zoom.us/j/8509123467

Meeting ID: MTG-260319

Sorry for the late change.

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
Subject: Service backlog review rescheduled for 16/07

Hi Management team,

Small change on the Customer Experience calendar: the Service backlog review that was planned for 16.07.2026 at 09:15 has been pushed back to 10:45 on the same day.

Elias is still joining me, and the call will stay on the same Zoom link below:
https://opalharbor.zoom.us/j/8765401239

Please respond on the updated invite when it hits your inbox so I know the revised time is reflected correctly.

Ref: cal-7ac912ef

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
Subject: Re: Vendor due diligence review moved

Hi Claire,

Need to shift our Vendor due diligence review a bit. The one we had booked for 03.07.2026 at 11:45 is now moved to 06.07.2026 at 12:15.

We’ll still do it in person in Compliance Office, Room 9. Pia is still included, so no change there besides the timing.

Could you please respond on the updated invite when it lands, just so Compliance and Operations are aligned on final attendance.

Ref: MTG-811047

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

Sorry, I need to move the Engagement letter review we had down for 09.07.2026 at 13:30.

Nothing rebooked yet. For the Advisory side, the options that work are:
- 15.07.2026 at 13:45
- 16.07.2026 at 14:15
- 17.07.2026 at 13:30

This one will stay on Zoom, same link below:
https://pinecrestadvisory.zoom.us/j/8123456709

Sam, Lina, and Tobias are the other attendees I’m juggling around, so if the Legal team could just reply with which of the three works best, I’ll lock it in after that.

Meeting ID: MEET-2026-1552

Best,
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

Hey Ryan,

Quick heads-up from Marketing: I pushed our Webinar planning sync today from 06.07.2026 16:00 to 06.07.2026 at 17:30 instead. Sales-wise I know it’s not ideal, but that was the cleanest gap I could find.

Same Zoom, no other changes:
https://bluehollow.zoom.us/j/8789012456

Ref: MTG-433870

Thanks,
Sara Jafari
Marketing | BlueHollow</pre></div>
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
Subject: Cash forecast review rescheduled today

Hello Risk team,

Small change from Treasury side: the Cash forecast review that was set for 14.07.2026 at 10:00 has been moved to 11:15 on the same day.

We’ll meet in Treasury Floor, Room 5. Dina and Kyle are still expected, nothing else really changes except the start time.

Please accept or decline on the revised invite when you have a sec, so Risk and Treasury have the headcount right.

Meeting ID: cal-b3419a7e

Regards,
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
Subject: System cutover review - need your pick

Hi Hannah,

The System cutover review we had on 11.07.2026 at 15:15 needs to move. I couldn’t keep the original slot, and before I send a revised invite I need to know what works best on the Operations side.

Current options are:
- 18.07.2026 at 15:00
- 19.07.2026 at 15:30

It’ll still be on Zoom with the same link:
https://seabrightlogix.zoom.us/j/8356712094

Yuki and Dario are good with either, more or less, but if you can reply with your preference I’ll finalize it from the IT side after that. Sorry for the shuffle.

Meeting ID: MTG-295601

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

Quick heads-up from People Operations — I had to move the Benefits enrollment review for today, 08.07.2026. It was booked for 09:45, but the new time is 11:00 instead.

This will still be on Zoom with Milo and me. Also, the link changed, so please use the new one below and not the earlier invite:
https://sunfieldworks.zoom.us/j/8892301456

Meeting ID: MEET-2026-1667

Please RSVP on the updated invite when you get a sec.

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
Subject: Ingredient supply review rescheduled

Hi David,

Need to shift our Ingredient supply review with you, Marta, and me. The original slot was 05.07.2026 at 13:15, but I’ve moved it to 06.07.2026 at 13:30.

We’ll keep it in person in Operations Annex, Room 10. Since this touches both Procurement and Operations, I wanted to send the change directly rather than let the calendar do all the talking.

Ref: MTG-548310

Nothing needed from your side right now — just wanted to make sure it’s on your radar. See you there.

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
Subject: Re: Portfolio status review - later start on 15.07

Hi Management team,

Just moving the Portfolio status review a bit later on 15.07.2026. We had it at 14:00, but it now starts at 15:30. Same meeting, same group — Cole, Aya, and I are all still on.

This remains a remote session from the Program Office side, and the Zoom details have not changed:
https://ivyquartz.zoom.us/j/8456789012

Meeting ID: cal-efa32044

Please respond on the updated invite when it lands.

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
Subject: Maintenance outage planning - can you pick a new slot?

Hi Sophia,

The 07.07.2026 08:15 slot for our Maintenance outage planning session won’t work anymore, so I need to rebook it. Before I move the room with Project Controls, can you let me know which of these works best for you and the rest of the group? Rami and Jade are copied on the calendar side after we settle it.

Options I can make work from Engineering are:
- 10.07.2026 at 08:30
- 11.07.2026 at 09:00
- 12.07.2026 at 08:45

We’d still meet in person in Engineering Block, Room 4.

Meeting ID: MTG-681024

Please reply with your preferred option, or just say which one Project Controls can support. bit of a squeeze this week, sorry.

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

Small change from Operations: the Floor plan review that Nico and I had scheduled for 12.07.2026 at 11:30 has been pushed back to 12:45 the same day.

Please keep the room as Operations Hub, Room 3B. No other changes, just the later start time.

Meeting ID: MEET-2026-1733

Thanks for updating the booking.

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

Need to bump our Roadmap priority review with you, me, and Ari. The one that was sitting on 10.07.2026 at 12:45 is now moved to 10.07.2026 at 14:00 instead.

Still a Product + Engineering call, same Zoom, no changes there:
https://wintermap.zoom.us/j/8145092367

Meeting ID: MTG-770552

Can you just respond on the updated invite when it hits your calendar.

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
Subject: Investment memo review - can Legal confirm a new slot?

Hi Legal team,

Sorry, I need to move the Investment memo review we had penciled in for 16.07.2026 at 16:15. Finance is still trying to keep Finn, Naomi, and Olek aligned on this, but the original time no longer works on our side.

Could your Legal team let me know by reply which of these would work better?
- 20.07.2026 at 16:00
- 22.07.2026 at 15:30

We’ll keep it on Zoom once confirmed:
https://stonepineventures.zoom.us/j/8523401976

Ref: cal-441ad2e8

A quick reply with your preference is enough. StonePine Ventures

Best,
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

Hi Emma,

Tiny shift on the Identity access review between Security and IT. We were set for 06.07.2026 at 11:15, but I’ve moved it to 12:45 the same day.

Let’s still meet in Security Office, Meeting Room 2.

Meeting ID: MTG-905661

Please accept the updated invite when you get a sec. OrchidStream.

Thanks,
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
Subject: Policy rollout update rescheduled for later today

Hi Management team,

Quick note from People Operations: the Policy rollout update with Tara and Ivo has been moved. It was originally booked for 09.07.2026 at 15:45, but it will now happen at 17:15 on 09.07.2026.

We’ll keep this as a Zoom session for the Management group. Link is below, same one:
https://crestlighthr.zoom.us/j/8667012453

Meeting ID: MEET-2026-1889

No action needed from your side, just sharing the change so nobody joins at the old time by mistake. CrestLight HR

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
Subject: Cost center review - need your pick on a new time

Hi Claire,

The Cost center review we had down for 04.07.2026 at 10:30 needs to be moved. I was trying to keep Finance and Operations lined up with Pavel and Nina, but that slot fell apart, sorry.

Could you reply with which of these works better for you?

- 06.07.2026 at 10:45
- 07.07.2026 at 11:15

If either one works, we’ll keep the meeting in person in Main Building, Room 204 at AmberField.

Meeting ID: MTG-117402

Just send me a quick yes on one of the two and I’ll lock it in.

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

Quick heads-up from Design — I had to bump the Creative asset review we had down for 14.07.2026 at 11:00. It’s now confirmed for 14.07.2026 at 12:15 instead, same day.

This is still on Zoom, and the link is the same:
https://glowridge.zoom.us/j/8045123796

Elena and I should both be there, along with the rest of the group as needed. Ref: cal-f0a51d62.

Please just respond on the updated calendar invite when you get a sec.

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

Bit of a shuffle on the Business Systems side, sorry — the ERP rollout check-in that was set for 07.07.2026 at 14:45 has been moved to 16:15 on 07.07.2026.

One important thing: the Zoom details changed, so please use the new link below rather than the old one:
https://brooklinenexus.zoom.us/j/8823419056

I’ve kept Hugo on it as well. Meeting ID: MTG-556901.

No action needed from Finance, just wanted to make sure you had the right time and the right link before the afternoon gets away from us.

Thanks,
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
Subject: Re: Access control update - need to move it

Hi Priya,

Need to shift our Access control update call that was sitting on 06.07.2026 at 09:00. Something collided on the IT side this morning, sorry about that.

Could you let me know by reply if either of these works for you and the Security folks:
- 08.07.2026 at 09:30
- 09.07.2026 at 10:00

Jonas and Amira are still meant to join, so once you pick one I’ll lock it in for the group.

Same Zoom as before:
https://lumenpathsystems.zoom.us/j/8451102936

Meeting ID: MTG-773018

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations &lt;peopleops@marblecirrus.com&gt;
From: Nadia El-Sayed &lt;nadia.el-sayed@marblecirrus.com&gt;
Subject: Team offsite planning moved to 16:30 today

Hi People Operations team,

Just a quick note from Marketing: the Team offsite planning session that was on 14.07.2026 at 15:15 has been moved later today, now 14.07.2026 at 16:30.

Clara and Ben are still on it with me, no attendee changes. It will stay on Zoom and the link is the same:
https://zoom.us/j/8712345678

Ref: MEET-2026-1189

If you could update the calendar on your side, appreciated. Please have everyone respond on the refreshed invite rather than replying here.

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

I’ve moved our Quarterly spend review from 04.07.2026 at 13:00 to 07.07.2026 at 13:45.

We’ll still meet in person, at Main Tower, 8th Floor, Aspen Room. No other changes from the Finance side; this is just to keep the Executive Office timing workable after a knock-on conflict earlier in the week.

Meeting ID: MTG-620441

No need to reply, I just wanted to make sure the updated time was in front of you and not buried in calendar noise.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Management &lt;management@auroragrid.com&gt;
From: Thabo Dlamini &lt;thabo.dlamini@auroragrid.com&gt;
Subject: Site readiness briefing - can we rebook

Hi Management team,

The Site readiness briefing that was booked for 10.07.2026 at 08:45 needs to be pushed out. Field Operations got pulled into a site issue, so that slot is gone for us.

Can you reply with which of the below works best from the Management side? I need to keep Ethan, Lebo, and Rina aligned as well.

Options I can make:
- 16.07.2026 at 09:00
- 19.07.2026 at 08:30
- 22.07.2026 at 09:15

Still planning to hold it in person in Operations Center, Room 12.

Ref: cal-c903ad11

Sorry for the shuffling, not ideal I know.

Thanks,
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

Had to move our Client renewal prep session with you and Tessa. It was originally set for 12.07.2026 at 10:45, but the new time is 20.07.2026 at 11:00.

We’ll keep it as a Zoom meeting for Sales and Customer Success, same link below:
https://verdepulse.zoom.us/j/8021945671

Meeting ID: MTG-118560

Please just respond on the updated invite when it hits your calendar - accept/decline there is fine.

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

Quick heads-up from Analytics: the &quot;Dashboard migration review&quot; has been pushed from 05.07.2026 at 15:00 to 05.07.2026 at 16:15 instead. Felix and I will use Zoom as planned, but the link has changed, so please note the new one below.

Meeting ID: MEET-2026-2051
New Zoom link: https://zoom.us/j/9456781234

No action needed from the IT side, just wanted the timing and link corrected on your end if you track these things. Sorry for the shuffle.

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
Subject: Trial documentation review - updated time for 11/07

Hi Emily,

Need to move our trial documentation review a bit later on 11.07.2026. We had it blocked for 13:15, but the new time is 14:45 the same day.

We’ll still meet in person in Lab Building 2, Conference Room B. Nina and Arjun are still included, no other changes from the Research side, and I assume that still works for Regulatory too.

Ref: MTG-309774

Can you please respond on the updated calendar invite when you get a sec.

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

Sorry, need to reschedule the carrier contract discussion we originally had down for 03.07.2026 at 10:30. Logistics has a conflict on that slot now.

Rather than locking a new time without checking, could you reply with which of these works better for your side?
- 07.07.2026 at 11:00
- 08.07.2026 at 10:45

If either is fine, just say so in reply and I’ll send the final update. Liam and Yara are still expected to join once we settle it.

We’ll keep this one on Zoom:
https://glacierroute.zoom.us/j/8734412095

Reference: cal-48de2f91

Thanks a lot,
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
Subject: Re: Seasonal assortment review moved to 1:30 pm

Hi Jacob,

Small change on our seasonal assortment review: I’ve moved it from 16.07.2026 at 12:00 to 16.07.2026 at 13:30. Same agenda, just later in the day.

This stays virtual for both Merchandising and Planning. Zoom link is unchanged:
https://zoom.us/j/8219056734

Meeting ID: MTG-664280

Please accept or decline on the updated invite when it lands. Hopefully that works better anyway.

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
Subject: Policy exception review rescheduled to 07.07

Hi Legal,

Just updating you that the policy exception review has been moved. It was set for 06.07.2026 at 17:00, but that slot no longer works on our Compliance side.

The new time is 07.07.2026 at 10:15, in person, North Wing, Room 5A. Maya and Tom should still be there, barring anything last-minute.

Meeting ID: MEET-2026-3330

No need to reply, this is just so the Legal team has the correct timing.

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

Need to shift our Prototype feedback session that was sitting on 15.07.2026 at 14:00. Design has a conflict on my side and I also want to keep Sofia and Kenji in the loop, so can we pick one of these instead for the Engineering/Design review?

- 18.07.2026 at 14:15
- 19.07.2026 at 13:45
- 20.07.2026 at 15:00
- 21.07.2026 at 14:30

Same Zoom, no change there:
https://pixelcrafthouse.zoom.us/j/8965401123

Meeting ID: MTG-841992

Reply with which slot works best for you from the Engineering side and I’ll lock it in for the rest of the group.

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

Quick one from People Operations: the Headcount planning update with Iris has been moved from 13.07.2026, 09:45 to today at 11:00 instead.

It will still be on Zoom here:
https://harborlynx.zoom.us/j/8102234591

Ref: cal-11a7e4d9

Please just respond on the updated calendar invite when you get a sec.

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
Subject: Supplier audit debrief rescheduled

Hi Patrick,

Just moving the Supplier audit debrief from 07.07.2026 at 08:30 to 10:00 the same morning. Ana and I can still make it, but the earlier slot got messy after the QA review ran over.

We’ll keep it in person in Plant 1, Meeting Room Delta, so nothing else changes for Production apart from the start time.

Meeting ID: MTG-551887

No action needed from you, this is only so you have the right time in mind.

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
Subject: FW: Pipeline review now at 17:15 + new Zoom link

Hi Sales Operations,

Please note the Pipeline review for me, Hana, Victor and Mila has been pushed back by an hour. It was booked for 10.07.2026 at 16:15 and is now confirmed for 17:15 on the same day.

Important bit: the Zoom link changed, so please use the new one below and ignore the old invite details if those are still hanging around somewhere.
https://novafieldsolutions.zoom.us/j/8642390154

Meeting ID: MEET-2026-4177

Could you update from your side by accepting/declining on the revised calendar invite once it lands? Business Development is aligned on the new time.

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
Subject: Release readiness check - need to move

Hey Samuel,

I need to reschedule our Release readiness check that was on 04.07.2026 at 11:15. Engineering got pulled into another issue around that time, so can we shift it and find something that works for Product too?

Options I can do:
- 06.07.2026 at 11:30
- 08.07.2026 at 10:45
- 12.07.2026 at 11:15

We can use the same Zoom room:
https://wildpinesoftware.zoom.us/j/8321189076

Meeting ID: MTG-730015

Just reply with the one that works best, or if none of them do, send me another slot and I’ll try to make it work.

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

Need to shift the Control review follow-up we had down for 11.07.2026 at 12:30. Something collided on the Risk side and Grace/Jon also needed a bit more time, so I’ve moved it.

New time is 22.07.2026 at 13:00.
Location stays Tower 2, Room 19.
Ref: cal-a4b92310.

Please just respond on the updated calendar invite when it lands. Ahmed Benali, Grace and Jon are still the attendees from my side.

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
Subject: quick shift on campaign kickoff revision

Hi Henry,

Small move on the Campaign kickoff revision — the 08.07.2026 slot at 15:30 no longer works, so I pushed it later the same day.

New time: 08.07.2026 at 16:45.
We’ll keep it on Zoom for the Creative/Accounts group: https://mistvalecreative.zoom.us/j/8870012456
Meeting ID: MTG-401226

Pablo and Nora are still on it, no other changes. No action needed from Accounts, just wanted you to have the right time before calendars get weird.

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

Hi Operations,

The Route exception review that was set for 14.07.2026 at 10:15 needs to move. Marco and I can still do it this week, just not at the original time.

Could you let me know by reply which of these works for the Operations side?
- 15.07.2026 at 10:45
- 17.07.2026 at 09:30

We’d meet in person at the Dispatch Center, Bay 4 Office, same as planned.
Ref: MEET-2026-5220.

If one of those is fine, I’ll lock it in after I hear back. Sorry for the shuffle, bit of a Fleet fire drill this morning.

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

Rescheduling the Cloud cost review we had booked for 05.07.2026 at 09:30. I had a clash with another Platform Engineering item, so I moved it by a day.

New slot is 06.07.2026 at 09:45.
Zoom stays the same: https://skylattice.zoom.us/j/8015672345
Meeting ID: MTG-275441

Ivy is still included, and nothing else changes for the Infrastructure side. When the revised invite comes through, could you accept/decline there rather than reply here?

Cheers,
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
Subject: Matter budgeting review moved to 12:15

Hello Finance team,

Just flagging a same-day change from Legal Operations. The Matter budgeting review that was scheduled for 12.07.2026 at 11:00 has been pushed back slightly and will now start at 12:15 on 12.07.2026.

We’re still meeting in West Office, Room 301.
Meeting ID: cal-90ce1f24

Derek, Alma, and Rui are still expected, so the group stays the same — only the start time shifts. No need to send anything back; this is just so Finance has the correct slot before people head over.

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

Quick one — I had to push our Partner rollout sync from 06.07.2026 at 13:45 to 06.07.2026 at 15:15. This is the one for you and me from Partnerships / Operations, ref MTG-992104.

Also, the Zoom details changed, so please use the new link below rather than the old invite link:
https://moonrivermobility.zoom.us/j/8546712309

I’ve already sent an updated calendar invite. When you have a sec, please RSVP there so we know it landed correctly.

Sorry for the late shuffle.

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
Subject: Packaging change review - can Quality confirm a new slot?

Hi Quality team,

Need to move the Packaging change review we had down for 13.07.2026 at 14:45. Luca, Erin and I from Supply Chain still need the session, just not at that time.

Could someone on the Quality side reply with which of these works best?
- 17.07.2026 at 14:30
- 18.07.2026 at 15:00
- 19.07.2026 at 14:15

Once you confirm by email, I’ll lock it in and send the update around. Same Zoom for now:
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
Subject: Re: Brand refresh alignment rescheduled

Hi Brandon,

Had to bump the Brand refresh alignment session we had booked for 07.07.2026, 10:00. I’ve moved it to 09.07.2026 at 10:30 instead.

We’ll keep it in person with Client Services and the rest of the group — Zoe and Rafael included — in Studio A, Workshop Room. No other changes apart from the timing.

Reference for the booking is MTG-188402.

Please accept the updated invite when it comes through so Brand Strategy can finalize the slot on our side at RedSpruce Studio.

Sorry, a bit of calendar chaos this week.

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

Just flagging that the Liquidity planning review originally set for 15.07.2026 at 08:00 has been shifted to 09:15 the same day. Mia is aware on my end from Treasury, and I’ve adjusted my calendar already.

We’re still meeting over Zoom, same link as before:
https://pinewavefinance.zoom.us/j/8190345621

Ref: cal-6d7e8c31.

No action needed from Management, this is only so the timing is clear in case anyone checks the morning schedule. PineWave Finance

Regards,
Carlos Mendes
Treasury</pre></div>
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
Subject: Launch readiness sync rescheduled to 8 July

Hi Grace,

Sorry — I need to move our Launch readiness sync with you, me, and Priyanka. We had it in for 02.07.2026 at 16:30, but I’ve now rescheduled it to 08.07.2026 at 16:00.

Still a Zoom meeting, same details below:
https://elmbridgepharma.zoom.us/j/8421765903

This is for the Medical Affairs / Commercial follow-up, and the reference is MTG-720018.

Please respond on the updated invite when it hits your inbox so I know the new time works on your side too. ElmBridge Pharma calendars have been all over the place lately, so appreciate the flex.

Best,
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
Subject: CRM outage review - need to move from 06.07

Hi IT team,

Sorry, I need to shift the CRM outage review we had sitting for 06.07.2026 at 12:15. Ref: MEET-2026-7003.

This is the Customer Operations review with Neil, Aya, Theo and me, and I can&#39;t keep the original slot.

Could you let me know by reply which of these works better?
- 09.07.2026 at 12:30
- 10.07.2026 at 13:00

We&#39;ll keep it on Zoom, same link as before:
https://tidalroot.zoom.us/j/8756190243

Once you confirm, I&#39;ll lock it in for the group.

Thanks,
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

Quick note from Events - I&#39;ve moved our Venue staffing review from 09.07.2026 at 17:15 to 18:00 the same evening.

We&#39;ll still meet in person in Hotel East, Conference Office 2. Meeting ID: MTG-581046.

Just flagging it so Operations has the right time on hand. It&#39;s still just you and me on this one, no other changes.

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
Subject: Warehouse safety walkthrough rescheduled this morning

Hello Facilities team,

Please note the Warehouse safety walkthrough has been moved from 08.07.2026 at 09:15 to 10:15 on the same date.

Ref: cal-55aa8f10. This is the Procurement session with Dean, Salma and me, and we&#39;ll still meet in Warehouse 3, Safety Briefing Room.

Could you please update the room booking on your side? Also, when the revised invite comes through, please respond there so we know the change has landed properly.

Regards,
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

Need to move the Implementation timeline review we had booked for 05.07.2026 at 14:00. Meeting ID: MTG-339145.

I&#39;m trying to line this back up with Customer Success plus Riko and Ella, and these are the slots I can make from the Solutions Engineering side:
- 13.07.2026 at 14:15
- 16.07.2026 at 13:30
- 19.07.2026 at 15:00

Can you reply with which one works best for you? If one of them is okay for the rest of your side, that&#39;s fine too and I&#39;ll sort the invite after.

We&#39;ll keep the same Zoom room:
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

Small change here - the Launch copy review that was on 14.07.2026 at 13:30 has been moved to 15.07.2026 at 13:45.

Meeting ID: MEET-2026-8122. Owen and I are still on, and we&#39;ll keep it as a Zoom call for Editorial using the same link below:
https://emberlinepress.zoom.us/j/8312459076

Please respond on the updated invite when it hits your inbox so we can make sure the new time sticks.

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
Subject: Re: Port readiness review moved today

Hi Olivia,

Quick heads-up from Marine Operations — I had to push the Port readiness review that was sitting at 11:45 on 10.07.2026. It’s now locked in for 13:15 the same day.

We’ll still meet in person in Harbor Office, Room 7. Kian is still on it as well, so no other changes from my side.

Ref: MTG-447201.

Sorry for the shuffle, bit of a messy morning on ops. Since this is mainly for the Safety side and Marine Operations together, I’m just sending this as an update — no need to reply.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: legal@frostbridgeventures.com
From: Linh Nguyen &lt;linh.nguyen@frostbridgeventures.com&gt;
Subject: Board materials review rescheduled + new Zoom

Hi Legal team,

I’ve moved the Board materials review that was originally on 03.07.2026 at 09:00. The new time is 07.07.2026 at 09:30.

Important bit: the call link changed, so please use the updated Zoom below and not the old one:
https://frostbridgeventures.zoom.us/j/8882341056

Ava, Mason, and Hiro are still included from my side in Investor Relations. If someone on the Legal side needs to swap, that’s fine, but please respond on the updated calendar invite rather than by email so I can keep the attendee list straight. Bit easier that way.

Meeting ID: cal-1bbf45c8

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

Need to shift our ESG metrics review from 16.07.2026 at 15:45, sorry. Something else landed on top of it here in Sustainability.

Could you let me know by reply which of these works better for Operations?
- 17.07.2026 at 16:00
- 18.07.2026 at 15:15

Nothing is final yet, I’ll confirm once I hear back from you. We can keep it on Zoom, same link as before:
https://verdantaxis.zoom.us/j/8445092317

Ref: MTG-801566

If neither slot works, send me another idea and I’ll try to make it fit. Thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@granitebloom.com
From: Tomasz Nowak &lt;tomasz.nowak@granitebloom.com&gt;
Subject: Shift coverage planning moved this morning

Hi HR,

Just updating you that the Shift coverage planning meeting was moved from 11.07.2026, 08:15 to 11.07.2026, 09:45.

We’ll still use Plant Admin Block, Room 6. Eli and Marta are unchanged on the attendee side from Manufacturing.

Meeting ID: MEET-2026-9008

No action needed from Human Resources, I only wanted the timing clear in case anyone was tracking room use or the morning schedule. Sorry for the last-minute bump, the floor situation started earlier than expected.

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
Subject: Re: Integration milestone check rescheduled

Hi Connor,

Small change on the Integration milestone check: the session that was on 12.07.2026 at 10:30 has been pushed to 12.07.2026 at 12:00 instead.

We’ll keep it as a Zoom meeting, same link below:
https://opalridgesystems.zoom.us/j/8221456790

Lara and Jun are still included. From the Program Management side I’ve already sent the updated invite, so when you get a sec please accept/decline there for Engineering rather than replying here.

Ref: MTG-670412

Thanks, and sorry for the midday nudge — calendar got a bit ugly.

Best,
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
Subject: Re: Commission structure review - need to move

Hi Finance team,

Need to shift the Commission structure review we had sitting on 08.07.2026 at 14:15. Noel is still in on it from my side in Partnerships, but that slot won’t work anymore.

Could you reply and tell me which of these is best for Finance?
- 10.07.2026 at 14:30
- 11.07.2026 at 15:00
- 12.07.2026 at 13:45

We’ll keep it on Zoom, same link as before:
https://silveroaktravel.zoom.us/j/8551204398

Ref: cal-77f0ad91

Once you pick one, I’ll lock it in. Thanks.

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

Quick heads-up: I’m cancelling the Month-end close sync that was booked for 07.07.2026 at 16:45. Please treat that session as cancelled for Accounting; Paul was also on the invite, so I’ll make sure he sees it too.

Nothing to reschedule yet - we’ll regroup once the Finance side has the numbers in a cleaner place, bc right now it’s messy.

Meeting ID: MTG-234118
Zoom link that was on the invite, for reference only: https://horizonmint.zoom.us/j/8234501765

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

Hello Management team,

Just moving the Reporting priorities check-in from 13.07.2026 at 11:15 to 13.07.2026 at 12:45 instead. Reed, Sana, and Mateo are still included, and nothing else changes from the Business Intelligence side.

It will stay on Zoom:
https://blueravendata.zoom.us/j/8462190357

Meeting ID: MEET-2026-9541

Please respond on the updated calendar invite when it hits your inbox.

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
Subject: Office move coordination rescheduled

Hi Sophie,

The Office move coordination meeting we had for 09.07.2026 at 10:00 has been moved out. New slot is 23.07.2026 at 09:30.

Still in person, not changing the setup there - we’ll meet in the Head Office, Ground Floor Briefing Room. I pushed it because a couple of Facilities items slipped and I’d rather talk once they’re actually ready than do a half-baked update for Operations.

Meeting ID: MTG-501993

No action needed from you, just using this note so you have the right time in front of you.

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

Hi People Operations,

Sorry, need to bump the Interview panel alignment we had on 10.07.2026 at 15:00. Ruth and Ben are still the same attendees from my Talent Acquisition side, but that original time is now clashing with another interview block.

Could you reply with which of these works better?
- 14.07.2026 at 15:15
- 16.07.2026 at 14:30

If one of those is okay for People Operations, I’ll send the updated hold right after.

Zoom link stays the same:
https://thundermeadow.zoom.us/j/8843201567

Meeting ID: cal-02deaf77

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
