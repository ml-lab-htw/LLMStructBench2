# Dataset Report

- Cases: **77**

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
| `e_length` | `4` |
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
Subject: Need sign-off for a couple of summit bookings

Hi,

I want to get attendance cleared for two upcoming events.

First is AI Systems &amp; Robotics Congress in Berlin, 14.10.2026 to 16.10.2026. This one is on-site, and I’ll need travel arranged. It would be me and Chinedu Eze going from Engineering. We’ve been looking at the robotics systems track and it lines up pretty closely with some of the autonomy work on our side.

Second is Cloud Infrastructure Strategy Forum in Singapore, 08.01.2027 to 10.01.2027, but I’d join online so no travel needed there. That one is just me.

If there’s a budget form or the usual approval chain I missed, send it over and I’ll sort it. Thanks.</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travel-approval@cedarcrestcapital.com
From: hiro.tanaka@cedarcrestcapital.com
Subject: Zurich summit approval

Hello,

Requesting approval to attend the Global Financial Leadership Summit in Zurich from 21.11.2026 through 24.11.2026. This is in-person, so I’ll need travel and hotel covered. It would be just me from the Finance Department.

I know this is a bit ahead of time, but the registration window usually gets pricier later and I’d rather not deal with that mess again. The agenda looks useful for planning and leadership forecasting topics, so I think it’s worth attending.

Please let me know what else you need from me.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internal-requests@northharbormedia.co
From: sofia.petrov@northharbormedia.co
Subject: FW: summit attendance request, a bit of a two-parter

Hi team,

Putting this through for approval before I forget.

For the Digital Brand Innovation Summit in Barcelona, 03.12.2026 to 05.12.2026, we’d like to attend online only, so no travel needed. The group would be me, Elena Marin, and Tomasz Wilk from Marketing. It seems useful for campaign innovation and brand experimentation angles, especially with next year’s planning creeping up on us already.

Then separately, I’m requesting attendance for the Global Content Strategy Forum in Toronto, 17.02.2027 to 19.02.2027. That one is on-site and I’ll need travel for it. Just me for that event.

Sorry this is bundled together, but it was easier than sending two different notes. If you want separate approvals, fine, I can resend.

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
Subject: attendance okay for Amsterdam event?

Hey,

Can you approve attendance for the Workforce Culture &amp; Talent Summit in Amsterdam, running 28.09.2026 to 30.09.2026? We’d be joining virtually, so no travel needed. It’s two of us from Human Resources.

I’m asking now because we may want the team access sorted early if there are limited passes or whatever weird vendor rule they use. Looks relevant enough to current hiring and retention work, not trying to oversell it though.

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
Subject: Re: product team summit requests

Hi,

I need approval for two events coming up.

The first is Global Product Leadership Summit in London, from 12.11.2026 to 14.11.2026. I’d attend in person and will need travel for that one. Just me from Product Management.

The second is Customer Experience Design Forum in Melbourne, 09.03.2027 through 11.03.2027. That one would be online, no travel needed. Planned attendees are me and Kavya Menon. I think the customer design sessions could be pretty helpful for some roadmap decisions we’ve been circling, although yeah, I know everybody says that about conferences.

Anyway, if this needs manager signoff first, I can chase it down. Appreciate it.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@regalpathconsulting.com
From: ahmed.benali@regalpathconsulting.com
Subject: quick ok for International Contract Management Forum

Hi,

I want to put in a request to attend the International Contract Management Forum in Casablanca, running 30.09.2026 to 02.10.2026. This one is online/virtual, so no travel needed and it&#39;s just me attending.

I&#39;m with Legal, and the sessions look pretty relevant to current contract review work, esp. around cross-border terms and governance. I know this is a bit early maybe, but I wanted to get it logged before calendars get ugly later in the year.

Please mark it approved if there&#39;s no issue from budget/compliance side. Since it&#39;s remote there shouldn&#39;t be any extra cost apart from the registration.

Thanks,
Ahmed Benali</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@opalstreaminsights.com
From: katarzyna.zielinska@opalstreaminsights.com
Subject: FW: summit attendance request - Dublin + Montreal

Hello,

Sending this a bit rough, sorry, but I need approval for two upcoming events.

First: Predictive Analytics Leadership Summit in Dublin, 01.12.2026 to 03.12.2026. That one is in-person/on-site and I’ll need travel. It would be me and Marek Nowak attending.

Second: Data Intelligence Strategy Summit in Montreal, 03.03.2027 to 05.03.2027. This one is virtual/online, no travel needed, and only I would join.

For context, I&#39;m in Data Science and both are directly tied to roadmap planning. Dublin is more useful for live networking and vendor conversations, while Montreal is enough to attend remotely because the content is strategy-heavy anyway. If there are separate forms for the travel portion vs the online registration, pls point me there and I’ll sort it out.

Can you confirm whether both can move forward?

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@ridgepointretail.com
From: tomas.rojas@ridgepointretail.com
Subject: need sign-off for Santiago summit

Hi team,

Need approval for the Retail Sourcing and Vendor Summit in Santiago, 12.01.2027 through 14.01.2027. This is an in-person/on-site event, so I’ll need travel arranged. It would be two of us from Procurement: me and Camila Fuentes.

Reasonably speaking, it makes sense for us to be there because several supplier groups we already deal with are expected on site, and the agenda covers vendor performance and sourcing terms that line up with Q1 work. Could probably get more from being in the room than from notes after.

Please let me know what else you need from my side, if anything. Gracias,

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@lakesidebio.com
From: aiko.yamamoto@lakesidebio.com
Subject: Re: attendance plan for two research summits

Hello,

I need approval for two research events I&#39;m planning around next cycle.

1) Biotech Innovation Research Summit, Boston, 21.10.2026 to 23.10.2026. I would attend virtually/online, no travel needed, just me.

2) Emerging Technology Research Summit, Vienna, 25.02.2027 to 27.02.2027. This one is in-person/on-site and I’ll need travel. The attendees would be myself and Kenji Sato.

I&#39;m in Research and Development, and both events are relevant enough that I don&#39;t want to miss the registration windows. Boston is fine remotely because I mainly want the technical sessions and panel access. Vienna feels more worth attending on site since the program is broader and should allow direct discussion with research partners and tool providers. Sorry if this is slightly early, but these things tend to fill up and then it gets annoying later.

If approval can be split by event, that&#39;s okay too.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@graniteecho.com
From: petar.dimitrov@graniteecho.com
Subject: Media Relations Leadership Summit approval pls

Hey,

Can someone approve my attendance for the Media Relations Leadership Summit in Athens, from 13.11.2026 to 15.11.2026? I’d be joining virtually/online, no travel needed, only me.

I work in Communications and it looks useful for media handling stuff we keep bumping into lately, especially leadership-side messaging and press coordination. Since it&#39;s remote, this should be pretty low lift for the company, cost-wise and logistics-wise both.

