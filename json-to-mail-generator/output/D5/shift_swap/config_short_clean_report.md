# Dataset Report

- Cases: **73**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_short_clean` |
| **tier_name** | |
| `tier_name` | `Short Clean Configuration` |
| **general** | |
| `base_date` | `05.07.2026` |
| `name_diversity` | `1` |
| `p_recipient_name_null` | `0.5` |
| `p_sender_name_null` | `0` |
| `number_of_jsons` | `70` |
| `output_format` | `0` |
| **scenario** | |
| `pCoverFound` | `0.55` |
| `pCoverEmailProvided` | `0.65` |
| `pOvernightShift` | `0.08` |

### JSON-to-email message generation (`configs.json_message`)

| Key | Value |
|---|---|
| **general** | |
| `e_tone` | `1` |
| `e_length` | `1` |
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@northquayfoods.com
From: aisha.khan@northquayfoods.com
Subject: Shift coverage arranged for 09.07.2026

Hi Staffing team,

I’m writing about my shift on 09.07.2026 from 14:00–22:00. I’ve already arranged coverage, and Maya Patel has agreed to take it for me. Her email is maya.patel@northquayfoods.com.

Please update the schedule when you have a moment.

Thanks,
Aisha Khan
Line Cook</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@northquayfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@northquayfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Line Cook&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Maya Patel&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;maya.patel@northquayfoods.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ethan.brooks@harborlinelogistics.com
From: luca.moretti@harborlinelogistics.com
Subject: Cover request for 12.07.2026 shift

Hi Ethan,

Could you please help me find coverage for my shift on 12.07.2026, 08:00–16:30? I haven’t been able to secure anyone yet and wanted to let you know as early as possible.

Please let me know if there’s anything else you need from me.

Best,
Luca Moretti
Warehouse Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Luca Moretti&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.moretti@harborlinelogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.brooks@harborlinelogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: grace.miller@auroraclinicgroup.com
From: sofia.petrova@auroraclinicgroup.com
Subject: 07.07.2026 shift cover confirmation

Hi Grace,

Just confirming that coverage is in place for my shift on 07.07.2026 from 07:00–15:00. Elena Ivanova has agreed to cover it for me.

Please update the rota when convenient.

Kind regards,
Sofia Petrova
Care Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Petrova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.petrova@auroraclinicgroup.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Miller&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.miller@auroraclinicgroup.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Care Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Ivanova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@cedarstreetmarket.com
From: daniel.kim@cedarstreetmarket.com
Subject: Help needed for 18.07.2026 shift coverage

Hello Management team,

I need help finding coverage for my scheduled shift on 18.07.2026 from 12:00–20:00. I haven’t found anyone available yet, so I’m sending this through in case the team can assist.

Please let me know if I should also post this elsewhere.

Thank you,
Daniel Kim
Cashier</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Kim&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniel.kim@cedarstreetmarket.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@cedarstreetmarket.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cashier&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: oliver.grant@silverfernsecurity.com
From: thandiwe.ndlovu@silverfernsecurity.com
Subject: Re: 11.07.2026 night shift coverage

Hi Oliver,

I’m confirming that my shift on 11.07.2026, from 22:00–06:00, is covered. Sipho Dlamini agreed to take the shift, and his email is sipho.dlamini@silverfernsecurity.com.

Please amend the roster accordingly.

Regards,
Thandiwe Ndlovu
Security Guard</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Thandiwe Ndlovu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;thandiwe.ndlovu@silverfernsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Oliver Grant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;oliver.grant@silverfernsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Security Guard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Sipho Dlamini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;sipho.dlamini@silverfernsecurity.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@glacierbayretail.com
From: mariana.lopes@glacierbayretail.com
Subject: Shift coverage for 12.07.2026

Hi Staffing team,

I need to request a shift swap for 12.07.2026, 09:00–17:00. I already arranged coverage with Patricia Nunes, and she agreed to take the shift for me.

Please update the schedule when you can.

Thank you,
Mariana Lopes
Cashier</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Lopes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.lopes@glacierbayretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@glacierbayretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cashier&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Patricia Nunes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kevin.marshall@suncrestmaintenance.com
From: dawit.tesfaye@suncrestmaintenance.com
Subject: Coverage request for 14.07.2026 shift

Hi Kevin,

I’m writing to ask for help finding coverage for my shift on 14.07.2026 from 16:00–22:00. I haven’t been able to secure anyone yet, so I’d appreciate it if you could check whether someone is available.

Please let me know if anything can be arranged.

Best,
Dawit Tesfaye
Cleaner</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Dawit Tesfaye&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;dawit.tesfaye@suncrestmaintenance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kevin Marshall&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kevin.marshall@suncrestmaintenance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cleaner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@orchardviewbakery.com
From: giulia.romano@orchardviewbakery.com
Subject: Shift change request - 11.07.2026

Hello HR,

Please note I need coverage for my shift on 11.07.2026, from 05:00–13:00. Francesca Greco has already agreed to cover it for me, and her email is francesca.greco@orchardviewbakery.com.

Could you please update the roster accordingly?

Thanks,
Giulia Romano
Baker</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Giulia Romano&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;giulia.romano@orchardviewbakery.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@orchardviewbakery.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Baker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Francesca Greco&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;francesca.greco@orchardviewbakery.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: melissa.bryant@rapidcareambulance.com
From: sanjay.iyer@rapidcareambulance.com
Subject: Request for coverage on 24.07.2026

Hi Melissa,

I’m requesting coverage for my scheduled shift on 24.07.2026 from 07:00–19:00. I have not found anyone to take it yet, so I’m asking if you can please help arrange coverage.

Let me know if you need anything else from me.

Regards,
Sanjay Iyer
EMT</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sanjay Iyer&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sanjay.iyer@rapidcareambulance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Melissa Bryant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;melissa.bryant@rapidcareambulance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;EMT&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@amberfieldevents.com
From: helena.costa@amberfieldevents.com
Subject: Coverage arranged for 10.07.2026

Hello Management team,

I’m sending this to confirm coverage for my shift on 10.07.2026, 15:00–23:00. Ines Martins has agreed to cover it, and her email is ines.martins@amberfieldevents.com.

Please update the schedule when possible.

Kind regards,
Helena Costa
Event Staff</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Helena Costa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.costa@amberfieldevents.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@amberfieldevents.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Event Staff&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Martins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.martins@amberfieldevents.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: stephanie.cole@ironwillgym.com
From: rokas.kazlauskas@ironwillgym.com
Subject: Coverage request for 13.07.2026 shift

Hi Stephanie,

I’m writing to ask for help finding coverage for my shift on 13.07.2026 from 06:00–14:00. I’m not able to work that shift and I haven’t been able to secure anyone to take it yet.

Please let me know if there is anyone available.

Best,
Rokas Kazlauskas
Front Desk Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rokas Kazlauskas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rokas.kazlauskas@ironwillgym.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Stephanie Cole&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;stephanie.cole@ironwillgym.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Front Desk Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@skylineaviationcatering.com
From: noemi.vargas@skylineaviationcatering.com
Subject: Shift coverage confirmed for 20.07.2026

Hello Operations team,

Just letting you know that coverage is already arranged for my shift on 20.07.2026, 04:00–12:00. Paula Medina agreed to cover it for me.

Please update the schedule when you have a moment. Thank you.

Regards,
Noemi Vargas
Catering Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Noemi Vargas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;noemi.vargas@skylineaviationcatering.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@skylineaviationcatering.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Catering Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Paula Medina&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jason.kelly@brookstonepharmacy.com
From: farah.osman@brookstonepharmacy.com
Subject: Coverage arranged for 16.07.2026

Hi Jason,

I wanted to confirm that my shift on 16.07.2026 from 12:00–20:00 is covered. Hodan Ahmed has agreed to take it, and I’ve copied her details here for reference: hodan.ahmed@brookstonepharmacy.com.

Please let me know if you need anything else from me to update the rota.

Thanks,
Farah Osman
Pharmacy Technician</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Osman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.osman@brookstonepharmacy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jason Kelly&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jason.kelly@brookstonepharmacy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Pharmacy Technician&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Hodan Ahmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;hodan.ahmed@brookstonepharmacy.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@harborpointstorage.com
From: takeshi.ito@harborpointstorage.com
Subject: Request for coverage on 06.07.2026

Hi Staffing team,

Could you please help me find coverage for my shift on 06.07.2026 from 14:30–22:30? I have not found anyone available to take it yet.

I’d appreciate any help with getting this covered.

Sincerely,
Takeshi Ito
Warehouse Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Takeshi Ito&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;takeshi.ito@harborpointstorage.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@harborpointstorage.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: brandon.fisher@rosewoodbistro.com
From: lina.markovic@rosewoodbistro.com
Subject: 17.07.2026 shift coverage confirmation

Hi Brandon,

I’m confirming that my shift on 17.07.2026 from 16:00–23:00 is covered. Jelena Savic agreed to take the shift, and her email is jelena.savic@rosewoodbistro.com.

Please mark the change on the schedule. Thanks.

Best regards,
Lina Markovic
Server</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Markovic&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.markovic@rosewoodbistro.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brandon Fisher&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brandon.fisher@rosewoodbistro.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Server&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Jelena Savic&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;jelena.savic@rosewoodbistro.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@primeguardservices.com
From: abebe.bekele@primeguardservices.com
Subject: Coverage request for 28.07.2026 night shift

Hello Management team,

I’m requesting coverage for my shift on 28.07.2026 from 22:30 to 06:30. I have not been able to arrange coverage myself, so I’d appreciate help finding someone to take it.

Thank you,
Abebe Bekele
Security Guard</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Abebe Bekele&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;abebe.bekele@primeguardservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@primeguardservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Security Guard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: victoria.long@seasideaquatics.com
From: natalia.mendez@seasideaquatics.com
Subject: Shift coverage arranged for 18.07.2026

Hi Victoria,

I wanted to let you know that I already found coverage for my shift on 18.07.2026, from 10:00 to 18:00. Daniela Fuentes agreed to cover it for me.

Please let me know if you need anything else from me to confirm the change.

Best,
Natalia Mendez
Lifeguard</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Natalia Mendez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;natalia.mendez@seasideaquatics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Victoria Long&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;victoria.long@seasideaquatics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Lifeguard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Daniela Fuentes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@alpineautocare.com
From: viktor.horvat@alpineautocare.com
Subject: 15.07.2026 shift coverage confirmation

Hello HR,

This is to confirm that coverage has been arranged for my shift on 15.07.2026 from 08:00 to 17:00. Marko Kovac has agreed to cover the shift, and his email is marko.kovac@alpineautocare.com.

Please update the schedule when convenient.

Regards,
Viktor Horvat
Auto Service Technician</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Viktor Horvat&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;viktor.horvat@alpineautocare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@alpineautocare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Auto Service Technician&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Marko Kovac&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;marko.kovac@alpineautocare.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: thomas.greene@meadowbrookschoolmeals.com
From: ifeoma.eze@meadowbrookschoolmeals.com
Subject: Coverage needed for 09.07.2026

Hi Thomas,

Could you please help me find coverage for my shift on 09.07.2026, from 07:00 to 14:00? I haven’t been able to secure anyone yet and wanted to notify you as soon as possible.

Thanks very much,
Ifeoma Eze
Cafeteria Worker</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ifeoma Eze&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ifeoma.eze@meadowbrookschoolmeals.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Thomas Greene&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;thomas.greene@meadowbrookschoolmeals.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cafeteria Worker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@northgatehardware.com
From: bruno.lima@northgatehardware.com
Subject: Shift swap covered for 21.07.2026

Hello Management team,

I’m writing to confirm that my shift on 21.07.2026 from 11:00 to 19:00 is covered. Felipe Rocha agreed to take it, and his email is felipe.rocha@northgatehardware.com.

Please note the change on the schedule. Thanks.

Sincerely,
Bruno Lima
Store Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Bruno Lima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;bruno.lima@northgatehardware.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@northgatehardware.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Store Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Felipe Rocha&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;felipe.rocha@northgatehardware.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rebecca.holmes@silverlinecare.com
From: meryem.aydin@silverlinecare.com
Subject: Shift coverage confirmed for 22.07.2026

Hi Rebecca,

I’m writing to confirm coverage for my shift on 22.07.2026, from 19:00–07:00. Selin Demir has agreed to cover it, and I’ve copied her details here: selin.demir@silverlinecare.com.

Please let me know if you need anything else from me to update the schedule.

Best regards,
Meryem Aydin
Nurse</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Meryem Aydin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;meryem.aydin@silverlinecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rebecca Holmes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rebecca.holmes@silverlinecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Nurse&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Selin Demir&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;selin.demir@silverlinecare.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@trailheadoutdoors.com
From: andres.paredes@trailheadoutdoors.com
Subject: Coverage request for 07.07.2026 shift

Hello Staffing team,

Could you please help me find coverage for my shift on 07.07.2026 from 10:00–18:00? I haven’t been able to arrange anyone yet and wanted to send this through as soon as possible.

Please let me know if you need anything else from me.

Thanks,
Andres Paredes
Stock Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Andres Paredes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;andres.paredes@trailheadoutdoors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@trailheadoutdoors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Stock Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: patrick.howard@opalcitydental.com
From: yara.saad@opalcitydental.com
Subject: 19.07.2026 coverage confirmation

Hi Patrick,

Just letting you know that I’ve arranged coverage for my shift on 19.07.2026, 08:30–16:30. Mariam Ghaly has agreed to take the shift for me.

Please update the rota when you have a moment. Thanks so much.

Kind regards,
Yara Saad
Dental Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Saad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.saad@opalcitydental.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Patrick Howard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;patrick.howard@opalcitydental.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Dental Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Mariam Ghaly&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@eastbridgecouriers.com
From: filip.stojanovic@eastbridgecouriers.com
Subject: Request for shift cover on 25.07.2026

Hi Operations team,

I need help finding coverage for my shift on 25.07.2026 from 06:00–14:00. I haven’t managed to secure cover on my end, so I’d appreciate it if the team could assist.

Please let me know if there’s anything I should do next.

Regards,
Filip Stojanovic
Delivery Driver</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Filip Stojanovic&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;filip.stojanovic@eastbridgecouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@eastbridgecouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Delivery Driver&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: scott.diaz@clearwaterwellness.com
From: nadia.rahimi@clearwaterwellness.com
Subject: Shift coverage arranged for 12.07.2026

Hi Scott,

This is to confirm that I found coverage for my shift on 12.07.2026, from 13:00–21:00. Shabnam Hosseini agreed to cover it, and her email is shabnam.hosseini@clearwaterwellness.com.

Please update the schedule when convenient.

Thank you,
Nadia Rahimi
Spa Attendant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia Rahimi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.rahimi@clearwaterwellness.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Scott Diaz&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;scott.diaz@clearwaterwellness.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Spa Attendant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Shabnam Hosseini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;shabnam.hosseini@clearwaterwellness.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@greenforkcanteen.com
From: joao.mendes@greenforkcanteen.com
Subject: Shift coverage arranged for 08.07.2026

Hello HR,

I need to request approval for a shift swap for my scheduled shift on 08.07.2026, from 11:00–19:00. I have already arranged coverage, and Pedro Alves has agreed to take the shift for me.

Please let me know if anything else is needed from my side.

Best regards,
Joao Mendes
Kitchen Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Joao Mendes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;joao.mendes@greenforkcanteen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@greenforkcanteen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Kitchen Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Pedro Alves&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: caroline.west@stonepathlabs.com
From: hana.lee@stonepathlabs.com
Subject: Coverage request for 26.07.2026 shift

Hi Caroline,

Could you please help me find coverage for my shift on 26.07.2026 from 09:00–17:00? I have not been able to arrange anyone yet and wanted to send this over as soon as possible.

Please let me know if I should also post it anywhere else.

Thank you,
Hana Lee
Lab Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Lee&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.lee@stonepathlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Caroline West&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;caroline.west@stonepathlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Lab Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@urbanbloomflorist.com
From: oksana.melnyk@urbanbloomflorist.com
Subject: 14.07.2026 coverage confirmation

Hello Management team,

I am writing to confirm coverage for my shift on 14.07.2026, scheduled from 08:00–16:00. I have already found cover, and Iryna Shevchenko agreed to work the shift. Her email is iryna.shevchenko@urbanbloomflorist.com.

Please update the roster when convenient.

Kind regards,
Oksana Melnyk
Floral Designer</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Oksana Melnyk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;oksana.melnyk@urbanbloomflorist.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@urbanbloomflorist.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Floral Designer&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Iryna Shevchenko&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;iryna.shevchenko@urbanbloomflorist.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: monica.barnes@ridgewaytransit.com
From: kofi.asante@ridgewaytransit.com
Subject: Request for cover on 11.07.2026

Hi Monica,

I need some help finding coverage for my shift on 11.07.2026 from 14:00–22:00. I have not managed to secure anyone so far, so I wanted to ask if you could assist with arranging cover.

Please let me know if there is anything I should do next.

Regards,
Kofi Asante
Train Station Attendant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Asante&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;kofi.asante@ridgewaytransit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Monica Barnes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;monica.barnes@ridgewaytransit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Train Station Attendant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@violetlaneboutique.com
From: lucie.bernard@violetlaneboutique.com
Subject: Shift swap approved coverage for 23.07.2026

Hi Staffing team,

I’m sending this to confirm that my shift on 23.07.2026, from 12:00–20:00, is covered. Emma Laurent has agreed to take it, and her email is emma.laurent@violetlaneboutique.com.

Please record the change when you have a moment.

Thank you,
Lucie Bernard
Sales Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Lucie Bernard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucie.bernard@violetlaneboutique.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@violetlaneboutique.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Sales Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Emma Laurent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.laurent@violetlaneboutique.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peter.lawson@harborviewitineraries.com
From: rohan.kapoor@harborviewitineraries.com
Subject: Shift coverage confirmed for 17.07.2026

Hi Peter,

I’m writing to request approval for a shift swap for my shift on 17.07.2026, from 09:00–17:00. I’ve already arranged coverage with Karan Malhotra, and he has agreed to take the shift.

Please let me know if you need anything else from me.

Best,
Rohan Kapoor
Travel Support Agent</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rohan Kapoor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rohan.kapoor@harborviewitineraries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Peter Lawson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.lawson@harborviewitineraries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Travel Support Agent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Karan Malhotra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@goldenfieldlaundry.com
From: marta.zielinska@goldenfieldlaundry.com
Subject: Coverage request for 10.07.2026

Hello HR,

Could you please help me find coverage for my shift on 10.07.2026, scheduled 07:30–15:30? I’m not able to work that shift and have not been able to secure anyone to take it yet.

Please let me know if there’s anything I should do on my side.

Regards,
Marta Zielinska
Laundry Attendant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Marta Zielinska&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;marta.zielinska@goldenfieldlaundry.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@goldenfieldlaundry.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Laundry Attendant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nicole.hart@crestlineelectronics.com
From: omar.haddad@crestlineelectronics.com
Subject: 18.07.2026 shift coverage arranged

Hi Nicole,

I wanted to let you know that I need coverage for my shift on 18.07.2026, from 06:00–14:00. Karim Nasser has agreed to cover it for me, and I’m copying his address here for reference: karim.nasser@crestlineelectronics.com.

Please confirm if this can be updated on the schedule.

Thank you,
Omar Haddad
Assembly Technician</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.haddad@crestlineelectronics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nicole Hart&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nicole.hart@crestlineelectronics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Assembly Technician&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Karim Nasser&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;karim.nasser@crestlineelectronics.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@suntrailpharmacy.com
From: mateo.alvarez@suntrailpharmacy.com
Subject: Shift coverage arranged for 06.07.2026

Hello HR,

I’m writing to confirm coverage for my shift on 06.07.2026 from 09:00–17:00. Lucia Romero has agreed to cover it for me, and she can be reached at lucia.romero@suntrailpharmacy.com if needed.

Please update the schedule when you have a moment.

Best,
Mateo Alvarez
Pharmacy Technician</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@suntrailpharmacy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@suntrailpharmacy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Pharmacy Technician&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Romero&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.romero@suntrailpharmacy.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: noah.bennett@clearwavecontact.com
From: priya.raman@clearwavecontact.com
Subject: Coverage request for 20.07.2026 shift

Hi Noah,

Could you please help me find coverage for my shift on 20.07.2026, 10:00–18:00? I haven’t been able to arrange anyone yet and wanted to let you know as early as possible.

Please let me know if there’s anything else you need from me.

Regards,
Priya Raman
Call Center Agent</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Raman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.raman@clearwavecontact.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.bennett@clearwavecontact.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Call Center Agent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@redmaplehotel.com
From: hiro.tanaka@redmaplehotel.com
Subject: 08.07.2026 evening shift coverage

Hello Management team,

Just confirming that my shift on 08.07.2026 from 15:00–23:00 is covered. Kenji Sato agreed to take the shift for me.

Please note the change in the rota. Thank you.

Sincerely,
Hiro Tanaka
Receptionist</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@redmaplehotel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@redmaplehotel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Receptionist&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Sato&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jacob.reed@greenforgemanufacturing.com
From: camila.ferreira@greenforgemanufacturing.com
Subject: Request for shift coverage on 16.07.2026

Hi Jacob,

I need to request coverage for my shift on 16.07.2026 from 06:00–14:00. I haven’t found anyone available to take it yet, so I’m asking for help with coverage.

Please let me know if the team can assist with this.

Thank you,
Camila Ferreira
Production Operator</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Ferreira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.ferreira@greenforgemanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jacob Reed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jacob.reed@greenforgemanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Production Operator&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@willowbrookcare.com
From: nikolai.petrov@willowbrookcare.com
Subject: Coverage confirmed for 14.07.2026 night shift

Hi Staffing team,

I’m emailing to confirm that coverage has been arranged for my shift on 14.07.2026, 19:00–03:00. Irina Volkova agreed to cover it, and her email is irina.volkova@willowbrookcare.com.

Please update the schedule accordingly.

Best regards,
Nikolai Petrov
Nurse</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Nikolai Petrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;nikolai.petrov@willowbrookcare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@willowbrookcare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Nurse&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Irina Volkova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;irina.volkova@willowbrookcare.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: megan.scott@brightbasketretail.com
From: fatima.zahra@brightbasketretail.com
Subject: Shift coverage for 10.07.2026

Hi Megan,

I’m writing to request approval for a shift swap for my scheduled shift on 10.07.2026 from 11:00–19:00. I’ve already arranged coverage, and Yasmin El Amrani has agreed to take the shift. Her email is yasmin.elamrani@brightbasketretail.com.

Please let me know if you need anything else from me.

Best,
Fatima Zahra
Store Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@brightbasketretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Megan Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;megan.scott@brightbasketretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Store Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Yasmin El Amrani&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;yasmin.elamrani@brightbasketretail.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@ironridgefreight.com
From: jonas.muller@ironridgefreight.com
Subject: Coverage request for 22.07.2026 shift

Hello Operations team,

Could you please help me find coverage for my shift on 22.07.2026, scheduled from 13:00–21:00? I haven’t been able to secure anyone yet, so I’m sending this through in case the team can assist.

Please let me know if I should also log this anywhere else.

Regards,
Jonas Muller
Forklift Operator</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Muller&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.muller@ironridgefreight.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@ironridgefreight.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Forklift Operator&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: chloe.adams@seabreezehospitality.com
From: leila.haddad@seabreezehospitality.com
Subject: Coverage arranged for 13.07.2026

Hi Chloe,

Just sending this over to confirm that I need to be off my shift on 13.07.2026 from 16:00–23:00. I already found coverage, and Nadia Mansour agreed to take it for me.

Please confirm when you have a moment. Thanks so much.

Kind regards,
Leila Haddad
Server</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@seabreezehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Adams&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.adams@seabreezehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Server&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia Mansour&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@oaklinefacilities.com
From: samuel.okoro@oaklinefacilities.com
Subject: Request for shift coverage on 17.07.2026

Hello HR,

I’m requesting help with coverage for my scheduled shift on 17.07.2026 from 07:30–15:30. At the moment I have not found anyone available to take it, so I would appreciate any assistance with arranging cover.

Please advise on the next step when convenient.

Sincerely,
Samuel Okoro
Cleaner</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Okoro&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.okoro@oaklinefacilities.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@oaklinefacilities.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cleaner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ryan.cooper@swiftdropcouriers.com
From: ana.silva@swiftdropcouriers.com
Subject: 19.07.2026 shift coverage confirmation

Hi Ryan,

I wanted to let you know that I need coverage for my shift on 19.07.2026 from 08:30–17:00, and I’ve already arranged it. Beatriz Costa agreed to cover the shift for me. Her contact is beatriz.costa@swiftdropcouriers.com.

Please mark the schedule accordingly. Thank you.

Best regards,
Ana Silva
Delivery Driver</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ana Silva&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ana.silva@swiftdropcouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.cooper@swiftdropcouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Delivery Driver&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Beatriz Costa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;beatriz.costa@swiftdropcouriers.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@lakesidelabs.com
From: mina.park@lakesidelabs.com
Subject: Coverage arranged for 15.07.2026 shift

Hi Staffing team,

I’m writing to request approval for a shift swap on 15.07.2026, from 09:00 to 17:30. Jisoo Choi has agreed to cover this shift for me, so coverage is already arranged.

Please let me know if anything else is needed to update the schedule.

Best,
Mina Park
Lab Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.park@lakesidelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@lakesidelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Lab Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Jisoo Choi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emily.turner@meadowgrainbakery.com
From: tomas.novak@meadowgrainbakery.com
Subject: Need coverage for 06.07.2026

Hi Emily,

Could you please help me find coverage for my shift on 06.07.2026, from 06:30 to 14:30? I haven’t been able to arrange anyone yet and wanted to ask if the schedule team can assist.

Thanks very much,
Tomas Novak
Barista</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Tomas Novak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomas.novak@meadowgrainbakery.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emily Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emily.turner@meadowgrainbakery.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Barista&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@copperleafdining.com
From: rania.khalil@copperleafdining.com
Subject: Shift coverage confirmed for 24.07.2026

Hello Management team,

I wanted to let you know that I need coverage for my shift on 24.07.2026 from 17:00 to 23:00, and I have already arranged it. Salma Nasser agreed to take the shift, and I’ve copied her details here: salma.nasser@copperleafdining.com.

Please update the rota when you have a moment.

Regards,
Rania Khalil
Host</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rania Khalil&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rania.khalil@copperleafdining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@copperleafdining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Host&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Salma Nasser&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;salma.nasser@copperleafdining.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hannah.price@pinecrestgrocers.com
From: diego.morales@pinecrestgrocers.com
Subject: Coverage request for 21.07.2026 early shift

Hi Hannah,

I’m reaching out to ask for help finding coverage for my scheduled shift on 21.07.2026, from 05:00 to 13:00. I haven’t found anyone available yet, so I’d appreciate any help with getting it covered.

Thank you,
Diego Morales
Stock Clerk</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Morales&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.morales@pinecrestgrocers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hannah Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.price@pinecrestgrocers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Stock Clerk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@northstarairservices.com
From: yuki.nakamura@northstarairservices.com
Subject: Coverage arranged for 09.07.2026

Hello Operations team,

Please note that I need coverage for my shift on 09.07.2026, from 04:30 to 12:30. Haruto Watanabe has already agreed to cover it for me, and his email is haruto.watanabe@northstarairservices.com.

Please update the schedule accordingly. Thank you.

Sincerely,
Yuki Nakamura
Ground Crew Agent</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Nakamura&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.nakamura@northstarairservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@northstarairservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Ground Crew Agent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Haruto Watanabe&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;haruto.watanabe@northstarairservices.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: liam.foster@riverstoneclinic.com
From: amara.mensah@riverstoneclinic.com
Subject: Shift coverage request for 23.07.2026

Hi Liam,

I’m writing to ask for help finding coverage for my shift on 23.07.2026, from 08:00–16:00. I haven’t been able to arrange anyone to take it yet, so I’d appreciate it if you could let me know whether there’s anyone available.

Thank you,
Amara Mensah
Medical Receptionist</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Amara Mensah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;amara.mensah@riverstoneclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Liam Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.foster@riverstoneclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Medical Receptionist&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@everfieldfarms.com
From: gabriel.sousa@everfieldfarms.com
Subject: Coverage arranged for 07.07.2026 shift

Hello HR,

Just to let you know, I’ve already found coverage for my shift on 07.07.2026 from 07:00–15:00. Tiago Pereira agreed to cover it for me, so please update the schedule when you have a moment.

Best,
Gabriel Sousa
Packing Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriel Sousa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriel.sousa@everfieldfarms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@everfieldfarms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Packing Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Tiago Pereira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.ward@blueharborresort.com
From: elena.popescu@blueharborresort.com
Subject: Shift swap coverage for 18.07.2026

Hi Sophie,

I wanted to confirm that coverage is arranged for my shift on 18.07.2026, scheduled 09:00–17:00. Ioana Ionescu has agreed to take the shift, and I’ve copied her details here for reference: ioana.ionescu@blueharborresort.com.

Please let me know if you need anything else from me.

Kind regards,
Elena Popescu
Housekeeper</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Popescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.popescu@blueharborresort.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophie Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.ward@blueharborresort.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Housekeeper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Ioana Ionescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;ioana.ionescu@blueharborresort.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@granitepeakstorage.com
From: kwame.boateng@granitepeakstorage.com
Subject: Request for shift coverage on 25.07.2026

Hello Management team,

Could you please assist with finding coverage for my shift on 25.07.2026 from 14:00–22:00? I have not been able to secure anyone yet and wanted to submit the request as soon as possible.

Please let me know if any further steps are needed from my side.

Regards,
Kwame Boateng
Warehouse Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Boateng&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;kwame.boateng@granitepeakstorage.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@granitepeakstorage.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nathan.bell@sunmeadowcafe.com
From: isabella.rossi@sunmeadowcafe.com
Subject: Re: 11.07.2026 morning shift coverage

Hi Nathan,

I’ve arranged coverage for my shift on 11.07.2026, from 07:00–15:00. Giulia Bianchi agreed to cover it, and her email is giulia.bianchi@sunmeadowcafe.com if you need to confirm directly.

Thanks,
Isabella Rossi
Barista</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Rossi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.rossi@sunmeadowcafe.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nathan Bell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nathan.bell@sunmeadowcafe.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Barista&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Giulia Bianchi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;giulia.bianchi@sunmeadowcafe.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@metrocleanservices.com
From: chen.wei@metrocleanservices.com
Subject: Shift coverage request for 12.07.2026

Hi Staffing team,

I’m writing to ask for coverage for my shift on 12.07.2026, from 18:00 to 23:00. I haven’t been able to arrange anyone yet, so I’d appreciate help finding coverage if possible.

Thank you,
Chen Wei
Cleaner</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Chen Wei&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;chen.wei@metrocleanservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@metrocleanservices.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cleaner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: owen.murphy@starlitecinemas.com
From: valentina.cruz@starlitecinemas.com
Subject: Shift swap update for 08.07.2026

Hi Owen,

Just letting you know I found coverage for my shift on 08.07.2026, 16:30 to 23:30. Daniela Rojas has agreed to take it for me.

Please let me know if you need anything else from me to update the roster.

Best,
Valentina Cruz
Usher</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Cruz&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.cruz@starlitecinemas.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Owen Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;owen.murphy@starlitecinemas.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Usher&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Daniela Rojas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@foxglovepharma.com
From: arjun.mehta@foxglovepharma.com
Subject: Coverage arranged for 26.07.2026 shift

Hello HR,

I wanted to inform you that coverage has already been arranged for my shift on 26.07.2026 from 10:00 to 18:00. Neha Kapoor has agreed to cover it, and her email is neha.kapoor@foxglovepharma.com.

Kindly update the schedule accordingly.

Regards,
Arjun Mehta
Lab Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Mehta&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;arjun.mehta@foxglovepharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@foxglovepharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Lab Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Neha Kapoor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;neha.kapoor@foxglovepharma.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: benjamin.hayes@urbanforkkitchen.com
From: milica.jovanovic@urbanforkkitchen.com
Subject: Need coverage for 14.07.2026

Hi Benjamin,

Could you please help me find coverage for my shift on 14.07.2026, from 15:00 to 23:00? I have not found anyone to take it yet.

I’d really appreciate any help with this.

Thanks,
Milica Jovanovic
Line Cook</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Milica Jovanovic&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;milica.jovanovic@urbanforkkitchen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Benjamin Hayes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;benjamin.hayes@urbanforkkitchen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Line Cook&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@highlandtransit.com
From: ahmed.elsayed@highlandtransit.com
Subject: Coverage confirmed for 10.07.2026

Hello Operations team,

This is to confirm that I found coverage for my shift on 10.07.2026 from 05:30 to 13:30. Omar Farouk agreed to cover it, and his email is omar.farouk@highlandtransit.com.

Please update the assignment when you can.

Regards,
Ahmed El Sayed
Bus Driver</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ahmed El Sayed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ahmed.elsayed@highlandtransit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@highlandtransit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Bus Driver&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Farouk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.farouk@highlandtransit.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rachel.evans@mapleleafschools.com
From: luciana.gomez@mapleleafschools.com
Subject: Coverage request for 20.07.2026

Hi Rachel,

I’m writing to ask for help finding coverage for my shift on 20.07.2026, from 08:00–15:00. I haven’t been able to arrange anyone yet, so I’d appreciate it if you could assist with coverage.

Thank you,
Luciana Gomez
Teaching Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Gomez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;luciana.gomez@mapleleafschools.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rachel Evans&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rachel.evans@mapleleafschools.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Teaching Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@nightwatchpatrol.com
From: bongani.maseko@nightwatchpatrol.com
Subject: Shift coverage arranged for 16.07.2026

Hello Management team,

Just letting you know that I have arranged coverage for my shift on 16.07.2026, 23:00–07:00. Themba Nkosi has agreed to cover it for me.

Regards,
Bongani Maseko
Security Guard</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Bongani Maseko&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;bongani.maseko@nightwatchpatrol.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@nightwatchpatrol.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Security Guard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Themba Nkosi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: claire.morgan@harvestmoonmarket.com
From: emi.kobayashi@harvestmoonmarket.com
Subject: 13.07.2026 shift coverage

Hi Claire,

I wanted to confirm that coverage is already arranged for my shift on 13.07.2026 from 13:00–21:00. Aiko Yamamoto agreed to take it, and her email is aiko.yamamoto@harvestmoonmarket.com.

Best,
Emi Kobayashi
Cashier</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Emi Kobayashi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;emi.kobayashi@harvestmoonmarket.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Claire Morgan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;claire.morgan@harvestmoonmarket.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Cashier&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Aiko Yamamoto&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;aiko.yamamoto@harvestmoonmarket.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: staffing@stonebridgemedical.com
From: petar.dimitrov@stonebridgemedical.com
Subject: Request for coverage on 17.07.2026

Hi Staffing team,

I need to request coverage for my shift on 17.07.2026, scheduled from 11:00–19:00. I have not found anyone to take it yet, so please let me know if staffing can help arrange coverage.

Sincerely,
Petar Dimitrov
Orderly</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Petar Dimitrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;petar.dimitrov@stonebridgemedical.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;staffing@stonebridgemedical.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Orderly&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: adam.richardson@cypresslanehotel.com
From: noura.benali@cypresslanehotel.com
Subject: Coverage confirmed for 06.07.2026

Hi Adam,

This is to confirm that my shift on 06.07.2026 from 14:00–22:00 is covered. Lina Cherif agreed to take the shift, and you can reach her at lina.cherif@cypresslanehotel.com if needed.

Kind regards,
Noura Benali
Receptionist</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Noura Benali&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;noura.benali@cypresslanehotel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Adam Richardson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;adam.richardson@cypresslanehotel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Receptionist&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Cherif&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.cherif@cypresslanehotel.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@westharborfoods.com
From: rafael.duarte@westharborfoods.com
Subject: Coverage request for 19.07.2026 shift

Hello HR,

I’m writing to request coverage for my shift on 19.07.2026 from 08:00–16:00. I’m not able to work that shift and I have not found anyone to take it yet, so I’d appreciate help arranging coverage.

Thank you,
Rafael Duarte
Prep Cook</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Duarte&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;rafael.duarte@westharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@westharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Prep Cook&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: julia.simmons@peaklineoutfitters.com
From: anika.desai@peaklineoutfitters.com
Subject: Shift coverage confirmed for 15.07.2026

Hi Julia,

Just letting you know that I’ve arranged coverage for my 15.07.2026 shift, 10:00–18:00. Riya Shah agreed to take it for me, so I wanted to send this over for approval and scheduling.

Best,
Anika Desai
Store Associate</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Anika Desai&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;anika.desai@peaklineoutfitters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Julia Simmons&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;julia.simmons@peaklineoutfitters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Store Associate&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Riya Shah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ops@freshpathdistribution.com
From: mateusz.kowalski@freshpathdistribution.com
Subject: Coverage arranged for 21.07.2026 night shift

Hello Operations team,

Please note that coverage has been arranged for my shift on 21.07.2026 from 21:00–05:00. Piotr Nowak has agreed to cover it, and I’m including his contact here: piotr.nowak@freshpathdistribution.com.

Regards,
Mateusz Kowalski
Forklift Operator</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Kowalski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateusz.kowalski@freshpathdistribution.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ops@freshpathdistribution.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Forklift Operator&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Piotr Nowak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;piotr.nowak@freshpathdistribution.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: michael.ross@northwindeldercare.com
From: sara.johansson@northwindeldercare.com
Subject: Request for shift coverage on 09.07.2026

Hi Michael,

I need to request coverage for my shift on 09.07.2026, scheduled from 07:00–15:00. I haven’t been able to find anyone to cover it yet, so could you please help with arranging cover if possible?

Thanks,
Sara Johansson
Care Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Johansson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.johansson@northwindeldercare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Michael Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;michael.ross@northwindeldercare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Care Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@brighttrailcouriers.com
From: luis.herrera@brighttrailcouriers.com
Subject: Coverage update for 27.07.2026 shift

Hello Management,

I wanted to confirm that coverage is already in place for my shift on 27.07.2026 from 09:00–17:30. Carlos Mendez agreed to cover it for me. His email is carlos.mendez@brighttrailcouriers.com in case you need to reach him directly.

Thank you,
Luis Herrera
Delivery Driver</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Luis Herrera&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;luis.herrera@brighttrailcouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@brighttrailcouriers.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Delivery Driver&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;carlos.mendez@brighttrailcouriers.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lauren.perry@crestviewdiagnostics.com
From: zainab.yusuf@crestviewdiagnostics.com
Subject: Coverage confirmed for 08.07.2026 shift

Hi Lauren,

I’m writing to request approval for a shift swap for my scheduled shift on 08.07.2026 from 06:00–14:00. I have already arranged coverage, and Halima Bello has agreed to take the shift for me.

Please let me know if you need anything else from me to update the schedule.

Best,
Zainab Yusuf
Phlebotomist</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Zainab Yusuf&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;zainab.yusuf@crestviewdiagnostics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lauren Perry&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lauren.perry@crestviewdiagnostics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Phlebotomist&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Halima Bello&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hr@riverbendbrew.com
From: javier.ortega@riverbendbrew.com
Subject: Request for coverage on 18.07.2026

Hello HR,

Could you please help me find coverage for my shift on 18.07.2026, scheduled from 17:00–01:00? I haven’t been able to secure anyone yet and wanted to submit the request as soon as possible.

Please let me know if there’s anything else you need from me.

Thank you,
Javier Ortega
Bartender</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Javier Ortega&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;javier.ortega@riverbendbrew.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hr@riverbendbrew.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Bartender&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: dylan.hughes@greenhollowfloral.com
From: ayumi.sato@greenhollowfloral.com
Subject: Shift coverage for 22.07.2026

Hi Dylan,

I’d like to confirm coverage for my shift on 22.07.2026 from 09:30–17:30. Mai Suzuki has agreed to cover it for me, and I’ve copied her details here as part of the request: mai.suzuki@greenhollowfloral.com.

Please approve the change when you have a moment. Thank you.

Kind regards,
Ayumi Sato
Florist Assistant</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Ayumi Sato&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;ayumi.sato@greenhollowfloral.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.hughes@greenhollowfloral.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Florist Assistant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Mai Suzuki&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;mai.suzuki@greenhollowfloral.com&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: management@silveroakprint.com
From: katarzyna.nowak@silveroakprint.com
Subject: Coverage request for 12:00–20:00 shift

Hi Management team,

I’m requesting help with coverage for my shift on 07.07.2026, from 12:00–20:00. I haven’t found anyone available to take it yet, so I’m asking if the team can assist with finding coverage.

Please let me know once there is any update.

Regards,
Katarzyna Nowak
Production Operator</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Katarzyna Nowak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;katarzyna.nowak@silveroakprint.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;management@silveroakprint.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Production Operator&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">false</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: erin.wallace@lighthousecall.com
From: tariq.rahman@lighthousecall.com
Subject: Coverage arranged for 23.07.2026

Hi Erin,

Just sending this through to request approval for a covered shift on 23.07.2026 from 11:00–19:00. Imran Ali has agreed to take the shift, and his email is imran.ali@lighthousecall.com.

Please let me know if you’d like me to submit anything else for the roster change.

Thanks,
Tariq Rahman
Call Center Agent</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;employeeName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Rahman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.rahman@lighthousecall.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Erin Wallace&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;erin.wallace@lighthousecall.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;employeeRole&quot;</span>: <span style="color:#ce9178;">&quot;Call Center Agent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftStartTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;shiftEndTime&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverFound&quot;</span>: <span style="color:#dcdcaa;">true</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonName&quot;</span>: <span style="color:#ce9178;">&quot;Imran Ali&quot;</span>,
  <span style="color:#9cdcfe;">&quot;coverPersonEmail&quot;</span>: <span style="color:#ce9178;">&quot;imran.ali@lighthousecall.com&quot;</span>
}</pre></div>
</div>
</div>

</details>
