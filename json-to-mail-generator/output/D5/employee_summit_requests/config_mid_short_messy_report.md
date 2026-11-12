# Dataset Report

- Cases: **77**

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
| `e_length` | `2` |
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
Subject: need approval for a couple summit things

Hi,

Can you please approve attendance for the AI Systems &amp; Robotics Congress in Berlin, 14.10.2026 to 16.10.2026. This one is on-site, and it would be me plus Tunde Balogun, so we’ll need travel booked.

Also asking for signoff for the Cloud Infrastructure Strategy Forum in Singapore, 08.01.2027 to 10.01.2027. I’d join that one online, just me, so no travel needed. I’m in Engineering and both are pretty relevant, esp. the first one.

thanks,
Amina</pre></div>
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
Subject: Zurich summit approval

Hello,

I need approval for the Global Financial Leadership Summit in Zurich, running 21.11.2026 through 24.11.2026. It’s in-person and I’ll need travel arranged; attendance would be just me.

I’m with the Finance Department and this one would be useful for next year planning + leadership benchmarking, so seems worth it. Please let me know if there’s some form I forgot, possible I missed one.

Regards,
Hiro Tanaka</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: manager@northharbormedia.co
From: sofia.petrov@northharbormedia.co
Subject: Re: summit attendance requests

Hey,

Putting in two requests from Marketing.

First is the Digital Brand Innovation Summit in Barcelona, 03.12.2026 to 05.12.2026. We’d attend online only, no travel needed, and the group would be me, Elena Markovic, and Lucas Reed.

Second is the Global Content Strategy Forum in Toronto, 17.02.2027 to 19.02.2027. That one is on-site and would just be me, so I’d need travel for it.

The Barcelona one is more team learning, Toronto is more specific to content planning. Sorry this is a bit bare-bones.

Best,
Sofia</pre></div>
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
Subject: request to join Amsterdam summit online

Hi team,

Could you approve attendance for the Workforce Culture &amp; Talent Summit in Amsterdam, from 28.09.2026 to 30.09.2026? This would be online rather than on-site, so no travel needed, and there would be 2 of us joining.

From Human Resources side, it lines up pretty well with some culture work we’re already doing, so I’d rather not miss it. If you need names added later I can send them over, no problem.

Thanks,
Mateo Alvarez</pre></div>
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
Subject: FW: attendance approval needed

Hi,

I want to get approval for two events tied to Product Management.

1) Global Product Leadership Summit, London, 12.11.2026 to 14.11.2026 — in-person, just me attending, and I’ll need travel.
2) Customer Experience Design Forum, Melbourne, 09.03.2027 to 11.03.2027 — online attendance, no travel needed, for me and Kavya Menon.

The London one is more immediate for roadmap leadership stuff; Melbourne is useful too but easier since it’s virtual. Hopefully this can be cleared early because calendars get messy fast.

Thanks,
Priya</pre></div>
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
Subject: need signoff for International Contract Management Forum

Hi,

Can you put me down for the International Contract Management Forum in Casablanca, 30.09.2026 to 02.10.2026. I’d join online, so no travel needed, just me. I’m in Legal and it lines up pretty well with a few contract workflow issues we keep bumping into, so it should be useful.

Please approve it when you get a sec.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@opalstreaminsights.com
From: katarzyna.zielinska@opalstreaminsights.com
Subject: FW: summit attendance request

Hello,

I need approval for two upcoming events. First is the Predictive Analytics Leadership Summit in Dublin, 01.12.2026–03.12.2026, on-site. That one would be for me and Marek Nowak, so yes, we’ll need travel.

Second is the Data Intelligence Strategy Summit in Montreal, 03.03.2027 to 05.03.2027. I would attend that one online, just me, no travel involved.

These are both relevant for current roadmap work in Data Science, even if Montreal is more strategy-level than hands-on. Please process both together if easier.

Thanks,
Katarzyna Zielinska</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandapprovals@ridgepointretail.com
From: tomas.rojas@ridgepointretail.com
Subject: Re: Santiago summit

Hey,

Sending this late, sorry — can we get approval for the Retail Sourcing and Vendor Summit in Santiago, from 12.01.2027 through 14.01.2027? It’s in person, and the two attending would be me and Camila Fuentes, so we’ll need travel booked.

This one makes sense for current supplier reviews in Procurement, and I’d rather not miss the registration window over admin stuff.

Thanks,
Tomás Rojas</pre></div>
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
Subject: attendance approvals for two research summits

Hi team,

I’m requesting approval for two events.

1) Biotech Innovation Research Summit, Boston, 21.10.2026 to 23.10.2026 — I’d attend online, just me, no travel needed.
2) Emerging Technology Research Summit, Vienna, 25.02.2027 to 27.02.2027 — on-site attendance for me and Kenji Sato, so travel will be needed there.

Both are relevant to Research and Development, though in slightly different ways. Boston is closer to current biotech work, while Vienna looks broader but still useful for planning next-cycle projects.

Please let me know if you need anything else from my side. どうぞよろしくお願いします,
Aiko Yamamoto</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@graniteecho.com
From: petar.dimitrov@graniteecho.com
Subject: quick approval ask - Athens