If there&#39;s a training budget code I should use, send it over, otherwise I assume normal approval is enough.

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
Subject: Need sign-off for Rome summit in Jan

Hi,

Putting this through a bit early so it doesn&#39;t get lost later — I&#39;d like approval for us to attend the Platform Product Strategy Summit in Rome from 07.01.2027 to 09.01.2027.

This is an in-person event, so I’ll need travel arranged. From Product Management, the plan is for me, Luca Bianchi, and Sofia Moretti to go. We’ve been lining up roadmap work for next year and it would honestly help to hear how other teams are handling platform prioritization, partner dependencies, the usual messy stuff.

If you need it more plainly:
- event: Platform Product Strategy Summit
- location: Rome
- dates: 07.01.2027–09.01.2027
- on-site attendance
- travel required

Please confirm if this can be approved and sent on for booking. Thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internal-approvals@byteharvest.io
From: rohan.kapoor@byteharvest.io
Subject: 2 summit requests - one online, one Zurich

Hello,

Sending this in one note because they&#39;re both mine and it&#39;s easier than two threads, I guess.

First, I’m requesting approval to join the Software Architecture Leadership Forum in Austin, running 28.10.2026 through 30.10.2026. I’d be attending online only, just me, so no travel needed there.

Also, I need approval for the Platform Engineering World Summit in Zurich from 01.03.2027 to 03.03.2027. That one is on-site and would require travel. For that event the attendees would be me and Ananya Mehta from Engineering.

The architecture forum is useful for keeping current on design governance and platform scaling discussions, and the Zurich summit is more hands-on around platform operations, which maps pretty directly to what we&#39;re building. Not writing a giant essay on it, but both are relevant.

Can this be cleared when you have a minute? thx.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@frostlineventures.com
From: helena.svensson@frostlineventures.com
Subject: Stockholm summit approval request

Hi team,

I need approval for attendance at the Investor Relations and Finance Summit in Stockholm, 15.10.2026 to 17.10.2026.

This one is in-person, not online, and travel will be needed. The attendees from the Finance Department would be me and Erik Lund. We have a few investor reporting and planning items coming up later in the year, so the timing is actually quite good for us, even if the calendar is already getting crowded.

Please process it when possible, and let me know if there&#39;s a form I forgot or some odd budget code that has to be added — wouldn&#39;t be the first time.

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
Subject: online attendance request - Nairobi summit

Hi,

Requesting approval for me to attend the Agritech Partnerships Summit, scheduled in Nairobi from 17.11.2026 to 19.11.2026.

I’d be joining virtually rather than on-site, so no travel needed. Just me from Business Development. There are usually a good number of regional distribution and ecosystem partners in those sessions, so even attending online should still be worthwhile for pipeline conversations and keeping visibility. Or, well, that&#39;s the idea anyway.

If approved, I’ll register on the virtual pass and keep costs pretty minimal.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops-approvals@bluehearthospitality.com
From: natalia.garcia@bluehearthospitality.com
Subject: Re: approval needed for two HR events

Hello,

I need sign-off for two upcoming events I&#39;m planning around, both relevant to Human Resources.

1) Hospitality Talent Strategy Forum — Miami — 08.12.2026 to 10.12.2026
This one would be in-person and I’ll need travel. The attending group would be me, Camila Torres, and Jason Reed. Given the hiring pressure across properties, this is the more immediate one for us.

2) People Operations Leadership Summit — Dublin — 18.03.2027 to 20.03.2027
For this event I&#39;d attend virtually, just me, so no travel involved.

I know it looks a little odd to ask for both now, but the first is tied to next season&#39;s staffing plans and the second has useful people-ops content that can be covered remotely without adding travel cost. Trying to be sensible about it, more or less.

Please let me know if both can move ahead, or if you&#39;d rather split the approvals.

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
Subject: quick approval ask - Network Security Operations Summit

Hi,

Need approval for the Network Security Operations Summit in Taipei, running 22.10.2026 to 24.10.2026.
It’s online attendance, so no travel needed. From Cybersecurity, it would be me and Lin Yu joining.

Main reason is pretty simple: the sessions on incident response coordination and SOC workflow updates look directly useful for what we&#39;re handling lately. I know this is a bit early, but better to lock it in now than scramble later.

If there’s a budget code or form I forgot, send it over and I’ll sort it.

Thanks,
Chen Wei
Cybersecurity</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandapprovals@sunspangoods.com
From: amara.ncube@sunspangoods.com
Subject: Re: attendance request for Consumer Brand Growth Summit

Hello team,

I’d like approval to attend the Consumer Brand Growth Summit in Lagos from 26.11.2026 through 28.11.2026. This one is on-site, just me attending, and I’ll need travel arranged.

I think it would be useful for the Marketing side, esp. since a lot of the agenda seems focused on regional brand expansion and consumer loyalty work. Feels relevant to what we&#39;re trying to sharpen next cycle. I haven&#39;t got exact hotel preferences or anything yet, so whatever is within policy is fine.

Please let me know the next step when you can.

Best,
Amara Ncube
Marketing</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops-approvals@stonebranchmanufacturing.com
From: marek.kowalski@stonebranchmanufacturing.com
Subject: 2 summit requests, one now one later

Hi,

Putting in a slightly messy request because there are two separate events I need cleared.

First is the Manufacturing Operations Excellence Summit in Katowice, 05.11.2026 to 07.11.2026. That one is online, no travel needed. For Operations, it would be me plus Piotr Nowak.

Second is the Operational Excellence World Summit in Houston, from 10.02.2027 until 12.02.2027. That one is in-person and only I would attend, so I’ll need travel support for it.

The Katowice event is more immediate and practical for the team. The Houston one is a broader industry event, maybe a little more strategic, but still relevant enough that I’d rather request it now before planning windows get tight. If there’s any issue approving both in the same thread, I can split them out, no problem.

Please advise what works.

Regards,
Marek Kowalski
Operations</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internalrequests@emberleafinteriors.com
From: ines.ferreira@emberleafinteriors.com
Subject: approval request - Interior Design Innovation Summit

Hi,

Can you approve my attendance for the Interior Design Innovation Summit in Barcelona, 19.01.2027 to 21.01.2027?

It’s an online event, so no travel needed, and it would just be me from Design. I’m asking now because a few of the talks seem aligned with the material and space-planning work we’ve been circling lately, and honestly it looks more useful than some of the broader design conferences that end up too generic.

If there&#39;s a cap on registration cost, let me know before I submit anything. Thanks.

Best,
Ines Ferreira
Design</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@northcovehealth.com
From: yara.khoury@northcovehealth.com
Subject: FW: summit attendance plans for next cycle

Hello,

I need approval for two events.

1) Patient Experience Leadership Summit, Dubai, 06.10.2026 - 08.10.2026. This is on-site, and travel will be needed. From Customer Success, the plan is for me and Rami Haddad to attend.

