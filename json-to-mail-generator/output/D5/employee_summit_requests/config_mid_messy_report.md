# Dataset Report

- Cases: **77**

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
| `bool_distribution_virtual_attendance` | `0.5` |
| `bool_distribution_needs_travel` | `0.5` |
| `max_summits_per_employee` | `3` |
| `multi_summits_frequency` | `0.5` |
| `max_attendees` | `3` |
| `multi_attendees_frequency` | `0.5` |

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
| `e_department_placement` | `2` |
| `p_attendance_reasoning` | `0.5` |
| `e_reasoning_depth` | `2` |
| `p_participant_name_mention` | `0.5` |

## Cases
<details open>
<summary><strong>Example Case 1</strong></summary>

<div style="display:flex; gap:32px; align-items:flex-start; flex-wrap:wrap;">
<div style="flex:1 1 480px; min-width:320px;">
<h4>Email message</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@quantumbloom.io
From: amina.okafor@quantumbloom.io
Subject: Need approval for a couple summit bookings

Hi,

Putting this in before I forget. I’d like approval to attend AI Systems &amp; Robotics Congress in Berlin, 14.10.2026 to 16.10.2026, on-site. It would be me and Chinedu Eze from Engineering, so I’ll need travel arranged for two people.

Also asking for access to Cloud Infrastructure Strategy Forum in Singapore, 08.01.2027 to 10.01.2027. That one is online, just me, so no travel needed there.

Both are useful for roadmap planning and keeping up with vendor direction, though the second one is more lightweight. Please let me know if this needs separate approvals or whatever.

Thanks,
Amina Okafor
Engineering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amina Okafor&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.okafor@quantumbloom.io&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;AI Systems &amp; Robotics Congress&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Berlin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Cloud Infrastructure Strategy Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Singapore&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travel-approvals@cedarcrestcapital.com
From: hiro.tanaka@cedarcrestcapital.com
Subject: re: Zurich summit attendance request

Hello,

I want to get approval for the Global Financial Leadership Summit in Zurich from 21.11.2026 through 24.11.2026. This would be in-person, and I’ll need travel since it isn’t remote. It’s just me attending.

I’m in the Finance Department and I think the sessions on capital planning and leadership trends would be worth it, even if some of these events can be a bit buzzword-heavy tbh. If approved, I can keep costs sensible and share notes back after.

Regards,
Hiro Tanaka
Finance Department</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@cedarcrestcapital.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Financial Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Zurich&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@northharbormedia.co
From: sofia.petrov@northharbormedia.co
Subject: Summit requests - Barcelona + Toronto

Hi team,

Can you put through two attendance requests for me.

First one is Digital Brand Innovation Summit in Barcelona, 03.12.2026 to 05.12.2026. That one is online, no travel needed, and the group would be me, Elena Markova, and Daniel Reed. We figured it makes sense for the broader campaign planning work instead of only one person joining and relaying half of it later.

Second is Global Content Strategy Forum in Toronto, from 17.02.2027 to 19.02.2027. That would be on-site and just me attending, so I’d need travel for that one.

I’m with Marketing, in case this has to be coded somewhere differently. Sorry if this is a bit scrappy, sending between meetings.

Best,
Sofia Petrov
Marketing</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Petrov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.petrov@northharbormedia.co&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Digital Brand Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Barcelona&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Content Strategy Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Toronto&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@silverpineworks.com
From: mateo.alvarez@silverpineworks.com
Subject: quick approval ask for culture/talent summit

Hey,

Requesting approval for the Workforce Culture &amp; Talent Summit in Amsterdam, running 28.09.2026 to 30.09.2026. We’d attend online, no travel needed, and it would be two of us from Human Resources.

Main reason is the agenda lines up pretty closely with retention and manager capability stuff we’re already working on. If there’s budget signoff needed first, point me to whoever owns it because I never remember the order of these things.

Thanks,
Mateo Alvarez
Human Resources</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@silverpineworks.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Workforce Culture &amp; Talent Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Amsterdam&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@lumenforge.tech
From: priya.nair@lumenforge.tech
Subject: FW: attendance approval needed for upcoming product events

Hi,

Sending this a bit late, sorry. I’m requesting approval for Global Product Leadership Summit in London, 12.11.2026 to 14.11.2026. That one is in-person, just me attending, and I’ll need travel booked.

I also want to join Customer Experience Design Forum in Melbourne from 09.03.2027 to 11.03.2027. That session is online, so no travel needed, and it would be me plus Arjun Menon from Product Management.

The London event is the more strategic one for leadership and prioritization themes; the Melbourne one is useful for design handoff and customer journey work. If these should be split into separate requests, I can resend, not ideal but fine.

Best,
Priya Nair
Product Management</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@lumenforge.tech&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Product Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;London&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Customer Experience Design Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Melbourne&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: ahmed.benali@regalpathconsulting.com
Subject: quick approval for International Contract Management Forum

Hi,

Can you put me down for the International Contract Management Forum in Casablanca, 30.09.2026 to 02.10.2026. I’d be joining online, so no travel needed, just me attending.

It lines up pretty well with some current Legal work on contract review practices, so it would be useful to sit in on it. If there’s an approval form I forgot, send it over and I’ll sort it.

Thanks,
Ahmed Benali
Legal</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ahmed Benali&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ahmed.benali@regalpathconsulting.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;International Contract Management Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Casablanca&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Travel &amp; Approvals
From: katarzyna.zielinska@opalstreaminsights.com
Subject: Re: summit attendance request

Hello,

Need this approved when you can.

I’m asking to attend the Predictive Analytics Leadership Summit in Dublin from 01.12.2026 to 03.12.2026, on-site. That one would be for me and Marek Nowak, so we’ll need travel arranged.

Also, I’d like to join the Data Intelligence Strategy Summit in Montreal from 03.03.2027 to 05.03.2027 online. For that one it’s just me, no travel.

Both are relevant to ongoing work in Data Science, especially the planning side and model governance bits. Sorry this is a bit blunt, sending between meetings.

Best,
Katarzyna Zielinska
Data Science</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Katarzyna Zielinska&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Science&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;katarzyna.zielinska@opalstreaminsights.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Predictive Analytics Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Dublin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Data Intelligence Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Montreal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals
From: tomas.rojas@ridgepointretail.com
Subject: attendance ask - Retail Sourcing and Vendor Summit

Hi team,

Please approve attendance for the Retail Sourcing and Vendor Summit in Santiago, 12.01.2027 through 14.01.2027. This would be in-person, and I’ll need travel. Two of us from Procurement are planning to go, me and Camila Sepúlveda.

Feels worth it because supplier terms and vendor mix are moving around again, and this one looks practical rather than fluffy, honestly. If there are budget caps for airfare/hotel let me know before booking so we dont have to redo it later.

Gracias,
Tomás Rojas
Procurement</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tomás Rojas&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomas.rojas@ridgepointretail.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Retail Sourcing and Vendor Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Santiago&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Admin / approvals
From: aiko.yamamoto@lakesidebio.com
Subject: FW: conference approval thing

Hello,

I need approval for two events.

First is the Biotech Innovation Research Summit in Boston, running 21.10.2026 to 23.10.2026. I would attend virtually, no travel needed, just me.

Second is the Emerging Technology Research Summit in Vienna, 25.02.2027 to 27.02.2027. That one is on-site and would need travel. Attendees would be Aiko Yamamoto and Kenji Sato.

I think both are useful for current program direction in Research and Development, especially the second one since it crosses into methods we’ve been discussing internally. Not writing a whole essay here, but yes, there is a solid work reason behind it. Please route wherever this is supposed to go because I can never remember if it starts with ops or finance.

