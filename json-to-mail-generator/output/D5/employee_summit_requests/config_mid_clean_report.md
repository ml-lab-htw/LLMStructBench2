# Dataset Report

- Cases: **77**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_clean` |
| **tier_name** | |
| `tier_name` | `Midlength Clean Configuration` |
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
| `e_length` | `3` |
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@quantumbloom.io
From: amina.okafor@quantumbloom.io
Subject: Request to attend upcoming engineering summits

Hello,

I’d like to request approval for two upcoming events relevant to our current work.

First, I’m asking for in-person attendance at the AI Systems &amp; Robotics Congress in Berlin, running 14.10.2026 to 16.10.2026. I’ll need travel for that one, and the plan is for two of us to attend: me and Daniel Eze. It looks closely aligned with the robotics systems work we’ve been discussing.

I’d also like approval to join the Cloud Infrastructure Strategy Forum in Singapore from 08.01.2027 to 10.01.2027. That one is online, so no travel needed, and it would be just me.

Please let me know if you need anything else from my side.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@cedarcrestcapital.com
From: hiro.tanaka@cedarcrestcapital.com
Subject: Approval request for Global Financial Leadership Summit

Dear Team,

I would like to request approval to attend the Global Financial Leadership Summit in Zurich from 21.11.2026 through 24.11.2026. This would be an in-person event, and I will need travel arrangements. The attendance would be just me.

I believe the sessions on financial leadership and market outlook would be useful for upcoming planning work, and I can share notes with the wider team afterward.

Thank you for your consideration.

Kind regards,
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
Subject: Summit attendance request for December and February

Hi,

I’m sending over a request for two upcoming events.

For the Digital Brand Innovation Summit in Barcelona, 03.12.2026 to 05.12.2026, we’d like to join online. No travel is needed, and the attendees would be Sofia Petrov, Elena Markovic, and Lucas Meyer.

I’m also requesting approval for the Global Content Strategy Forum in Toronto from 17.02.2027 to 19.02.2027. That one is in-person, so I’ll need travel, and the attendance would be just me.

Both events are relevant to current campaign and content planning, especially going into next year.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@silverpineworks.com
From: mateo.alvarez@silverpineworks.com
Subject: Request to join Workforce Culture &amp; Talent Summit

Hello,

Could you please approve attendance for the Workforce Culture &amp; Talent Summit in Amsterdam, taking place 28.09.2026 to 30.09.2026?

This one would be online, so no travel needed. We’re planning for two attendees from Human Resources: myself and Noor de Vries. It seems useful for some of the culture and retention conversations we’ve been having internally.

Appreciate it,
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
Subject: Attendance approval request for product-related forums

Dear Approvals Team,

I’m requesting approval for two events coming up over the next few months.

The first is the Global Product Leadership Summit in London, scheduled for 12.11.2026 to 14.11.2026. This is an in-person event, so I will need travel, and the attendance would be just me.

The second is the Customer Experience Design Forum in Melbourne from 09.03.2027 to 11.03.2027. That one will be attended online, with no travel needed. We’d like to have two participants for it: me and Anika Rao.

I think both would be helpful from a planning perspective, especially as we refine roadmap and experience priorities.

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
Subject: Request to attend International Contract Management Forum

Hello,

I would like to request approval to attend the International Contract Management Forum in Casablanca, running from 30.09.2026 to 02.10.2026. I would be joining virtually, so no travel needed, and it would be just me.

The sessions look closely aligned with several agreement review topics our Legal team has been handling lately, so I believe it would be useful.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Approvals
From: katarzyna.zielinska@opalstreaminsights.com
Subject: Summit attendance approval request

Good morning,

I am requesting approval for two upcoming events I would like to attend.

First, the Predictive Analytics Leadership Summit in Dublin, from 01.12.2026 to 03.12.2026, would be in-person. I would need travel for that one, and the plan is for two of us to attend: myself and Marek Nowak.

Second, I would like to join the Data Intelligence Strategy Summit in Montreal, taking place 03.03.2027 to 05.03.2027. That one is online, with no travel needed, and I would attend on my own.

Both are relevant to current Data Science planning, especially around model strategy and stakeholder-facing analytics direction.

Kind regards,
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
Subject: Approval request for Retail Sourcing and Vendor Summit

Hi team,

Could you please approve attendance for the Retail Sourcing and Vendor Summit in Santiago, scheduled for 12.01.2027 through 14.01.2027? This would be an on-site event, so I’ll need travel arranged. The attendance would be for two people from Procurement.

It should be helpful for supplier discussions we have coming up early next year, particularly on vendor performance and sourcing benchmarks.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Approvals
From: aiko.yamamoto@lakesidebio.com
Subject: Request to attend upcoming research summits

Dear team,

I’m writing to request approval for two summit attendances over the coming cycle.

The first is the Biotech Innovation Research Summit in Boston, from 21.10.2026 to 23.10.2026. I would join virtually, so no travel is required, and it would be just me.

The second is the Emerging Technology Research Summit in Vienna, taking place 25.02.2027 to 27.02.2027. That one is in-person, and I would need travel support. We expect two attendees for that event: myself and Kenji Sato.

Both programs appear highly relevant to current work in Research and Development, especially where new platform methods and applied research trends overlap.

Thank you for considering this.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Employee Development
From: petar.dimitrov@graniteecho.com
Subject: Media Relations Leadership Summit attendance request

Hello,

I’d like to request approval to attend the Media Relations Leadership Summit in Athens on 13.11.2026 to 15.11.2026. I would participate online, with no travel needed, and the request is for just me.

The agenda seems useful for a few communications planning areas we are working through at the moment, particularly external messaging and press coordination.

Sincerely,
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
Subject: Attendance request for Platform Product Strategy Summit

Hello,

I’d like to request approval to attend the Platform Product Strategy Summit in Rome from 07.01.2027 to 09.01.2027. This would be an in-person event, and I’ll need travel arrangements.

From Product Management, I’m planning for three of us to attend: myself, Luca Bianchi, and Sofia Conti. I think it would be useful for aligning our roadmap discussions and bringing back current platform strategy insights for the team.

Please let me know if you need anything else from my side to move this forward.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@byteharvest.io
From: rohan.kapoor@byteharvest.io
Subject: Request to attend upcoming architecture and platform summits

Hello,

I’m writing to request approval for two upcoming events.

First, I’d like to join the Software Architecture Leadership Forum in Austin, running 28.10.2026 to 30.10.2026. I would attend online, so no travel needed. That one would be just me.

Second, I’m requesting approval for the Platform Engineering World Summit in Zurich from 01.03.2027 to 03.03.2027. This one is in-person, and I’ll need travel. For that event, two of us from Engineering are planning to attend: me and Anika Meier.

Both are highly relevant to our current platform and design work, especially the Zurich event.

Thanks in advance,
Rohan Kapoor</pre></div>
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
Subject: Approval request – Investor Relations and Finance Summit

Dear Team,

I would like to request approval for attendance at the Investor Relations and Finance Summit in Stockholm, scheduled for 15.10.2026 through 17.10.2026.

This is an in-person event, so travel will be required. Two of us from the Finance Department would attend: myself and Erik Lund. The agenda looks closely aligned with our investor reporting and market communication priorities for next year, so it should be valuable to have coverage from our side.

Please let me know the next steps when convenient.

Kind regards,
Helena Svensson</pre></div>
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
Subject: Request to attend Agritech Partnerships Summit

Hello,

I’m requesting approval to attend the Agritech Partnerships Summit in Nairobi from 17.11.2026 to 19.11.2026. I would be joining virtually, so no travel is needed.

This would be just me from Business Development. It seems like a good opportunity to stay close to partnership trends and potential collaboration models in the agritech space.

Many thanks,
Samir Gupta</pre></div>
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
Subject: Summit attendance approval request

Dear Approvals Team,

I’d like to request approval for two upcoming events relevant to our Human Resources planning.

The first is the Hospitality Talent Strategy Forum in Miami, taking place 08.12.2026 to 10.12.2026. This one is in-person, and travel would be needed. We are proposing attendance for three colleagues: myself, Daniela Ruiz, and Marcus Lee.

The second is the People Operations Leadership Summit in Dublin, scheduled for 18.03.2027 to 20.03.2027. I would attend that one online, so no travel needed. For Dublin, it would be just me.

Both events would be helpful from a workforce planning and retention perspective, especially as we refine next year’s people priorities.

Thank you,
Natalia Garcia</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR &amp; Learning Approvals &lt;hr@silentgrovesystems.com&gt;
From: Chen Wei &lt;chen.wei@silentgrovesystems.com&gt;
Subject: Request to join Network Security Operations Summit

Hello,

I’d like approval to attend the Network Security Operations Summit in Taipei from 22.10.2026 to 24.10.2026. This would be online, so no travel is needed.

From Cybersecurity, I’m planning for two attendees: myself and Lin Yu. The sessions look relevant to our current monitoring and response work, especially around security operations coordination.

Please let me know if you need anything else from me to process this.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations &lt;peopleops@sunspangoods.com&gt;
From: Amara Ncube &lt;amara.ncube@sunspangoods.com&gt;
Subject: Approval request for Consumer Brand Growth Summit attendance

Hi team,

I’m requesting approval to attend the Consumer Brand Growth Summit in Lagos, running 26.11.2026 through 28.11.2026. This one is on-site, so I’ll need travel arrangements and related approval as well.

It would be just me attending from Marketing. I think it would be useful for next year’s campaign planning and regional brand positioning work, especially since several consumer growth sessions seem closely aligned with what we’ve been discussing internally.

Please let me know the next step when you have a moment.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Conference Approvals &lt;approvals@stonebranchmanufacturing.com&gt;
From: Marek Kowalski &lt;marek.kowalski@stonebranchmanufacturing.com&gt;
Subject: Summit attendance request for upcoming Operations events

Good morning,

I’d like to request approval for two upcoming events relevant to Operations.

First, the Manufacturing Operations Excellence Summit in Katowice, 05.11.2026 to 07.11.2026, will be attended online. No travel is needed for that one. We would have two people joining: myself and Piotr Nowak.

Second, I’m requesting approval for the Operational Excellence World Summit in Houston from 10.02.2027 to 12.02.2027. That event is in-person, and I’ll need travel support. For Houston, it would be just me.

Both programs seem useful for process improvement benchmarking and practical operations leadership takeaways.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Development &lt;training@emberleafinteriors.com&gt;
From: Ines Ferreira &lt;ines.ferreira@emberleafinteriors.com&gt;
Subject: Interior Design Innovation Summit approval

Hello,

Could I please get approval to attend the Interior Design Innovation Summit in Barcelona on 19.01.2027 to 21.01.2027? I would be joining online, so no travel is needed.

It would be just me from Design. The agenda looks closely connected to the materials and concept work we’ve been building recently, so I think it would be worth attending.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Employee Development &lt;development@northcovehealth.com&gt;
From: Yara Khoury &lt;yara.khoury@northcovehealth.com&gt;
Subject: Request for approval - upcoming leadership summits

Hi,

I’m writing to request approval for two summit attendances over the next two cycles.

The first is the Patient Experience Leadership Summit in Dubai, from 06.10.2026 to 08.10.2026. This is an in-person event, and travel would be needed. We’re proposing two attendees from Customer Success: myself and Rami Haddad.

The second is the Customer Retention Leadership Summit in Manchester, scheduled for 09.03.2027 to 11.03.2027. That one would be attended online, so no travel is required. For the Manchester program, it would be just me.

Both events are closely related to customer journey quality and long-term retention themes we’ve been working through, so I believe they would be valuable.

Best,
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
Subject: Approval request for Telecom Revenue Acceleration Summit

Hello,

I would like to request approval for our team to attend the Telecom Revenue Acceleration Summit in Johannesburg from 11.11.2026 to 13.11.2026. This would be an in-person event, and I’ll need travel arranged for the group.

The Sales team members planning to attend are Bongani Ndlovu, Lerato Maseko, and Kabelo Khumalo. We believe the sessions on revenue growth and commercial strategy will be useful for our planning cycle and should give us ideas we can apply back into the pipeline work.

Please let me know if you need any other details to move this forward.

Kind regards,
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
Subject: Request to join Cloud Support and Reliability Forum

Hello,

I’m requesting approval to attend the Cloud Support and Reliability Forum online from 23.09.2026 to 25.09.2026. This would be just me, and no travel is needed.

I work in IT Support, and the agenda looks closely aligned with the incidents and platform stability issues we’ve been handling lately, so it should be directly relevant.

Thank you for considering it.

Best regards,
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
Subject: Engineering summit attendance request

Dear Team,

I’m writing to request approval for two upcoming summit attendances.

First, I would like approval for the Autonomous Mobility Engineering Summit in Stuttgart, taking place 02.12.2026 to 04.12.2026. This is an in-person event and travel will be needed. The attendees would be Javier Ortega and Marta Keller.

Second, I would also like to attend the Embedded Systems Engineering Summit in Taipei from 11.03.2027 to 13.03.2027. I would join that one virtually, so no travel is required, and it would be just me.

From the Engineering side, both events are closely related to our current development work, especially around systems integration and architecture decisions. Please let me know if I should submit anything else with this request.

Sincerely,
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
Subject: Approval request: International Arbitration and Compliance Summit

Dear Approvals Team,

Please approve attendance for the International Arbitration and Compliance Summit in Paris, scheduled for 14.01.2027 through 16.01.2027. This will be in person, and travel arrangements will be needed.

Two of us from Legal would attend: Soraya Haddad and Julien Mercier. The event is highly relevant to the cross-border matters we have been reviewing, particularly on the compliance side, and it would be beneficial to bring back practical updates for the team.

I would appreciate your approval when convenient.

Best,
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
Subject: Request for attendance approval for upcoming summits

Hello,

I’d like to request approval for two upcoming events.

The first is the Machine Learning Infrastructure Summit in Tokyo, from 20.10.2026 to 22.10.2026. I would attend online, just me, and no travel would be needed.

The second is the Predictive Analytics Leadership Summit in London, scheduled for 22.03.2027 to 24.03.2027. That one is in person, and travel will be required. The planned attendees are Takeshi Ito, Hana Sato, and Daniel Brooks.

I’m part of Data Science, and both events look useful from slightly different angles: one is more technical and operational, while the London summit seems stronger on strategy and leadership. If approved, I can share notes back with the team afterward.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: larissa.becker@harborpeakretail.com
Subject: Request to attend Global Procurement Transformation Summit

Hello,

I’d like to request approval to attend the Global Procurement Transformation Summit in Hamburg from 27.11.2026 to 29.11.2026. This would be online attendance only, so no travel is needed, and it would be just me.

As part of Procurement, I think the sessions on transformation trends and supplier process improvements could be useful for our planning work next year.

Thanks in advance.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Approvals
From: nicolas.dupont@moonfieldmaterials.com
Subject: Summit attendance approval request

Hello,

I’m requesting approval for two upcoming events relevant to my work in Research and Development.

First, I would like to attend the Advanced Materials Innovation Summit in Lyon, from 18.11.2026 to 20.11.2026, together with Claire Moreau. This one is in-person, so we’ll need travel arranged.

Second, I’d like to join the Innovation Pipeline Management Summit in Vancouver from 17.02.2027 to 19.02.2027. That one is online, no travel needed, and it would be just me attending.

The Lyon event is especially timely for current materials testing discussions, and the Vancouver program looks useful from a portfolio planning angle as well.

Please let me know if you need any additional details from my side.

Best,
Nicolas Dupont</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Approvals
From: alina.stoica@wildfernmedia.com
Subject: Approval request for Strategic Media Communications Summit

Hi team,

Could you please approve attendance for the Strategic Media Communications Summit in Bucharest, running 07.10.2026 through 09.10.2026? This would be an in-person trip for two people from Communications, so travel would be needed.

The attendees would be me and Andrei Pavel. We’re looking at this mainly because the agenda seems closely aligned with campaign planning, media response coordination, and broader messaging work coming up later in the year.

If approved, we’ll sort the booking details right after.

Kind regards,
Alina Stoica</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: L&amp;D and Travel Desk
From: rahul.iyer@coppertrailsoftware.com
Subject: Re: Product summit attendance request

Hello,

I’m sending over a request for approval for two product events next cycle.

1) Enterprise Product Leadership Forum, Bengaluru, 30.11.2026 to 02.12.2026
This one would be online, no travel needed, and it’s just me attending.

2) Platform Product Strategy Summit, Berlin, 04.03.2027 to 06.03.2027
This would be in-person, and I’ll need travel for two attendees from Product Management.

I think both are relevant in different ways — the Bengaluru sessions look helpful for leadership alignment, while the Berlin summit seems more directly tied to platform roadmap and cross-functional strategy topics.

Please let me know if I should submit anything else along with this request.

Regards,
Rahul Iyer</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Approval Inbox
From: sara.alami@olivebranchenergy.com
Subject: Request to join Energy Finance Leadership Summit

Good morning,

I’d like to request approval for attendance at the Energy Finance Leadership Summit in Abu Dhabi, scheduled for 21.01.2027 to 23.01.2027. We would attend virtually, so no travel is needed.

From the Finance Department side, the proposed attendees are me, Omar Haddad, and Leila Mansouri. The program appears relevant for budgeting outlooks, capital planning discussions, and wider sector finance developments, so it would be valuable for the team to join live rather than review materials afterward.

Please confirm if this can be approved.

Best regards,
Sara Alami</pre></div>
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
Subject: Request to attend Venture Growth and Partnerships Summit

Hello,

I’d like to request approval to attend the Venture Growth and Partnerships Summit in Warsaw from 15.10.2026 to 17.10.2026. This would be on-site, and I’ll need travel arrangements since I’m planning to attend in person.

I’m requesting this for just me. Given my work in Business Development, I expect the sessions and networking to be directly useful for current partnership conversations and lead generation.

Please let me know if you need anything else from me to process it.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hroperations@riverskyeducation.com
From: ji.eun.kim@riverskyeducation.com
Subject: Approval request for upcoming leadership summits

Dear Team,

I’m writing to request approval for two upcoming events.

First, I would like to join the Education Workforce Leadership Summit in Seoul, running 09.11.2026 to 11.11.2026, as an online attendee. Ji-eun Kim and Min-seo Park would both participate, so no travel would be needed for that one.

I’d also like approval to attend the Leadership Development &amp; Talent Summit in Auckland from 11.02.2027 to 13.02.2027. That event would be on-site, and I would need travel support. This second request is for me only.

Both are closely aligned with Human Resources planning for next year, especially around talent retention and manager capability development.

Thank you for reviewing this.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@blueorbittravel.com
From: daniela.paredes@blueorbittravel.com
Subject: Travel Brand Innovation Summit attendance request

Hi,

Could you please approve attendance for the Travel Brand Innovation Summit in Lima, from 03.12.2026 through 05.12.2026? Daniela Paredes and Valeria Soto would attend in person, and we would need travel booked.

This would be valuable for Marketing as we’re shaping next season’s campaign direction and looking at stronger brand partnerships in the region. If approved, I can send over any additional details needed.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: training-approvals@graniteveilsecurity.com
From: khalid.mansour@graniteveilsecurity.com
Subject: Request to attend cyber summit sessions

Dear Approvals Team,

I’d like to request approval for two events over the coming cycle.

The first is the Security Operations Center Summit in Riyadh, scheduled for 28.09.2026 to 30.09.2026. I would attend online, so there is no travel needed. That request is for just me.

The second is the Global Cyber Resilience Summit in Amsterdam, from 02.03.2027 to 04.03.2027. For that event, Omar Al-Harbi and I would attend on-site, and we would need travel support.

Both are relevant to our Cybersecurity priorities, particularly operational resilience and incident response maturity, and I believe the mix of virtual and in-person participation makes sense here.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: corporateapprovals@pinecrestpharma.com
From: milena.vukovic@pinecrestpharma.com
Subject: Approval needed for Pharmaceutical Operations Excellence Summit

Hello,

I’m requesting approval to attend the Pharmaceutical Operations Excellence Summit in Basel on 12.11.2026 to 14.11.2026. I would be attending on-site, and I’ll need travel arrangements for the trip.

This request is for just me. The agenda looks very relevant to current Operations priorities, especially around process efficiency and site coordination, so I think it would be worthwhile.

Please let me know if you’d like a cost estimate or any further information.

Sincerely,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: hassan.jalloh@verdantroutecargo.com
Subject: Request to attend Freight Sales Strategy Summit online

Hello,

I’d like to request approval to attend the Freight Sales Strategy Summit in Nairobi from 13.01.2027 to 15.01.2027. This would be online, so no travel needed.

From Sales, I’m planning for two of us to join, as the sessions look useful for pipeline planning and regional account strategy going into Q1. If approved, we’ll share notes back with the wider team afterward.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR &amp; Approvals
From: olga.markova@lumenframecreative.com
Subject: Approval request for upcoming summit attendance

Hello,

I’m writing to request approval for two upcoming events.

First, I’d like to attend the Visual Identity Leadership Summit in Prague, 21.10.2026 to 23.10.2026, in person. This one will require travel. The planned group is Olga Markova, Petra Němcová, and Milan Král.

I’d also like approval for the Design Systems Innovation Summit in San Francisco, scheduled for 24.03.2027 to 26.03.2027. That one is online, just me, so no travel needed.

I’m in Design, and both events are closely aligned with current brand and systems work, especially the balance between identity consistency and scalable component thinking. Happy to provide anything else needed for sign-off.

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
Subject: Request to attend International Revenue Growth Summit in Dubai

Hello,

I’d like to request approval for attendance at the International Revenue Growth Summit in Dubai, taking place from 19.10.2026 to 21.10.2026.

This would be an in-person event, and I will need travel arrangements. We are planning for three attendees from Sales: Luca Moretti, Giulia Conti, and Marco Bellini.

I believe the sessions will be useful for our commercial planning and partner development work going into Q4, especially given the regional market focus.

Please let me know if you need anything else from my side.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@oakriverlogistics.com
From: yuki.sato@oakriverlogistics.com
Subject: Summit attendance approval request

Hello,

I’m requesting approval for two upcoming events.

First, I would like to join the Operational Excellence World Summit in Tokyo from 07.12.2026 to 09.12.2026. I would attend online, so no travel is needed.

Second, I’m requesting approval for the Supply Chain Resilience Forum in Chicago, scheduled for 25.01.2027 through 27.01.2027. That one is in person and will require travel. The planned attendees are Yuki Sato and Kenji Watanabe.

I’m in Operations, and both events are closely aligned with our current process and network resilience priorities.

Thank you for considering this.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@verdantpeakgroup.com
From: nandi.dlamini@verdantpeakgroup.com
Subject: Approval request for Corporate Governance &amp; Compliance Summit

Good day,

Please may I request approval to attend the Corporate Governance &amp; Compliance Summit in Brussels from 15.09.2026 to 17.09.2026.

I would be joining virtually, so no travel is needed, and it would be just me attending. As part of Legal, I expect the compliance updates and governance discussions to be relevant to several policy reviews we are already working through.

If approved, I’ll make sure key notes are shared back with the team afterward.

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
Subject: Request for approval - upcoming summit attendance

Hi team,

I’m sending over a request for two events I’d like approval for.

The first is the Customer Retention Leadership Summit in Lisbon, running 04.11.2026 to 06.11.2026. This one is in person, so travel would be needed. We’d like to send two people from Customer Success: Camila Rocha and Rafael Mendes.

The second is the Service Experience Innovation Forum in Mexico City, from 22.02.2027 to 24.02.2027. I would attend that one online, so no travel is required, and it would be just me.

Both events look highly relevant to renewal strategy and service design work we’re doing over the next few quarters.

Thanks in advance,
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
Subject: Attendance request for Advanced Analytics &amp; Machine Learning Summit

Hello,

I’d like to request approval for attendance at the Advanced Analytics &amp; Machine Learning Summit in Seoul, scheduled for 11.01.2027 through 14.01.2027.

This is an on-site event, and travel will be required. The expected group size is three attendees from Data Science.

The program appears very relevant to our current modeling and deployment work, particularly around production ML practices and applied analytics trends. I think it would be a strong opportunity for external benchmarking and a useful source of ideas we can bring back into the team.

Please let me know what additional details are needed to move this forward.

Regards,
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
Subject: Request to join Strategic Sourcing Leadership Forum online

Hello,

I’d like to request approval to attend the Strategic Sourcing Leadership Forum in Copenhagen from 06.10.2026 to 08.10.2026. I would be joining remotely, so no travel is needed, and it would be just me attending.

From the Procurement side, I think the sessions on sourcing leadership and supplier strategy would be useful for our planning work next year. Please let me know if you need anything else from me to confirm the registration.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: arjun.mehta@bluequarrysystems.com
Subject: Approval request for upcoming security summits

Hi team,

I’m requesting approval for two upcoming events I’d like our team to attend.

First is the Cyber Defense &amp; Risk Summit in San Francisco, running 18.11.2026 through 20.11.2026. This one would be in-person, and I’ll need travel. The attendees would be Arjun Mehta and Priya Nair.

Second is the Secure Cloud Architecture Forum in Dublin from 16.03.2027 to 18.03.2027. I would attend that one online, so no travel needed, and it would be just me.

These would be valuable for Cybersecurity planning across both operational defense and cloud design, especially as we review controls for next year. If approved, I can handle the registration details right away.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: elena.ionescu@novasproutlabs.com
Subject: Attendance request — Emerging Technology Research Summit

Hello,

I’d like to request approval for the Emerging Technology Research Summit in Stockholm, taking place 27.10.2026 to 29.10.2026. We would attend online, with no travel required.

There would be two of us joining from Research and Development. The agenda looks closely aligned with a few areas we’re already exploring, so it seems like a good chance to benchmark current work and gather a broader view of what others are testing.

If this is fine, I can proceed with registration once approved.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: thabo.mbeki@granitemesh.com
Subject: Request for summit attendance approval

Dear team,

I’m writing to request approval for two upcoming events.

The first is the Embedded Systems Engineering Summit in Munich, from 30.11.2026 to 02.12.2026. I would attend in person, and I’ll need travel for that event. It would be just me.

The second is the Industrial Automation Forum in Osaka, taking place 10.02.2027 to 12.02.2027. That one would be online, so no travel needed. The participants would be Thabo Mbeki, Aiko Dlamini, and Kabelo Naidoo.

From Engineering, both events are relevant to current platform and automation discussions, so I believe they would be worthwhile. Please let me know the next step for approval.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals
From: mariana.costa@eclipseharbor.com
Subject: Approval request for Corporate Communications Strategy Summit

Hello,

I’d like to request approval to attend the Corporate Communications Strategy Summit in Sydney on 13.10.2026–15.10.2026. This would be an in-person event, and I’ll need travel. The attendance request is for just me.

As part of Communications, I think this summit would be useful for sharpening campaign planning and executive messaging ideas ahead of next year’s rollout. Please let me know if you’d like me to send over the event link or estimated travel costs.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Corporate Approvals
From: kenji.watanabe@riverstoneholdings.com
Subject: Summit attendance request for upcoming finance events

Hello,

I’d like to request approval for two upcoming events relevant to my work in the Finance Department.

First is the Treasury Innovation &amp; Risk Forum in Hong Kong, running 09.11.2026 to 11.11.2026. We would join online, so no travel is needed. It would be Kenji Watanabe and Aiko Tanaka attending.

The second is the Global Financial Leadership Summit in Frankfurt, from 08.03.2027 to 10.03.2027. This one is on-site, and I would need travel arrangements as I plan to attend in person.

Both events look closely aligned with treasury, risk oversight, and broader finance leadership priorities.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approval Team
From: isabella.martinez@opalhorizonstudio.com
Subject: Request to attend Product Design Futures Summit

Hi team,

I’m requesting approval to attend the Product Design Futures Summit in Milan, scheduled for 20.01.2027 through 22.01.2027. We would be joining virtually, so there’s no travel involved. The two attendees would be me and Lucia Bianchi.

I think this would be a useful opportunity to stay current on design direction and product-thinking trends that are relevant to ongoing work in Design.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Event Approval Desk
From: omar.elsayed@summittrailfreight.com
Subject: Approval request for Global Logistics Transformation Summit

Hello,

Please approve attendance for the Global Logistics Transformation Summit taking place in Doha from 22.10.2026 to 24.10.2026. This is an in-person event, and travel will be required.

From Operations, the proposed attendees are Omar El-Sayed, Faisal Rahman, and Mariam Haddad. We expect the sessions to be valuable for process improvement, network planning, and broader logistics transformation work already underway across the team.

If approved, we can coordinate booking details afterward.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Management Approvals
From: anya.kovalenko@wildorbitventures.com
Subject: Attendance request for two upcoming partnership/expansion forums

Dear team,

I’d like to request approval for two events tied to current work in Business Development.

The first is the Strategic Partnerships Growth Summit in Vienna, 01.12.2026 to 03.12.2026. I would attend online, and no travel is needed. That request is just for me.

The second is the Market Expansion Leadership Forum in Sao Paulo, taking place 15.02.2027 through 17.02.2027. This one is in person, and travel support would be needed. Planned attendees are Anya Kovalenko and Rafael Costa.

Both events seem relevant to partnership strategy and market entry conversations we’ve been having recently.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development Approvals
From: diego.fernandez@clearpathnetworks.com
Subject: Request to join Enterprise IT Service Summit

Hi,

Please approve my attendance at the Enterprise IT Service Summit in Atlanta, scheduled for 16.09.2026 to 18.09.2026. I’d be attending virtually, so no travel is needed, and it would be just me from IT Support.

I’m interested because the agenda appears useful for service desk operations and support process improvements, especially around enterprise support standards.

Best,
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
Subject: Request to attend Leadership Development &amp; Talent Summit in Vancouver

Hello,

I’d like to request approval to attend the Leadership Development &amp; Talent Summit in Vancouver from 24.11.2026 to 26.11.2026. This would be an in-person event, so I’ll need travel arranged as well.

From Human Resources, I think it would be useful for next year’s leadership pipeline work and talent planning discussions. Two of us are hoping to attend so we can divide sessions and bring back a fuller summary for the team.

Please let me know the next step for approval and travel booking.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Training &amp; Approvals
From: rafael.silva@forgewaveindustries.com
Subject: Engineering summit attendance request for Jan and Mar 2027

Hello,

I’m sending in one request covering two upcoming events relevant to our current engineering roadmap.

First, I’d like to attend the Smart Manufacturing Engineering Forum in Detroit from 05.01.2027 to 07.01.2027. I would join online, so no travel is needed. That one would be just me.

Second, I’m requesting approval for the AI Systems &amp; Robotics Congress in Prague, taking place 23.03.2027 through 25.03.2027. This one is in-person and would require travel. The group would be me, Petra Novak, and Daniel Costa.

From Engineering, both events line up well with our automation and controls work, especially the Prague congress. If needed, I can send a short breakdown of expected value for each session track.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Conference Approval Team
From: mila.jovanovic@crystalforgepharma.com
Subject: Approval request — Quality Systems Leadership Summit

Dear team,

I would like to request approval to attend the Quality Systems Leadership Summit in Basel, scheduled for 14.10.2026 to 17.10.2026. This is an on-site event, and travel will be needed.

I’m planning for two attendees from Quality Assurance. The program looks closely aligned with the quality systems and compliance topics we’ve been reviewing internally, so it should be practical, not just informational.

If approved, we’ll share notes and a brief recap with the broader group after the summit.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: tariq.rahman@glaciermintadvisors.com
Subject: Request to join Corporate Budgeting &amp; Planning Summit online

Hello,

Could you please approve my attendance at the Corporate Budgeting &amp; Planning Summit in Edinburgh, running from 02.12.2026 to 04.12.2026? I would attend virtually, so no travel is needed, and it would be just me.

From the Finance Department side, the agenda seems useful for our planning cycle and budget review prep. Please let me know if anything else is needed from me.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Internal Approvals
From: lucia.bianchi@everfieldcreative.com
Subject: Summit approval request for marketing team

Hi,

I’m requesting approval for two upcoming events connected to our work in Marketing.

The first is the Performance Marketing Leaders Summit in New York, from 26.10.2026 to 28.10.2026. This would be in-person, and travel would be required. The attendees would be me, Giulia Conti, and Marco Rinaldi.

The second is the Global Content Strategy Forum in Cape Town, taking place 01.03.2027 to 03.03.2027. I’d attend that one online, so no travel is needed. That session would be just me.

The New York event is especially relevant for campaign measurement and paid growth planning, while the March forum looks strong on editorial and cross-market content strategy. Happy to submit a fuller justification if needed.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@pineforgecloud.com
From: noah.mensah@pineforgecloud.com
Subject: Request to attend Customer Experience Operations Summit in Auckland

Hello,

I’d like to request approval to attend the Customer Experience Operations Summit in Auckland from 12.01.2027 to 14.01.2027. This would be an on-site event, so I’ll need travel arranged.

I’m planning for two attendees from Customer Success, as the sessions look directly relevant to service operations and post-sale experience improvements we’ve been discussing internally. Having both of us there would help us split tracks and bring back more practical takeaways for the team.

Please let me know if you need anything else from my side to move this forward.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@harborlinelawtech.com
From: ece.demir@harborlinelawtech.com
Subject: Approval request for upcoming compliance events

Dear Team,

I’m writing to request approval for two upcoming events relevant to my work in Legal.

First, I would like to join the International Privacy &amp; Compliance Forum taking place online from 29.09.2026 to 01.10.2026. This would be just me, and no travel is needed.

Separately, I’d also like approval for the Corporate Governance &amp; Compliance Summit in Abu Dhabi, scheduled for 18.02.2027 through 20.02.2027. That one is in person and would require travel. For Abu Dhabi, the expected attendees would be Ece Demir and Mert Aydin.

Both events align closely with current compliance priorities, especially around regulatory updates and governance practice. Please let me know if I should submit these as two separate requests.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@redcedarcommerce.com
From: santiago.ruiz@redcedarcommerce.com
Subject: Re: Attendance approval - Global Enterprise Sales Summit

Hi,

Could you please approve my attendance for the Global Enterprise Sales Summit in Madrid, running 17.11.2026 to 19.11.2026? I’d be attending virtually, so no travel is needed.

It would be just me from Sales. The agenda seems useful for enterprise pipeline strategy and account expansion topics, so I think it would be worth joining.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@nebularootanalytics.com
From: fatima.zahra@nebularootanalytics.com
Subject: Request for summit attendance approval

Dear Approvals Team,

I’d like to request approval for two events over the coming cycle.

The first is the Data Intelligence Strategy Summit in Paris, from 07.10.2026 to 09.10.2026. This one is on-site, so travel would be needed. We are proposing two attendees from Data Science for that event.

The second is the Advanced Analytics &amp; Machine Learning Summit, which runs online from 09.02.2027 to 12.02.2027. For that session, it would be just me and no travel is required.

The Paris event looks especially useful for broader strategy discussions, while the February program seems more technical and directly relevant to current model development work. If approved, I’m happy to share a short readout with the team afterward.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: approvals@ivystoneglobal.com
From: petr.svoboda@ivystoneglobal.com
Subject: Approval request for Supplier Innovation &amp; Sourcing Summit

Hello,

I’m requesting approval to attend the Supplier Innovation &amp; Sourcing Summit in Warsaw from 19.01.2027 to 21.01.2027. This is an in-person event, so I’ll need travel support.

The proposed attendees are Petr Svoboda, Jana Kralova, and Tomas Benes. Since the program covers sourcing strategy and supplier innovation, it would be useful for us to attend together and divide sessions across the three days.

Please let me know if there is a preferred process for booking once this is approved.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: mei.lin@sunridgeapps.com
Subject: Request to attend upcoming product summits

Hello,

I’d like to request approval for two upcoming events relevant to my work in Product Management.

First, I’m planning to join the Product Strategy and Roadmap Summit in San Diego from 10.11.2026 to 12.11.2026. I would attend online, so no travel is needed, and it would be just me.

I’m also requesting approval for the Global Product Leadership Summit in Copenhagen, taking place 17.03.2027 through 19.03.2027. That one would be on-site, and I would need travel support. The planned attendees are Mei Lin and Daniel Cho.

Both events line up well with next year’s roadmap planning and leadership alignment work.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: andrei.popescu@tidalnova.com
Subject: Approval request for Innovation Pipeline Management Summit

Hi team,

Could you please approve my attendance for the Innovation Pipeline Management Summit in Helsinki, scheduled for 06.10.2026 to 08.10.2026? I’ll be joining virtually, so no travel is needed, and it would be just me.

This would be useful for some of our current planning work in Research and Development, especially around how we prioritize early-stage ideas and move them forward.

Thank you,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: salma.benyoussef@maplepeakpr.com
Subject: Summit attendance request for November and February

Dear team,

I’m writing to request approval for two communications-related events.

The first is the Global Public Affairs Summit in Washington, from 03.11.2026 to 05.11.2026. I’m requesting on-site attendance and would need travel arranged. Two of us would attend: Salma Ben Youssef and Nadia El Amrani.

The second is the Corporate Communications Strategy Summit in Brisbane, running 24.02.2027 to 26.02.2027. For that one, I would participate online, so no travel is needed, and it would be just me.

Both are closely connected to upcoming planning in Communications, especially stakeholder messaging and external positioning.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: ivan.horvat@greenquarryfoods.com
Subject: Request to attend Food Supply Chain Excellence Summit

Dear Approvals Team,

Please approve attendance for the Food Supply Chain Excellence Summit in Rotterdam, taking place from 13.10.2026 to 15.10.2026.

This would be an on-site event, and I’ll need travel. From Operations, the attendees would be Ivan Horvat and Marko Kralj.

I believe the sessions will be directly useful for our current supply coordination and process improvement work, particularly with the cross-border vendor piece we’ve been reviewing lately.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Summit Approvals Team
From: linh.nguyen@cobaltmeadow.com
Subject: Approval request for engineering summit participation

Hello,

I’d like to request approval for two upcoming events tied to current engineering priorities.

For the Platform Engineering World Summit in Seattle, scheduled for 15.12.2026 to 17.12.2026, I would attend online. No travel is needed, and it would be just me.

I’m also requesting approval for the Distributed Systems Architecture Forum in Tallinn from 11.03.2027 to 13.03.2027. That one would be on-site, and I would need travel. The planned group is Linh Nguyen, Huy Tran, and Marcus Bell.

The topics at both events are closely aligned with platform reliability and architecture decisions our Engineering team will be working through over the next cycle.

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
Subject: Request to join Clean Energy Partnerships Summit

Hello Team,

I’d like to request approval to attend the Clean Energy Partnerships Summit in Oslo from 25.11.2026 to 27.11.2026. I would be joining online, so no travel is needed, and it would be just me.

From the Business Development side, I think this summit could be useful for keeping up with partnership trends and hearing how other firms are structuring cross-border clean energy collaborations.

Please let me know if you need anything else from me to process this.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: travelandtraining@blackreefsecurity.com
From: zara.ali@blackreefsecurity.com
Subject: Approval request for upcoming security summits

Hi,

I’m requesting approval for two upcoming events.

First is the Global Cyber Resilience Summit in Tel Aviv, running 08.12.2026 through 10.12.2026. This one is in-person, and I’ll need travel. The attendees would be me and Omar Haddad.

Second is the Identity Security Leadership Forum in Boston from 23.02.2027 to 25.02.2027. I’d attend that one online, so no travel is needed, and it would just be me.

In Cybersecurity, both are pretty relevant to our roadmap, especially around resilience planning and identity controls, so I’d like to get these on the calendar early.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: conference.approvals@alpenvistaag.com
From: gregor.muller@alpenvistaag.com
Subject: Request for attendance approval – Strategic Finance Transformation Summit

Dear Colleagues,

I would like to submit an approval request for our team to attend the Strategic Finance Transformation Summit in Luxembourg from 20.10.2026 to 22.10.2026.

This is an in-person event, so travel arrangements will be required. The planned attendees are Gregor Müller, Lena Baumann, and Tobias Schmid.

For the Finance Department, the program looks especially relevant given the current focus on process modernization, reporting efficiency, and transformation planning. It seems like a strong fit for the work we are already doing internally, and attending on-site would give us a better opportunity to speak directly with peers and solution leaders.

Please let me know the next step for approval and booking.

Kind regards,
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
Subject: Online attendance request for People Operations Leadership Summit

Hello,

Could you please approve attendance for the People Operations Leadership Summit in Bangkok, 14.01.2027 to 16.01.2027? This would be online only, with no travel needed, for two of us from Human Resources.

The attendees would be myself and Ploy Srisawat. I think the sessions should be useful for some of the people-process updates we’ve been discussing lately, especially around team support and operating models.

If approved, we’ll coordinate our schedules around the summit timings.

Thank you,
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
Subject: Re: Summit attendance approval request

Hi team,

I’m sending through a request for two upcoming events I’d like approval for.

The first is the Design Systems Innovation Summit in Copenhagen, from 22.09.2026 to 24.09.2026. That one is in-person, so I’ll need travel, and I would attend on my own.

The second is the User Experience Research Forum in Portland, scheduled for 02.03.2027 to 04.03.2027. That one is virtual, with no travel needed, and the attendees would be me and Matej Horvat.

From the Design team perspective, both events are very aligned with current work - one more on systems thinking and scalable design practice, the other on research methods and insight quality.

Please let me know if you’d like me to break out estimated costs for the Copenhagen trip separately.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: People Operations
From: kwame.boateng@suncrestmobility.com
Subject: Request for approval to attend Mobility Market Growth Summit

Hello Team,

I’d like to request approval to attend the Mobility Market Growth Summit in Johannesburg, scheduled for 27.10.2026 to 29.10.2026. This is an in-person event, and I will need travel arrangements.

Two of us from Sales are hoping to attend, as the sessions look closely tied to regional expansion and partner development work we’re currently handling. I believe the summit would be useful for market insights as well as networking.

Please let me know the next step for approval and booking.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Approvals
From: emilia.nowak@northloopsystems.com
Subject: Attendance request for upcoming support events

Hello,

I’m writing to ask for approval for two upcoming events relevant to my current support responsibilities.

First, I would like to join the IT Operations and Support Summit in Budapest from 18.11.2026 to 20.11.2026. I would attend online, so no travel would be needed. It looks especially useful for day-to-day service reliability topics.

I’d also like approval for the Enterprise Service Desk Forum in Denver, taking place 09.03.2027 to 11.03.2027. That one is in person, and travel would be required. For Denver, the expected group is Emilia Nowak, Tomasz Zieliński, and Marta Kowalczyk.

I think both events would be valuable for the IT Support team, though in slightly different ways.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Learning &amp; Development
From: farah.hassan@violetbridgefashion.com
Subject: Retail Brand Experience Summit approval request

Hi team,

Could I please get approval to attend the Retail Brand Experience Summit in Milan, running from 04.11.2026 to 06.11.2026? I would be joining online, so no travel is needed.

It’s just me attending from Marketing, and the agenda seems quite relevant to current brand and customer experience planning for next season. If approved, I’m happy to share notes back with the team afterward.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: Travel and Approvals
From: joao.pereira@harborstonemarine.com
Subject: Request to attend two operations summits

Dear Team,

I’m requesting approval for two upcoming events tied to our planning work in Operations.

The first is the Maritime Operations Leadership Summit in Lisbon, from 16.12.2026 to 18.12.2026. This one is in person and I will need travel support. We expect two attendees for that summit.

The second is the Global Logistics Transformation Summit in Panama City, taking place 16.03.2027 to 18.03.2027. I would attend that one online, so no travel would be required. For that event, it would be just me.

Both programs appear relevant to process coordination and wider logistics visibility, so I’d appreciate approval when convenient.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: HR Team
From: mina.park@cloudcanyoncrm.com
Subject: Approval request for Client Success Innovation Summit

Hello,

I’d like to request approval for attendance at the Client Success Innovation Summit in Seoul, taking place from 06.10.2026 to 08.10.2026. This will be an on-site event, so travel will be needed.

The planned attendees are Mina Park, Ji-eun Lee, and Daniel Choi. We felt it would make sense for a small group from Customer Success to attend together, since several sessions appear focused on retention strategy, service design, and scaling customer programs across accounts.

Please let me know if you need anything else from my side to move this forward.

Sincerely,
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