2) Customer Retention Leadership Summit, Manchester, 09.03.2027 - 11.03.2027. This one is online, no travel needed, and only I’d be joining.

The Dubai event is the bigger ask because of travel, obviously, but it lines up well with the patient journey and service recovery work we keep discussing internally. The Manchester one is easier and more focused on retention practice, so I’d like to keep that on the list too.

Sorry this is all in one note, trying to get ahead of calendars before they fill up.

Thanks,
Yara Khoury
Customer Success</pre></div>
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
Subject: Need sign-off for Telecom Revenue Acceleration Summit in Joburg

Hi,

Can you please approve attendance for the Telecom Revenue Acceleration Summit in Johannesburg, 11.11.2026 to 13.11.2026.

This would be for me, Lerato Maseko, and Themba Khumalo. We’re from Sales and it’s an on-site event, so I’ll need travel arranged. Main reason is pretty simple: there are usually strong pipeline and partner sessions there, and honestly that’s useful for what we’re pushing next quarter.

I know this is a bit early, but if we can get the ok sorted now it helps with prices and all that. If there’s a form I missed, send it over and I’ll fix it.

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
Subject: quick approval request - Cloud Support and Reliability Forum

Hello,

I’d like approval to attend the Cloud Support and Reliability Forum in Istanbul from 23.09.2026 to 25.09.2026. It will be online, so no travel needed, just me attending.

I’m in IT Support, and a few of the sessions look directly relevant to recurring support escalations we’ve been seeing. Not writing a whole essay about it :) but it would be useful and pretty low-cost since it’s virtual.

Please let me know if this can be cleared.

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
Subject: FW: summit approvals needed for next cycle

Hi team,

Putting in one request covering two events because otherwise I’ll forget and then chase it later.

First is the Autonomous Mobility Engineering Summit in Stuttgart, 02.12.2026 to 04.12.2026. That one is in-person and I’ll need travel. Attendees would be me and Anja Becker.

Second is the Embedded Systems Engineering Summit in Taipei, running 11.03.2027 through 13.03.2027. For that one, I’m only asking for online attendance, just me, so no travel involved there.

I’m with Engineering, and both events line up with current platform work, especially reliability and integration topics. Not saying they’ll magically solve everything, but they should help us avoid some rework and pick up what other teams are doing in the space.

If these need separate approvals in the system, fine, I can split them after the fact. Just wanted to get the dates blocked before calendars become chaos.

Thanks,
Javier Ortega
Engineering</pre></div>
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
Subject: Re: request to attend International Arbitration and Compliance Summit

Hello,

Please approve attendance for the International Arbitration and Compliance Summit in Paris, from 14.01.2027 until 16.01.2027.

This would be for two of us from Legal: myself and Karim Benyoussef. It is an on-site event, so we will need travel support booked. I’m requesting it now because January schedules get messy fast, and I’d rather not leave flights/hotel to the last minute.

The agenda appears relevant enough to warrant attendance, especially the compliance-focused panels and cross-border dispute discussions. Not trying to oversell it, but it does fit the kind of matters we’re handling more often now.

Let me know what else you need from me.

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
Subject: two summit requests - one online, one travel

Hi,

I need approval for two upcoming events.

1) Machine Learning Infrastructure Summit, Tokyo, 20.10.2026 to 22.10.2026.
This one is online only for me, so no travel needed.

2) Predictive Analytics Leadership Summit, London, 22.03.2027 to 24.03.2027.
For that one, attendance would be on-site and I’d need travel. The group would be me, Haruka Sato, and Kenji Watanabe.

I’m in Data Science. Broadly, the first event is useful from an infrastructure angle, while the London one looks more strategic and probably better suited for cross-team planning and leadership discussions. I know that sounds vague, but that’s the rough idea.

If budget timing is an issue, the Tokyo item should be easy since it’s virtual, and the London one can be reviewed separately if needed.

Thanks,
Takeshi Ito
Data Science</pre></div>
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
Subject: quick ask - Global Procurement Transformation Summit

Hi,

Can you put me down for the Global Procurement Transformation Summit in Hamburg, 27.11.2026 to 29.11.2026.
It’s online for me, so no travel needed, just me attending from Procurement.

I want to sit in mainly for the supplier process and sourcing sessions — looks useful for what we’re fixing next quarter, unless the agenda changed since I last looked.

If there’s an approval step or cost center note I forgot, send it over and I’ll sort it.

Thanks,
Larissa Becker
Procurement</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@moonfieldmaterials.com
From: nicolas.dupont@moonfieldmaterials.com
Subject: FW: summit attendance + travel request

Hello,

I need approval for two upcoming events tied to our work in Research and Development.

First one is the Advanced Materials Innovation Summit in Lyon, from 18.11.2026 through 20.11.2026. That one would be on-site, and I’ll need travel. It would be Nicolas Dupont and Claire Martin attending.

Second is the Innovation Pipeline Management Summit in Vancouver, 17.02.2027 to 19.02.2027. For that one I would join online only, no travel needed, just me.

The Lyon event is the more urgent approval because of transport and hotel booking windows. The Vancouver one is mostly for keeping our pipeline review methods a bit sharper, so virtual is enough there.

Sorry if this should have gone in another mailbox first, I got two diff answers when I asked.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@wildfernmedia.com
From: alina.stoica@wildfernmedia.com
Subject: need sign-off for Bucharest summit

Hi team,

Can we get approval for the Strategic Media Communications Summit in Bucharest, 07.10.2026–09.10.2026?
This would be in-person, so I’ll need travel arranged. Planned attendees from Communications are Alina Stoica and Andreea Popescu.

I’m asking a bit early because flight prices jump weirdly in autumn and I’d rather not leave it to the last minute again. The program looks relevant for message planning and cross-channel response work, especially with how much external visibility we’re expecting later in the year.

If there’s a preferred booking route, let me know and I’ll follow it. If not, just approve and I’ll coordinate the rest.

Best,
Alina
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@coppertrailsoftware.com
From: rahul.iyer@coppertrailsoftware.com
Subject: Re: product summit approvals

Hi,

Putting this in one note because I need sign-off for two Product Management events.

1) Enterprise Product Leadership Forum, Bengaluru, 30.11.2026 to 02.12.2026.
I’ll attend online for this one, no travel needed, just me.

2) Platform Product Strategy Summit, Berlin, 04.03.2027 to 06.03.2027.
That one is on-site and needs travel. Attendees would be Rahul Iyer and Neha Kulkarni.

The first event is mainly for keeping up with leadership discussions around enterprise product orgs. The Berlin summit is probably more directly useful to us because of the platform roadmap work coming up, so if budget gets awkward, please prioritize that one rather than dropping both.

Also, sorry, I know this email is a bit rough — sending between calls.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning.approvals@olivebranchenergy.com
From: sara.alami@olivebranchenergy.com
Subject: Abu Dhabi summit request

Hello,