Regards,
Aiko Yamamoto
Research and Development</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aiko Yamamoto&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research and Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aiko.yamamoto@lakesidebio.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Biotech Innovation Research Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Boston&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Emerging Technology Research Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Vienna&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Services
From: petar.dimitrov@graniteecho.com
Subject: Media Relations Leadership Summit

Hey,

Can someone approve my attendance for the Media Relations Leadership Summit in Athens, 13.11.2026 to 15.11.2026? I’ll be joining online, so no travel needed, just me.

It should be useful for Communications planning around external messaging and media handling. Keeping this short because I’m chasing two other deadlines and one of them is already shouting at me lol.

Thanks,
Petar Dimitrov
Communications</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Petar Dimitrov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Communications&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;petar.dimitrov@graniteecho.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Media Relations Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Athens&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@silverorbitapps.com
From: valentina.rossi@silverorbitapps.com
Subject: need sign-off for Platform Product Strategy Summit in Rome

Hi,

I want to get approval for the Platform Product Strategy Summit in Rome, running 07.01.2027 to 09.01.2027. This one is on-site, so I’ll need travel arranged.

From Product Management, the plan is for me, Luca Bianchi, and Giulia Conti to attend. It lines up pretty closely with our planning work for next year and, honestly, it would be useful to get the team in the room instead of just reading recap decks after.

Please let me know what you need from my side to move it forward.

Thanks,
Valentina Rossi
Product Management</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Rossi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.rossi@silverorbitapps.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Platform Product Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Rome&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@byteharvest.io
From: rohan.kapoor@byteharvest.io
Subject: Re: forum + summit attendance request

Hey,

Putting in a request for two events.

First is the Software Architecture Leadership Forum in Austin, 28.10.2026 to 30.10.2026. I’d join online, just me, so no travel needed there.

Second is the Platform Engineering World Summit in Zurich, 01.03.2027 through 03.03.2027. That one is in-person and I’d need travel. For Zurich it would be me and Anika Meier from Engineering.

The Austin event is more for keeping current, the Zurich one is probably the bigger priority because of the platform scaling topics. Sorry this is a bit blunt, sending fast before I forget.

Thanks,
Rohan Kapoor
Engineering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rohan Kapoor&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rohan.kapoor@byteharvest.io&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Software Architecture Leadership Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Austin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Platform Engineering World Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Zurich&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@frostlineventures.com
From: helena.svensson@frostlineventures.com
Subject: requesting approval - Investor Relations and Finance Summit

Hello,

Please approve attendance for the Investor Relations and Finance Summit in Stockholm, 15.10.2026 to 17.10.2026. This is an in-person event, and travel will be needed.

From the Finance Department, two of us would attend: myself and Erik Lund. A lot of the agenda looks directly relevant to reporting expectations and investor comms, so it seems worth it, even if the timing is a little tight on our side.

If budget needs checking first, that’s fine, just point me to the right person.

Best,
Helena Svensson
Finance Department</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Helena Svensson&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.svensson@frostlineventures.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Investor Relations and Finance Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Stockholm&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@terranovaagritech.com
From: samir.gupta@terranovaagritech.com
Subject: quick approval ask for Agritech Partnerships Summit

Hi team,

Can you approve my attendance for the Agritech Partnerships Summit in Nairobi from 17.11.2026 to 19.11.2026? I’d be attending virtually, so no travel needed, just me.

I’m in Business Development and this one looks useful for partnership conversations in East Africa. Not saying it’ll magically fix pipeline stuff, but it should help open a few doors at least.

Thanks,
Samir Gupta
Business Development</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Samir Gupta&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;samir.gupta@terranovaagritech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Agritech Partnerships Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Nairobi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@bluehearthospitality.com
From: natalia.garcia@bluehearthospitality.com
Subject: HR summit approvals needed - Miami and Dublin

Hi,

Sending over two attendance requests.

For the Hospitality Talent Strategy Forum in Miami, 08.12.2026 to 10.12.2026, we’d like to attend in person and would need travel booked. The group would be me, Sofia Morales, and Daniel Reed. Since we’re in Human Resources, the sessions around hiring and retention are probably the main draw.

Then for the People Operations Leadership Summit in Dublin, 18.03.2027 to 20.03.2027, I’d join virtually, just me, so no travel needed there.

If these need separate approvals, that’s okay, I can resend split out. Just trying to keep this in one note before it gets buried in my inbox lol.

Thanks,
Natalia Garcia
Human Resources</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Natalia Garcia&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;natalia.garcia@bluehearthospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Hospitality Talent Strategy Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Miami&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;People Operations Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Dublin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@silentgrovesystems.com
From: chen.wei@silentgrovesystems.com
Subject: need signoff for Network Security Operations Summit

Hi,

Can you put through approval for the Network Security Operations Summit in Taipei, 22.10.2026 to 24.10.2026? This one is online, so no travel needed.

From Cybersecurity, it would be Chen Wei and Lin Yu joining. The agenda looks pretty close to what we&#39;re handling lately on monitoring/response, so it would be useful, not just random conference stuff.

If there&#39;s a form I forgot, send it over and I&#39;ll fix it.

Chen Wei</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Chen Wei&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cybersecurity&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;chen.wei@silentgrovesystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Network Security Operations Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Taipei&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travel-approvals@sunspangoods.com
From: amara.ncube@sunspangoods.com
Subject: Lagos summit approval request

Hello,

I&#39;d like approval to attend the Consumer Brand Growth Summit in Lagos from 26.11.2026 through 28.11.2026. This will be in-person, and I&#39;ll need travel arrangements since it&#39;s not a remote event.

I&#39;m in Marketing and it would be just me attending. I think it could help with a few campaign planning gaps we keep circling around, especially on brand expansion work for next year.

Please let me know what else you need from my side.

Thanks,
Amara Ncube</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amara Ncube&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amara.ncube@sunspangoods.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Consumer Brand Growth Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Lagos&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@stonebranchmanufacturing.com
From: marek.kowalski@stonebranchmanufacturing.com
Subject: two summit requests, sorry to bundle them

Hi,

I need approval for two different events.

First is the Manufacturing Operations Excellence Summit in Katowice, 05.11.2026 to 07.11.2026. That one is online, no travel needed. For Operations, it would be Marek Kowalski and Piotr Nowak attending.

Second is the Operational Excellence World Summit in Houston, from 10.02.2027 until 12.02.2027. That one is in-person and I&#39;d need travel for it. Just me for the Houston event.

Bundling both in one mail because I will forget later if I don&#39;t. The topics are relevant enough to current plant workflow reviews and broader process improvement work.

Can you confirm what can be approved now vs later, thanks.

Regards,
Marek Kowalski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Marek Kowalski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;marek.kowalski@stonebranchmanufacturing.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Manufacturing Operations Excellence Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Katowice&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Operational Excellence World Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Houston&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@emberleafinteriors.com
From: ines.ferreira@emberleafinteriors.com
Subject: re: approval for January design summit

Hi team,

Requesting approval for me to attend the Interior Design Innovation Summit in Barcelona, 19.01.2027 to 21.01.2027. It&#39;s a virtual event, so no travel needed.

From Design, it would only be me. Feels worth doing since a lot of the sessions seem aligned with materials, concept development, and where clients are pushing us lately. Not writing a huge essay about it, but yes, it seems useful :)

Please mark it approved if okay.

Best,
Ines Ferreira</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Ferreira&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.ferreira@emberleafinteriors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Interior Design Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Barcelona&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@northcovehealth.com
From: yara.khoury@northcovehealth.com
Subject: summit attendance approvals needed

Hello,

Sending this a bit early so it doesn&#39;t get lost.