Hi,

I want to attend the Media Relations Leadership Summit in Athens on 13.11.2026 to 15.11.2026. I’d be joining virtually, no travel needed, just me.

It’s useful for some Communications planning we’ve got coming up, or at least it should be. Can you approve when possible?

Best,
Petar Dimitrov</pre></div>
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
Subject: Need approval for Platform Product Strategy Summit in Rome

Hi,

Can you approve attendance for the Platform Product Strategy Summit in Rome, 07.01.2027 to 09.01.2027? This one is on-site, so I’ll need travel booked.

From Product Management, it would be me, Luca Bianchi, and Sofia Conti going. We want to align on roadmap stuff for Q1/Q2 and honestly it’s more useful in person than dialling in.

Please let me know what you need from me to move it along.

Thanks,
Valentina Rossi</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@byteharvest.io
From: rohan.kapoor@byteharvest.io
Subject: Re: summit attendance approvals

Hey,

Need sign-off for two events.

First: Software Architecture Leadership Forum, Austin, 28.10.2026–30.10.2026. I’ll attend online, just me, so no travel needed there.

Second: Platform Engineering World Summit in Zurich from 01.03.2027 to 03.03.2027. That one is in-person and I’ll need travel. Two of us from Engineering are planning to join.

The first one is mainly for keeping up with architecture direction, the Zurich one is more hands-on and worth being there live, imo.

Can this be approved when you get a sec?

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandapprovals@frostlineventures.com
From: helena.svensson@frostlineventures.com
Subject: Investor Relations and Finance Summit approval

Hello,

I’m sending this through to request approval for the Investor Relations and Finance Summit in Stockholm, running 15.10.2026 through 17.10.2026. This is an in-person event, so travel will be needed.

From the Finance Department, Anders Nilsson and I would attend. It should be useful for current investor comms planning and benchmarking, so I’d prefer not to miss the registration window.

Please process when possible. Takk.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: manager@terranovaagritech.com
From: samir.gupta@terranovaagritech.com
Subject: quick approval needed - Agritech Partnerships Summit

Hi,

Requesting approval for me to attend the Agritech Partnerships Summit online from 17.11.2026 to 19.11.2026. It’s listed in Nairobi, but I’d be joining virtually, so no travel needed.

I’m in Business Development and this is relevant for partner conversations already in progress, so it would help a bit. Just me attending.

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
Subject: FW: attendance request for upcoming forums

Hello,

I need approval for two upcoming events.

For the Hospitality Talent Strategy Forum in Miami, 08.12.2026 to 10.12.2026, this would be in-person and travel is needed. The attendees would be me, Elena Morales, and Jason Reed from Human Resources.

Also requesting approval for the People Operations Leadership Summit in Dublin on 18.03.2027–20.03.2027. I’d attend that one online, just me, so no travel needed.

The Miami event is more collaborative and probably better face-to-face; Dublin works fine virtually. Sorry, bit of a stacked request.

Regards,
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
Subject: need signoff - Network Security Operations Summit

Hi,

Can you put me down for the Network Security Operations Summit in Taipei, 22.10.2026 to 24.10.2026. This one is online, so no travel needed. From Cybersecurity, it would be me and Linh Tran attending.

Feels useful for the team because the sessions line up pretty closely with our current monitoring work, so I&#39;d rather not miss it if budget is still open.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@sunspangoods.com
From: amara.ncube@sunspangoods.com
Subject: approval pls for Lagos summit

Hello team,

I&#39;d like approval to attend the Consumer Brand Growth Summit in Lagos from 26.11.2026 to 28.11.2026. This would be in-person, just me, and I&#39;ll need travel arranged.

I&#39;m in Marketing and I think it could be worth it for next year&#39;s campaign planning, though I know it&#39;s a bit early. If approved, I can sort the rest quickly.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@stonebranchmanufacturing.com
From: marek.kowalski@stonebranchmanufacturing.com
Subject: FW: summit attendance request, 2 items

Hi,

Sending this a bit rough, sorry. I need approval for two events for Operations.

First is Manufacturing Operations Excellence Summit, Katowice, 05.11.2026-07.11.2026, online only, no travel. That would be me plus Tomasz Nowak.

Second one is Operational Excellence World Summit in Houston, 10.02.2027 to 12.02.2027, in-person, just me, and I will need travel for that one.

The first is more for team sharing, the Houston one is more strategic if we&#39;re okay on cost.

Thanks,
Marek</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: learning@emberleafinteriors.com
From: ines.ferreira@emberleafinteriors.com
Subject: Re: summit request

Hi,

Requesting approval for me to join the Interior Design Innovation Summit in Barcelona, running 19.01.2027 through 21.01.2027. It&#39;s online, so no travel needed.

From the Design side, I think the material should be pretty relevant to current concept work, especially trend forecasting and finishes. Nothing too dramatic, I just want to secure the spot before it fills up.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@northcovehealth.com
From: yara.khoury@northcovehealth.com
Subject: summit approvals needed - Dubai + Manchester

Hello,