Please approve attendance for the Energy Finance Leadership Summit in Abu Dhabi, running 21.01.2027 to 23.01.2027.
We would join virtually rather than on-site, so no travel needed.

The attendees from Finance Department would be Sara Alami, Omar Haddad, and Leila Mansouri.

I know three people may look like a lot for an online event, but the agenda splits pretty neatly across planning, reporting, and investment topics, so it makes sense on our side. We can also share notes back with the wider team after, no issue there. If budget or seat limits become tight, tell me first before cutting names randomly please.

Thanks,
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
Subject: need sign-off for Warsaw summit

Hi,

Can you approve my attendance for the Venture Growth and Partnerships Summit in Warsaw, 15.10.2026 to 17.10.2026. It’s on-site, not online, so I’ll need travel booked.

This is for me only. I’m in Business Development and it’s pretty relevant to the partnership pipeline we’re building for Q4/Q1, so it would be useful to be there in person rather than dial in etc. I know this is a bit early, but rates usually jump if we wait.

Please let me know what else you need from me, if anything.

Thanks,
Mateusz Wisniewski
Business Development</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr-approvals@riverskyeducation.com
From: ji.eun.kim@riverskyeducation.com
Subject: 2 summit requests - one online, one travel

Hello,

I need approval for two separate events.

First is the Education Workforce Leadership Summit in Seoul, from 09.11.2026 to 11.11.2026. This one would be online only, no travel needed. The attendees would be me and Min-seo Park.

Second is the Leadership Development &amp; Talent Summit in Auckland, 11.02.2027 through 13.02.2027. That one is in-person and I would attend alone, so I’ll need travel for it.

From the Human Resources side, both are useful but in different ways — the Seoul sessions are more immediately practical for workforce planning, while Auckland looks more focused on leadership development trends. If budget is tight and these need to be handled separately, that’s okay, but I’d still like to put both forward now before registration windows get messy.

Thanks,
Ji-eun Kim
Human Resources</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: finance-ops@blueorbittravel.com
From: daniela.paredes@blueorbittravel.com
Subject: FW: Lima summit attendance request

Hi team,

Sending this before I forget — I’d like approval for the Travel Brand Innovation Summit in Lima, 03.12.2026 to 05.12.2026. This is an in-person event, so travel will be needed.

It would be Daniela Paredes and Camila Rojas attending from Marketing. We’ve been looking at brand partnership ideas and customer campaign formats for next season, and a lot of the sessions seem directly on point. Not saying every summit says that lol, but this one actually does look useful.

If approved, I can sort the agenda and expected takeaways into something cleaner afterward. Gracias,

Daniela Paredes
Marketing</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@graniteveilsecurity.com
From: khalid.mansour@graniteveilsecurity.com
Subject: summit approvals - Riyadh + Amsterdam

Hi,

Need approvals on two items.

1) Security Operations Center Summit, Riyadh, 28.09.2026 to 30.09.2026. I’d join remotely, so no travel needed. Just me for that one.

2) Global Cyber Resilience Summit, Amsterdam, 02.03.2027 to 04.03.2027. This one is on-site and would require travel. We’d send two people from Cybersecurity: Khalid Mansour and Omar Al-Harbi.

The Riyadh event is more tactical and easy enough to cover online. Amsterdam is the one where being physically there probably matters more, especially for side meetings and the resilience workshops. Sorry if this is a bit bluntly written, I’m between incident review calls.

Please process when you can.

Regards,
Khalid Mansour
Cybersecurity</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference.approvals@pinecrestpharma.com
From: milena.vukovic@pinecrestpharma.com
Subject: Basel summit - attendance approval pls

Hello,

I’m requesting approval to attend the Pharmaceutical Operations Excellence Summit in Basel from 12.11.2026 until 14.11.2026. It’s an in-person event, and I’ll need travel arranged since I’m the only attendee planned from Operations.

A few of the sessions seem closely tied to plant coordination and efficiency topics we’ve been discussing internally, so I think it would be worthwhile. I don’t have a huge speech ready about it, but it does line up well with current work and feels more practical than some of the broader industry events.

If approved, I can send over estimated costs once I check the usual options. Thanks.

Best,
Milena Vukovic
Operations</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: Hassan Jalloh &lt;hassan.jalloh@verdantroutecargo.com&gt;
Subject: quick approval needed - Freight Sales Strategy Summit

Hi,

Can you pls approve attendance for the Freight Sales Strategy Summit in Nairobi, running 13.01.2027 to 15.01.2027.

This one is online, so no travel needed. It would be for me and Mariama Sesay from Sales. We want to join the full program if budget/approval is okay. I think it should be useful for pipeline planning and regional account approach, though I know January gets busy and maybe this is late to send.

If you need anything else for the registration let me know, otherwise please go ahead and mark us in. Thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR &amp; Admin
From: Olga Markova &lt;olga.markova@lumenframecreative.com&gt;
Subject: FW: summit attendance request, a bit early maybe

Hello team,

Sending this in one note so it doesnt get split up later.

I need approval for two different events. First is the Visual Identity Leadership Summit in Prague, 21.10.2026 to 23.10.2026, and that one is in-person/on-site, so I’ll need travel. It would be three of us attending: Olga Markova, Petra Dvorak, and Milan Kovac. We’ve been talking about going because the agenda looks closely tied to brand governance and presentation consistency across client work.

Second is the Design Systems Innovation Summit in San Francisco, from 24.03.2027 to 26.03.2027. For that one I’d attend online, just me, so no travel needed. Honestly that one is simpler and mostly just registration/coverage on the calendar.

I’m in Design, in case you need to route this somewhere else. If there are separate approval forms for the Prague travel part versus the online March event, send them over and I’ll fill them in. Sorry if this is a little messy, trying to get ahead of planning before schedules lock up.

Best,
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

Putting this through a bit quickly before my afternoon calls — I’d like approval for the International Revenue Growth Summit in Dubai, running 19.10.2026 to 21.10.2026. This one is on-site, not online, so I’ll need travel arranged.

From Sales, the plan is for Luca Moretti, Giulia Rinaldi, and Marco Bellini to attend. We’ve been looking at events with stronger revenue-side networking, and this one seems useful for pipeline partnerships in the region, so it feels worth sending a small group rather than only one person.

If approved, could travel booking be started early-ish? Fares to Dubai can jump around.

Thanks,
Luca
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@oakriverlogistics.com
From: yuki.sato@oakriverlogistics.com
Subject: 2 summit requests - one online, one with travel

Hello,

I need to submit two attendance requests.

First is the Operational Excellence World Summit in Tokyo, 07.12.2026 to 09.12.2026. I would join virtually, so no travel needed for that one, just me.

Second is the Supply Chain Resilience Forum in Chicago from 25.01.2027 until 27.01.2027. That one is in-person and would require travel. For Chicago, the attendees would be Yuki Sato and Kenji Watanabe from Operations.