I need approval for the Patient Experience Leadership Summit in Dubai, 06.10.2026 to 08.10.2026. That one is in-person and I&#39;ll need travel. From Customer Success, the attendees would be Yara Khoury and Leila Haddad.

Also requesting approval for the Customer Retention Leadership Summit in Manchester, 09.03.2027 to 11.03.2027. That one is online, so no travel needed, and it would be just me attending.

Both are pretty relevant to the service side of what we&#39;re trying to improve across patient communication and long-term engagement, though I know that&#39;s the sort of thing everyone says in these requests. Still true, annoyingly.

Let me know if you want this split into separate requests.

Thanks,
Yara Khoury</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Khoury&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.khoury@northcovehealth.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Patient Experience Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Dubai&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Customer Retention Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Manchester&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@clearwatertelecom.com
From: bongani.ndlovu@clearwatertelecom.com
Subject: Need signoff for Telecom Revenue Acceleration Summit

Hi,

Can you approve attendance for the Telecom Revenue Acceleration Summit in Johannesburg, 11.11.2026 to 13.11.2026.
This is for Sales, and the group would be me, Lerato Maseko and Sipho Khumalo. It&#39;s on-site, so yes, we&#39;ll need travel arranged.

I know this is a bit early maybe, but it would help to lock things in before prices jump. The event looks pretty relevant for pipeline and partner conversations next year.

Please let me know what else you need.

Thanks,
Bongani Ndlovu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Bongani Ndlovu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;bongani.ndlovu@clearwatertelecom.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Telecom Revenue Acceleration Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Johannesburg&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@orbitbridgeit.com
From: elif.aydin@orbitbridgeit.com
Subject: Re: Cloud Support and Reliability Forum attendance

Hello,

I&#39;d like approval to attend the Cloud Support and Reliability Forum taking place online from 23/09/2026 to 25/09/2026. Just me for this one, no travel needed.

Since I&#39;m in IT Support, a few of the sessions around service stability and incident handling look directly useful for our team, so I think it makes sense to join if budget is okay.

Please confirm when you can.

Best,
Elif Aydin</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elif Aydin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elif.aydin@orbitbridgeit.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Cloud Support and Reliability Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Istanbul&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@brightreefmobility.com
From: javier.ortega@brightreefmobility.com
Subject: 2 summit requests - pls process

Hi team,

Putting in one request for two events.

First: Autonomous Mobility Engineering Summit, Stuttgart, 02.12.2026 to 04.12.2026. This one is in-person and will need travel. Attendees would be me and Marta Klein.

Second: Embedded Systems Engineering Summit, Taipei, 11.03.2027 through 13.03.2027. That one is online only, so no travel, just me attending.

I&#39;m with Engineering and both are pretty on-point for current platform work, esp. the reliability and controls side. Sorry, bit blunt here, just trying to get this submitted before I forget again.

Can you approve both under the training/events budget?

Thanks,
Javier Ortega</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Javier Ortega&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;javier.ortega@brightreefmobility.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Autonomous Mobility Engineering Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Stuttgart&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Embedded Systems Engineering Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Taipei&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@truepointadvisory.com
From: soraya.haddad@truepointadvisory.com
Subject: Paris summit approval request

Hi,

Requesting approval for the International Arbitration and Compliance Summit in Paris, from 14 January 2027 to 16 January 2027. It is an on-site event, so I’ll need travel, and there would be 2 attendees from Legal.

This one should be useful given the cross-border matters we’ve been seeing lately, especially on the compliance side. Not writing a whole essay on it, but yes, it does line up with active work.

If approved, I can sort the rest quickly.

Regards,
Soraya Haddad</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Soraya Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;soraya.haddad@truepointadvisory.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;International Arbitration and Compliance Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Paris&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@evergridanalytics.com
From: takeshi.ito@evergridanalytics.com
Subject: FW: summit attendance request

Hello,

I need approval for two upcoming events.

1) Machine Learning Infrastructure Summit, Tokyo, 20.10.2026-22.10.2026. This one is online, so no travel needed, just me attending.

2) Predictive Analytics Leadership Summit, London, 22.03.2027 to 24.03.2027. This is in-person and travel will be needed. The attendees would be me, Yuki Sato, and Daniel Brooks.

From the Data Science side, both are relevant enough; one is more technical infrastructure, the London one is more strategy/leadership, which honestly we also need. Apologies for the rough format, sending this quickly between meetings.

Please approve when possible. どうぞよろしくお願いします

Thanks,
Takeshi Ito</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Takeshi Ito&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Science&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;takeshi.ito@evergridanalytics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Machine Learning Infrastructure Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Tokyo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Predictive Analytics Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;London&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@harborpeakretail.com
From: larissa.becker@harborpeakretail.com
Subject: quick approval for Global Procurement Transformation Summit

Hi,

Can you please put me down for the Global Procurement Transformation Summit in Hamburg, running 27.11.2026 to 29.11.2026. I’d be joining online, so no travel needed and it’s just me.

I’m in Procurement and this one is pretty relevant to the supplier/process work we’ve been untangling lately, so I’d like approval if possible. Sorry, short note, trying to send this before another call starts.

Thanks,
Larissa Becker</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Larissa Becker&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;larissa.becker@harborpeakretail.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Procurement Transformation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Hamburg&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr-approvals@moonfieldmaterials.com
From: nicolas.dupont@moonfieldmaterials.com
Subject: Re: summit attendance request

Hello,

Sending this a bit rough but hopefully clear enough. I’d like approval for two upcoming events tied to current work in Research and Development.

First is the Advanced Materials Innovation Summit in Lyon, 18.11.2026–20.11.2026. This would be on-site and I’ll need travel. The plan is for me and Camille Bernard to attend.

Second is the Innovation Pipeline Management Summit in Vancouver, 17.02.2027 to 19.02.2027. For that one I would join virtually, no travel involved, just me.

The Lyon event makes sense because we’re already evaluating new composites and need more direct industry input; the Vancouver one is more about how teams manage handoff from concept to validated pipeline, which has been a pain point here honestly.

If there’s a preferred form for the Lyon travel piece, send it over and I’ll sort it.

Thanks,
Nicolas Dupont
Research and Development</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nicolas Dupont&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research and Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nicolas.dupont@moonfieldmaterials.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Advanced Materials Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Lyon&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Innovation Pipeline Management Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Vancouver&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internalrequests@wildfernmedia.com
From: alina.stoica@wildfernmedia.com
Subject: Bucharest summit attendance

Hi team,

I need approval for the Strategic Media Communications Summit in Bucharest, 07.10.2026 - 09.10.2026. This would be in-person, and I’ll need travel booked. Two of us from Communications are planning to go: me and Andreea Marin.

Not writing a whole essay here, but it lines up well with campaign planning and media-response work we’ve been handling, especially with the more cross-market stuff. If approved soon, that would help because prices usually jump if we leave it too long.

Best,
Alina Stoica
Communications</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Alina Stoica&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Communications&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;alina.stoica@wildfernmedia.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Strategic Media Communications Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Bucharest&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@coppertrailsoftware.com
From: rahul.iyer@coppertrailsoftware.com
Subject: need sign-off for two product summits

Hey,

Dropping this quickly before I forget again.

I’m requesting attendance approval for two events for Product Management. One is the Enterprise Product Leadership Forum in Bengaluru, 30.11.2026 to 02.12.2026. I’d attend online, no travel needed, just me.

The other is the Platform Product Strategy Summit in Berlin, 04.03.2027–06.03.2027. That one is on-site and I’ll need travel. We want to send two people: me and Neha Kapoor.