I need signoff for two upcoming events for Customer Success.

1) Patient Experience Leadership Summit, Dubai, 06.10.2026 to 08.10.2026. This is in-person and will require travel. Attendees would be me and Rami Haddad.

2) Customer Retention Leadership Summit, Manchester, 09.03.2027-11.03.2027. This one is virtual, no travel, and just me.

The Dubai event is the more urgent ask. The Manchester one is lighter logistically, obviously. Let me know if you need cost details or if this should go somewhere else bc I may have the wrong inbox.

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
Subject: Need sign-off for Telecom Revenue Acceleration Summit

Hi,

Can you approve attendance for the Telecom Revenue Acceleration Summit in Johannesburg, 11.11.2026 to 13.11.2026. This is for Sales and it would be me, Thando Maseko, and Lerato Khumalo going. It&#39;s on-site, not online, so yes I’ll need travel sorted for the 3 of us.

It should be useful for pipeline and partner stuff next quarter, so seems worth it tbh. Please process when you can.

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
Subject: Re: Cloud Support and Reliability Forum approval

Hello,

I want approval to join the Cloud Support and Reliability Forum in Istanbul from 23/09/2026 to 25/09/2026. It will be online only, so no travel needed, just me attending from IT Support.

A few of the sessions look directly relevant to our ticket escalation and uptime support work, so I’d like to sit in if that’s okay. Please let me know.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@brightreefmobility.com
From: javier.ortega@brightreefmobility.com
Subject: two summit requests, pls review

Hi team,

Need approval for two events.

First one is Autonomous Mobility Engineering Summit in Stuttgart, 02.12.2026 to 04.12.2026. That one is in-person and I’ll need travel. Attendees would be me and Marta Ruiz.

Second is Embedded Systems Engineering Summit in Taipei, 11.03.2027 through 13.03.2027. That one is online, so no travel, just me dialing in.

Both are relevant for Engineering planning next cycle, esp. the Stuttgart one. Sorry bit blunt here, sending this fast before another meeting.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internalapprovals@truepointadvisory.com
From: soraya.haddad@truepointadvisory.com
Subject: Approval request - Paris summit

Hi,

Please approve attendance for the International Arbitration and Compliance Summit in Paris, running 14.01.2027 to 16.01.2027. This is for Legal, and it would be two of us attending on-site: me and Rania Benyoussef. We’ll need travel arrangements.

The agenda appears pretty close to the cross-border compliance matters we’ve been handling lately, so it makes sense to go, even if the timing is a bit annoying. Let me know if anything else is needed.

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

I need clearance for two events.

1) Machine Learning Infrastructure Summit, Tokyo, 20.10.2026 to 22.10.2026. This one is online, no travel needed, just me.
2) Predictive Analytics Leadership Summit, London, 22.03.2027 - 24.03.2027. This one is in-person and I’ll need travel for three attendees from Data Science: me, Yuki Sato, and Kenji Morita.

The London program looks more strategic than technical, which is why I think sending a small group makes sense. If budget is tight, approve Tokyo first at least.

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
Subject: quick ok for Global Procurement Transformation Summit

Hi,

Can you please sign off my attendance for the Global Procurement Transformation Summit in Hamburg, 27.11.2026 to 29.11.2026. It’s online for me, so no travel needed, just me attending from Procurement.

I want to sit in mainly for supplier process updates and whatever useful benchmark bits come out of it. Should be pretty relevant to the team.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travel-approvals@moonfieldmaterials.com
From: nicolas.dupont@moonfieldmaterials.com
Subject: Re: summit attendance + travel request

Hello,

Need approval for two events, pls.

First one is the Advanced Materials Innovation Summit, Lyon, 18.11.2026-20.11.2026. This one is on-site and I’ll need travel. Attendees would be Nicolas Dupont and Claire Moreau from Research and Development.

Second is the Innovation Pipeline Management Summit in Vancouver, from 17.02.2027 to 19.02.2027. I would join that one online, no travel needed, only me.

The Lyon event is the more urgent one because of booking prices etc. Vancouver is mainly for portfolio/process discussions, useful but simpler logistically.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: internal.requests@wildfernmedia.com
From: alina.stoica@wildfernmedia.com
Subject: Bucharest summit request

Hi team,

I need approval for the Strategic Media Communications Summit in Bucharest, 07.10.2026 to 09.10.2026. This is an in-person event and I’ll need travel arranged. It would be 2 of us from Communications going.

Reasonably sure it will help with campaign messaging alignment and media response planning, so I’d like to lock it in now before rates jump. Sorry for the blunt note, sending this between calls.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@coppertrailsoftware.com
From: rahul.iyer@coppertrailsoftware.com
Subject: FW: product summit approvals needed

Hey,

Can someone clear these two for me.

1) Enterprise Product Leadership Forum, Bengaluru, 30.11.2026-02.12.2026. I’d attend online, no travel needed, just me from Product Management.

2) Platform Product Strategy Summit, Berlin, 04.03.2027-06.03.2027. That one is on-site and will need travel. Going would be Rahul Iyer and Meera Nandakumar.