Reasonably speaking, the Tokyo sessions are directly tied to process standardization work we already have underway, and the Chicago event could be useful for contingency planning discussions, esp. with the vendor volatility we’ve had lately. Not writing a whole essay here, but both are relevant.

Please let me know if you need separate forms, I can do that too.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning@verdantpeakgroup.com
From: nandi.dlamini@verdantpeakgroup.com
Subject: Brussels compliance summit approval

Hi team,

Can you please register me for the Corporate Governance &amp; Compliance Summit in Brussels, 15.09.2026 through 17.09.2026.

I’d be attending online rather than on-site, so no travel is required. It’s just me from Legal. I don’t think this needs a huge explanation, but the governance updates and cross-border compliance panels would be useful background for the policy review work coming later this year.

If there’s a budget code or a different process for virtual events, send it over and I’ll sort it. Thanks.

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
Subject: summit approval req - Lisbon + Mexico City

Hello,

Sending this a bit messy because I’m between customer calls.

I’d like approval for two events. The first is the Customer Retention Leadership Summit in Lisbon, 04.11.2026 to 06.11.2026. This one is in-person, so travel would be needed. The attendees would be Camila Rocha and Beatriz Nunes from Customer Success.

The second is the Service Experience Innovation Forum in Mexico City on 22.02.2027 to 24.02.2027. For that one, I would attend virtually, so no travel needed, just me.

Main reason is pretty straightforward: the Lisbon event looks especially relevant to renewal strategy and churn reduction conversations, while the Mexico City program seems more focused on service design ideas we can join remotely without extra cost. So, one feels worth the trip, the other probly doesn’t need it.

Please confirm if both can be processed under the same request or if finance wants two separate approvals.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@auroragrid.ai
From: jakub.novak@auroragrid.ai
Subject: Approval needed - Seoul ML summit in January

Hi,

Requesting approval for attendance at the Advanced Analytics &amp; Machine Learning Summit in Seoul, taking place 11.01.2027 to 14.01.2027. This is an in-person event, so travel support will be needed.

From Data Science, we want to send three people: Jakub Novak, Petra Svobodova, and Min-Jun Lee. I know three can sound like a lot at first glance, but the agenda appears split across modeling, deployment, and governance tracks, so having a small team there would make more sense than one person trying to cover everything and coming back with half-notes. Also, Seoul is not exactly a quick pop-in trip, so if we go, we should get decent coverage from it.

If this gets the go-ahead, please advise on the booking window and any approval form I forgot, because there is always one more form somehow.

Best,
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
Subject: quick ask - Strategic Sourcing Leadership Forum access

Hi,

Can you put me down for the Strategic Sourcing Leadership Forum in Copenhagen, running 06.10.2026 to 08.10.2026. I’d be joining online, so no travel needed, just me.

I’m in Procurement and the sessions look close enough to a couple of supplier governance topics we’re already untangling, so it would be useful if I can get access sorted early. If there’s a registration step or cost center thing I forgot, send it over and I’ll deal with it.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@bluequarrysystems.com
From: arjun.mehta@bluequarrysystems.com
Subject: need approval for two summit registrations

Hello,

I need approval for two upcoming events.

First, for the Cyber Defense &amp; Risk Summit in San Francisco, 18.11.2026 to 20.11.2026, Arjun Mehta and Neha Kapoor would attend on-site. We’ll need travel arranged for that one.

Second, I’d like to join the Secure Cloud Architecture Forum in Dublin from 16.03.2027 through 18.03.2027. That one is online only for me, so no travel needed.

For context, both line up with current work in Cybersecurity, especially around incident readiness and cloud control reviews. Not writing a novel here, but yes, these are directly relevant and not random nice-to-haves.

Please confirm what you need from me next, budget code, manager note, whatever. Appreciate it.

Arjun Mehta</pre></div>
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
Subject: Emerging Technology Research Summit - attendance request

Hi team,

Can you approve attendance for the Emerging Technology Research Summit in Stockholm, 27.10.2026 to 29.10.2026? Elena Ionescu and Andrei Petrescu would be joining online, so no travel needed.

This is for Research and Development. A few of the agenda tracks seem pretty close to what we’re already investigating internally, and it would help to have two of us there so one can focus on the technical sessions while the other tracks the partnership and methods discussions. Slightly clunky explanation, I know, but the short version is: it’s relevant, and we’d actually use the material.

If approval is fine, please let me know whether you want one request per person or if this email is enough.

Best,
Elena</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops-approvals@granitemesh.com
From: thabo.mbeki@granitemesh.com
Subject: FW: summit approvals needed, one travel / one online

Hey,

Sending this before I forget again.

I need sign-off for two events tied to Engineering work.
- Embedded Systems Engineering Summit, Munich, 30.11.2026 to 02.12.2026 — on-site, just me, and I’ll need travel.
- Industrial Automation Forum, Osaka, 10.02.2027 to 12.02.2027 — online attendance for Thabo Mbeki, Aiko Tanaka, and Kabelo Ndlovu, so no travel needed there.

The first one makes sense because of the firmware and systems integration topics we’ve been wrestling with lately. The second is broader, but having three people split the sessions should give us better coverage without extra travel spend, which is probably the only sensible part of this email.

If there’s a form, link it. If not, please process it from this note.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internalrequests@eclipseharbor.com
From: mariana.costa@eclipseharbor.com
Subject: approval request for Sydney communications summit

Hello,

I’m requesting approval to attend the Corporate Communications Strategy Summit in Sydney from 13.10.2026 to 15.10.2026. This would be in-person attendance, and I’ll need travel arranged; it’s just me attending.

From the Communications side, the event looks useful for current planning around messaging consistency and leadership comms, especially as we head into next year’s campaigns. I don’t want to oversell it, but it does seem more practical than a lot of these things usually are.

Could you let me know the next step for booking and registration when you have a minute?

Thanks,
Mariana Costa</pre></div>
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
Subject: Re: attendance request for upcoming finance summits

Hi,

I want to put in an attendance request for two upcoming events.

First is Treasury Innovation &amp; Risk Forum in Hong Kong, 09.11.2026 to 11.11.2026. We would join online only, no travel needed. It would be me and Aiko Tanaka attending from the Finance Department.

Second is Global Financial Leadership Summit in Frankfurt, 08.03.2027 through 10.03.2027. That one is on-site, and I’ll need travel arranged since I would attend in person, just me.

The first one is useful for current treasury controls work, and the Frankfurt event is more leadership/strategy focused, so I’d like to keep both in the plan if possible. Sorry this is a bit blunt, sending between meetings.

Thanks,
Kenji Watanabe
Finance Department</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internal-approvals@opalhorizonstudio.com
From: isabella.martinez@opalhorizonstudio.com
Subject: Milan summit request

Hello,

Can you approve attendance for the Product Design Futures Summit in Milan, running 20.01.2027–22.01.2027?

This would be online for us, so no travel needed. I’d like to join together with Lucia Bianchi from Design. We’ve been tracking a few direction changes in product experience work, and this one looks pretty relevant, even if we only dial in for selected sessions.