The Bengaluru session is useful for roadmap/leadership topics, and the Berlin one looks more directly tied to platform decisions we’re making next year, so I’d prefer not to miss it. If there’s budget timing I should keep in mind, let me know.

Thanks,
Rahul Iyer
Product Management</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rahul Iyer&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rahul.iyer@coppertrailsoftware.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Enterprise Product Leadership Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Bengaluru&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Platform Product Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Berlin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@olivebranchenergy.com
From: sara.alami@olivebranchenergy.com
Subject: FW: attendance request - Energy Finance Leadership Summit

Hello,

Please approve our participation in the Energy Finance Leadership Summit in Abu Dhabi, from 21.01.2027 until 23.01.2027. We would attend virtually, so no travel needed.

From the Finance Department side, the attendees would be me, Omar Haddad, and Lina Benyoussef. I know this is a bit early maybe, but the agenda appears closely connected to funding structures and planning assumptions we’ll be dealing with next cycle, so it would be useful to have the group in the sessions together rather than splitting notes after.

If anything else is needed from me for registration, send it over. Thanks.

Regards,
Sara Alami
Finance Department</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Alami&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.alami@olivebranchenergy.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Energy Finance Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Abu Dhabi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@starhollowventures.com
From: mateusz.wisniewski@starhollowventures.com
Subject: Warsaw summit request

Hi,

I want approval to attend the Venture Growth and Partnerships Summit in Warsaw, 15.10.2026 to 17.10.2026. This would be on-site, not online, and I’ll need travel booked since it’s not a remote setup. It’s just me going from Business Development.

Think it could be useful for partner pipeline convos and some investor-side networking, assuming budget is okay. Please let me know what else you need from me.

Thanks,
Mateusz Wisniewski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Wisniewski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateusz.wisniewski@starhollowventures.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Venture Growth and Partnerships Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Warsaw&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@riverskyeducation.com
From: ji.eun.kim@riverskyeducation.com
Subject: Re: summit attendance plans

Hello,

Putting in one request that covers two events.

First, for the Education Workforce Leadership Summit in Seoul, running 09.11.2026 to 11.11.2026, we’d like to join online only, no travel needed. The attendees would be me and Min-seo Park. We’re in Human Resources and it lines up pretty well with workforce planning work already in progress.

Second, I’d also like approval for the Leadership Development &amp; Talent Summit in Auckland from 11.02.2027 to 13.02.2027. That one is in-person, and I would need travel arrangements for myself.

Sorry this is in one note not two, just trying to keep it simple.

Best,
Ji-eun Kim</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ji-eun Kim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ji.eun.kim@riverskyeducation.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Education Workforce Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Seoul&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Leadership Development &amp; Talent Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Auckland&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandapprovals@blueorbittravel.com
From: daniela.paredes@blueorbittravel.com
Subject: need sign-off for Lima event

Hi team,

Can you approve attendance for the Travel Brand Innovation Summit in Lima, 03.12.2026 through 05.12.2026? This one is in-person, so yes, travel would be needed. From Marketing, Daniela Paredes and Valeria Soto would attend.

Main reason is it looks relevant for brand partnerships and campaign ideas for next season, though I know budgets are getting tight a bit. If approved, we can sort flights/hotel right after.

Gracias,
Daniela</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Daniela Paredes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniela.paredes@blueorbittravel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Travel Brand Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Lima&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@graniteveilsecurity.com
From: khalid.mansour@graniteveilsecurity.com
Subject: FYI / approval needed for two security summits

Hello,

I’m sending this a bit early because there are two separate events I want to lock in.

For the Security Operations Center Summit in Riyadh, 28.09.2026 to 30.09.2026, I plan to attend online. No travel needed for that one, just me from Cybersecurity.

Then later, I’d like approval for the Global Cyber Resilience Summit in Amsterdam, 02.03.2027 through 04.03.2027. That event is on-site, and travel would be needed. The planned attendees are me and Omar Al-Harthi.

The first one is practical for current SOC workflows; the Amsterdam one seems broader and more strategic. If there’s a preferred budget code or form I forgot, send it over and I’ll fix it.

Regards,
Khalid Mansour</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Khalid Mansour&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cybersecurity&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;khalid.mansour@graniteveilsecurity.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Security Operations Center Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Riyadh&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Cyber Resilience Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Amsterdam&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@pinecrestpharma.com
From: milena.vukovic@pinecrestpharma.com
Subject: Basel summit ok?

Hi,

Requesting approval to attend the Pharmaceutical Operations Excellence Summit in Basel from 12.11.2026 to 14.11.2026. It’s an in-person event, so I’ll need travel, and it would be just me attending from Operations.

I know this is a little ahead of time, but the sessions look close to a few process issues we’ve been trying to clean up internally, so it seems worth asking now rather than late. If approved, I can work around production timing and keep disruption low.

Thanks,
Milena Vukovic</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Milena Vukovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;milena.vukovic@pinecrestpharma.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Pharmaceutical Operations Excellence Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Basel&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Ops
From: Hassan Jalloh &lt;hassan.jalloh@verdantroutecargo.com&gt;
Subject: can we get signed up for Freight Sales Strategy Summit

Hi,

Need approval to register for the Freight Sales Strategy Summit in Nairobi, 13.01.2027 to 15.01.2027. This one is online/virtual, so no travel needed.

There would be 2 of us attending from Sales. I want to join because the sessions look pretty close to what we&#39;re trying to fix on pipeline conversion this quarter, and it should be useful if a second person can compare notes after.

Can you ok it and let me know the next step? thanks.

Hassan Jalloh
Sales</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hassan Jalloh&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hassan.jalloh@verdantroutecargo.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Freight Sales Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Nairobi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Admin / approvals
From: Olga Markova &lt;olga.markova@lumenframecreative.com&gt;
Subject: FW: summit plans - need approval pls

Hello,

I need approval for two summit attendances next cycle.

First is the Visual Identity Leadership Summit, Prague, 21.10.2026–23.10.2026. That one is in-person/on-site and I’ll need travel. Attendees would be me, Petra Nováková, and Lenka Svobodová.

Second is Design Systems Innovation Summit in San Francisco, 24.03.2027 to 26.03.2027. For that one it&#39;s virtual/online, just me, so no travel needed.

I&#39;m in Design and both are pretty relevant, although in slightly different ways — the Prague one is more brand leadership side, the March one is more systems/process and easier to join remotely anyway. Sorry this is all in one note, trying to send it before I forget.

Please confirm if this can be approved, or if you need budget codes first.

Regards,
Olga Markova
Design</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Olga Markova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;olga.markova@lumenframecreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Visual Identity Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Prague&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Design Systems Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;San Francisco&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@brightatlaspartners.com
From: luca.moretti@brightatlaspartners.com
Subject: Need sign-off for Dubai summit trip

Hi,

Can you approve attendance for the International Revenue Growth Summit in Dubai, 19.10.2026 to 21.10.2026. This one is on-site, not online, so I’ll need travel arranged.

It would be Luca Moretti, Sofia Conti, and Marco Bellini going from Sales. We think it’s a good fit ahead of Q4 pipeline work and partner meetings there, even if the timing is a bit tight.

Please let me know what you need from me to move it forward.

Thanks,
Luca Moretti
Sales</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Luca Moretti&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.moretti@brightatlaspartners.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;International Revenue Growth Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Dubai&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: eventrequests@oakriverlogistics.com
From: yuki.sato@oakriverlogistics.com
Subject: RE: summit attendance request

Hello,

I need approval for two upcoming events.

First is the Operational Excellence World Summit in Tokyo, running 07.12.2026 to 09.12.2026. I would join online only, so no travel needed, just me.