The Berlin one is probably more hands-on for roadmap/platform discussions, so that’s the one I care about more tbh. But both make sense.

Thanks,
Rahul</pre></div>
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
Subject: attendance request - Energy Finance Leadership Summit

Hello,

Requesting approval for the Energy Finance Leadership Summit in Abu Dhabi, 21.01.2027 through 23.01.2027. We would attend online only, so no travel needed. From the Finance Department it would be Sara Alami, Omar Haddad, and Leila Mansouri.

This should be useful for market outlook and financing conversations going into planning season, so I’d prefer to have the three passes confirmed early if possible.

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
Subject: quick ask - Venture Growth and Partnerships Summit

Hi,

Can you approve my attendance for the Venture Growth and Partnerships Summit in Warsaw, 15.10.2026 to 17.10.2026. This would be on-site, not online, and I’ll need travel arranged. It’s just me from Business Development.

Feels useful for partner pipeline stuff and market chats, so I’d like to go if budget is okay. Sorry, sending this a bit fast.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@riverskyeducation.com
From: ji.eun.kim@riverskyeducation.com
Subject: Re: summit attendance approvals needed

Hello,

I need approval for two upcoming events. First is the Education Workforce Leadership Summit in Seoul from 09.11.2026 to 11.11.2026, and we’ll join online only, so no travel needed. That one would be for me and Min-seo Park.

Second is the Leadership Development &amp; Talent Summit in Auckland, 11.02.2027 to 13.02.2027. That one is in person and I’d need travel for myself.

Both are relevant to Human Resources planning for next year, esp. leadership development. Please process when you can.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@blueorbittravel.com
From: daniela.paredes@blueorbittravel.com
Subject: FW: Lima summit request

Hi team,

Putting this through before I forget — I’d like approval for the Travel Brand Innovation Summit in Lima, running 03.12.2026 through 05.12.2026. It’s on-site, so travel will be needed. Two of us from Marketing would attend: Daniela Paredes and Sofía Rojas.

I think it could help with campaign ideas and brand partnerships for next season, though we can keep it lean on costs. Gracias,

Daniela Paredes</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference-requests@graniteveilsecurity.com
From: khalid.mansour@graniteveilsecurity.com
Subject: need signoff for 2 cyber events

Hi,

Need approval on two summit attendances.

1) Security Operations Center Summit, Riyadh, 28.09.2026 to 30.09.2026. I’ll attend online, no travel needed, just me from Cybersecurity.

2) Global Cyber Resilience Summit, Amsterdam, 02.03.2027 to 04.03.2027. This one is in person and travel is needed. Planned attendees are Khalid Mansour and Omar Al-Harbi.

The first is easy, the second is probly more budget-sensitive, but useful enough to ask now. Thanks.

Khalid</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@pinecrestpharma.com
From: milena.vukovic@pinecrestpharma.com
Subject: Basel summit attendance request

Hello,

Requesting approval for me to attend the Pharmaceutical Operations Excellence Summit in Basel from 12.11.2026 to 14.11.2026. This is an in-person event, so I’ll need travel support; no one else from Operations is included, just me.

I know this is a bit early maybe, but I’d rather get it booked before prices jump. It should be worthwhile for process benchmarking and ops contacts.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@verdantroutecargo.com
From: hassan.jalloh@verdantroutecargo.com
Subject: quick ok for Freight Sales Strategy Summit

Hi,

Can you approve attendance for the Freight Sales Strategy Summit in Nairobi, 13.01.2027 to 15.01.2027? This one is online, so no travel needed. It would be me and Mariama Conteh joining from Sales.

Feels useful for pipeline planning and regional freight deals, so I’d rather lock it in now before calendars get ugly. pls confirm when you can.

Thanks,
Hassan Jalloh</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peopleops@lumenframecreative.com
From: olga.markova@lumenframecreative.com
Subject: FW: summit approvals needed

Hello,

Need approval for two upcoming events from Design.

First is the Visual Identity Leadership Summit, Prague, 21.10.2026–23.10.2026. That one is in-person/on-site, and I’ll need travel. Three of us plan to attend: Olga Markova, Petra Nováková, and Milan Král. It makes sense since we’re reworking brand governance anyway.

Second is the Design Systems Innovation Summit in San Francisco, 24.03.2027–26.03.2027, but I’d join online, just me, so no travel needed there.

Can this be cleared this week? trying to sort things before it becomes a whole mess.

Best,
Olga Markova</pre></div>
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
Subject: Need ok for Dubai summit trip

Hi,

Can you approve attendance for the International Revenue Growth Summit in Dubai, 19.10.2026 to 21.10.2026. This would be in-person, and from Sales we want to send Luca Moretti, Giulia Conti, and Karim Haddad, so travel will be needed for all three.

I think it would be useful for pipeline planning and partner meetings, though I know it&#39;s still a bit early. If anything else is needed from me, send it over.

Thanks,
Luca Moretti</pre></div>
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
Subject: Re: summit attendance requests

Hello,

I need approval for two events. First is the Operational Excellence World Summit in Tokyo, running 07.12.2026 to 09.12.2026. I would join that online, so no travel needed, just me.