If there’s a registration deadline coming up, please let me know and I’ll sort the rest fast. Appreciate it.

Best,
Isabella Martinez
Design</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@summittrailfreight.com
From: omar.elsayed@summittrailfreight.com
Subject: need approval - Doha summit

Hi team,

Requesting approval for the Global Logistics Transformation Summit in Doha, from 22.10.2026 to 24.10.2026. This one is on-site, not online, so travel will be needed.

The plan is for three of us to attend: me, Youssef Haddad, and Karim Mansour. We’re in Operations and want coverage across network planning, warehouse flow, and carrier coordination. Felt better to send one request instead of 3 seperate mails.

Reasonably sure this will help with some of the process cleanup we’ve been trying to push through lately, especially around handoff issues between teams. If approved, we’d need the usual flight/hotel support and registration handling.

Thanks,
Omar El-Sayed
Operations</pre></div>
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
Subject: FW: summit attendance request

Hello,

I’m sending over a request for two events I’d like us to cover.

1) Strategic Partnerships Growth Summit, Vienna, 01.12.2026 to 03.12.2026. I would attend online, just me, so no travel needed.

2) Market Expansion Leadership Forum, Sao Paulo, 15.02.2027 through 17.02.2027. This one is in-person and would require travel. Expected attendees are two people from Business Development.

The Vienna program looks useful for partner framework discussions, and the Sao Paulo event seems more relevant for direct expansion conversations. Not writing a huge essay here because I know these requests usually just need the facts first :) but both are tied to pipeline-building work for next year.

Please let me know if there’s a form I missed.

Thanks,
Anya Kovalenko
Business Development</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approval-desk@clearpathnetworks.com
From: diego.fernandez@clearpathnetworks.com
Subject: quick request - Enterprise IT Service Summit

Hey,

Can I get approval to attend the Enterprise IT Service Summit in Atlanta on 16.09.2026 to 18.09.2026? I’d be joining online only, so no travel needed, just me from IT Support.

Main reason is it looks useful for service desk workflow ideas and some practical sessions around enterprise support ops. If budget-wise it’s okay, I’d like to register before the price jumps again. Sorry for the quick note.

Thanks,
Diego Fernandez
IT Support</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: aya.nakamura@stellarcovegroup.com
Subject: need approval for Vancouver summit trip

Hi,

I want to put in a request to attend the Leadership Development &amp; Talent Summit in Vancouver from 24.11.2026 to 26.11.2026. This would be on-site, not online, and I’ll need travel arranged.

It would be me and Daniel Sato going from Human Resources. We’ve been talking about leadership pipeline work lately, so this one feels pretty relevant and not just a nice-to-have. If approved, could you also point us to the travel booking process? I dont want to miss the cheaper flights.

Please let me know what else you need from my side.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Approvals Team
From: rafael.silva@forgewaveindustries.com
Subject: couple summit requests, one online and one travel one

Hello,

Can you help me get approval for two upcoming events I’m planning around?

First is the Smart Manufacturing Engineering Forum in Detroit, running 05.01.2027 to 07.01.2027. I’d be attending online only for that one, so no travel needed, just me.

Second is the AI Systems &amp; Robotics Congress in Prague, 23.03.2027 through 25.03.2027. That one is in-person and would need travel. The group for Prague would be Rafael Silva, Petra Novak, and Luis Mendonca.

I’m in Engineering, and the mix actually makes sense for our current roadmap - the Detroit sessions are more easy to cover remotely, while Prague looks like the stronger networking/technical deep-dive event. Sorry this is in one note, trying to get ahead of calendars before things fill up.

If there’s a form I missed, send it over.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Conference Approval Desk
From: mila.jovanovic@crystalforgepharma.com
Subject: Basel summit attendance request

Hi team,

Sending this a bit quickly, but I’d like approval for the Quality Systems Leadership Summit in Basel, 14.10.2026–17.10.2026. This is an in-person event, so travel would be needed.

There would be 2 attendees from Quality Assurance. I think it’s worth it because a lot of the current discussion around quality systems leadership overlaps with work we’re already doing internally, especially on process consistency and cross-site alignment. Not writing a huge essay here, just flagging that it’s directly useful and not random conference tourism :)

If approved, I’d appreciate next steps on flights/hotel timing since October gets busy fast.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Training Approvals
From: tariq.rahman@glaciermintadvisors.com
Subject: online attendance ok? budgeting summit in Dec

Hello,

Requesting approval for me to join the Corporate Budgeting &amp; Planning Summit in Edinburgh from 02.12.2026 to 04.12.2026. I’d be attending virtually, so no travel is involved.

I’m with the Finance Department, and this one looks useful ahead of year-end planning cycles. Mostly asking now so I can block the time before meetings start stacking up all over those dates.

It would be just me.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Events Approval Mailbox
From: lucia.bianchi@everfieldcreative.com
Subject: FW: summit plans for next cycle

Hey,

I need sign-off for two different events and figured it was easier to send them together, even if that’s slightly chaotic.

1) Performance Marketing Leaders Summit, New York, 26.10.2026 to 28.10.2026. This one is in-person and needs travel. Attending would be Lucia Bianchi, Marco Conti, and Elena Russo.

2) Global Content Strategy Forum, Cape Town, 01.03.2027 to 03.03.2027. That one I’d join online, so no travel needed, only me.

From the Marketing side, the New York event seems better for the broader team because of the performance focus and the chance to compare channel strategy with peers face-to-face. The March forum feels more like something I can cover remotely and then share back notes after. So, not asking for travel on both - only the first one.

Sorry the formatting is a bit ugly. If budget needs these split into separate requests I can resend, but hoping this works as-is.

Grazie,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Ops
From: noah.mensah@pineforgecloud.com
Subject: quick approval ask - Customer Experience Operations Summit in Auckland

Hi,

Need to put in a request for the Customer Experience Operations Summit in Auckland, running 12.01.2027 to 14.01.2027. This one is on-site, not online, so I’ll need travel booked.

From Customer Success, I’m planning for me and Ama Serwah to attend. We’ve been dealing with a lot of scale issues on onboarding and support handoff lately, so this feels pretty useful and honestly pretty timely. Not saying it will magically fix things, but the sessions look close to the work we are already doing.

If approved, can you help start the travel process and whatever internal registration is needed? I know it’s a bit early, just trying not to leave it too late this time.

Thanks,
Noah Mensah
Customer Success</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Admin Approvals
From: ece.demir@harborlinelawtech.com
Subject: Re: summit attendance requests

Hello,

I need approval for two upcoming events relevant to my work in Legal.

First is the International Privacy &amp; Compliance Forum in Geneva, 29.09.2026 to 01.10.2026. I would join online only, so no travel needed there. That one would be just me.

Second is the Corporate Governance &amp; Compliance Summit in Abu Dhabi, from 18.02.2027 through 20.02.2027. That one is in-person and will require travel. For Abu Dhabi, the plan is for two attendees: myself and Melis Kaya.