Second is the Supply Chain Resilience Forum in Chicago on 25.01.2027 through 27.01.2027. That one is in-person and I’ll need travel support. The attendees would be Yuki Sato and Daichi Tanaka.

Both are relevant to Operations planning for next year, esp. the Chicago sessions on continuity and supplier risk. Sorry this is in one note, trying to get it submitted before I forget.

Best,
Yuki Sato
Operations</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Sato&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.sato@oakriverlogistics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Operational Excellence World Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Tokyo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Supply Chain Resilience Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Chicago&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internal.approvals@verdantpeakgroup.com
From: nandi.dlamini@verdantpeakgroup.com
Subject: Brussels compliance summit

Hi team,

Requesting approval for me to attend the Corporate Governance &amp; Compliance Summit in Brussels from 15.09.2026 to 17.09.2026. I’d be attending virtually, so no travel needed.

From the Legal side, the agenda looks useful for upcoming governance reviews and cross-border compliance updates. If there’s a form I missed, pls send it over and I’ll fix that.

Regards,
Nandi Dlamini
Legal</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nandi Dlamini&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nandi.dlamini@verdantpeakgroup.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Governance &amp; Compliance Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Brussels&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@skyfoundrysolutions.com
From: camila.rocha@skyfoundrysolutions.com
Subject: quick request - summit attendance

Hey,

Can we get approval for two events I’m trying to line up?

1) Customer Retention Leadership Summit, Lisbon, 04.11.2026 to 06.11.2026. This one is in-person, so travel would be needed. It would be Camila Rocha and Beatriz Lima attending.

2) Service Experience Innovation Forum in Mexico City, 22.02.2027 to 24.02.2027. I’d join that one online, just me, no travel.

Both connect pretty directly to Customer Success work we’re doing around renewals and service design. I know this is a bit early for the Feb forum, but I’d rather get it in now than chase it later :)

Thanks,
Camila
Customer Success</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Rocha&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.rocha@skyfoundrysolutions.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Customer Retention Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Lisbon&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Service Experience Innovation Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Mexico City&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@auroragrid.ai
From: jakub.novak@auroragrid.ai
Subject: Seoul ML summit approval?

Hi,

Putting in a request for the Advanced Analytics &amp; Machine Learning Summit in Seoul, 11.01.2027 to 14.01.2027. This is on-site, so yes, I’ll need travel.

The planned group is Jakub Novak, Petra Svobodova, and Minjun Lee. For Data Science, the summit looks strong on applied ML sessions, and honestly a couple of the workshop tracks line up well with what we’ve been testing internally lately.

If budget is the issue, we can maybe keep it lean on flights/hotel, but I’d still like to get the attendance approved first.

Thanks,
Jakub Novak
Data Science</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Jakub Novak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Science&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;jakub.novak@auroragrid.ai&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Advanced Analytics &amp; Machine Learning Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Seoul&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@ironwillprocurement.com
From: leila.haddad@ironwillprocurement.com
Subject: quick ask - Strategic Sourcing Leadership Forum

Hi,

Can you put me down for the Strategic Sourcing Leadership Forum in Copenhagen, 06.10.2026 to 08.10.2026. I’d be joining online, so no travel needed and it’s just me.

I’m in Procurement and this one looks pretty relevant to current supplier planning work, so I’d like approval to attend if budget/training slots are still open. If there’s a form i forgot, send it over.

Thanks,
Leila Haddad</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@ironwillprocurement.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Strategic Sourcing Leadership Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Copenhagen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: training-requests@bluequarrysystems.com
From: arjun.mehta@bluequarrysystems.com
Subject: Re: summit approvals needed

Hello,

Need sign-off for two upcoming events.

First is the Cyber Defense &amp; Risk Summit in San Francisco, running 18.11.2026 through 20.11.2026. This would be on-site, and I’ll need travel. Attending would be Arjun Mehta and Priya Nair from the team.

Second is the Secure Cloud Architecture Forum in Dublin, 16.03.2027 to 18.03.2027. That one is online only for me, so no travel on that one.

I’m with Cybersecurity, and both are pretty aligned with work we already have underway around risk review and cloud controls, so I’d rather get these booked early before pricing jumps. messy note maybe, sorry.

Thanks,
Arjun Mehta
Cybersecurity</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Mehta&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cybersecurity&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;arjun.mehta@bluequarrysystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Cyber Defense &amp; Risk Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;San Francisco&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Secure Cloud Architecture Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Dublin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning@novasproutlabs.com
From: elena.ionescu@novasproutlabs.com
Subject: request for Emerging Technology Research Summit attendance

Hi team,

I want to request approval for the Emerging Technology Research Summit in Stockholm, from 27.10.2026 to 29.10.2026. We would attend online rather than on-site, so no travel is needed. The attendees would be me and Andrei Popa.

For context, in Research and Development we’ve been tracking a few adjacent topics that usually come up at this event, and it would be useful to compare notes with what other labs are prioritizing next year. Not trying to over-sell it, just think it would be worth the time.

Please let me know if you need anything else from my side.

Best,
Elena Ionescu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Ionescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research and Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.ionescu@novasproutlabs.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Emerging Technology Research Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Stockholm&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvers@granitemesh.com
From: thabo.mbeki@granitemesh.com
Subject: FW: conference approvals - Munich + Osaka

Hi,

Sending this before I forget.

I need approval for the Embedded Systems Engineering Summit in Munich, 30.11.2026 to 02.12.2026. That one is in-person and I’ll need travel, just me attending.

Also requesting the Industrial Automation Forum in Osaka, 10.02.2027 through 12.02.2027. For that event we’d join online, no travel needed. Attendees would be Thabo Mbeki, Sibusiso Dlamini, and Naledi Khumalo.

From the Engineering side both are useful enough, one more hardware focused and the other broader automation, so I’m trying to get both cleared now instead of doing this last minute again.

Regards,
Thabo Mbeki</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Mbeki&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;thabo.mbeki@granitemesh.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Embedded Systems Engineering Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Munich&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Industrial Automation Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Osaka&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@eclipseharbor.com
From: mariana.costa@eclipseharbor.com
Subject: Sydney summit request

Hello,

Requesting approval to attend the Corporate Communications Strategy Summit in Sydney on 13.10.2026–15.10.2026. This one is on-site, so I’ll need travel, and it would be just me.

I’m in Communications and there should be a decent amount there on leadership messaging and internal comms planning, which is honestly why I want to go. If approved, I can sort the rest quickly. Gracias,

Mariana Costa
Communications</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Costa&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Communications&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.costa@eclipseharbor.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Communications Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Sydney&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@riverstoneholdings.com
From: kenji.watanabe@riverstoneholdings.com
Subject: Re: summit attendance request

Hi,

I want to put in two summit requests from Finance Department.

First is Treasury Innovation &amp; Risk Forum in Hong Kong, 09.11.2026 to 11.11.2026. This one would be attended online, so no travel needed. It would be for me and Yuki Sato.

Second is Global Financial Leadership Summit in Frankfurt, 08.03.2027 to 10.03.2027. That one is on-site and I’ll need travel arranged, just me for that one.

Both look relevant for current treasury planning and leadership exposure, esp the Frankfurt event. Please let me know if anything else is needed from my side.

Thanks,
Kenji Watanabe</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Watanabe&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.watanabe@riverstoneholdings.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Treasury Innovation &amp; Risk Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Hong Kong&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Financial Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Frankfurt&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@opalhorizonstudio.com
From: isabella.martinez@opalhorizonstudio.com
Subject: Product Design Futures Summit request

Hello,

Can you please approve attendance for the Product Design Futures Summit in Milan, running 20.01.2027–22.01.2027? It’s online for us, so no travel needed.