Second is the Supply Chain Resilience Forum in Chicago on 25.01.2027 through 27.01.2027. That one is on-site and would require travel. The plan is for 2 people from Operations to attend.

The timing for both is relevant to planning work next cycle, so I&#39;d like to get this moving now if possible. Thanks.

Best,
Yuki Sato</pre></div>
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

Please put me down for the Corporate Governance &amp; Compliance Summit in Brussels, 15.09.2026 to 17.09.2026. I will attend virtually/online, so no travel is required and it&#39;s just me from Legal.

Would like approval when convenient. It lines up pretty well with some policy review work on my side, more or less.

Regards,
Nandi Dlamini</pre></div>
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
Subject: FW: two summit requests for next cycle

Hey,

Sending this a bit rough, sorry. I need approval for two events tied to Customer Success planning.

1) Customer Retention Leadership Summit, Lisbon, 04.11.2026 to 06.11.2026, in-person/on-site. Travel needed. Attendees would be Camila Rocha and Fernanda Alves.

2) Service Experience Innovation Forum, Mexico City, 22.02.2027 to 24.02.2027, online only. No travel needed, just me for that one.

Main reason is keeping up with retention and service trends before Q1 work gets locked. Let me know if I should file anything else because I may have missed a form here.

Thanks,
Camila</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@auroragrid.ai
From: jakub.novak@auroragrid.ai
Subject: Seoul ML summit - approval needed

Hi,

Requesting approval for the Advanced Analytics &amp; Machine Learning Summit in Seoul, from 11.01.2027 to 14.01.2027. This is an in-person event, so I’ll need travel arranged. We are planning for 3 attendees from Data Science.

Feels like a good one for model ops and applied ML exposure, even if the agenda is probably over-marketed a bit :) If approved, I can sort the rest fast.

Thanks,
Jakub Novak</pre></div>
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

Can you put me down for the Strategic Sourcing Leadership Forum in Copenhagen, 06.10.2026 to 08.10.2026? I’d be joining online, so no travel needed, just me.

I’m in Procurement and the sessions look close enough to our supplier planning work that it seems worth attending. If there’s a form I forgot, send it over.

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
Subject: Re: summit approvals needed

Hello,

Need approval for two events from Cybersecurity.

First one is the Cyber Defense &amp; Risk Summit in San Francisco, running 18.11.2026–20.11.2026. This would be on-site, and I’ll need travel. It would be Arjun Mehta and Neha Batra attending.

Also requesting access for the Secure Cloud Architecture Forum in Dublin, 16.03.2027 to 18.03.2027. That one is online, no travel needed, just me.

The first is more urgent because of flights etc. Please process when you can, thanks.

-Arjun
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
Subject: attendance request - Emerging Technology Research Summit

Hi team,

Could you approve attendance for the Emerging Technology Research Summit in Stockholm on 27.10.2026 through 29.10.2026? We’d be joining online, no travel needed. Two from Research and Development would attend: Elena Ionescu and Andrei Popa.

It lines up pretty well with the exploratory work we’ve got underway, so I think it would be useful, even if only for the panel sessions and networking rooms. Sorry this is a bit blunt, long morning.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@granitemesh.com
From: thabo.mbeki@granitemesh.com
Subject: FW: summit bookings / Engineering

Hey,

Please sort approval for 2 events from Engineering.

1) Embedded Systems Engineering Summit, Munich, 30.11.2026 to 02.12.2026. I’ll attend on-site and I’ll need travel. Just me for that one.

2) Industrial Automation Forum, Osaka, 10.02.2027 - 12.02.2027. This one is online, no travel needed. Three attending: Thabo Mbeki, Sipho Dlamini, and Lerato Nkosi.

The Osaka one can be handled later, but Munich probably needs a quicker yes/no because of booking windows. Thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr-approvals@eclipseharbor.com
From: mariana.costa@eclipseharbor.com
Subject: need sign-off for Corporate Communications Strategy Summit

Hi,

Requesting approval for me to attend the Corporate Communications Strategy Summit in Sydney from 13.10.2026 to 15.10.2026. This one is in-person, and I’ll need travel.

I’m with Communications, and it’s relevant enough to our planning for next year that I’d rather not miss it. Just me attending. If budget is tight, I can keep the trip lean, no problem.

Best,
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
Subject: Re: request for summit attendance approvals

Hello,

I need approval for two upcoming events. For the Treasury Innovation &amp; Risk Forum in Hong Kong, 09.11.2026 to 11.11.2026, we would join online only, so no travel needed. It would be me and Aiko Tanaka attending from the Finance Department.

Also requesting approval for the Global Financial Leadership Summit in Frankfurt, 08.03.2027 to 10.03.2027. That one is in-person/on-site and I’ll need travel. Just me for that.

These are both relevant to current treasury planning work, especially the Frankfurt one. Thanks, and sorry for sending both in one note.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@opalhorizonstudio.com
From: isabella.martinez@opalhorizonstudio.com
Subject: Product Design Futures Summit approval

Hi team,

