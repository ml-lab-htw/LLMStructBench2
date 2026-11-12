# Dataset Report

- Cases: **77**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_long_clean` |
| **tier_name** | |
| `tier_name` | `Long Clean Configuration` |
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
| `e_tone` | `1` |
| `e_length` | `5` |
| `e_structure` | `1` |
| `p_noise` | `0` |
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Approvals Team
From: amina.okafor@quantumbloom.io
Subject: Request for summit approval: AI Systems &amp; Robotics Congress and Cloud Infrastructure Strategy Forum

Hello,

I’d like to request approval to attend two upcoming events that are relevant to my work in Engineering.

First, I’m requesting approval for the AI Systems &amp; Robotics Congress in Berlin, running from 14.10.2026 to 16.10.2026. This one is on-site, and I would need travel arrangements for it. The plan is for two of us from the team to attend: Amina Okafor and Daniel Eze. The robotics and applied AI sessions look particularly aligned with some of the systems work we’ve been discussing for next year, and it would be useful to bring back both technical insights and vendor comparisons.

I’d also like approval for the Cloud Infrastructure Strategy Forum in Singapore, from 08.01.2027 to 10.01.2027. I would join that one online, so no travel would be needed, and it would be just me attending. I expect that forum to be valuable from a platform and architecture perspective, especially around reliability planning and scaling strategy.

If it helps, I can also put together a short summary afterward for the wider team so the takeaways are shared more broadly.

Please let me know if you need anything else from me to move this forward.

Best regards,
Amina Okafor
Engineering
amina.okafor@quantumbloom.io</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approval Desk
From: hiro.tanaka@cedarcrestcapital.com
Subject: Approval request for Global Financial Leadership Summit

Dear team,

I am writing to request approval to attend the Global Financial Leadership Summit in Zurich from 21.11.2026 through 24.11.2026. This is an in-person event, so I would need travel support, and the request is for just me.

From the Finance Department side, I believe the summit would be worthwhile because it tends to bring together senior finance leaders around risk outlook, capital planning, reporting changes, and broader market strategy. Even when the agenda is somewhat high level, these events are usually helpful for benchmarking how other firms are approaching planning cycles and financial governance. That perspective would be useful for us as we prepare for the next operating period.

If approved, I will keep costs reasonable and share a concise recap with the team afterward, including any ideas or practices that may be relevant to our planning and reporting work.

Please let me know if you need a budget estimate or any additional information.

Kind regards,
Hiro Tanaka
Finance Department
hiro.tanaka@cedarcrestcapital.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations / Approvals
From: sofia.petrov@northharbormedia.co
Subject: Summit attendance request for December and February

Hi team,

I’d like to get approval for two upcoming events for Marketing.

The first is the Digital Brand Innovation Summit in Barcelona, from 03.12.2026 to 05.12.2026. We would attend online, so no travel is needed. The group would be three people: Sofia Petrov, Elena Markovic, and Daniel Hughes. Since a lot of the sessions appear focused on evolving brand channels, audience behavior, and campaign innovation, it seems like a good fit for the team, especially if we divide sessions and compare notes after.

The second request is for the Global Content Strategy Forum in Toronto, taking place 17.02.2027 to 19.02.2027. That one would be in person, and I’d need travel support. Attendance would be just me. I’m particularly interested in that event because the content strategy angle is very practical, and I think it could help sharpen how we structure cross-market messaging and editorial planning.

If approved, I’m happy to circulate key takeaways after both events so the rest of the group can benefit too.

Thanks very much,
Sofia Petrov
Marketing
sofia.petrov@northharbormedia.co</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Approval Coordinator
From: mateo.alvarez@silverpineworks.com
Subject: Request to attend Workforce Culture &amp; Talent Summit

Hello,

I’m requesting approval for the Workforce Culture &amp; Talent Summit in Amsterdam, scheduled for 28.09.2026 through 30.09.2026. This one is online, so there’s no travel involved.

Two of us from Human Resources would join: Mateo Alvarez and Sofia Mendes. The event seems directly relevant to current priorities around hiring experience, retention, and culture-building practices. I’m especially interested in hearing how other organizations are approaching talent development in a way that is practical rather than just aspirational. Those kinds of sessions usually give us a few usable ideas we can adapt internally.

Because it’s virtual, the cost and time impact should be fairly manageable, and we can split sessions between us to cover more ground. Afterward, I can put together a short internal debrief for the team with the most relevant takeaways and anything worth piloting.

Please let me know if you’d like me to send a registration estimate before approval.

Best,
Mateo Alvarez
Human Resources
mateo.alvarez@silverpineworks.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Learning Approvals
From: priya.nair@lumenforge.tech
Subject: Approval request - Global Product Leadership Summit / Customer Experience Design Forum

Hi,

I’m sending over a request for approval to attend two upcoming events tied to Product Management priorities.

The first is the Global Product Leadership Summit in London, taking place from 12.11.2026 to 14.11.2026. I would attend in person, and I’d need travel for that trip. Attendance for this event would be just me. The leadership focus is the main reason I’m interested; I expect the sessions to be useful for product planning, stakeholder alignment, and decision-making frameworks, especially as our roadmap gets more cross-functional.

The second is the Customer Experience Design Forum in Melbourne, from 09.03.2027 to 11.03.2027. That one would be online, so no travel is required. Two of us would join virtually: Priya Nair and Kavya Menon. I think this forum could be a strong complement to the London event because it goes deeper into experience design and customer-facing product choices, which is an area we’ve been trying to improve in a more structured way.

If both requests are approved, I can consolidate notes and share a practical readout afterward rather than just a generic event summary. That should help the broader team benefit from the sessions without everyone needing to attend.

Thanks for considering this.

Regards,
Priya Nair
Product Management
priya.nair@lumenforge.tech</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: ahmed.benali@regalpathconsulting.com
Subject: Request to attend International Contract Management Forum online

Hello,

I would like to request approval to attend the International Contract Management Forum taking place in Casablanca from 30.09.2026 to 02.10.2026. I am planning to join remotely, so no travel arrangements will be needed and this would be for just me.

The agenda appears closely aligned with several of the contract governance and negotiation topics I have been supporting recently, and I think it would be useful to hear how other legal teams are handling current compliance and vendor-risk issues. Even though I would be attending online rather than on-site, I expect the sessions and discussion panels to be directly relevant to my ongoing work.

If approved, I will make sure attendance does not interrupt priority deadlines and I can share a short summary of relevant takeaways afterward.

Thank you for considering the request.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: katarzyna.zielinska@opalstreaminsights.com
Subject: Attendance approval request for upcoming analytics summits

Dear Team,

I’m writing to request approval for attendance at two upcoming events relevant to my work.

First, I would like approval for the Predictive Analytics Leadership Summit in Dublin, running from 01.12.2026 to 03.12.2026. This would be an on-site trip, and I’ll need travel support. The attendees would be me and Piotr Nowak.

Second, I would also like to attend the Data Intelligence Strategy Summit in Montreal from 03.03.2027 to 05.03.2027. For that one, I would join online, so no travel is needed, and it would be just me.

Both events fit well with current planning in Data Science, especially around forecasting maturity, model governance, and how teams are operationalizing data strategy across business units. The Dublin summit looks particularly valuable from a leadership and peer-exchange perspective, while the Montreal program seems more focused on strategic direction and practical implementation trends, which would also be helpful for upcoming roadmap work.

If the requests are approved, I’m happy to coordinate schedules carefully and share notes back with the team after each event.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: tomas.rojas@ridgepointretail.com
Subject: Approval request for Retail Sourcing and Vendor Summit

Hello,

I’d like to submit a request for attendance at the Retail Sourcing and Vendor Summit in Santiago, scheduled for 12.01.2027 through 14.01.2027. This would be in person, and I’ll need travel arranged. The plan is for two attendees from the company.

I’m requesting this because the program seems very relevant to supplier negotiations, sourcing resilience, and vendor management priorities we’ve been dealing with lately. A number of the sessions look directly connected to the cost-control and supplier review work currently underway, and I believe attending on-site would be the best way to get value from the networking and panel discussions.

If approved, I’ll coordinate coverage for open items before traveling and prepare a short recap for the wider team afterward so the insights are shared beyond the attendees.

For reference, I’m writing from Procurement.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: aiko.yamamoto@lakesidebio.com
Subject: Request for approval to attend two research summits

Dear Colleagues,

I would like to request approval for two upcoming summit opportunities that I believe would be beneficial.

The first is the Biotech Innovation Research Summit in Boston, from 21.10.2026 to 23.10.2026. I would attend online, so no travel would be required, and this would be just me.

The second is the Emerging Technology Research Summit in Vienna, taking place 25.02.2027 to 27.02.2027. That event would be on-site, and I’ll need travel support. The attendees would be me and Haruka Sato.

Both events seem well matched to ongoing priorities in Research and Development. The Boston program appears especially useful for keeping current on biotech research directions without creating travel overhead, while the Vienna summit looks like a stronger opportunity for direct discussion and networking around emerging technologies with practical relevance to future project planning. I think the combination of one remote event and one in-person event would be a sensible balance.

If approved, I will organize my schedule to avoid disruption to current deliverables and can circulate a concise summary of key findings afterward.

Thank you very much for your consideration.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: petar.dimitrov@graniteecho.com
Subject: Media Relations Leadership Summit approval request

Hi team,

I’m requesting approval to attend the Media Relations Leadership Summit in Athens from 13.11.2026 to 15.11.2026. I would be joining online, so no travel is needed, and the request is for just me.

The event looks highly relevant to current communications planning, especially around leadership messaging, media engagement, and response coordination. Since the format is remote, it should be relatively easy for me to participate while still keeping up with active priorities. I think it could be a good way to bring back a few useful ideas and benchmarks from peers working in similar environments.

I’m part of Communications, and if this is approved I’ll share a short write-up with the team after the summit.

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
Subject: Attendance request for Platform Product Strategy Summit in Rome

Hello,

I’d like to request approval to attend the Platform Product Strategy Summit in Rome, taking place from 07.01.2027 to 09.01.2027.

This would be an on-site event, so I’ll need travel arrangements as well. From Product Management, the plan is for three of us to attend: Valentina Rossi, Luca Bianchi, and Giulia Conti.

I think the summit would be useful for us because the agenda appears closely aligned with our platform roadmap planning for early 2027, especially around portfolio prioritization and cross-functional product strategy. It would also give us a chance to compare how other teams are approaching platform governance and long-term product positioning, which is very relevant to the work we’re doing now.

If approved, we would coordinate schedules early so coverage remains in place while we are away. Please let me know if you need any additional details from my side for registration or travel booking.

Thank you,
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
Subject: Request to join two upcoming leadership summits

Hi team,

I’m writing to get approval for two upcoming events that would be valuable for our work in Engineering.

First, I’d like to attend the Software Architecture Leadership Forum in Austin from 28.10.2026 to 30.10.2026. I would be joining online for that one, so no travel needed. It’s just me.

Second, I’d like approval for the Platform Engineering World Summit in Zurich, scheduled for 01.03.2027 through 03.03.2027. That one is in-person, and I’ll need travel support. The current plan is for two attendees: Rohan Kapoor and Anika Meier.

The first event seems especially relevant because it focuses on architecture leadership, which ties directly into some of the design and scaling decisions we’re making across core services. The Zurich summit also looks worthwhile given the stronger platform engineering angle, and I expect it would be useful for sharing back practical ideas on developer enablement, internal tooling, and operating models.

If this is approved, I’m happy to handle the registration timing and coordinate with the team so there’s no disruption around project milestones.

Best,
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
Subject: Approval request: Investor Relations and Finance Summit

Dear Team,

I would like to request approval for attendance at the Investor Relations and Finance Summit in Stockholm, scheduled for 15.10.2026 to 17.10.2026.

This is an in-person event, and travel will be required. We expect two attendees from the Finance Department: Helena Svensson and Erik Lund.

The program appears relevant to several priorities we are working through, particularly external reporting expectations, capital markets communication, and broader finance leadership practices. While I do not want to overstate it, I believe there would be practical value in attending and bringing back notes that can support future planning and stakeholder communication. Since the event is in Stockholm, logistics should also be relatively straightforward.

If approved, I can move ahead with registration and coordinate the trip details accordingly. Please let me know whether you need estimated costs or any additional internal forms completed first.

Kind regards,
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
Subject: Request to attend Agritech Partnerships Summit online

Hello,

I’m requesting approval to attend the Agritech Partnerships Summit in Nairobi from 17.11.2026 to 19.11.2026.

I would be attending virtually, so no travel is needed, and it would be just me from Business Development. I’m interested in joining mainly because the summit appears to bring together partnership-focused discussions across the agritech space, which could be helpful as we continue evaluating collaboration opportunities in new markets. Even if I only attend selected sessions, I expect there will be useful takeaways and a few relevant contacts.

Please let me know if you’re okay for me to proceed with registration.

Best regards,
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
Subject: Attendance approval request for upcoming HR leadership events

Hi,

I’d like to request approval for two upcoming events that I believe would be useful for our Human Resources planning over the next cycle.

The first is the Hospitality Talent Strategy Forum in Miami, running from 08.12.2026 to 10.12.2026. This would be an in-person event, so travel would be needed. We are hoping to send three people: Natalia Garcia, Sofia Martinez, and Daniel Perez.

The second is the People Operations Leadership Summit in Dublin, taking place 18.03.2027 to 20.03.2027. I would attend that one online, so no travel would be required, and it would be just me.

The Miami event seems especially relevant given the hospitality-specific talent focus, which lines up well with the hiring, retention, and workforce planning topics we’ve been discussing internally. The Dublin event also looks helpful from a broader people operations perspective, particularly for comparing processes and hearing how other organizations are approaching team support, structure, and execution.

If approved, I can proceed with the sign-up steps and make sure internal coverage is arranged in advance. Thanks in advance for taking a look.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations &lt;peopleops@silentgrovesystems.com&gt;
From: Chen Wei &lt;chen.wei@silentgrovesystems.com&gt;
Subject: Request to join Network Security Operations Summit in October

Hello People Operations,

I would like to request approval for attendance at the Network Security Operations Summit taking place in Taipei from 22.10.2026 to 24.10.2026. This one is offered online, so no travel is needed.

From our Cybersecurity team, Li Jun and I would like to attend. The sessions look closely aligned with the work we are doing around monitoring, incident handling, and improving day-to-day security operations. I think it would be a practical event rather than just high-level talks, which is why I am putting this forward now.

Since we would be joining remotely, the request should be fairly straightforward from a logistics standpoint. If approved, we will make sure coverage is arranged so our regular responsibilities are not affected during the summit hours.

Please let me know if you need any additional information from my side or if there is a specific internal form we should complete.

Best regards,
Chen Wei
Cybersecurity
chen.wei@silentgrovesystems.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Approvals &lt;travel@sunspangoods.com&gt;
From: Amara Ncube &lt;amara.ncube@sunspangoods.com&gt;
Subject: Approval request for Consumer Brand Growth Summit

Dear Team,

I am writing to request approval to attend the Consumer Brand Growth Summit in Lagos from 26.11.2026 through 28.11.2026. This would be an on-site event, and I will need travel arrangements to be made.

I am planning to attend on my own. From Marketing, I see this as a valuable opportunity to hear how other regional brands are approaching growth, customer positioning, and campaign performance in markets that are highly relevant to ours. I expect the summit will also be useful for benchmarking ideas we can apply in upcoming planning cycles.

If approved, I would appreciate guidance on the next steps for booking transport and accommodation in line with company policy. I can also share a brief summary afterward with the wider team so the takeaways are put to use internally.

Thank you for considering the request.

Kind regards,
Amara Ncube
Marketing
amara.ncube@sunspangoods.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Approvals &lt;hr@stonebranchmanufacturing.com&gt;
From: Marek Kowalski &lt;marek.kowalski@stonebranchmanufacturing.com&gt;
Subject: Attendance approval for two upcoming operations summits

Dear HR Team,

I would like to request approval for attendance at two upcoming events that are relevant to our current priorities in Operations.

The first is the Manufacturing Operations Excellence Summit in Katowice, scheduled for 05.11.2026 to 07.11.2026. This will be attended online, so no travel is needed. Anna Nowak and I would like to join those sessions remotely.

The second is the Operational Excellence World Summit in Houston, running from 10.02.2027 to 12.02.2027. That one is in person, and I would need travel support for it. For Houston, it would be just me attending.

I am grouping both requests together because the topics are connected and both events fit the same broader improvement track we have been discussing internally. The Katowice program seems more practical and closer to plant-level execution, while the Houston summit appears broader and would likely give stronger exposure to cross-industry operational methods and leadership approaches. Together, they should provide a useful mix of immediate ideas and longer-range perspective.

If it helps, I can prepare a short internal recap after each event and share recommendations with the team.

Please let me know if you would prefer these submitted as separate requests.

Best regards,
Marek Kowalski
Operations
marek.kowalski@stonebranchmanufacturing.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Team Admin &lt;admin@emberleafinteriors.com&gt;
From: Ines Ferreira &lt;ines.ferreira@emberleafinteriors.com&gt;
Subject: Online attendance request - Interior Design Innovation Summit

Hello,

I would like to request approval to attend the Interior Design Innovation Summit in Barcelona from 19.01.2027 to 21.01.2027. I would be joining online, so there is no travel involved, and it would be just me attending.

The agenda looks quite relevant to current work across Design, especially the parts focused on material direction, space planning trends, and innovation in residential and hospitality interiors. Even though it is not an in-person trip, I think the sessions could still be useful for idea gathering early in the year when we are shaping new concepts.

If approved, I will block the time carefully around project deadlines and share key notes back with the team afterward.

Thank you,
Ines Ferreira
Design
ines.ferreira@emberleafinteriors.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development &lt;learning@northcovehealth.com&gt;
From: Yara Khoury &lt;yara.khoury@northcovehealth.com&gt;
Subject: Request for approval for Dubai and Manchester summit attendance

Dear Learning &amp; Development Team,

I am reaching out to request approval for two summit attendances over the coming months.

First, I would like approval for the Patient Experience Leadership Summit in Dubai, taking place from 06.10.2026 to 08.10.2026. This is an in-person event, so travel will be required. Omar Haddad and I would attend from Customer Success.

Second, I would like to join the Customer Retention Leadership Summit in Manchester from 09.03.2027 to 11.03.2027. That event is available online, so no travel would be needed, and for that one it would be just me.

The reason I am requesting both is that they support slightly different but connected parts of our work. The Dubai summit seems especially relevant to service experience, communication standards, and how organizations build trust through the full patient journey. The Manchester event, while virtual, appears more focused on retention strategy and long-term relationship management, which also ties directly into our current goals.

If these are approved, I will make sure any takeaways are documented and shared back with the broader team in a concise summary.

Thank you for your time and consideration.

Sincerely,
Yara Khoury
Customer Success
yara.khoury@northcovehealth.com</pre></div>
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
Subject: Request for approval to attend Telecom Revenue Acceleration Summit

Hello Team,

I would like to request approval for our attendance at the Telecom Revenue Acceleration Summit in Johannesburg, taking place from 11.11.2026 to 13.11.2026.

This would be an on-site event, and I will need travel arrangements for the group. From our side, the attendees would be Bongani Ndlovu, Lerato Maseko, and Sibusiso Khumalo. I’m submitting this early so there is enough time to coordinate flights and accommodation without last-minute cost increases.

From the Sales side, the summit looks highly relevant because several sessions focus on revenue growth, retention strategy, and commercial execution in telecom environments similar to ours. It should also be a useful chance to meet vendors and peers dealing with the same market pressures we’re seeing. I believe the practical takeaways would support upcoming planning for next year and help us sharpen a few approaches already under discussion internally.

If approved, I can also send through any additional details needed for booking and budgeting.

Thank you for considering the request.

Kind regards,
Bongani Ndlovu
Sales</pre></div>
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
Subject: Approval request for Cloud Support and Reliability Forum

Hello,

I’m writing to request approval to attend the Cloud Support and Reliability Forum, which runs in Istanbul from 23.09.2026 to 25.09.2026.

I would be joining online, so no travel is needed. It would just be me attending. I think this event is a good fit for the IT Support team because the agenda appears to cover reliability practices, support workflows, and incident response topics that connect closely with the issues we handle day to day. Even if I attend remotely, I expect it will be useful to pick up a few ideas we can apply internally, especially around service stability and troubleshooting processes.

If there are any forms or budget notes required on my side, please let me know and I’ll complete them.

Best regards,
Elif Aydin
IT Support</pre></div>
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
Subject: Request for approval to attend upcoming engineering summits

Dear Approvals Team,

I’d like to request approval for attendance at two upcoming events that are relevant to our current work.

The first is the Autonomous Mobility Engineering Summit in Stuttgart, scheduled for 02.12.2026 through 04.12.2026. This would be an in-person event, and travel would be required. The proposed attendees are Javier Ortega and Lukas Schneider.

The second is the Embedded Systems Engineering Summit in Taipei, taking place from 11.03.2027 to 13.03.2027. I would attend that one online, so no travel would be needed. That attendance would be just me.

Both events seem well aligned with the priorities we are handling in Engineering. The Stuttgart summit is especially relevant because it appears focused on technical developments around autonomous systems, integration challenges, and engineering practices that map closely to our current product direction. Having two people attend on-site would help us split sessions and bring back a broader set of notes. The Taipei event looks more specialized around embedded systems, so attending remotely should still be effective and more efficient in that case.

If approval is possible, I’m happy to prepare a short summary afterward for the wider team.

Thank you,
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
Subject: Attendance approval request - International Arbitration and Compliance Summit

Dear Colleagues,

I am requesting approval for attendance at the International Arbitration and Compliance Summit in Paris, from 14.01.2027 to 16.01.2027.

This is an on-site event, so travel will be required. We would like to send two attendees: Soraya Haddad and Nicolas Benali.

The program appears directly relevant to the work we are managing in Legal, particularly where arbitration risk, cross-border obligations, and compliance expectations overlap. It would be valuable to hear how other organizations are approaching developments in these areas and to bring back current perspectives that may help with our own advisory work. Having two attendees should also allow better coverage of parallel sessions and improve the quality of the internal recap afterward.

Please let me know if you need any additional information for approval or travel planning. I would appreciate confirmation once convenient so we can proceed in good time.

Kind regards,
Soraya Haddad
Legal</pre></div>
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
Subject: Request to attend ML Infrastructure and Predictive Analytics summits

Dear Team,

I would like to submit an approval request for two upcoming events that I believe would be worthwhile for our group.

First, I am planning to attend the Machine Learning Infrastructure Summit in Tokyo from 20.10.2026 to 22.10.2026. I would join online for that one, so no travel is needed. It would be just me attending.

Second, I would like approval for attendance at the Predictive Analytics Leadership Summit in London, taking place from 22.03.2027 to 24.03.2027. This is an in-person event, and travel arrangements would be required. The proposed attendees are Takeshi Ito, Mei Tanaka, and Riku Sato.

These two events serve slightly different purposes. The Tokyo summit seems more technical and focused on infrastructure topics, which is useful for staying current on operational and platform-side practices. The London summit looks broader and more strategic, with a stronger emphasis on leadership, applied analytics, and how teams are translating predictive work into business decisions. That mix would be helpful for us in Data Science because we are balancing both technical execution and stakeholder-facing impact.

If approved, I can coordinate the logistics for the London group and share a short summary from both events afterward. どうぞよろしくお願いします。

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: Larissa Becker &lt;larissa.becker@harborpeakretail.com&gt;
Subject: Request to join Global Procurement Transformation Summit

Hello,

I’d like to request approval to attend the Global Procurement Transformation Summit taking place in Hamburg from 27.11.2026 to 29.11.2026. I would be joining remotely, so no travel is needed and this would be for just me.

From the Procurement side, I think this event would be useful because the agenda appears to focus on transformation topics that connect pretty directly to supplier collaboration, sourcing efficiency, and process standardization. We are already having more conversations internally around improving purchasing workflows, and I expect the sessions and case studies could give me practical benchmarks we can compare against our current way of working.

I’m also interested in the networking portions, even in the online format, since these procurement-focused events often include good discussions around digitization and operating models. If approved, I can put together a short recap afterward with the main takeaways that would be relevant for our team and any recommendations worth exploring further.

Please let me know if you need anything else from my side to confirm the registration.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Approvals
From: Nicolas Dupont &lt;nicolas.dupont@moonfieldmaterials.com&gt;
Subject: Attendance approval request for upcoming R&amp;D summits

Dear team,

I’m writing to request approval for two upcoming events I’d like to attend on behalf of the Research and Development group.

The first is the Advanced Materials Innovation Summit in Lyon, scheduled for 18.11.2026 through 20.11.2026. This one would be in person, and I would need travel arranged. The planned attendees are myself and Claire Moreau.

The second is the Innovation Pipeline Management Summit in Vancouver, running from 17.02.2027 to 19.02.2027. I would attend that one online, so no travel would be required. That registration would be for me only.

Both events are closely aligned with current priorities for us. The Lyon program is especially relevant because it appears to cover applied materials development, industry collaboration, and near-term innovation practices that could support several of our active projects. Having two of us there in person would help us split sessions and cover more ground, then consolidate findings afterward for the wider team.

The February summit seems more useful from a process and portfolio perspective. I’m hoping it will provide a clearer view of how other organizations manage innovation flow, prioritization, and handoff between research and productization. Even though that one is online, I think it could still be quite valuable.

If approval is granted, I’m happy to share a short post-event summary for each. Please let me know what details you need next.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Training and Travel
From: Alina Stoica &lt;alina.stoica@wildfernmedia.com&gt;
Subject: Approval request - Strategic Media Communications Summit

Hello team,

I’d like to request approval for attendance at the Strategic Media Communications Summit in Bucharest, taking place from 07.10.2026 to 09.10.2026. This would be an on-site event, so travel will be needed.

The attendees would be me and Andreea Marin from Communications. We thought it made sense for two people to join rather than one, mainly because the program looks broad and likely to run parallel sessions across media strategy, stakeholder messaging, crisis response, and digital channel planning. If both of us attend, we can divide coverage and bring back a fuller summary for the team.

From a practical standpoint, this summit seems well matched to work we’ve already been doing. We’ve had more cross-functional messaging requests this year, and it would be helpful to benchmark how other communications teams are handling alignment across brand, internal updates, and external visibility. Bucharest is also a convenient location for us compared with some of the larger international events, which makes this one a pretty reasonable option.

Assuming approval, we’ll keep costs sensible and share notes afterward with the rest of the group so the benefit isn’t limited to the two of us.

Please let me know the next step for sign-off.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: Rahul Iyer &lt;rahul.iyer@coppertrailsoftware.com&gt;
Subject: Request for summit attendance approval

Hi team,

I’m sending across a request for approval for two product-focused events over the next cycle.

First, I’d like to attend the Enterprise Product Leadership Forum in Bengaluru from 30.11.2026 to 02.12.2026. I would be joining virtually for that one, with no travel needed, and it would be just me.

Second, I’m requesting approval for the Platform Product Strategy Summit in Berlin, scheduled for 04.03.2027 through 06.03.2027. That event is in person, so I’ll need travel. The planned attendees are me and Kavya Menon.

These are both pretty relevant to current work in Product Management, though in slightly different ways. The Bengaluru forum looks stronger on leadership, operating models, and product decision-making at scale, which is useful for the org questions we’ve been navigating lately. The Berlin summit seems more directly tied to platform strategy and cross-team planning, so having two of us there would help us capture both strategic and execution-focused sessions.

My thinking is that the online event gives us efficient exposure with minimal cost, while the Berlin trip would be the one where face-to-face discussion and broader coverage really add value. If approved, I can consolidate notes from both and circulate a summary to the team afterward.

Happy to provide any additional details if needed.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Executive Development Approvals
From: Sara Alami &lt;sara.alami@olivebranchenergy.com&gt;
Subject: Online attendance request for Energy Finance Leadership Summit

Dear colleagues,

I would like to request approval for our team to attend the Energy Finance Leadership Summit in Abu Dhabi from 21.01.2027 to 23.01.2027. We would join online, so no travel is needed.

The intended attendees are Sara Alami, Omar Haddad, and Leila Mansouri. We felt a group registration made sense because the content is likely to touch different parts of our work, including planning, financing frameworks, and leadership decision-making across the energy space. Since the sessions are virtual, it should also be easier for us to balance attendance with regular responsibilities and compare notes in real time.

Within the Finance Department, there’s quite a bit of value in attending something like this together rather than individually. We can divide sessions, cover more topics, and then consolidate the most useful insights for the broader team. I’m particularly interested in hearing how peer organizations are approaching finance leadership in a changing market environment, especially where capital priorities and strategic reporting intersect.

If approved, I’ll coordinate the registrations and make sure we share a brief summary afterward.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel &amp; Learning Approvals &lt;approvals@starhollowventures.com&gt;
From: Mateusz Wisniewski &lt;mateusz.wisniewski@starhollowventures.com&gt;
Subject: Request to attend Venture Growth and Partnerships Summit in Warsaw

Hello,

I would like to request approval to attend the Venture Growth and Partnerships Summit in Warsaw, scheduled for 15.10.2026 through 17.10.2026. This would be an in-person event, and I would need travel arrangements for it.

I am planning to attend on my own. From the Business Development side, I think this summit is a strong fit with the partnership pipeline we are building for next year, especially given the focus on venture growth, deal sourcing, and strategic collaboration. Even if the agenda ends up being broader than expected, it should still be useful for relationship-building and for getting a clearer sense of where comparable firms are placing emphasis.

If approved, I would use the trip to meet potential partners and gather practical takeaways that can be shared back with the team afterward. I can also prepare a short summary after the event with notes, relevant contacts, and any recommendations worth following up on.

Please let me know if you need anything further from me to process the request.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations Approvals &lt;peopleops@riverskyeducation.com&gt;
From: Ji-eun Kim &lt;ji.eun.kim@riverskyeducation.com&gt;
Subject: Attendance approval request for upcoming leadership summits

Dear Team,

I’m writing to request approval for two upcoming events that would be valuable for our work in Human Resources.

First, I would like to register for the Education Workforce Leadership Summit in Seoul, taking place 09.11.2026 to 11.11.2026. This one is online, so no travel is needed. The planned attendees would be myself and Min-seo Park. I believe it would be useful for us to join together since the sessions appear closely aligned with workforce planning, retention, and leadership capability in education-focused organizations.

Second, I’d like approval to attend the Leadership Development &amp; Talent Summit in Auckland from 11.02.2027 to 13.02.2027. That event is on-site, so I would need travel support for myself. It seems like a good opportunity to bring back current practices around talent development and leadership pathways that could help shape our planning for the next cycle.

If these are approved, I’m happy to share notes and a brief recap with the wider team after each event so the learnings are not limited to just the attendees.

Please let me know if you would like me to submit estimated costs or any additional documentation.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Finance &amp; Travel Approval Desk &lt;travelapproval@blueorbittravel.com&gt;
From: Daniela Paredes &lt;daniela.paredes@blueorbittravel.com&gt;
Subject: Approval request: Travel Brand Innovation Summit

Hi team,

Could I please get approval for attendance at the Travel Brand Innovation Summit in Lima, running from 03.12.2026 to 05.12.2026? This would be an in-person event, and travel would be needed.

The plan is for two of us from Marketing to attend: Daniela Paredes and Lucía Herrera. We have been discussing a few brand positioning and campaign ideas lately, and this summit looks especially relevant to that work. The sessions seem likely to cover how travel brands are adapting messaging, customer experience, and innovation storytelling, which is pretty close to what we’re working on now.

I also think there is value in having two people there rather than one, since we can split sessions, compare notes afterward, and come back with a broader view of what may be useful for our market. If approved, we’ll share a short readout with the team after the event, including ideas worth testing and any competitor or industry trends that stand out.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Conference Review &lt;conference.review@graniteveilsecurity.com&gt;
From: Khalid Mansour &lt;khalid.mansour@graniteveilsecurity.com&gt;
Subject: Request for approval to attend two cybersecurity summits

Dear colleagues,

I would like to request approval for participation in two upcoming cybersecurity events relevant to our work in Cybersecurity.

The first is the Security Operations Center Summit in Riyadh, from 28.09.2026 to 30.09.2026. I would attend online, and no travel would be required. This seems like a practical event to follow because of its likely emphasis on SOC processes, monitoring maturity, response workflows, and current operational challenges.

The second is the Global Cyber Resilience Summit in Amsterdam, taking place 02.03.2027 to 04.03.2027. This would be an in-person event and would require travel. For that summit, the intended attendees are Khalid Mansour and Omar Al-Harbi. Having two attendees there would help us cover more sessions and compare takeaways, especially if the program includes parallel tracks.

Both events appear useful in slightly different ways: the Riyadh summit is more immediately applicable to operational practices, while the Amsterdam summit should offer broader perspective on resilience planning, cross-functional coordination, and how organizations are strengthening continuity under evolving threat conditions.

If approved, I can compile a concise summary after each event and highlight recommendations that may be relevant for our current roadmap.

Thank you for considering this request.

Sincerely,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Travel &amp; Development &lt;corpservices@pinecrestpharma.com&gt;
From: Milena Vukovic &lt;milena.vukovic@pinecrestpharma.com&gt;
Subject: Summit attendance request - Pharmaceutical Operations Excellence Summit

Hello,

I’d like to request approval to attend the Pharmaceutical Operations Excellence Summit in Basel from 12.11.2026 to 14.11.2026. This is an on-site event, so I would need travel arranged.

It would be just me attending. From an Operations perspective, the summit looks relevant to several of the process and efficiency topics we’ve been reviewing internally. I’m particularly interested in the operational excellence angle, since events like this often provide useful examples of how other pharmaceutical organizations are approaching planning, execution, and continuous improvement in a practical way rather than only at a high level.

If the request is approved, I’ll make sure to capture key takeaways and share them back with the team in a short summary afterward. That should help us decide whether any ideas from the sessions are worth exploring further here.

Please let me know if you need cost estimates or any other information from my side.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: hassan.jalloh@verdantroutecargo.com
Subject: Request to attend Freight Sales Strategy Summit in January

Hello,

I’d like to request approval for attendance at the Freight Sales Strategy Summit taking place in Nairobi from 13.01.2027 to 15.01.2027. This one is being offered online for us, so no travel is needed.

There would be two of us joining from the Sales side. I’m planning to attend together with Mariama Koroma so we can both cover the sessions and compare notes afterward with the wider team. It looks relevant to our current commercial planning, especially as we are reviewing account growth priorities and how we approach regional freight opportunities next year.

If approved, we’ll make sure coverage is maintained during the event and share a brief write-up with the team once it’s done.

Please let me know if you need anything else from me to process this.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: olga.markova@lumenframecreative.com
Subject: Approval request for upcoming design summits

Hello,

I’m writing to request approval for two upcoming events I’d like to attend.

First is the Visual Identity Leadership Summit in Prague, running 21.10.2026 through 23.10.2026. This one is in-person, and I’ll need travel arranged. We’re planning for three attendees in total from the Design team: me, Petra Vlkova, and Daniel Sidorov. It would be especially useful for us because we’re handling branding work across multiple accounts right now, and attending together would help us align faster on ideas we can actually bring back into our process.

The second event is the Design Systems Innovation Summit in San Francisco from 24.03.2027 to 26.03.2027. For that one, I would attend online, just me, so no travel would be needed. I’m particularly interested in the sessions around scalable component libraries and governance models, since those topics connect pretty directly to the internal system work already on our roadmap.

If both can be approved, I’m happy to handle scheduling carefully around project deadlines and circulate notes afterward so the broader team benefits too.

Thanks very much,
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
Subject: Request for approval to attend International Revenue Growth Summit in Dubai

Hello,

I would like to request approval for attendance at the International Revenue Growth Summit taking place in Dubai from 19.10.2026 to 21.10.2026.

This would be an on-site event, so I will need travel arrangements. The plan is for three of us to attend: myself, Giulia Conti, and Marco Bellini. We are part of Sales, and I believe the sessions focused on revenue expansion, cross-market strategy, and enterprise pipeline development would be directly useful for our work going into next year. It also looks like a strong opportunity to meet potential partners and compare approaches with teams working in similar markets.

If approved, we would appreciate support with the standard travel booking process for flights and hotel. I can also share the event agenda and estimated costs if that helps with review.

Please let me know if anything else is needed from my side.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: training-approvals@oakriverlogistics.com
From: yuki.sato@oakriverlogistics.com
Subject: Attendance request for upcoming operations summits

Hello Team,

I’m requesting approval for two upcoming events relevant to my work in Operations.

First, I would like to join the Operational Excellence World Summit, held online from 07.12.2026 to 09.12.2026. This one is virtual, so no travel is needed. It would be just me attending.

Second, I’m also seeking approval for the Supply Chain Resilience Forum in Chicago, scheduled for 25.01.2027 through 27.01.2027. That event is in-person, and travel would be required. The expected attendance from our side is two people.

Both programs seem closely aligned with current planning around process reliability, continuity, and network efficiency. I think the virtual event is especially easy to accommodate, and the Chicago forum may be useful because of its focus on disruption readiness and practical supply chain response models.

If approved, I can send over the registration links and a rough budget for the Chicago trip.

Best regards,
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
Subject: Approval request - Corporate Governance &amp; Compliance Summit

Good day,

Please could you approve my attendance at the Corporate Governance &amp; Compliance Summit, running from 15.09.2026 to 17.09.2026. Although the event is hosted in Brussels, I would be joining virtually, so no travel will be required.

As I support Legal matters tied to governance obligations and policy interpretation, the agenda appears very relevant to ongoing work, especially where regulatory updates and board-level compliance expectations are concerned. I expect the sessions to be practical rather than purely theoretical, which would make the time well spent.

This request is for just me. If approval is granted, I will complete registration right away and share any useful notes afterward with the wider team.

Kind regards,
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
Subject: Request to attend customer-focused summit and forum

Hi,

I’m writing to request approval for two upcoming events that are highly relevant to the work we’re doing in Customer Success.

The first is the Customer Retention Leadership Summit in Lisbon, from 04.11.2026 to 06.11.2026. This one would be in-person, and travel will be needed. We are hoping to send Camila Rocha and Rafael Mendes. A lot of the content appears centered on retention strategy, renewal health, and reducing preventable churn, which lines up closely with our priorities.

The second is the Service Experience Innovation Forum in Mexico City, taking place 22.02.2027 to 24.02.2027. I would attend that one online, so no travel is needed, and it would be just me. That program looks broader, but still very useful for service design ideas and scaling customer experience improvements.

If there are any budget forms or internal steps I should complete now, please let me know and I’ll take care of them.

Many thanks,
Camila Rocha</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference-requests@auroragrid.ai
From: jakub.novak@auroragrid.ai
Subject: Advanced Analytics &amp; Machine Learning Summit attendance approval

Hello,

I’d like to submit a request for approval to attend the Advanced Analytics &amp; Machine Learning Summit in Seoul, scheduled for 11.01.2027 through 14.01.2027.

This is an in-person event, so I would need travel support. The proposed group is three attendees: Jakub Novak, Petra Svobodova, and Min-Jun Lee. Between the three of us, we cover model development, experimentation, and applied research, so the event should have good value for current and upcoming projects.

From what I’ve reviewed, the summit includes sessions on advanced modeling methods, production ML practices, and real-world deployment lessons, which are all relevant to our day-to-day work in Data Science. I’m also particularly interested in the chance to hear how other teams are handling performance monitoring and scaling issues in live environments. If the schedule allows, it could also be a useful networking opportunity for future recruiting and technical partnerships.

Please let me know if you’d like me to provide the agenda, expected cost estimate, or a short business case before this is processed.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: leila.haddad@ironwillprocurement.com
Subject: Request to join Strategic Sourcing Leadership Forum in October

Hello,

I’d like to request approval to attend the Strategic Sourcing Leadership Forum taking place in Copenhagen from 06.10.2026 to 08.10.2026. I would be joining online, so no travel needed and this would be just me.

From the Procurement side, the agenda looks very relevant to the supplier strategy work we’re doing and the sessions on sourcing leadership would be useful for the planning cycle we start shortly after Q3. I expect it will also give me a better view of how other teams are approaching resilience and vendor collaboration, which has come up a lot lately.

If approved, I’ll make sure the timing does not interfere with ongoing deliverables and I can circulate a short summary afterward with the most applicable takeaways for the team. Since attendance is virtual, the request should only involve the registration.

Please let me know if you need any additional information from me to process this.

Best regards,
Leila Haddad
Procurement</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: arjun.mehta@bluequarrysystems.com
Subject: Approval request for upcoming security summits

Hello,

I’m writing to request approval for two upcoming events I’d like to attend.

First is the Cyber Defense &amp; Risk Summit in San Francisco, scheduled for 18.11.2026 through 20.11.2026. This would be in-person, and I’ll need travel for two attendees: Arjun Mehta and Priya Nair. We believe the sessions there would be especially valuable given the current risk review work and the broader conversations around incident response maturity.

The second event is the Secure Cloud Architecture Forum in Dublin, running 16.03.2027 to 18.03.2027. For that one, I would attend online, so no travel needed, and it would be just me. The cloud architecture focus overlaps well with several of the security design discussions already underway, so it feels like a practical fit rather than a nice-to-have.

I’m in Cybersecurity, and both events seem directly aligned with near-term priorities for the team. The San Francisco summit would help with external benchmarking and peer exchange, while the Dublin forum should be useful for more technical architecture perspectives without requiring additional travel budget.

If approved, I can coordinate schedules on our side and share a concise readout after each event so the wider team can benefit from the material as well.

Thanks for considering this request.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: elena.ionescu@novasproutlabs.com
Subject: Request for online attendance - Emerging Technology Research Summit

Hi,

I’d like to ask for approval for two of us to attend the Emerging Technology Research Summit in Stockholm from 27.10.2026 to 29.10.2026. We would join online, so no travel needed. The attendees would be Elena Ionescu and Andrei Popa.

This feels particularly relevant for the Research and Development group because the program appears to cover early-stage methods and applied research themes that connect pretty closely with work we’re currently exploring. I’m not expecting immediate implementation from every session, of course, but it should help us compare our direction with what other labs and product teams are prioritizing.

If it’s approved, we can divide sessions between us and then consolidate notes into one short internal recap for the rest of the team. That way we get broader coverage without too much disruption to the week.

Please let me know if there’s a preferred approval route or if you need the registration details sent separately.

Kind regards,
Elena Ionescu
Research and Development</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: thabo.mbeki@granitemesh.com
Subject: Summit approval request for late 2026 / early 2027

Hello,

I’d like to submit a request covering two upcoming events that are relevant to our current work.

The first is the Embedded Systems Engineering Summit in Munich, from 30.11.2026 to 02.12.2026. I would attend in person and I’ll need travel for that one. It would be just me.

The second is the Industrial Automation Forum in Osaka, scheduled for 10.02.2027 through 12.02.2027. That event would be online, so no travel needed, with three attendees from Engineering: Thabo Mbeki, Lerato Dlamini, and Sipho Khumalo.

Both events line up well with the technical direction of the team. The Munich summit looks particularly useful for deeper embedded systems discussions, while the Osaka forum seems broader and better suited for shared attendance so we can split sessions and compare notes afterward. I’m hoping the combination gives us both depth and range, rather than duplicating the same type of learning twice.

If this is approved, I’ll coordinate coverage with the team to make sure project timelines stay on track. We can also put together a short internal summary after each event, especially for the online forum since multiple people would be attending.

Please let me know if you’d prefer separate approvals for each summit or if one request is fine.

Regards,
Thabo Mbeki
Engineering</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: mariana.costa@eclipseharbor.com
Subject: Approval request to attend Corporate Communications Strategy Summit

Hello,

I’m requesting approval to attend the Corporate Communications Strategy Summit in Sydney, taking place from 13.10.2026 to 15.10.2026. This would be an in-person event, and I’ll need travel. The attendance would be just me.

I work in Communications, and the subject matter seems closely tied to the kind of planning and message coordination we’ve been discussing internally. In particular, I think the exposure to broader strategy conversations would be useful ahead of next year’s planning window and should help sharpen how we approach alignment across channels and stakeholder groups.

I know travel requests need a bit more scrutiny, so I wanted to send this early. If approved, I’ll keep the trip as lean as possible and share a summary afterward with any practical ideas we can apply, not just general conference notes. I’m mainly interested in attending sessions that speak to strategy, narrative consistency, and cross-functional communication planning.

Please let me know if you’d like me to submit any supporting details or estimated costs separately.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Approvals
From: kenji.watanabe@riverstoneholdings.com
Subject: Attendance request for upcoming finance forums

Hello,

I would like to request approval for two upcoming events relevant to our work in the Finance Department.

First, I am asking to register for the Treasury Innovation &amp; Risk Forum in Hong Kong, running from 09.11.2026 to 11.11.2026. We plan to join online, so no travel is needed. The attendees would be me and Mai Tanaka.

I would also like approval for the Global Financial Leadership Summit in Frankfurt, scheduled for 08.03.2027 through 10.03.2027. This one is on-site, and I would need travel arrangements as I would be attending alone.

Both events are closely aligned with our current priorities around treasury controls, risk visibility, and broader financial leadership planning. The first is useful for team benchmarking, while the Frankfurt event looks more senior-level and would be valuable for bringing back strategic insights for next years planning cycle.

Please let me know if you need registration links, estimated costs, or any additional internal forms completed. I can send those over right away.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: isabella.martinez@opalhorizonstudio.com
Subject: Request to attend Product Design Futures Summit

Hi team,

Id like to request approval for the Product Design Futures Summit in Milan, taking place from 20.01.2027 to 22.01.2027.

This would be an online attendance request, so no travel support is needed. Two of us from Design would join: Sofia Rinaldi and I. The program looks especially relevant to the work were doing around design systems, prototyping workflows, and how product teams are adapting to changing user expectations. Even attending remotely, I think it would be a strong opportunity to collect ideas we can bring back into current projects and team critiques.

If approved, Ill handle the registration details and share a short recap with the rest of the team afterward.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals Desk
From: omar.elsayed@summittrailfreight.com
Subject: Approval request - Global Logistics Transformation Summit, Doha

Dear team,

Please approve attendance for the Global Logistics Transformation Summit taking place in Doha from 22.10.2026 to 24.10.2026.

This is an in-person event, and travel will be required. We are proposing three attendees from Operations: myself, Lina Haddad, and يوسف Rahman. The agenda appears directly connected to several of the process and network-efficiency topics we have been working through this year, particularly around route resilience, warehouse coordination, and operating-model changes across regions.

Because this one is on-site, it would also give us a better chance to speak directly with vendors and peer operators rather than just sit through presentations. I expect that to be more useful for practical takeaways and follow-up contacts.

If there is a preferred process for booking flights and hotel after approval, please point me in the right direction and Ill coordinate with the others. Happy to provide the event link or a quick estimated budget as well.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Approvals Team
From: anya.kovalenko@wildorbitventures.com
Subject: Request for summit attendance approval

Hello,

Im writing to request approval for two events Id like to attend over the coming months.

The first is the Strategic Partnerships Growth Summit in Vienna, scheduled for 01.12.2026 to 03.12.2026. I would attend online only, so no travel is needed. That one would be just me.

The second is the Market Expansion Leadership Forum in Sao Paulo, taking place from 15.02.2027 through 17.02.2027. This is an on-site event, and travel support will be needed. For that forum, the proposed attendees are me and Rafael Mendes.

From the Business Development side, both events are a strong fit. The Vienna program seems more focused on partnership models and relationship-building approaches, which is useful for several conversations already in progress. The Sao Paulo forum looks more commercially broad, with a stronger emphasis on market entry and leadership perspective, so I think attending in person would be worthwhile there.

If approved, I can follow up with registration details, projected costs, and a short outline of expected value for each event.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Approvals
From: diego.fernandez@clearpathnetworks.com
Subject: Re: approval to join Enterprise IT Service Summit

Hi,

Could you please approve my attendance for the Enterprise IT Service Summit in Atlanta from 16.09.2026 to 18.09.2026?

Id be joining online, so no travel is required, and it would be just me from IT Support. The sessions look useful for service desk operations, support tooling, and incident-response improvements, which line up well with the issues weve been trying to tighten up internally. I think it would be a practical event rather than just high-level talk.

If this is fine, Ill move ahead with registration and share notes back with the team after the event.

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
Subject: Request for approval to attend Leadership Development &amp; Talent Summit

Hello,

I’d like to request approval to attend the Leadership Development &amp; Talent Summit in Vancouver, scheduled for 24.11.2026 through 26.11.2026. This would be an on-site event, so I’ll need travel arranged as well.

I’m planning for two attendees from Human Resources: myself and Keiko Tan. We have been looking for a stronger external program focused on leadership pipelines, succession planning, and manager capability building, and this summit seems closely aligned with a few priorities we’re already working through internally. I think it would be especially useful for us to bring back practical ideas rather than just high-level themes.

If approved, we would appreciate support with registration and standard travel booking for Vancouver. We can keep the trip fairly tight around the event dates.

Please let me know if you need any additional information, estimated cost details, or a formal justification note from Human Resources before moving this forward.

Thank you,
Aya Nakamura
Human Resources
aya.nakamura@stellarcovegroup.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Conference Approvals
From: rafael.silva@forgewaveindustries.com
Subject: 2027 summit attendance request

Hello,

I’m submitting a request covering two upcoming events I’d like approved for the Engineering team.

First is the Smart Manufacturing Engineering Forum in Detroit, running 05.01.2027 to 07.01.2027. I would attend that one online, with no travel needed, and it would be just me.

The second is the AI Systems &amp; Robotics Congress in Prague from 23.03.2027 through 25.03.2027. That one is in-person, and I’ll need travel support for three attendees total. The group would be me, Petra Novak, and Bruno Almeida.

The Detroit program is a good fit for keeping up with current manufacturing systems discussions without much cost or schedule disruption. For the Prague congress, the case is a bit broader: several of the sessions appear directly relevant to our automation roadmap and some robotics integration questions we’ve been working through this year. I’m not expecting immediate miracles from one event, of course, but I do think the exposure would help us compare approaches and bring back a few practical ideas.

If there’s a preferred process for handling the registration separately for the online forum and the travel-related approval for Prague, I’m happy to split the request into two forms. Otherwise, one approval note covering both would be great.

Thanks very much,
Rafael Silva
Engineering
rafael.silva@forgewaveindustries.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Travel Approval Team
From: mila.jovanovic@crystalforgepharma.com
Subject: Approval request for Quality Systems Leadership Summit in Basel

Dear team,

I am writing to request approval for attendance at the Quality Systems Leadership Summit taking place in Basel from 14.10.2026 to 17.10.2026.

This is an in-person event, so travel will be required. We are requesting attendance for two people from Quality Assurance. At the moment, the plan is for me and one colleague from the team to attend.

The program appears highly relevant to several topics we are currently managing, particularly around quality systems governance and leadership practices in regulated environments. From what I can see, the agenda is less promotional than some of the usual conferences and more focused on operational lessons, which is exactly the kind of thing that tends to be useful afterwards. I believe the event could help us benchmark our current approach and bring back ideas that are practical, not just theoretical.

If approved, could you please advise on next steps for registration and travel booking to Basel? I can also share any supporting material needed for internal approval.

Kind regards,
Mila Jovanovic
Quality Assurance
mila.jovanovic@crystalforgepharma.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: L&amp;D Approvals
From: tariq.rahman@glaciermintadvisors.com
Subject: Request to join Corporate Budgeting &amp; Planning Summit online

Dear colleagues,

I’d like to request approval to attend the Corporate Budgeting &amp; Planning Summit, which runs from 02.12.2026 to 04.12.2026 and is hosted from Edinburgh. I would be attending virtually, so no travel is needed, and it would be just me from the Finance Department.

The timing is useful for our planning cycle, and I expect the sessions on budgeting and forecasting trends to be relevant to work already underway. Since it is online, the request should be fairly low-impact from a cost standpoint while still being worthwhile from a development perspective.

Please let me know if you need anything else from me to confirm the registration.

Best regards,
Tariq Rahman
Finance Department
tariq.rahman@glaciermintadvisors.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals Team
From: lucia.bianchi@everfieldcreative.com
Subject: Request for two marketing event approvals

Hello team,

I’m sending through a request for approval for two upcoming events relevant to Marketing.

The first is the Performance Marketing Leaders Summit in New York, from 26.10.2026 to 28.10.2026. This one would be in-person and requires travel. We’d like approval for three attendees: me, Marco Rinaldi, and Sofia Conti.

The second is the Global Content Strategy Forum in Cape Town, scheduled for 01.03.2027 to 03.03.2027. I would attend that one online, so no travel is needed, and it would be just me.

There are slightly different reasons behind each request. The New York summit looks especially valuable for the broader team because the agenda seems heavily focused on performance measurement, paid growth strategy, and channel effectiveness, which ties directly to current campaign planning. Having three of us attend should help cover more sessions and compare takeaways afterward instead of relying on one person’s notes.

The Cape Town forum is a more targeted request for me personally, mainly because the content strategy side overlaps with a few cross-functional projects I’m supporting right now. Since that one is virtual, it feels like a practical add-on without creating travel cost.

If approved, please let me know whether you’d prefer separate submissions for the on-site and online events, or if this email can be used to start both.

Many thanks,
Lucia Bianchi
Marketing
lucia.bianchi@everfieldcreative.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: noah.mensah@pineforgecloud.com
Subject: Approval request for Customer Experience Operations Summit in Auckland

Hello Team,

I’d like to request approval to attend the Customer Experience Operations Summit in Auckland, taking place from 12.01.2027 to 14.01.2027.

This would be an on-site event, so I’ll need travel arrangements. The plan is for two of us from Customer Success to attend. I’m proposing that I go together with Aisha Boateng, since a lot of the agenda appears focused on service workflows, retention operations, and post-sale customer health programs that map closely to the work we’re doing now.

I think it would be useful for us to join in person rather than remotely, mainly because several sessions seem to be built around roundtables and operator-led discussions. We’ve been trying to tighten handoff points between onboarding and ongoing account support, and this summit looks relevant to that. It should also give us a good chance to bring back practical ideas rather than just broad conference talking points.

If approved, could you please advise on the next step for registration and travel booking? Happy to share the event link or a more detailed estimate if needed.

Best regards,
Noah Mensah
Customer Success
noah.mensah@pineforgecloud.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR and Travel Approvals
From: ece.demir@harborlinelawtech.com
Subject: Request to register for upcoming compliance forums

Dear Team,

I’m writing to request approval for two upcoming events I’d like to attend.

The first is the International Privacy &amp; Compliance Forum in Geneva, scheduled for 29.09.2026 through 01.10.2026. I would attend that one online, so no travel is needed, and it would be just me.

The second is the Corporate Governance &amp; Compliance Summit in Abu Dhabi, taking place from 18.02.2027 to 20.02.2027. That event would be in person, and travel would be required. For that summit, the proposed attendees are myself and Murat Aydin.

From a Legal perspective, both events are timely. The Geneva program looks especially useful for keeping current on privacy and cross-border compliance developments, while the Abu Dhabi summit seems more practical for broader governance frameworks and implementation discussions. I believe attending both would help us stay ahead of regulatory expectations and support internal policy work already in progress.

Please let me know if you’d like me to submit registration details separately for each event, or if there is a single approval flow for both.

Kind regards,
Ece Demir
Legal
ece.demir@harborlinelawtech.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: santiago.ruiz@redcedarcommerce.com
Subject: Re: Attendance approval for Global Enterprise Sales Summit

Hello,

Could you please approve my registration for the Global Enterprise Sales Summit in Madrid, running from 17.11.2026 to 19.11.2026?

I’d be attending online, so no travel is needed, and it would just be me. I’m in Sales, and the agenda looks closely aligned with several enterprise pipeline conversations we’re working through this year. In particular, the sessions around deal strategy and multi-stakeholder selling seem directly useful for the segment I cover.

I’d appreciate confirmation when you have a moment, and I can handle the registration right after that.

Thanks,
Santiago Ruiz
Sales
santiago.ruiz@redcedarcommerce.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Operations Approval Desk
From: fatima.zahra@nebularootanalytics.com
Subject: Summit attendance request for October and February

Dear Team,

I’d like to request approval for two upcoming events that would be valuable for our current work.

First, the Data Intelligence Strategy Summit in Paris is scheduled for 07.10.2026 to 09.10.2026. This would be an in-person event, so travel would be required. The expected attendees are two from Data Science: myself and Youssef Benali.

Second, I would also like to join the Advanced Analytics &amp; Machine Learning Summit in Bengaluru from 09.02.2027 to 12.02.2027. That one is available online, so no travel is needed, and I would attend on my own.

The reason I’m putting both forward now is that they serve slightly different purposes. The Paris summit seems more strategy-oriented and would be helpful for discussions around how teams are operationalizing data products and decision frameworks across the business. The Bengaluru event looks more technical, with stronger coverage of applied machine learning methods and implementation trends. Together, they would give a good balance of practical and strategic insight.

If approved, I’m happy to coordinate registration timelines and provide any further information needed.

Best,
Fatima Zahra
Data Science
fatima.zahra@nebularootanalytics.com</pre></div>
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
Subject: Request for attendance approval - Supplier Innovation &amp; Sourcing Summit

Dear Colleagues,

I’d like to submit a request to attend the Supplier Innovation &amp; Sourcing Summit in Warsaw, which is being held from 19.01.2027 to 21.01.2027.

This is an in-person event and will require travel. We are proposing three attendees from Procurement: myself, Jana Kralova, and Tomas Dvorak.

The event appears relevant to a number of sourcing initiatives already under way, particularly around supplier innovation, category strategy, and improving evaluation approaches for new vendors. Bringing three of us would be useful because the sessions seem to span both strategic sourcing and operational procurement topics, and it would allow us to divide coverage across the program instead of trying to capture everything through one attendee alone.

If the request is approved, please let me know the process for registration and travel booking. I can also provide a rough cost outline if that helps with planning.

Thank you,
Petr Svoboda
Procurement
petr.svoboda@ivystoneglobal.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: mei.lin@sunridgeapps.com
Subject: Attendance request for upcoming product summits

Hello,

I’d like to request approval to attend two upcoming events that are relevant to my current planning work.

The first is the Product Strategy and Roadmap Summit in San Diego, running 10.11.2026 to 12.11.2026. I would join online, so no travel is needed, and it would be just me attending.

I’m also requesting approval for the Global Product Leadership Summit in Copenhagen, scheduled for 17.03.2027 through 19.03.2027. That one is in-person, and I would need travel support. The expected attendees from our side would be me and Daniel Cho.

I believe both would be useful in different ways. The San Diego program looks especially aligned with roadmap planning and prioritization work we’re already doing, while the Copenhagen event seems broader and more leadership-focused, which would help as we prepare next year’s cross-functional planning cycle. If approved, I can share notes and a short readout back with the team afterward.

For reference, I’m writing from Product Management.

Please let me know if you need anything else from me to process this.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Training Approvals
From: andrei.popescu@tidalnova.com
Subject: Request to join Innovation Pipeline Management Summit

Hello team,

I’m requesting approval to attend the Innovation Pipeline Management Summit in Helsinki, from 06.10.2026 to 08.10.2026. I would be attending online, so there’s no travel involved, and this request is only for me.

I’m with Research and Development, and the topic is quite close to the work we’re doing around idea screening and handoff between early research and applied development. I expect the sessions to be useful, especially if there are practical case studies rather than just high-level panels.

If this can be approved, I’ll make sure to circulate a short summary afterward with the more relevant takeaways for the team.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Events Approval Desk
From: salma.benyoussef@maplepeakpr.com
Subject: Approval request for communications and public affairs summits

Dear team,

I’m reaching out to request approval for two upcoming summit attendances connected to our work in Communications.

First, I’d like approval for the Global Public Affairs Summit in Washington, taking place 03.11.2026 to 05.11.2026. This would be an in-person trip and would require travel arrangements. The planned attendees are Salma Ben Youssef and Karim Haddad.

Second, I’d like to attend the Corporate Communications Strategy Summit in Brisbane from 24.02.2027 to 26.02.2027. For that one, I would join virtually, so no travel would be needed, and it would be only me.

The Washington event seems especially timely given the amount of stakeholder and reputation-sensitive work on our plate lately. Having two people there should help us divide sessions and capture more useful information, especially if there are concurrent tracks. The Brisbane summit, even though online, also looks worthwhile because it appears to focus more on planning frameworks and message consistency, which would be practical for our team.

If approved, I’m happy to consolidate notes from both events into one internal recap so others can benefit too.

Thank you for considering this request.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: ivan.horvat@greenquarryfoods.com
Subject: Request for approval - Food Supply Chain Excellence Summit

Hello,

Please approve attendance for the Food Supply Chain Excellence Summit in Rotterdam, scheduled for 13.10.2026 to 15.10.2026.

This would be an in-person event, so I’ll need travel arranged. We are planning for two attendees from Operations: me and Petra Kovač.

The agenda appears closely tied to supplier coordination, planning resilience, and execution standards, which makes it very relevant for the issues we’ve been working through this year. Having both of us attend would be helpful because we cover different parts of the flow and could compare notes across sessions instead of relying on one perspective only. I also expect there may be practical examples from food businesses facing similar operational constraints, which would be useful for us.

If the request is approved, we can prepare a short debrief for the wider team after the summit.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training and Conference Approvals
From: linh.nguyen@cobaltmeadow.com
Subject: Request to attend engineering summits in December and March

Hi,

I’d like to submit an approval request for two engineering events that look highly relevant to upcoming platform work.

The first is the Platform Engineering World Summit in Seattle, from 15.12.2026 to 17.12.2026. I would attend online, so no travel is required, and this one would be just me.

The second is the Distributed Systems Architecture Forum in Tallinn, taking place 11.03.2027 to 13.03.2027. That event is in-person and would require travel. We’re proposing three attendees from Engineering for it: Linh Nguyen, Arjun Patel, and Huy Tran.

The reason I’m grouping these together is that they serve slightly different purposes. The Seattle summit seems more operational and current-state focused, which is useful for the platform side of our day-to-day work. The Tallinn forum, on the other hand, looks deeper on architecture decisions and distributed system design tradeoffs. Since that area affects multiple teams, having three of us attend in person would make sense; we could split sessions, compare approaches, and bring back something more complete than a single attendee probably could.

I’m in Engineering, and I think both events would have clear practical value rather than being only general inspiration. If approved, I can organize a short internal knowledge-share after each one.

Thanks very much,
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
Subject: Request to join Clean Energy Partnerships Summit online

Hello Approval Team,

I’d like to request approval to attend the Clean Energy Partnerships Summit taking place in Oslo from 25.11.2026 to 27.11.2026. I would be joining remotely rather than on-site, so no travel will be needed and it would be just me attending.

From the Business Development side, this summit looks very relevant to the partnership conversations we expect to be having next year, especially around cross-border project development and utility relationships. Even attending online, I think the sessions and networking windows could be useful for identifying organizations we may want to follow up with afterward. I’m also expecting the policy and financing panels to be helpful background for a few discussions already in motion.

Because it is a virtual format for me, the cost impact should be minimal compared with an in-person trip, and I can still stay available for urgent internal matters during the event if needed. My plan would be to attend the key live sessions each day, keep notes, and circulate a short summary to the team afterward so the value extends beyond my participation.

Please let me know if you need anything else from me to process the request.

Best regards,
Carlos Mendez
Business Development
carlos.mendez@horizonmintenergy.com</pre></div>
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
Subject: Approval request for upcoming cybersecurity summit attendance

Hello Team,

I’m writing to request approval for two upcoming event attendances.

First, I’d like approval for the Global Cyber Resilience Summit in Tel Aviv, scheduled for 08.12.2026 through 10.12.2026. This would be an in-person trip, and travel arrangements will be needed. The attendees would be me and Omar Haddad.

Second, I’m requesting approval to attend the Identity Security Leadership Forum in Boston from 23.02.2027 to 25.02.2027. I would join that one online, so no travel is required, and that attendance would be just me.

Both events are highly relevant to current priorities in Cybersecurity. The Tel Aviv summit appears especially strong on resilience planning, incident coordination, and infrastructure protection, which lines up well with the work we are doing around readiness and response maturity. Having two of us there on-site would also help us split tracks and bring back broader coverage. The Boston forum is more focused on identity strategy and leadership discussions, which would be useful as we continue refining our access governance approach and longer-term identity roadmap.

If approved, I’ll make sure we consolidate notes and share a practical readout with the wider team after each event. For the on-site summit, we would keep travel as efficient as possible and align bookings with company policy.

Thanks in advance for reviewing this request.

Kind regards,
Zara Ali
Cybersecurity
zara.ali@blackreefsecurity.com</pre></div>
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
Subject: Strategic Finance Transformation Summit approval request

Dear Colleagues,

I would like to request approval for attendance at the Strategic Finance Transformation Summit in Luxembourg, taking place from 20.10.2026 to 22.10.2026. This is an on-site event, so travel will be required.

The proposed attendees are three from our side: myself, Sabine Keller, and Lukas Frei.

As part of the Finance Department, we see this summit as a timely opportunity to gather practical insight on finance operating models, planning modernization, process efficiency, and governance approaches that are becoming increasingly relevant to our current work. Several of the agenda themes appear closely aligned with the questions we’ve been discussing internally around transformation sequencing and how to balance control requirements with better reporting speed.

There is also value in having three attendees rather than one. We can cover different session tracks, compare perspectives in real time, and return with a more complete summary for the broader team. My expectation is that this will be more useful than a single-person attendance because the summit seems to combine strategic sessions with detailed implementation discussions, and it is difficult for one person to capture both properly.

If the request is approved, we will coordinate travel responsibly and follow company policy for booking and expenses. We can also prepare a short debrief afterward with takeaways relevant to budgeting, systems, and transformation planning.

Thank you for considering this request.

Sincerely,
Gregor Müller
Finance Department
gregor.muller@alpenvistaag.com</pre></div>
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
Subject: Request to attend People Operations Leadership Summit online

Dear Team,

I’m requesting approval for attendance at the People Operations Leadership Summit in Bangkok, running from 14.01.2027 to 16.01.2027. This would be an online attendance, so no travel is needed.

The attendees would be two of us: myself and Ploy Srisawat.

From the Human Resources perspective, the program looks useful for several priorities we’re already working through, especially people processes, manager support, and scaling operations more consistently across properties. Since the event is virtual, it gives us a fairly efficient way to access current practices and hear how other organizations are handling similar operational challenges without the added cost or time of travel.

Having two attendees should also help. One of us can focus more on operational process sessions while the other tracks leadership and employee experience topics, then we can combine notes and share back a clearer summary with the rest of the team. That feels like the best use of it.

Please let me know if you’d like me to submit any additional details before this can be approved.

Best,
Nok Chaiya
Human Resources
nok.chaiya@brightshorehotels.com</pre></div>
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
Subject: Re: Approval request for design summit participation

Hello,

I’d like to request approval for two upcoming events that would be valuable for our team.

The first is the Design Systems Innovation Summit in Copenhagen, from 22.09.2026 to 24.09.2026. I’m requesting to attend that one in person, so I would need travel arrangements. That would be just me attending.

The second is the User Experience Research Forum in Portland, scheduled for 02.03.2027 through 04.03.2027. For that event, the plan is to attend online, with no travel needed. Two of us would join: me and Maja Petrić.

In Design, both of these are relevant but in slightly different ways. The Copenhagen summit seems especially useful for system thinking, component governance, and cross-functional design operations, which connects pretty directly to the consistency issues we’ve been trying to solve lately. Being there on-site would likely make the workshops and peer discussions more worthwhile than trying to follow secondhand recaps.

The Portland forum is a better fit as a virtual event because the value there is more in the research talks and methodology discussions. Splitting attendance between me and Maja should help us cover more sessions and compare notes afterward, especially if there are parallel tracks on synthesis, participant recruitment, and applied research practice.

If approved, I’ll make sure both events result in something practical for the wider team, not just attendance for attendance’s sake — probably a short recap deck and a working session after each one.

Thanks for considering it.

Kind regards,
Ana Kovač
Design
ana.kovac@ivorypixelstudio.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Events Team
From: kwame.boateng@suncrestmobility.com
Subject: Request for approval to attend Mobility Market Growth Summit in Johannesburg

Hello Team,

I’d like to request approval to attend the Mobility Market Growth Summit in Johannesburg from 27.10.2026 to 29.10.2026.

This would be an in-person event, so I’ll need travel arrangements as well. From the Sales side, I’m hoping to attend together with Ama Mensah, so it would be for two of us in total.

I think the summit could be useful for us as we look at market expansion conversations and new partnership opportunities across the region. Even if I’m keeping this note brief, it feels like a good fit for the work currently on our plate, especially around pipeline growth and distributor discussions.

If approved, could you please advise on the next steps for registration, flights, and hotel booking? I can also send any additional details you need.

Thanks very much,
Kwame Boateng
Sales
kwame.boateng@suncrestmobility.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR and Conference Approvals
From: emilia.nowak@northloopsystems.com
Subject: Attendance request for upcoming support conferences

Hi,

I’m writing to request approval for two upcoming events I’d like to attend.

The first is the IT Operations and Support Summit in Budapest, running 18.11.2026 through 20.11.2026. I would join that one online, so no travel would be needed. That request is just for me.

The second is the Enterprise Service Desk Forum in Denver, scheduled for 09.03.2027 to 11.03.2027. That one is on-site, and I would need travel support. I’m planning this as a three-person group: myself, Tomasz Zieliński, and Marta Lewandowska.

Both events are directly relevant to the work we’re doing in IT Support, especially around ticket flow, service desk processes, and incident response consistency. The Budapest event seems like a practical way to pick up current ideas without additional travel cost, while Denver looks broader and more team-oriented, particularly for improving how we handle enterprise support operations.

If there are separate approval steps for the online registration versus the travel-based event, please let me know and I’ll complete them accordingly.

Best regards,
Emilia Nowak
IT Support
emilia.nowak@northloopsystems.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: farah.hassan@violetbridgefashion.com
Subject: Approval request - Retail Brand Experience Summit

Dear Team,

Could I please get approval to attend the Retail Brand Experience Summit in Milan, taking place from 04.11.2026 to 06.11.2026?

I would be joining virtually, so no travel support is needed, and it would be just me attending. The agenda looks highly relevant to the work we’re doing in Marketing, particularly around customer-facing storytelling, brand presentation, and the way retail experience is evolving across channels.

I’m especially interested because a lot of the discussions seem likely to overlap with projects we’ve been shaping recently, and this feels like a useful chance to gather a few outside perspectives without a large cost commitment. If approval is straightforward, I’m happy to handle the registration right away and share a short summary afterward with the team.

Please let me know if you need anything else from me to confirm attendance.

Kind regards,
Farah Hassan
Marketing
farah.hassan@violetbridgefashion.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Admin and Travel Coordination
From: joao.pereira@harborstonemarine.com
Subject: Request to attend two operations-related summits

Good afternoon,

I would like to submit an approval request for two upcoming events that are relevant to my current work.

First, I’m requesting attendance at the Maritime Operations Leadership Summit in Lisbon from 16.12.2026 to 18.12.2026. This is an in-person event, so I’ll need travel arranged. The plan is for two attendees: myself and Ricardo Matos.

Second, I’d also like approval for the Global Logistics Transformation Summit in Panama City, scheduled for 16.03.2027 through 18.03.2027. For that one, I would participate online only, with no travel required. That request is just for me.

Both events connect well to the priorities we’ve been working through in Operations. The Lisbon summit seems particularly relevant for day-to-day execution, leadership practice, and operational alignment in a maritime setting. The Panama City event looks more focused on broader logistics change, which could still be valuable even through virtual participation, especially if there are sessions on network efficiency and cross-border coordination.

If it helps, I can provide a short business justification for each separately, but I wanted to send the core request now so it’s on your radar early.

Obrigado,
João Pereira
Operations
joao.pereira@harborstonemarine.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Events Approval Desk
From: mina.park@cloudcanyoncrm.com
Subject: Client Success Innovation Summit attendance request

Hello,

I’m reaching out to request approval for attendance at the Client Success Innovation Summit in Seoul, scheduled for 06.10.2026 to 08.10.2026.

This one would be in person, and I would need travel arrangements. We are hoping to send three people from the team: myself, Jisoo Han, and Daniel Choi.

The reason I’m flagging this fairly early is that the event appears closely aligned with several of the customer lifecycle and retention initiatives we’ve been discussing recently in Customer Success. From the preliminary agenda, it seems likely there will be useful sessions on onboarding design, account health strategy, adoption measurement, and scaling support for higher-touch client segments. Those are all areas where practical ideas from other teams and companies could translate into immediate improvements for us.

I also think there’s value in attending as a small group rather than individually. If the three of us join, we can split sessions, compare notes, and bring back a more complete summary for the rest of the team afterward. That usually makes the learning much more actionable than having one person try to cover everything alone.

Please let me know what approvals or forms are needed on my side, and I’ll take care of them.

Best,
Mina Park
Customer Success
mina.park@cloudcanyoncrm.com</pre></div>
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