From Design, I’d like to join together with Lucia Ferraro. We’ve been looking at a few future-facing workflow topics lately, so this seems pretty on point and useful for the team.

If there’s a budget form I missed, send it over and I’ll sort it.

Best,
Isabella Martinez</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Martinez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.martinez@opalhorizonstudio.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Product Design Futures Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Milan&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@summittrailfreight.com
From: omar.elsayed@summittrailfreight.com
Subject: need approval for Doha summit

Hi,

Need this cleared please. I’m requesting attendance for the Global Logistics Transformation Summit in Doha, from 22.10.2026 to 24.10.2026. This is on-site, not online, and I’ll need travel.

From Operations, the plan is three of us attending: Omar El-Sayed, Hassan Rahman, and Leila Nasser. We’ve got enough active work around network changes and process handoffs that the sessions should be useful, assuming budget is okay.

Sorry, sending quick before I forget again. Please confirm once approved.

Regards,
Omar</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Omar El-Sayed&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.elsayed@summittrailfreight.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Logistics Transformation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Doha&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@wildorbitventures.com
From: anya.kovalenko@wildorbitventures.com
Subject: FW: summit plans for next cycle

Hi there,

Sending over two requests from Business Development.

1) Strategic Partnerships Growth Summit, Vienna, 01.12.2026 to 03.12.2026. I’d attend online only, no travel needed, just me.

2) Market Expansion Leadership Forum, Sao Paulo, 15.02.2027 to 17.02.2027. This one is in-person and would require travel. The attendees would be me plus Rafael Costa.

The second event is probly the more urgent one because of the market expansion angle, but I’d like both submitted if possible. Let me know if you need separate approval lines for each summit.

Thanks,
Anya Kovalenko</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Anya Kovalenko&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;anya.kovalenko@wildorbitventures.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Strategic Partnerships Growth Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Vienna&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Market Expansion Leadership Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Sao Paulo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: training@clearpathnetworks.com
From: diego.fernandez@clearpathnetworks.com
Subject: quick request - Enterprise IT Service Summit

Hey,

Requesting approval for Enterprise IT Service Summit in Atlanta, 16.09.2026 through 18.09.2026. It’s an online attendance setup for me, so no travel needed.

I’m in IT Support and it seems pretty relevant to service operations and support processes we keep running into, so I’d like to join if there’s still room in the learning budget.

Thanks,
Diego Fernandez</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Fernandez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.fernandez@clearpathnetworks.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Enterprise IT Service Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Atlanta&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@stellarcovegroup.com
From: aya.nakamura@stellarcovegroup.com
Subject: Need sign-off for Vancouver summit

Hi,

Putting this through for approval. I want to attend the Leadership Development &amp; Talent Summit in Vancouver, 24.11.2026 to 26.11.2026, and it’s on-site so I’ll need travel booked.

From Human Resources, it would be me plus Daniel Sato attending, so two of us total. We’ve been looking at a few leadership-program ideas already, and this one seems actually useful vs the usual fluffy event stuff.

Can you confirm if we’re okay to proceed with registration + flights/hotel? sorry for the rough note, sending this quick.

Thanks,
Aya Nakamura
Human Resources</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aya Nakamura&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aya.nakamura@stellarcovegroup.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Leadership Development &amp; Talent Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Vancouver&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference-approvals@forgewaveindustries.com
From: rafael.silva@forgewaveindustries.com
Subject: Re: 2 summit requests

Hello,

Need approval for two different events.

First is the Smart Manufacturing Engineering Forum in Detroit, running 05.01.2027 to 07.01.2027. I’d join online only, just me, so no travel needed there.

Second one is the AI Systems &amp; Robotics Congress in Prague, 23.03.2027 through 25.03.2027. That one is in-person and I’ll need travel. Team going would be me, Petra Novak, and Luis Mendes.

Engineering has been tracking a few robotics integration topics, so the Prague event could be worth it if budget still has room. If forms are needed send them over, I probably missed one.

Best,
Rafael Silva
Engineering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Silva&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rafael.silva@forgewaveindustries.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Smart Manufacturing Engineering Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Detroit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;AI Systems &amp; Robotics Congress&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Prague&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learningandtravel@crystalforgepharma.com
From: mila.jovanovic@crystalforgepharma.com
Subject: Basel summit attendance request

Hi team,

Can you approve attendance for the Quality Systems Leadership Summit in Basel from 14.10.2026 to 17.10.2026? This is an in-person event, so travel arrangements would be needed.

I’m sending this from Quality Assurance, and the plan is for 2 people to attend. The content looks closely aligned with some of the process consistency work we’ve been doing lately, so it seems like a good fit, at least on paper.

If approved, I can send the second attendee details after manager confirmation. Thanks in advance, and apologies if this is a bit late.

Regards,
Mila Jovanovic
Quality Assurance</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mila Jovanovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Quality Assurance&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mila.jovanovic@crystalforgepharma.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Quality Systems Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Basel&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@glaciermintadvisors.com
From: tariq.rahman@glaciermintadvisors.com
Subject: quick approval needed - Edinburgh summit

Hi,

Requesting approval to attend the Corporate Budgeting &amp; Planning Summit in Edinburgh, 02.12.2026 to 04.12.2026. I’d be joining virtually, just me, so no travel needed.

I’m in the Finance Department and figured this one is relevant enough to ask, though if budget is tight I get it. Let me know and I’ll register myself if that’s easier.

Thanks,
Tariq Rahman
Finance Department</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Rahman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.rahman@glaciermintadvisors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Budgeting &amp; Planning Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Edinburgh&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: events@everfieldcreative.com
From: lucia.bianchi@everfieldcreative.com
Subject: FW: marketing summit approvals

Hey,

I need signoff for two upcoming events.

1) Performance Marketing Leaders Summit, New York, 26.10.2026 - 28.10.2026. This one is in-person and I’ll need travel. Attending would be me, Marco Bellini, and Sofia Greco.

2) Global Content Strategy Forum, Cape Town, 01.03.2027 - 03.03.2027. I’d attend online for that one, just me, so no travel needed.

From Marketing, we’re splitting focus a bit between paid growth and content planning next cycle, so both are pretty relevant honestly. The New York trip is the bigger ask, obviously. If there’s some approval cap or weird form I forgot, pls point me to it.

Thanks,
Lucia Bianchi
Marketing</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Bianchi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.bianchi@everfieldcreative.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Performance Marketing Leaders Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;New York&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Content Strategy Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Cape Town&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Ops / Travel Approval
From: noah.mensah@pineforgecloud.com
Subject: quick approval request - Customer Experience Operations Summit

Hi,

I want to put in an attendance request for the Customer Experience Operations Summit in Auckland, running 12.01.2027 to 14.01.2027. This one is on-site, not online, so I’ll need travel arranged.

From the Customer Success side, it would be me and Priya Nair attending. We’ve been looking at a few ops gaps lately and this seems pretty relevant, esp. around support handoff/process stuff.

Can you please confirm approval for both of us when you can? I know it’s a bit early, just trying not to leave flights too late.

Thanks,
Noah Mensah</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Mensah&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.mensah@pineforgecloud.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Customer Experience Operations Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Auckland&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Operations
From: ece.demir@harborlinelawtech.com
Subject: attendance request for two compliance events

Hello,

Could you please log my attendance request for two upcoming events.

First, I’d like to join the International Privacy &amp; Compliance Forum in Geneva from 29.09.2026 to 01.10.2026. I would attend online only, so no travel needed there.

Second, I’m requesting approval for the Corporate Governance &amp; Compliance Summit in Abu Dhabi, 18.02.2027 through 20.02.2027. That one is in-person and would require travel. For Abu Dhabi, the attendees would be myself and Murat Aydin.