Main reason is pretty straightforward: the Geneva forum is useful for keeping up with privacy developments, while the Abu Dhabi summit looks more practical for governance frameworks and compliance operating models we may need soon. Sorry, bit blunt, but that’s the gist.

Please let me know if you want these submitted separately or if one approval note covers both.

Best,
Ece Demir
Legal</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals
From: santiago.ruiz@redcedarcommerce.com
Subject: FW: joining Global Enterprise Sales Summit online

Hey,

Can you mark me down for the Global Enterprise Sales Summit in Madrid, 17.11.2026 to 19.11.2026? I’d attend virtually, so no travel needed and it would just be me.

I’m in Sales and the timing is good because Q4 deal cycles are getting weirdly enterprise-heavy for us. A few of the agenda topics seem directly related to account expansion and multi-market sales motions, which is why I want in. If there’s a cap or some budget code thing, just send it over and I’ll sort it.

Gracias,
Santiago Ruiz
Sales</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Learning Desk
From: fatima.zahra@nebularootanalytics.com
Subject: attendance request for two analytics summits

Hi team,

Sending this a bit messily before I forget — I’d like approval for two events tied to work in Data Science.

1) Data Intelligence Strategy Summit, Paris, 07.10.2026 to 09.10.2026. This would be in-person and I’ll need travel. We are planning for two attendees on that one.

2) Advanced Analytics &amp; Machine Learning Summit, Bengaluru, 09.02.2027 to 12.02.2027. I would attend online only, so no travel needed. Just me for that one.

Reason-wise, the Paris event looks more strategy and cross-functional, which is useful because some of our current discussions are not only model performance but how insights are operationalized. The Bengaluru summit seems more technical and easier to attend remotely, so virtual makes sense there.

If it helps for planning, the Paris request is for me and Youssef El Idrissi. I know this is a lot in one email and maybe should have been two, but hopefully it’s still workable.

Please let me know next steps when you can.

Best,
Fatima Zahra
Data Science</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Operations Support
From: petr.svoboda@ivystoneglobal.com
Subject: need approval + travel for Warsaw sourcing summit

Hi,

Please approve attendance for the Supplier Innovation &amp; Sourcing Summit in Warsaw, 19.01.2027 to 21.01.2027. This is an on-site event, so travel will be needed.

From Procurement, we want three people to go: me, Jana Kralova, and Tomas Dvorak. We’ve been reviewing supplier concentration and a few sourcing process bottlenecks, and this summit seems relevant enough to justify sending a small group. Also, having three of us there is better than one person coming back with half-notes and trying to retell everything badly later — you know how that goes.

If approval is fine, please advise on booking timing for Warsaw and whether there’s any cap on hotel rate. I can share attendee details again if needed, no problem.

Regards,
Petr Svoboda
Procurement</pre></div>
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
Subject: Re: summit approvals i need to put through

Hi,

Can you help me get attendance cleared for two events I need to cover from Product Management.

First is Product Strategy and Roadmap Summit in San Diego, 10.11.2026 to 12.11.2026. I’d join online, just me, so no travel needed there.

The second one is Global Product Leadership Summit in Copenhagen, 17.03.2027 through 19.03.2027. That one is on-site and I’ll need travel arranged. It would be two of us from the team: me and Daniel Cho.

The San Diego one is mostly for roadmap alignment, and the Copenhagen event looks more leadership-focused, so both are useful in different ways. Sorry this is a bit scrappy, trying to send before I jump into another call.

Please let me know if you need anything else from my side.

Thanks,
Mei Lin
Product Management</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr-requests@tidalnova.com
From: andrei.popescu@tidalnova.com
Subject: attendance request - Helsinki thing

Hello,

I want to register for the Innovation Pipeline Management Summit in Helsinki, running 06/10/2026 to 08/10/2026. I’ll be attending online only, just me, so there’s no travel piece to sort out.

This one is relevant for my work in Research and Development, mainly because a few of the sessions look close to what we’re doing around early-stage screening and handoff. Not writing a novel about it :) but it would be useful.

If there is a form I missed, send it over and I’ll fix it.

Best,
Andrei Popescu
Research and Development</pre></div>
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
Subject: FW: two summit requests for next cycle

Hi team,

Sending this a bit late, sorry.

I need approval for two upcoming conferences tied to Communications.

1) Global Public Affairs Summit, Washington, 03.11.2026 to 05.11.2026. This one is in-person and would require travel. We’re planning for two attendees: myself and Nadia El Amrani.

2) Corporate Communications Strategy Summit, Brisbane, 24.02.2027 to 26.02.2027. For this one I’d attend online, only me, so no travel needed.

The Washington event is the more urgent request because of booking lead time, and because having a second person there would help us split stakeholder sessions and notes. The Brisbane summit is more strategy-focused, and virtual access should be enough on that one.

Could you please put both through, and if budget sign-off is needed separately for the Washington trip, let me know who should receive it. Merci.

Best,
Salma Ben Youssef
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@greenquarryfoods.com
From: ivan.horvat@greenquarryfoods.com
Subject: need signoff for Rotterdam summit

Hi,

Please approve attendance for the Food Supply Chain Excellence Summit in Rotterdam, 13th of October 2026 through 15th of October 2026. This is an on-site event, so I’ll need travel arranged.

There would be two of us from Operations going: me and Petra Kovač. We think it makes sense to attend together since the agenda covers both supplier continuity and warehouse flow, and splitting sessions would probably get us more back from it. If approvals should go to finance after this, just forward it, no problem.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference-approvals@cobaltmeadow.com
From: linh.nguyen@cobaltmeadow.com
Subject: quick request for two engineering events

Hello,

I’m sending over a request for two summit attendances from Engineering.

The first is Platform Engineering World Summit in Seattle, 15.12.2026 to 17.12.2026. I would attend remotely for that one, only me, and no travel is needed.

The second is Distributed Systems Architecture Forum in Tallinn, 11.03.2027 to 13.03.2027. That one is in-person and needs travel support. Planned attendees are three people: me, Huy Tran, and Marcus Bell.

Reasonably speaking, Seattle is enough as an online event since I’m mostly after the platform talks and recordings. Tallinn feels more worth attending on-site because the architecture sessions usually end up in smaller discussions where the useful details come out afterward, not always in the slides. Also with three of us we can cover different tracks instead of trying to choose one lane all day.

Sorry if this note is a little messy — doing this between deploy checks.

Thanks,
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
Subject: quick approval needed - Clean Energy Partnerships Summit

Hi,

Can you please approve my attendance for the Clean Energy Partnerships Summit in Oslo, running 25.11.2026 to 27.11.2026. I’d be joining online, so no travel needed, just me.

I’m in Business Development, and this one looks useful for partner scouting and keeping tabs on who is teaming up with whom in the clean-energy space. Not writing a novel here, but it would definitely help with current pipeline conversations.