Can you please approve attendance for the Product Design Futures Summit in Milan, running 20/01/2027 through 22/01/2027? We’d be attending online, no travel needed. It would be two of us from Design.

I think it’s worth joining since the sessions look aligned with our upcoming product refresh work, though I haven’t gone through every track yet. If all good, I’ll handle registration right after. Thanks!!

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@summittrailfreight.com
From: omar.elsayed@summittrailfreight.com
Subject: need approval - Doha summit

Hi,

Please approve attendance for the Global Logistics Transformation Summit in Doha, 22 Oct 2026 to 24 Oct 2026. This one is in-person/on-site, and I’ll need travel booked. The attendees would be Omar El-Sayed, Layla Hassan, and Karim Nasser from Operations.

We want to attend because a few panels seem directly tied to network efficiency and warehouse coordination. Sorry this is a bit last minute-ish, but if approved soon I can start the travel request flow.

Thanks,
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
Subject: FW: Summit attendance request

Hello,

Sending one combined request here. First is the Strategic Partnerships Growth Summit in Vienna, 01.12.2026 to 03.12.2026. I would attend virtually/online, no travel needed, just me from Business Development.

Second is the Market Expansion Leadership Forum in Sao Paulo, from 15.02.2027 until 17.02.2027. That one is in-person and I’ll need travel. Two people would go.

Both are useful for current partner pipeline discussions and next-year expansion planning, so I’d like to lock this in early if possible. Please let me know if you need anything else from me.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@clearpathnetworks.com
From: diego.fernandez@clearpathnetworks.com
Subject: quick approval request for IT summit

Hey,

Could I get approval to attend the Enterprise IT Service Summit in Atlanta, 16.09.2026 through 18.09.2026? I’d be joining online only, so no travel needed, and it’s just me from IT Support.

Main reason is to pick up a few ideas around service desk ops and incident handling. Seems pretty relevant to what we’ve been fixing lately. Thanks, appreciate it.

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
Subject: Need okay for Vancouver summit

Hi,

Putting in a request for the Leadership Development &amp; Talent Summit in Vancouver, 24.11.2026 to 26.11.2026. This one is on-site, not online, so I’ll need travel arranged. From Human Resources, it would be me and Daniel Sato attending.

Feels useful for succession planning stuff we keep talking about, so please approve when you can. thx.

Aya Nakamura</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@forgewaveindustries.com
From: rafael.silva@forgewaveindustries.com
Subject: summit attendance req - Jan + Mar

Hey,

Need this logged/approved.

For Engineering, I want to join the Smart Manufacturing Engineering Forum in Detroit from 05.01.2027 to 07.01.2027. I’d attend online, so no travel needed, just me.

Also asking for the AI Systems &amp; Robotics Congress in Prague, 23.03.2027 to 25.03.2027. That one is in-person and I’ll need travel. Group would be Rafael Silva, Mateus Costa, and Elena Petrov. It lines up pretty well with current automation work, more or less.

Can someone confirm both? thanks.

Rafael Silva</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@crystalforgepharma.com
From: mila.jovanovic@crystalforgepharma.com
Subject: Basel trip approval pls

Hello,

Requesting approval for the Quality Systems Leadership Summit in Basel, running 14.10.2026 through 17.10.2026. This is in-person, and travel will be needed. From Quality Assurance, it would be 2 of us going.

I know it’s a bit early maybe, but the sessions look relevant to site quality alignment. Please let me know what else you need.

Best,
Mila Jovanovic</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@glaciermintadvisors.com
From: tariq.rahman@glaciermintadvisors.com
Subject: Re: approval for budgeting summit

Hi team,

Can you approve my attendance for the Corporate Budgeting &amp; Planning Summit in Edinburgh, 02.12.2026 to 04.12.2026? I’d be joining virtually/online, so no travel needed, just me from Finance Department.

Should be useful ahead of next planning cycle. Please mark it through if fine.

Thanks,
Tariq Rahman</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@everfieldcreative.com
From: lucia.bianchi@everfieldcreative.com
Subject: Need signoff for two marketing events

Hey,

Sending this a bit messy, sorry. From Marketing, I need approval for two events.

First is the Performance Marketing Leaders Summit in New York, 26.10.2026 to 28.10.2026. That one is in-person/on-site and I’ll need travel. Attendees would be Lucia Bianchi, Marco Bellini, and Sofia Romano.

Second is the Global Content Strategy Forum in Cape Town from 01.03.2027 to 03.03.2027. I’d attend online for that one, no travel needed, just me.

The first is probably more urgent because of booking costs etc. Can this get cleared soon? Gracias.

Lucia</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@pineforgecloud.com
From: noah.mensah@pineforgecloud.com
Subject: need ok for Customer Experience Operations Summit

Hi,

Can you approve attendance for the Customer Experience Operations Summit in Auckland, 12.01.2027 to 14.01.2027? This one is on-site, so I’ll need travel booked. It would be me and Priya Nair from Customer Success going.

Feels useful for the team since a lot of the sessions are around support ops and retention workflows. Sorry, bit blunt here, just trying to get this in before calendars fill up.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandevents@harborlinelawtech.com
From: ece.demir@harborlinelawtech.com
Subject: Re: summit approvals needed