I’m in Legal, and both events line up well with current policy and governance work, though mainly I just want to make sure the request is in early enough. Please let me know if anything else is needed from me.

Best,
Ece Demir</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ece Demir&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Legal&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ece.demir@harborlinelawtech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;International Privacy &amp; Compliance Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Geneva&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Governance &amp; Compliance Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Abu Dhabi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: L&amp;D Team
From: santiago.ruiz@redcedarcommerce.com
Subject: Re: request to attend Global Enterprise Sales Summit

Hi,

Can you approve me for the Global Enterprise Sales Summit in Madrid, 17.11.2026 to 19.11.2026? I’d be joining virtually, so no travel needed and it’s just me.

I’m with Sales and this one looks useful for a few enterprise conversations we’ve got in motion. If there’s a form I missed, send it over and I’ll do it today.

Gracias,
Santiago Ruiz</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Santiago Ruiz&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;santiago.ruiz@redcedarcommerce.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Enterprise Sales Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Madrid&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Admin and Travel Desk
From: fatima.zahra@nebularootanalytics.com
Subject: summit attendance request - Paris + Bengaluru

Hi team,

Need to get approval in for two events, sorry this note is a little all over the place.

1) Data Intelligence Strategy Summit, Paris, 07.10.2026 to 09.10.2026. This would be in-person, and yes, I’ll need travel. Attendees for that one would be me and Youssef El Idrissi.

2) Advanced Analytics &amp; Machine Learning Summit, Bengaluru, 09.02.2027 to 12.02.2027. I’d attend online for that one, no travel needed, just me.

From the Data Science team, both are pretty relevant to work already underway, especially the strategy side and then the applied ML sessions after. Not writing a huge justification unless needed :) mainly wanted to get the request in before calendars get messy.

Please confirm once these are recorded.

Best,
Fatima Zahra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Data Science&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@nebularootanalytics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Data Intelligence Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Paris&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Advanced Analytics &amp; Machine Learning Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Bengaluru&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals
From: petr.svoboda@ivystoneglobal.com
Subject: FW: Warsaw sourcing summit approval

Hello,

Please approve attendance for the Supplier Innovation &amp; Sourcing Summit in Warsaw, from 19.01.2027 until 21.01.2027. This is an on-site event, so travel will be needed.

For Procurement, the proposed attendees are Petr Svoboda, Jana Kralova, and Tomas Vesely. We’ve had a few supplier discussions recently where better market visibility would honestly help, so I think this is worth sending a small group to.

If approved, we can sort the bookings right after. Let me know if you need cost center details or anything else, I probly should have included that first.

Regards,
Petr Svoboda</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Petr Svoboda&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Procurement&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;petr.svoboda@ivystoneglobal.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Supplier Innovation &amp; Sourcing Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Warsaw&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@sunridgeapps.com
From: mei.lin@sunridgeapps.com
Subject: quick ask re summit plans

Hi,

Need approval for two summit items.

First is Product Strategy and Roadmap Summit in San Diego, 10.11.2026 to 12.11.2026. I’d join online, just me, so no travel needed there.

Second is Global Product Leadership Summit in Copenhagen, 17.03.2027 through 19.03.2027. That one is in-person and I’ll need travel. It would be me plus Jonas Keller attending.

For context, I’m in Product Management and both are pretty aligned with planning cycles next year, esp the Copenhagen one. Sorry this is a bit blunt, trying to send before another call.

Thanks,
Mei Lin</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mei Lin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Product Management&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@sunridgeapps.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Product Strategy and Roadmap Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;San Diego&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Product Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Copenhagen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@tidalnova.com
From: andrei.popescu@tidalnova.com
Subject: Innovation Pipeline Management Summit - can I register?

Hello,

Can you approve my attendance for the Innovation Pipeline Management Summit in Helsinki, 06.10.2026 to 08.10.2026? This would be online only, just me, and no travel is needed.

I work in Research and Development, and it looks useful for how we track early-stage ideas into actual program work. Not writing a whole essay here, but it fits what I&#39;m doing now.

Please let me know if you need anything else.

Best,
Andrei Popescu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Andrei Popescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Research and Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrei.popescu@tidalnova.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Innovation Pipeline Management Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Helsinki&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandevents@maplepeakpr.com
From: salma.benyoussef@maplepeakpr.com
Subject: FW: summit attendance request

Hi team,

Putting in a request for two events.

1) Global Public Affairs Summit, Washington, 03.11.2026-05.11.2026. This one is on-site, and I’ll need travel. The plan is for two of us to attend: me and Nadia Rahman.

2) Corporate Communications Strategy Summit in Brisbane, 24/02/2027 to 26/02/2027. That one is virtual, only me, so no travel needed.

I’m from Communications, and both are relevant enough that I’d rather get them on the calendar now before budgets get weird later. The Washington event especially should help with stakeholder messaging work we’ve got building up.

Thanks in advance, and sorry for the slightly messy note.

Salma
Communications</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Salma Ben Youssef&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Communications&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;salma.benyoussef@maplepeakpr.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Public Affairs Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Washington&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Corporate Communications Strategy Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Brisbane&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: opsapprovals@greenquarryfoods.com
From: ivan.horvat@greenquarryfoods.com
Subject: Rotterdam summit request

Hi,

Requesting approval for the Food Supply Chain Excellence Summit in Rotterdam, from 13.10.2026 until 15.10.2026. This is in-person, so I’ll need travel arranged. There would be two attendees from our side, me and Petra Kovač.

From Operations, we’ve been dealing with enough supplier and handoff issues that this seems worth attending, even if I know budgets are tight. If approved, we’ll share notes back with the team after.

Thanks,
Ivan Horvat
Operations</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ivan Horvat&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ivan.horvat@greenquarryfoods.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Food Supply Chain Excellence Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Rotterdam&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@cobaltmeadow.com
From: linh.nguyen@cobaltmeadow.com
Subject: re: summit attendance request

Hello,

I need sign-off for two engineering events.

The first is Platform Engineering World Summit in Seattle, 15 Dec 2026 to 17 Dec 2026. I would attend online, just me, and no travel is needed.

The second is Distributed Systems Architecture Forum in Tallinn, 11.03.2027 to 13.03.2027. That one is in-person and would require travel. We’re looking at three attendees total: me, Quang Tran, and Elise Martin.

I’m with Engineering, and the Tallinn forum is probably the more important one for us because of current architecture work, though I don&#39;t want to oversell it. The Seattle event is lower lift since it’s virtual anyway, so feels straightforward.

Thank you,
Linh Nguyen
Engineering</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Linh Nguyen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Engineering&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;linh.nguyen@cobaltmeadow.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Platform Engineering World Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Seattle&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Distributed Systems Architecture Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Tallinn&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@horizonmintenergy.com
From: carlos.mendez@horizonmintenergy.com
Subject: clean energy thing in Oslo

Hi,

Can you put me down for the Clean Energy Partnerships Summit in Oslo, 25.11.2026 to 27.11.2026. I’d be joining online, so no travel needed, just me from Business Development.

Feels relevant for partnership pipeline stuff we’ve been chasing in the Nordics, so I want to sit in on it if budget/approval is okay. Sorry this is a bit blunt, sending fast between calls.

Carlos Mendez</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Business Development&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;carlos.mendez@horizonmintenergy.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Clean Energy Partnerships Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Oslo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@blackreefsecurity.com
From: zara.ali@blackreefsecurity.com
Subject: Re: summit approvals needed

Hello,

I need approval for two upcoming events.

First is the Global Cyber Resilience Summit in Tel Aviv, running 08.12.2026–10.12.2026. This one is on-site and I’ll need travel. The attendees would be me and Omar Haddad.