If there’s a form I missed, send it over and I’ll sort it.

Thanks,
Carlos Mendez
Business Development</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@blackreefsecurity.com
From: zara.ali@blackreefsecurity.com
Subject: summit attendance request - two upcoming security events

Hello,

I need approval for two upcoming events.

First is the Global Cyber Resilience Summit in Tel Aviv, 08.12.2026 to 10.12.2026. This one is on-site and I’ll need travel. The attendees would be me and Omar Haddad.

Second is the Identity Security Leadership Forum in Boston, 23.02.2027 through 25.02.2027. I’d attend that one online, no travel needed, and it would be just me.

For context, I’m with Cybersecurity, and both events line up pretty well with work we already have in motion around resilience planning and identity controls. The Tel Aviv summit is more valuable face-to-face, especially for vendor and peer discussions. The Boston forum being online is enough for what I need from it.

Can this be processed when you get a sec? I know it’s a bit early for February, but I’d rather get it in now than chase it later.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@alpenvistaag.com
From: gregor.muller@alpenvistaag.com
Subject: Re: approval for Strategic Finance Transformation Summit

Hi team,

Please put through an attendance approval for the Strategic Finance Transformation Summit in Luxembourg, 20.10.2026 - 22.10.2026.

This is in-person, so yes, travel is needed. We’d like three spots from the Finance Department: myself, Lena Schmid, and Tobias Keller.

Reasonably speaking, this summit is relevant to the finance transformation work already under discussion internally, especially around process harmonization and reporting structure changes. I don’t want to oversell it, but it should be useful, and frankly more useful than another generic webinar.

If there are budget caps or preferred booking windows, let me know before we lock anything. Also if only partial approval is possible, please say that upfront so we can decide who goes.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@brightshorehotels.com
From: nok.chaiya@brightshorehotels.com
Subject: request to join People Operations Leadership Summit

Hello,

Sending this over for approval before I forget again.

I’m requesting access for the People Operations Leadership Summit in Bangkok, from 14/01/2027 to 16/01/2027. We would attend online, so no travel needed. There are 2 attendees from Human Resources.

It’s relevant enough to our current people-ops planning, especially with staffing consistency and manager support topics coming up this quarter. I don’t have a grand speech for it, but it fits what we’re working on and should be practical.

Please confirm if this can be approved, or if you need the second attendee name added into a separate note. Sorry if that should already be here.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@ivorypixelstudio.com
From: ana.kovac@ivorypixelstudio.com
Subject: FW: summit approvals I need sorted

Hey,

I need approval for two design events.

1) Design Systems Innovation Summit, Copenhagen, 22.09.2026 to 24.09.2026. This is on-site, and I’ll need travel. That one is just me.

2) User Experience Research Forum, Portland, 02.03.2027 to 04.03.2027. We’d join online for that one, no travel needed. Attendees would be me and Petra Novak.

For context, I’m in Design, and the split actually makes sense: Copenhagen is the kind of thing worth being in the room for, especially if the sessions drift into implementation details and not just polished slides. The Portland forum can be covered well remotely, and having two of us there online means we can divide sessions and compare notes after.

Anyway, can this get approved when possible? If budgets are weird for the in-person piece, let me know before I start looking at options.

Thanks,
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
Subject: Need signoff for Johannesburg summit trip

Hi,

Can you please approve attendance for the Mobility Market Growth Summit in Johannesburg, running 27.10.2026 to 29.10.2026.

This one is on-site, not online, so I’ll need travel arranged. It would be me plus Ama Kusi attending from Sales. We’ve been looking at a few expansion conversations in that region, so it makes sense for us to be there in person and not just catch notes after.

I know it’s a bit early maybe, but flights into Johannesburg can get annoying/pricey if left too late. If approved, please let me know the next step for booking.

Thanks,
Kwame Boateng
Sales</pre></div>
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
Subject: Re: two summit requests for next cycle

Hello,

I need approval for two different events, sorry for putting both in one note but seemed easier.

First is the IT Operations and Support Summit in Budapest, 18.11.2026–20.11.2026. I’d attend online only, just me, so no travel needed there.

Second one is the Enterprise Service Desk Forum in Denver from 09.03.2027 to 11.03.2027. That would be in person and would require travel. The group for Denver would be me, Tomasz Zieliński, and Karolina Maj.

I’m in IT Support, and the Budapest event is mainly useful for current tooling/process updates, while Denver looks more practical for broader service desk benchmarking and sessions we can bring back to the team. If there are separate forms for virtual vs travel requests, send them over and I’ll fill them out, no problem.

Best,
Emilia Nowak
IT Support</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning@violetbridgefashion.com
From: farah.hassan@violetbridgefashion.com
Subject: quick approval needed - Milan summit

Hi team,

Can someone approve my attendance for the Retail Brand Experience Summit in Milan, 04.11.2026 through 06.11.2026? I’ll be joining virtually, so no travel needed, just me attending from Marketing.

I think it’s relevant for a few campaign planning ideas we’re already circling around for next season, especially around in-store storytelling and customer journey stuff. If there’s any issue with registering for the online pass instead of the full event, pls let me know before I do anything wrong.

Thanks,
Farah Hassan
Marketing</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@harborstonemarine.com
From: joao.pereira@harborstonemarine.com
Subject: Summit attendance approvals needed (Lisbon + Panama City)

Hello,

Sending this before I forget again.

I’d like approval for two upcoming events. The first is the Maritime Operations Leadership Summit in Lisbon, 16.12.2026 to 18.12.2026. That one is on-site and I’ll need travel arranged. Attendance would be for me and Inês Matos.

The second is the Global Logistics Transformation Summit in Panama City, 16.03.2027 through 18.03.2027. For that event I’d be joining online only, just me, so no travel needed.

From the Operations side, the Lisbon summit is the more immediate one for us because of the leadership and port-ops angle, while the Panama City event still looks worthwhile even virtually, mainly for the transformation sessions and market updates. If budget approvals are split by quarter, please process whichever one needs action first and tell me if the other should wait. Obrigado.

Best regards,
João Pereira
Operations</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@cloudcanyoncrm.com
From: mina.park@cloudcanyoncrm.com
Subject: FW: Seoul event attendance request

Hi,

Need approval for the Client Success Innovation Summit in Seoul, 06.10.2026 to 08.10.2026.

This is in person, so travel will be needed. The attendees would be me, Jisoo Han, and Daniel Cho from Customer Success. We’ve been talking for a while about improving renewal playbooks and escalation handling, and this summit looks pretty aligned with that, even if conference stuff can be a bit fluffy sometimes honestly.

If approved, can we move quickly on the booking side? Seoul in October usually fills up fast around bigger business events, and I’d rather not end up with weird flight times because we waited too long. Also, if there’s a cap on hotel rate, send it over so we don’t have to redo everything later.

Thanks,
Mina Park
Customer Success</pre></div>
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