Hello,

I need approval for two events. First is the International Privacy &amp; Compliance Forum in Geneva, running 29.09.2026 through 01.10.2026. I’d join that online, so no travel needed, just me.

Second is the Corporate Governance &amp; Compliance Summit in Abu Dhabi on 18.02.2027 to 20.02.2027. That one is in-person and will need travel arrangements. The attendees would be me and Murat Aydin.

Both are relevant to Legal, especially with the compliance updates expected there. Please process when you can.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: manager@redcedarcommerce.com
From: santiago.ruiz@redcedarcommerce.com
Subject: quick approval - Global Enterprise Sales Summit

Hey,

Can I get the go-ahead for the Global Enterprise Sales Summit in Madrid, 17.11.2026 to 19.11.2026? I’d attend online only, no travel needed, just me from Sales.

Looks worth it for enterprise pipeline stuff and partner sales convos. Let me know, thanks.

Santiago</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: events@nebularootanalytics.com
From: fatima.zahra@nebularootanalytics.com
Subject: FW: attendance request for upcoming summits

Hi team,

Putting this through a bit late, sorry. I’m requesting approval for two summits.

1) Data Intelligence Strategy Summit, Paris, 07.10.2026 to 09.10.2026. This is in-person, and I’ll need travel. The plan is for me and Youssef El Idrissi to attend from Data Science.

2) Advanced Analytics &amp; Machine Learning Summit, Bengaluru, 09.02.2027 to 12.02.2027. I would join that one virtually, no travel needed, just me.

Main reason is to keep up with practical strategy work and newer ML deployment discussions, not just theory. If budget is tight, the Paris one is probably the higher priority for us.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: admin@ivystoneglobal.com
From: petr.svoboda@ivystoneglobal.com
Subject: Warsaw summit travel/approval request

Hello,

Please approve attendance for the Supplier Innovation &amp; Sourcing Summit in Warsaw from 19.01.2027 until 21.01.2027. This is an on-site event, so travel will be needed.

We expect three attendees: me, Jana Kralova, and Tomas Novotny. Since a lot of supplier conversations are moving faster than usual, it would help if this gets cleared soon-ish. Sending a bit rough, I know.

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
Subject: summit requests - one online, one travel

Hi,

Need to get approval lined up for two events.

First is the Product Strategy and Roadmap Summit in San Diego, 10.11.2026 to 12.11.2026. I’d join online, just me, so no travel needed there.

Second is the Global Product Leadership Summit in Copenhagen, 17.03.2027 through 19.03.2027. That one is on-site and I’ll need travel. It would be me and Daniel Wu attending from Product Management.

Please let me know what else you need from me, if anything. thanks,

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: events@tidalnova.com
From: andrei.popescu@tidalnova.com
Subject: quick approval needed for Helsinki summit

Hello,

Can you put through my attendance request for the Innovation Pipeline Management Summit in Helsinki, from 06.10.2026 to 08.10.2026? I’ll be attending online only, just me, so no travel needed.

It’s relevant for my work in Research and Development and should be useful for the planning cycle coming after Q3, more or less. Sorry, sending this a bit fast.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandapprovals@maplepeakpr.com
From: salma.benyoussef@maplepeakpr.com
Subject: FW: attendance approval for upcoming comms summits

Hi team,

I need approval for two upcoming events.

1) Global Public Affairs Summit, Washington, 03.11.2026 to 05.11.2026. This one is in-person, and I’ll need travel. Attending would be me and Yasmine Haddad from Communications.

2) Corporate Communications Strategy Summit, Brisbane, 24.02.2027 to 26.02.2027. I would join that one online, just me, no travel needed.

The Washington meeting is the more time-sensitive one because of flights etc, so if that can be cleared first, that helps a lot. Appreciate it.

Best,
Salma Ben Youssef</pre></div>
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
Subject: Rotterdam trip approval

Hi,

Requesting signoff for the Food Supply Chain Excellence Summit in Rotterdam, 13.10.2026–15.10.2026. This is on-site, not online, and travel will be needed.

There would be 2 of us from Operations going. It fits some of the supplier and logistics work we’ve been untangling lately, so yes, useful. Can someone confirm next steps when you get a chance.

Thanks,
Ivan Horvat</pre></div>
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
Subject: need approval: Seattle online + Tallinn on-site

Hello,

Sending over two attendance requests.

For the Platform Engineering World Summit in Seattle, 15.12.2026 to 17.12.2026, I’d attend online. Just me for that one, no travel needed.

For the Distributed Systems Architecture Forum in Tallinn, 11.03.2027 to 13.03.2027, this would be on-site and I’ll need travel. The group would be me, Quang Tran, and Elisa Miettinen from Engineering.

The Tallinn event is probably the more important one for architecture alignment next year, though both are relevant. Please approve when possible, thank you.

Best,
Linh Nguyen</pre></div>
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
Subject: quick ok needed - Clean Energy Partnerships Summit

Hi,

Can you approve my attendance for the Clean Energy Partnerships Summit in Oslo, 25.11.2026 to 27.11.2026? I’d be joining online, so no travel needed, just me from Business Development.