Second is the Identity Security Leadership Forum in Boston, 23.02.2027 to 25.02.2027. That one is online, no travel needed, and only I’ll attend.

These are both useful for current planning around resilience and identity controls, especially with what our Cybersecurity team has on the roadmap. If anything needs splitting into separate requests, fine, just tell me where to resend it because the process is a little all over the place tbh.

Thanks,
Zara Ali
Cybersecurity</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Zara Ali&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Cybersecurity&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;zara.ali@blackreefsecurity.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Cyber Resilience Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Tel Aviv&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Identity Security Leadership Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Boston&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.02</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference-requests@alpenvistaag.com
From: gregor.muller@alpenvistaag.com
Subject: Strategic Finance Transformation Summit / Luxembourg

Hi,

Please approve attendance for the Strategic Finance Transformation Summit in Luxembourg, from 20.10.2026 until 22.10.2026. This is an in-person event, so travel will be required.

We plan to send three people from the Finance Department: me, Sabine Keller, and Lukas Frei. It should be worthwhile because a few sessions line up pretty closely with our current transformation topics, reporting workflow, and planning cycles. I know “summit” language is often fluffy, but this one actually looks practical.

If there is a preferred booking cap or hotel policy, send it over and we’ll keep inside it.

Regards,
Gregor Müller
Finance Department</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Gregor Müller&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Finance Department&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;gregor.muller@alpenvistaag.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Strategic Finance Transformation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Luxembourg&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning@brightshorehotels.com
From: nok.chaiya@brightshorehotels.com
Subject: people ops summit request

Hi team,

Sending this quickly before I forget — I’d like approval for the People Operations Leadership Summit in Bangkok, 14/01/2027 to 16/01/2027. It’s online only, so no travel needed.

There would be 2 attendees from Human Resources. The content looks pretty close to some of the staffing and operations issues we’ve been untangling lately, so it should help, or at least that’s the hope.

Please let me know if you want the registration links attached after approval.

Best,
Nok Chaiya
Human Resources</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nok Chaiya&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Human Resources&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nok.chaiya@brightshorehotels.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;People Operations Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Bangkok&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.01</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@ivorypixelstudio.com
From: ana.kovac@ivorypixelstudio.com
Subject: FW: conference approvals, design side

Hey,

I need sign-off for two events.

1) Design Systems Innovation Summit, Copenhagen, 22.09.2026–24.09.2026. This is in-person, so I’ll need travel. Just me for that one.

2) User Experience Research Forum, Portland, from 02.03.2027 to 04.03.2027. That one is online, no travel needed. Attending would be me and Petra Jurić.

I’m in Design, and both are relevant enough to justify the time — the first more for systems practice, the second for research methods we keep saying we want to improve but then never really stop to compare notes on. Slightly ranty, sorry.

If separate approvals are needed, go ahead and split them. Thanks.

Ana Kovač
Design</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ana Kovač&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Design&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ana.kovac@ivorypixelstudio.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Design Systems Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Copenhagen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;User Experience Research Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Portland&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@suncrestmobility.com
From: kwame.boateng@suncrestmobility.com
Subject: Need signoff for Mobility Market Growth Summit in Johannesburg

Hi,

Can you please approve attendance for the Mobility Market Growth Summit in Johannesburg, 27.10.2026 to 29.10.2026. This one is on-site, not online, so I’ll need travel arranged. From Sales, it would be me and Ama Mensah going.

I know this is a bit early maybe, but the event lines up with the market expansion work we keep talking about, so it makes sense to get it locked in before prices jump.

Thanks,
Kwame</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Boateng&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Sales&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kwame.boateng@suncrestmobility.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Mobility Market Growth Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Johannesburg&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@northloopsystems.com
From: emilia.nowak@northloopsystems.com
Subject: Re: two summit requests to put through

Hello,

I need approval for two events and wanted to send both in one note so this doesnt get split up.

First is the IT Operations and Support Summit in Budapest, running 18.11.2026 through 20.11.2026. I would attend online only, so no travel needed there, just me.

Second is the Enterprise Service Desk Forum in Denver, 09.03.2027 to 11.03.2027. That one is in-person and will need travel booking. We are planning for three people from IT Support: me, Tomasz Zieliński, and Marta Kurek.

The Denver one especially looks useful for service desk process ideas, though I dont have a huge writeup on it yet.

Best,
Emilia Nowak</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Emilia Nowak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;IT Support&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;emilia.nowak@northloopsystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;IT Operations and Support Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Budapest&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Enterprise Service Desk Forum&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Denver&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@violetbridgefashion.com
From: farah.hassan@violetbridgefashion.com
Subject: quick approval request - Retail Brand Experience Summit

Hi team,

Could you approve my attendance for the Retail Brand Experience Summit in Milan, 04.11.2026 to 06.11.2026? I’d be joining virtually, so no travel needed, just me from Marketing.

Feels relevant for the brand side of what we’re building next season, and honestly easier to attend online anyway.

Thanks,
Farah Hassan</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Hassan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Marketing&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.hassan@violetbridgefashion.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Retail Brand Experience Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Milan&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.11</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: summit.requests@harborstonemarine.com
From: joao.pereira@harborstonemarine.com
Subject: FW: attendance approval needed for Lisbon + Panama City events

Hello,

Sending this a little rough, sorry.

I need approval for two summit attendances. For the Maritime Operations Leadership Summit in Lisbon, 16.12.2026 to 18.12.2026, this is in-person so I’ll need travel. It would be 2 of us from Operations attending.

Then for the Global Logistics Transformation Summit in Panama City, 16.03.2027 to 18.03.2027, I would join online only, no travel needed, just me.

The first one is more immediate operational value for us, the second is more for keeping up with broader logistics changes. If budget needs to be split between periods, thats fine from my side.

Regards,
João Pereira</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;João Pereira&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Operations&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;joao.pereira@harborstonemarine.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Maritime Operations Leadership Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Lisbon&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.12</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">2</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Global Logistics Transformation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Panama City&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.03</span>.<span style="color:#b5cea8;">2027</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">1</span>
    }
  ]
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@cloudcanyoncrm.com
From: mina.park@cloudcanyoncrm.com
Subject: Client Success Innovation Summit approval request

Hi,

Requesting approval for the Client Success Innovation Summit in Seoul from 06.10.2026 to 08.10.2026. This is an on-site event, so travel will be needed. The plan is for three people from Customer Success to attend: me, Jisoo Han, and Daniel Cho.

I think it would be good for our renewals/workflow conversations and a few customer adoption ideas, not trying to oversell it lol, but it does look genuinely useful.

Please let me know what you need from me to move it ahead.

Thanks,
Mina Park</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employee&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
    <span style="color:#9cdcfe;">&quot;department&quot;</span>: <span style="color:#ce9178;">&quot;Customer Success&quot;</span>,
    <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.park@cloudcanyoncrm.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;summits&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;summit_name&quot;</span>: <span style="color:#ce9178;">&quot;Client Success Innovation Summit&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_city&quot;</span>: <span style="color:#ce9178;">&quot;Seoul&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_start_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;summit_end_date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
      <span style="color:#9cdcfe;">&quot;virtual_attendance&quot;</span>: <span style="color:#dcdcaa;">false</span>,
      <span style="color:#9cdcfe;">&quot;needs_travel&quot;</span>: <span style="color:#dcdcaa;">true</span>,
      <span style="color:#9cdcfe;">&quot;participants_count&quot;</span>: <span style="color:#b5cea8;">3</span>
    }
  ]
}</pre></div>
</div>
</div>

</details>