It looks useful for partner conversations we’re already having in Europe, and I want to sit in on the alliance sessions if possible. Please mark me in if that’s fine. thanks.

Carlos</pre></div>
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
Subject: FW: summit approvals i need

Hello,

Need this pushed through, please. I’m requesting attendance for two events.

First: Global Cyber Resilience Summit, Tel Aviv, 08.12.2026 to 10.12.2026. This one is in-person/on-site and I’ll need travel. The attendees would be Zara Ali and Noam Hadad.

Second: Identity Security Leadership Forum, Boston, 23.02.2027 to 25.02.2027. That one is online, no travel needed, and only me.

I’m in Cybersecurity and both are pretty relevant to current identity/risk work, so seems obvious tbh. Can someone approve or tell me what’s missing? thx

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: financeops@alpenvistaag.com
From: gregor.muller@alpenvistaag.com
Subject: Re: approval for Luxembourg summit

Hi,

Please approve our attendance for the Strategic Finance Transformation Summit in Luxembourg, running 20/10/2026 through 22/10/2026. This is in-person, so I’ll need travel arranged.

From the Finance Department, the group would be Gregor Müller, Lena Schmid, and Tobias Keller. We want to attend the planning and transformation tracks mostly; it lines up with the reporting process changes we keep discussing, and honestly it would help to hear how others are structuring the rollout.

Can this be signed off this week? bookings will get ugly if we wait too long.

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
Subject: People Operations Leadership Summit request

Hello team,

I want approval to join the People Operations Leadership Summit in Bangkok, 14.01.2027 to 16.01.2027. It will be virtual/online, so no travel needed. We’d like two spots for Human Resources.

Mainly this is for staying current on people ops policy and manager-support ideas before Q1 gets too busy. If approved, I’ll coordinate the registration on my side.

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
Subject: 2 summit asks, sorry, sending both here

Hey,

Putting both requests in one note because otherwise I’ll forget one.

1) Design Systems Innovation Summit — Copenhagen — 22.09.2026 to 24.09.2026. This is in-person/on-site, so I’ll need travel. Just me attending.

2) User Experience Research Forum — Portland — 02.03.2027 to 04.03.2027. This one is online, no travel needed. Attendees would be Ana Kovač and Mia Petrov.

I’m in Design, and the first one is more systems/process focused while the second helps on research practice, so together they cover diff. gaps we’ve been feeling lately. Please approve when you can, no huge drama, but earlier is better.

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
Subject: Need signoff for Johannesburg summit

Hi,

Can you approve attendance for the Mobility Market Growth Summit in Johannesburg, 27.10.2026 to 29.10.2026? This one is on-site, not online, so I’ll need travel arranged.

From Sales, it would be me and Ama Kusi going. We think it’s useful for partner leads in the region, nothing too dramatic, just good timing. Please let me know what else you need because I don&#39;t want to miss the booking window.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@northloopsystems.com
From: emilia.nowak@northloopsystems.com
Subject: Summit attendance req - a couple to line up

Hello,

I need approval for two events. First is the IT Operations and Support Summit in Budapest, 18.11.2026 to 20.11.2026, and I’d join online only, so no travel needed there.

Second is the Enterprise Service Desk Forum in Denver on 09.03.2027 through 11.03.2027. That one is in-person and would need travel. It would be 3 people from IT Support total.

The first one is mostly easy to fit around schedule, the Denver forum would help with service desk process ideas if budget is okay. Sorry, bit blunt, typing between tickets.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@violetbridgefashion.com
From: farah.hassan@violetbridgefashion.com
Subject: Quick approval for Milan session

Hi team,

Can I get approval to attend the Retail Brand Experience Summit in Milan, 04.11.2026 to 06.11.2026? I’d be joining virtually, just me, so no travel needed.

I’m in Marketing and it looks relevant for brand experience ideas ahead of planning season. If there’s any form I forgot, send it over pls.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@harborstonemarine.com
From: joao.pereira@harborstonemarine.com
Subject: Re: attendance approval needed

Hi,

Putting in a request for two events. For the Maritime Operations Leadership Summit in Lisbon, 16.12.2026-18.12.2026, it would be me and Rui Matos attending on-site, so yes, travel is needed.

Then the Global Logistics Transformation Summit in Panama City runs 16.03.2027 to 18.03.2027. I would attend that one online, just me, no travel.

Both are relevant to Operations, especially the Lisbon one for end-of-year planning. Let me know if you need cost estimates etc, havent attached anything yet.

Regards,
João</pre></div>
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
Subject: approval needed for Seoul summit trip

Hello,

Requesting approval for the Client Success Innovation Summit in Seoul from 06.10.2026 to 08.10.2026. This is in-person, and I’ll need travel.

From Customer Success, the attendees would be Mina Park, Jisoo Han, and Daniel Choi. We want to go together because the sessions seem more practical if we split coverage a bit, though I know budget is always a thing.

Please confirm if this can move ahead, ideally soon-ish so fares don’t get weird.

Thanks,
Mina</pre></div>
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
