# Dataset Report

- Cases: **77**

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
| `pDecisionEmail` | `0.35` |
| `pDecisionGranted` | `0.8` |
| `pTargetIsRequester` | `0.75` |
| `pTemporary` | `0.55` |
| `maxSystems` | `3` |
| `emailDirectionMode` | `mixed` |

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.martin@northquaylabs.com
From: amina.elidrissi@northquaylabs.com
Subject: Temporary access increase for July project work

Hi Sophie,

Could you please arrange a temporary access change for Amina El Idrissi (amina.elidrissi@northquaylabs.com)? This is for a project need, and the target is also Amina El Idrissi at amina.elidrissi@northquaylabs.com.

From 07.07.2026 through 22.07.2026, I need:
- GitLab: User to Maintainer
- Jira: Viewer to User

The elevated access is only needed for that period while I handle the delivery workstream.

Thanks,
Amina El Idrissi
amina.elidrissi@northquaylabs.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amina El Idrissi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.elidrissi@northquaylabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sophie Martin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophie.martin@northquaylabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Amina El Idrissi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.elidrissi@northquaylabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Amina El Idrissi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;amina.elidrissi@northquaylabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;GitLab&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Maintainer&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: priya.raman@cedarbridgeenergy.com
From: mateo.alvarez@cedarbridgeenergy.com
Subject: ServiceNow access request

Hi Priya,

Please can you review a permanent access update for Mateo Alvarez.

Mateo Alvarez  
mateo.alvarez@cedarbridgeenergy.com
for Mateo Alvarez  
mateo.alvarez@cedarbridgeenergy.com
starting 10.07.2026, permanent
reason: Im picking up ongoing coverage for the support queue

System change needed:
ServiceNow - Viewer to User

If you need anything else from me, let me know.

Best,
Mateo Alvarez
mateo.alvarez@cedarbridgeenergy.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@cedarbridgeenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Raman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.raman@cedarbridgeenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@cedarbridgeenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@cedarbridgeenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lucia.bianchi@auroraforge.io
From: kenji.sato@auroraforge.io
Subject: Re: Access change approved

Hi Lucia,

Your access request has been granted.

For Lucia Bianchi (lucia.bianchi@auroraforge.io), the approved permanent changes will take effect from 12/07/2026 as part of your role change. This applies to Lucia Bianchi at lucia.bianchi@auroraforge.io.

Approved items:
- Salesforce: User to Admin
- Workday: Viewer to User

If anything looks off once the update is live, just ping me.

Best regards,
Kenji Sato
kenji.sato@auroraforge.io</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Sato&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kenji.sato@auroraforge.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Bianchi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.bianchi@auroraforge.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Bianchi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.bianchi@auroraforge.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Bianchi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucia.bianchi@auroraforge.io&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: oliver.grant@silvermeadowhealth.com
From: nandi.okafor@silvermeadowhealth.com
Subject: Access needed for temporary assignment - Thabo Mbeki

Hi Oliver,

Id like to request access for Thabo Mbeki (thabo.mbeki@silvermeadowhealth.com) while he covers a temporary assignment with our team. Im Nandi Okafor, and the request is being raised by Nandi Okafor at nandi.okafor@silvermeadowhealth.com.

Please set up the following from 08.07.2026 to 04.08.2026:
- SAP: None to User

This is only for the assignment window, not an ongoing change. Let me know if you need manager confirmation and I can send it across.

Thanks,
Nandi Okafor
nandi.okafor@silvermeadowhealth.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nandi Okafor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nandi.okafor@silvermeadowhealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Oliver Grant&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;oliver.grant@silvermeadowhealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Nandi Okafor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;nandi.okafor@silvermeadowhealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Mbeki&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;thabo.mbeki@silvermeadowhealth.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: noah.wilson@glacierpathlogistics.com
From: isabella.rossi@glacierpathlogistics.com
Subject: ServiceNow admin access approved for audit work

Hi Noah,

Confirmed that your request has been granted.

This is for Noah Wilson (noah.wilson@glacierpathlogistics.com), and the change applies to Noah Wilson at noah.wilson@glacierpathlogistics.com for the audit work you flagged. The access will be temporary, from 15.07.2026 until 30.07.2026.

Approved update:
- ServiceNow: User to Admin

Please make sure anything completed during that window is handed back before the temporary elevation ends.

Regards,
Isabella Rossi
isabella.rossi@glacierpathlogistics.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Isabella Rossi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;isabella.rossi@glacierpathlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Wilson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.wilson@glacierpathlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Wilson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.wilson@glacierpathlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Noah Wilson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;noah.wilson@glacierpathlogistics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: dylan.ross@bluestonetel.com
From: mariam.said@bluestonetel.com
Subject: Access update approved for Jira and Bitbucket

Hi Dylan,

Your temporary access change has been approved for the project work you noted.

For Dylan Ross (dylan.ross@bluestonetel.com), the following will be in place from 20.08.2026 through 22.09.2026:
- Jira: User to Project Admin
- Bitbucket: Read to Write

So yes, this is granted. If anything looks off once the changes sync through, send me a note.

Best,
Mariam Said
mariam.said@bluestonetel.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mariam Said&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariam.said@bluestonetel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.ross@bluestonetel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.ross@bluestonetel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Dylan Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;dylan.ross@bluestonetel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Project Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Bitbucket&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Read&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Write&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: kevin.long@redmaplecare.com
From: luciana.pereira@redmaplecare.com
Subject: New starter access request

Hi Kevin,

Could you please set up my baseline access as part of onboarding? This is for Luciana Pereira, and the account to update is luciana.pereira@redmaplecare.com. Same person as the requester and target here: Luciana Pereira (luciana.pereira@redmaplecare.com).

A quick summary below:
Luciana Pereira
Permanent access starting 21/08/2026
Workday: None to User
ServiceNow: Viewer to Requester

Please process it when you have a moment. I need these for day-to-day setup and internal requests.

Thanks,
Luciana Pereira
luciana.pereira@redmaplecare.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Pereira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;luciana.pereira@redmaplecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Kevin Long&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;kevin.long@redmaplecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Pereira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;luciana.pereira@redmaplecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Pereira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;luciana.pereira@redmaplecare.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Requester&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: brooke.sanders@winterbaymarine.com
From: tendai.moyo@winterbaymarine.com
Subject: Temporary SharePoint owner access needed for audit prep

Hi Brooke,

I need a temporary change for an upcoming audit review. Please update Tendai Moyo (tendai.moyo@winterbaymarine.com) from Member to Site Owner in SharePoint.

The access is only needed from 22.08.2026 to 01.09.2026 while I coordinate document controls and permissions during the audit window. I&#39;m the requester as well — Tendai Moyo, tendai.moyo@winterbaymarine.com.

If you need me to raise this another way, let me know, but email is probably fastest.

Regards,
Tendai Moyo
tendai.moyo@winterbaymarine.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tendai Moyo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tendai.moyo@winterbaymarine.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brooke Sanders&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brooke.sanders@winterbaymarine.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Tendai Moyo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;tendai.moyo@winterbaymarine.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Tendai Moyo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;tendai.moyo@winterbaymarine.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SharePoint&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Site Owner&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: wyatt.foster@primecircuit.com
From: sakura.ito@primecircuit.com
Subject: Re: emergency access request approved

Hi Wyatt,

Approved.

Details:
For Wyatt Foster (wyatt.foster@primecircuit.com), temporary elevated access has been granted for incident response from 23.08.2026 to 25.08.2026.
- AWS Console: ReadOnly to SecurityAudit
- PagerDuty: User to Admin

The request is marked granted and should be applied shortly if it hasn&#39;t landed already.

Thanks,
Sakura Ito
sakura.ito@primecircuit.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sakura Ito&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sakura.ito@primecircuit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Wyatt Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;wyatt.foster@primecircuit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Wyatt Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;wyatt.foster@primecircuit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Wyatt Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;wyatt.foster@primecircuit.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;AWS Console&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;ReadOnly&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;SecurityAudit&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;PagerDuty&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lily.morgan@goldenheath.com
From: karim.benyoussef@goldenheath.com
Subject: Temporary Xero access request for cover period

Hi Lily,

I&#39;m covering part of the finance workload for a short period and need a temporary uplift in Xero access to handle that support properly.

Please arrange this for Karim Ben Youssef (karim.benyoussef@goldenheath.com). The account is currently on Standard and needs to be changed to Advisor from 24.08.2026 until 09.09.2026.

Just to be clear, the requester is Karim Ben Youssef, and the target user is also Karim Ben Youssef at karim.benyoussef@goldenheath.com.

Appreciate your help.

Best regards,
Karim Ben Youssef
karim.benyoussef@goldenheath.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Karim Ben Youssef&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;karim.benyoussef@goldenheath.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lily Morgan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lily.morgan@goldenheath.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Karim Ben Youssef&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;karim.benyoussef@goldenheath.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Karim Ben Youssef&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;karim.benyoussef@goldenheath.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Xero&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Advisor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jordan.perry@echofieldsecurity.com
From: natalia.volkova@echofieldsecurity.com
Subject: Re: Access update approved for late August coverage

Hi Jordan,

Your access change has been approved for the project work you outlined. This applies to Jordan Perry (jordan.perry@echofieldsecurity.com) for a temporary period from 25.08.2026 through 14.09.2026.

Approved changes:
- Splunk: User to Admin
- ServiceNow: Viewer to User

Please note this is only for the stated dates, after which access should revert through the usual process if no extension is needed.

Best,
Natalia Volkova
natalia.volkova@echofieldsecurity.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Natalia Volkova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;natalia.volkova@echofieldsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jordan Perry&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jordan.perry@echofieldsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Jordan Perry&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;jordan.perry@echofieldsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Jordan Perry&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;jordan.perry@echofieldsecurity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Splunk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sean.bailey@hollowcreekstudio.com
From: mina.park@hollowcreekstudio.com
Subject: Access request for Jae while he covers the assignment

Hi Sean,

Could you please arrange a temporary access update for Jae Park (jae.park@hollowcreekstudio.com)? He is stepping into a short assignment, so I need this in place from 26/08/2026 to 10/09/2026.

Mina Park (mina.park@hollowcreekstudio.com)
Target user: Jae Park
Dates: 26/08/2026 - 10/09/2026
Reason: covering a temporary assignment

Needed changes:
- Figma: Viewer to Editor
- Adobe Experience Manager: Author to Admin

If anything else is needed from me, please let me know.

Thanks,
Mina Park
mina.park@hollowcreekstudio.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.park@hollowcreekstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sean Bailey&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sean.bailey@hollowcreekstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;mina.park@hollowcreekstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Jae Park&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;jae.park@hollowcreekstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Figma&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Adobe Experience Manager&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Author&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: victoria.cox@brookvaleinfra.com
From: aleksandar.petrov@brookvaleinfra.com
Subject: Request for permanent Vault access update

Hi Victoria,

I’m requesting a permanent change to my access in AutoCAD Vault following my role change, effective 27.08.2026. Please update Aleksandar Petrov (aleksandar.petrov@brookvaleinfra.com); I’m the requester as well, and you can reach me at aleksandar.petrov@brookvaleinfra.com if anything needs clarifying.

At the moment my access in AutoCAD Vault is Editor, and I need it changed to Manager on a permanent basis starting 27.08.2026.

Thanks,
Aleksandar Petrov
aleksandar.petrov@brookvaleinfra.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aleksandar Petrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aleksandar.petrov@brookvaleinfra.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Victoria Cox&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;victoria.cox@brookvaleinfra.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Aleksandar Petrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;aleksandar.petrov@brookvaleinfra.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Aleksandar Petrov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;aleksandar.petrov@brookvaleinfra.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;AutoCAD Vault&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Manager&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: tyler.bennett@silverquarrymining.com
From: nneka.obi@silverquarrymining.com
Subject: Decision on your SAP access request

Hi Tyler,

Your request has been reviewed, and it was denied.

Details:
- Request submitted by Tyler Bennett (tyler.bennett@silverquarrymining.com)
- Access concerned Tyler Bennett at tyler.bennett@silverquarrymining.com
- System: SAP
- Current access: User
- Requested access: Audit Display
- Requested for audit work from 28.08.2026 to 30.08.2026

Let me know if you want me to check whether a different access path is available.

Regards,
Nneka Obi
nneka.obi@silverquarrymining.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nneka Obi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nneka.obi@silverquarrymining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Tyler Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;tyler.bennett@silverquarrymining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Tyler Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;tyler.bennett@silverquarrymining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Tyler Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;tyler.bennett@silverquarrymining.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Audit Display&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;denied&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: evan.richardson@pinecrestliving.com
From: valentina.cruz@pinecrestliving.com
Subject: Access change request for marketing project work

Hi Evan,

I’d like to request a permanent access update starting 29.08.2026 due to ongoing project needs on the marketing side. This request is for Valentina Cruz (valentina.cruz@pinecrestliving.com), and the account to update is also Valentina Cruz at valentina.cruz@pinecrestliving.com.

Could you please change the following:
- HubSpot: Viewer to Super Admin
- Google Analytics: Analyst to Editor

The HubSpot change is needed because I’m now handling more of the setup and governance work directly, and the Analytics update would support the same project stream. Permanent access from 29.08.2026 would be best.

Thank you,
Valentina Cruz
valentina.cruz@pinecrestliving.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Cruz&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.cruz@pinecrestliving.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Evan Richardson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;evan.richardson@pinecrestliving.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Cruz&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.cruz@pinecrestliving.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Valentina Cruz&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;valentina.cruz@pinecrestliving.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;HubSpot&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Super Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Google Analytics&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Analyst&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: megan.foster@ashgroveholdings.com
From: omar.khalil@ashgroveholdings.com
Subject: Temporary Oracle ERP access adjustment

Hi Megan,

Could you please arrange a temporary access change for Omar Khalil (omar.khalil@ashgroveholdings.com)? I need expanded coverage support while the team is split across month-end work, so please update Omar Khalil at omar.khalil@ashgroveholdings.com from Approver to Admin in Oracle ERP.

This should be in place from 30.08.2026 through 11.09.2026 only.

Thanks for your help.

Best,
Omar Khalil
omar.khalil@ashgroveholdings.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Khalil&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.khalil@ashgroveholdings.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Megan Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;megan.foster@ashgroveholdings.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Khalil&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.khalil@ashgroveholdings.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Omar Khalil&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;omar.khalil@ashgroveholdings.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Oracle ERP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Approver&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: caleb.murphy@brightforgeauto.com
From: yvonne.schmidt@brightforgeauto.com
Subject: Access approval confirmed

Hi Caleb,

Your access change request has been approved and will be applied effective 31.08.2026 as a permanent update tied to your role change.

For reference, this was for Caleb Murphy (caleb.murphy@brightforgeauto.com). The approved updates for Caleb Murphy at caleb.murphy@brightforgeauto.com are below:
- SAP: User to Plant Supervisor
- Power BI: Viewer to Admin

If anything looks off once it lands, let me know and I can check it.

Regards,
Yvonne Schmidt
yvonne.schmidt@brightforgeauto.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yvonne Schmidt&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yvonne.schmidt@brightforgeauto.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Caleb Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;caleb.murphy@brightforgeauto.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Caleb Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;caleb.murphy@brightforgeauto.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Caleb Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;caleb.murphy@brightforgeauto.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Plant Supervisor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Power BI&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: brandon.hayes@tidewaterbooks.com
From: priyanka.bose@tidewaterbooks.com
Subject: Access setup for my start on 01/09/2026

Hi Brandon,

As part of my onboarding, could you set up the remaining access I need from 01/09/2026 on a permanent basis?

Please update Priyanka Bose (priyanka.bose@tidewaterbooks.com). For Priyanka Bose at priyanka.bose@tidewaterbooks.com, the requested changes are Shopify Admin from Viewer to Staff, and Zendesk from None to Agent.

That should cover the core tools I need for the role. Thanks in advance.

Best,
Priyanka Bose
priyanka.bose@tidewaterbooks.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Priyanka Bose&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;priyanka.bose@tidewaterbooks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Brandon Hayes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;brandon.hayes@tidewaterbooks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Priyanka Bose&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;priyanka.bose@tidewaterbooks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Priyanka Bose&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;priyanka.bose@tidewaterbooks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Shopify Admin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Staff&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Zendesk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Agent&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: isaac.ward@cinderpath.ai
From: renata.lima@cinderpath.ai
Subject: Re: Databricks access for Sophia Reed

Hi Isaac,

Approved.

The temporary assignment access for Sophia Reed (sophia.reed@cinderpath.ai) has been granted. Details below:

- Requested by Isaac Ward (isaac.ward@cinderpath.ai)
- System: Databricks
- Change: Viewer to Workspace Admin
- Active from 02.09.2026 to 22.09.2026

Please have Sophia Reed at sophia.reed@cinderpath.ai test it once the change is live.

Regards,
Renata Lima
renata.lima@cinderpath.ai</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Renata Lima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;renata.lima@cinderpath.ai&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Isaac Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;isaac.ward@cinderpath.ai&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Isaac Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;isaac.ward@cinderpath.ai&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sophia Reed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sophia.reed@cinderpath.ai&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Databricks&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Workspace Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: erin.sullivan@northharborclinic.com
From: jamal.abdi@northharborclinic.com
Subject: Urgent temporary access needed this week

Hi Erin,

I need a temporary access increase for Jamal Abdi (jamal.abdi@northharborclinic.com) to support incident response from 03.09.2026 to 05.09.2026.

For Jamal Abdi at jamal.abdi@northharborclinic.com, please update:
- Epic from Viewer to Clinical User
- Okta from User to Admin

This is only for the response window noted above. Please let me know if you need anything else from me.

Thanks,
Jamal Abdi
jamal.abdi@northharborclinic.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Jamal Abdi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;jamal.abdi@northharborclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Erin Sullivan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;erin.sullivan@northharborclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Jamal Abdi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;jamal.abdi@northharborclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Jamal Abdi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;jamal.abdi@northharborclinic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Epic&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Clinical User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Okta&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: trevor.brooks@meadowcresttravel.com
From: lucie.bernard@meadowcresttravel.com
Subject: Temporary access change request for September project

Hi Trevor,

Could you please arrange a temporary access update for Lucie Bernard (lucie.bernard@meadowcresttravel.com)? I’m requesting this for a project assignment running from 04.09.2026 through 24.09.2026.

For Lucie Bernard at lucie.bernard@meadowcresttravel.com, the changes needed are:
- Amadeus: currently User, requested Supervisor
- Salesforce: currently Viewer, requested User

This is tied to project work only, so the change should apply just for that period.

Thanks,
Lucie Bernard
lucie.bernard@meadowcresttravel.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Lucie Bernard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucie.bernard@meadowcresttravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Trevor Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;trevor.brooks@meadowcresttravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Lucie Bernard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucie.bernard@meadowcresttravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Lucie Bernard&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucie.bernard@meadowcresttravel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Amadeus&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Supervisor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hailey.scott@redwillowmedia.com
From: takeshi.mori@redwillowmedia.com
Subject: Re: Google Ads access update approved

Hi Hailey,

Approved.

For Hailey Scott (hailey.scott@redwillowmedia.com), the temporary access increase in Google Ads has been granted to provide coverage support while the team is stretched.

Current access: Standard
Approved access: Admin
Effective dates: 05/09/2026 to 10/09/2026

This update is for Hailey Scott at hailey.scott@redwillowmedia.com and will be set for that period only.

Best,
Takeshi Mori
takeshi.mori@redwillowmedia.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Takeshi Mori&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;takeshi.mori@redwillowmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hailey Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hailey.scott@redwillowmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Hailey Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;hailey.scott@redwillowmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Hailey Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;hailey.scott@redwillowmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Google Ads&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Standard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: colin.price@ivorypeakdesign.com
From: sadia.noor@ivorypeakdesign.com
Subject: Access request for Dropbox Business admin rights

Hi Colin,

I need to request a temporary permission change for an upcoming audit review.

Please update Sadia Noor (sadia.noor@ivorypeakdesign.com) from Editor to Team Admin in Dropbox Business from 06.09.2026 until 16.09.2026. The extra admin rights are needed so I can manage the required audit checks and folder-level controls during that window.

The access is for Sadia Noor at sadia.noor@ivorypeakdesign.com only, and it should revert after 16.09.2026.

Thanks for taking a look.

Best,
Sadia Noor
sadia.noor@ivorypeakdesign.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sadia Noor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadia.noor@ivorypeakdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Colin Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;colin.price@ivorypeakdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Sadia Noor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadia.noor@ivorypeakdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sadia Noor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadia.noor@ivorypeakdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Dropbox Business&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Team Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ruby.bennett@seastonebio.com
From: mateusz.nowak@seastonebio.com
Subject: Permanent access change approved

Hi Ruby,

Your access request has been approved.

Details:
- User: Ruby Bennett (ruby.bennett@seastonebio.com)
- Effective from: 07.09.2026
- Duration: permanent
- LIMS: Analyst to Lab Manager
- Veeva: User to Admin

This was approved in line with your role change. The update applies to Ruby Bennett at ruby.bennett@seastonebio.com on a permanent basis starting 07.09.2026.

Regards,
Mateusz Nowak
mateusz.nowak@seastonebio.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Nowak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mateusz.nowak@seastonebio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ruby Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ruby.bennett@seastonebio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Ruby Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;ruby.bennett@seastonebio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ruby Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ruby.bennett@seastonebio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;LIMS&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Analyst&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Lab Manager&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Veeva&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ian.turner@crestpointadvisors.com
From: marisol.vega@crestpointadvisors.com
Subject: Request for permanent access adjustment

Hi Ian,

I’d like to request a permanent access update for Marisol Vega (marisol.vega@crestpointadvisors.com), effective 08.09.2026, to support my ongoing project responsibilities.

The changes needed for Marisol Vega at marisol.vega@crestpointadvisors.com are:
- Salesforce: from User to Manager
- DocuSign: from Sender to Admin

This should be set up as a permanent change starting on 08.09.2026, since the additional responsibilities will continue beyond the current project phase.

Many thanks,
Marisol Vega
marisol.vega@crestpointadvisors.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Marisol Vega&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;marisol.vega@crestpointadvisors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ian Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ian.turner@crestpointadvisors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Marisol Vega&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;marisol.vega@crestpointadvisors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Marisol Vega&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;marisol.vega@crestpointadvisors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Manager&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;DocuSign&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Sender&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: paige.morris@stonebridgecargo.com
From: amir.hosseini@stonebridgecargo.com
Subject: Temporary SAP access for Laleh Hosseini

Hi Paige,

Could you please arrange a temporary SAP access change for Laleh Hosseini (laleh.hosseini@stonebridgecargo.com)? She is covering a short assignment, so she needs her SAP profile moved from Display to Shipping Coordinator from 09.09.2026 through 29.09.2026.

I’m submitting this on behalf of Amir Hosseini, and you can use amir.hosseini@stonebridgecargo.com if anything needs to be tied back to the request.

Thanks,
Amir Hosseini
amir.hosseini@stonebridgecargo.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Amir Hosseini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;amir.hosseini@stonebridgecargo.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Paige Morris&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;paige.morris@stonebridgecargo.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Amir Hosseini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;amir.hosseini@stonebridgecargo.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Laleh Hosseini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;laleh.hosseini@stonebridgecargo.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Display&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Shipping Coordinator&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: gavin.hughes@aurorapointenergy.com
From: thandiwe.ncube@aurorapointenergy.com
Subject: Re: SCADA Portal access change approved

Hi Gavin,

Your request has been granted.

For the incident response work, your SCADA Portal access will be raised from Viewer to Operator for the temporary window of 10.09.2026 to 12.09.2026.

Details below:
Gavin Hughes (gavin.hughes@aurorapointenergy.com)
SCADA Portal: Viewer -&gt; Operator
Effective 10.09.2026 through 12.09.2026

Regards,
Thandiwe Ncube
thandiwe.ncube@aurorapointenergy.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Thandiwe Ncube&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;thandiwe.ncube@aurorapointenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Gavin Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;gavin.hughes@aurorapointenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Gavin Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;gavin.hughes@aurorapointenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Gavin Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;gavin.hughes@aurorapointenergy.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SCADA Portal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Operator&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: justin.perry@harborlinen.com
From: elif.demir@harborlinen.com
Subject: Access request for temporary NetSuite admin coverage

Hi Justin,

I need a temporary change to my NetSuite access while I cover the finance systems queue.

Please update Elif Demir (elif.demir@harborlinen.com) in NetSuite from User to Administrator for 11/09/2026 through 26/09/2026. This is only for coverage support during that period, not a permanent change.

If you need anything else attached to the request, I’m Elif Demir and you can reply directly to elif.demir@harborlinen.com.

Best,
Elif</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elif Demir&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elif.demir@harborlinen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Justin Perry&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;justin.perry@harborlinen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Elif Demir&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;elif.demir@harborlinen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Elif Demir&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;elif.demir@harborlinen.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;NetSuite&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Administrator&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: micah.coleman@clearforgelegal.com
From: beatriz.moreno@clearforgelegal.com
Subject: iManage access approved for audit period

Hi Micah,

Confirmed — the access change is approved.

Because of the audit work, Micah Coleman (micah.coleman@clearforgelegal.com) will be given temporary iManage access at the Records Manager level, replacing the current User level, from 12.09.2026 to 18.09.2026.

Once that period ends, it will roll back under the usual process.

Kind regards,
Beatriz Moreno
beatriz.moreno@clearforgelegal.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Beatriz Moreno&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;beatriz.moreno@clearforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Micah Coleman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;micah.coleman@clearforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Micah Coleman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;micah.coleman@clearforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Micah Coleman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;micah.coleman@clearforgelegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;iManage&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Records Manager&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: zoe.richardson@pinegroveworks.com
From: ibrahim.diallo@pinegroveworks.com
Subject: Permanent access update following role change

Hi Zoe,

I’m writing to request permanent access updates tied to my new role.

For Ibrahim Diallo (ibrahim.diallo@pinegroveworks.com), please make the following changes effective 13.09.2026 as part of the role change:
- SAP: change from User to Team Lead
- SharePoint: change from Member to Owner

These should be set up as permanent rather than time-limited.

Thanks for your help.

Best regards,
Ibrahim Diallo
ibrahim.diallo@pinegroveworks.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ibrahim Diallo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ibrahim.diallo@pinegroveworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Zoe Richardson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;zoe.richardson@pinegroveworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Ibrahim Diallo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;ibrahim.diallo@pinegroveworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ibrahim Diallo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ibrahim.diallo@pinegroveworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Team Lead&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SharePoint&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Owner&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: patrick.ross@cedarwavefoods.com
From: hana.kim@cedarwavefoods.com
Subject: Access setup for my start date

Hi Patrick,

Im getting my access lined up as part of onboarding and need a couple of changes effective 14/09/2026 on a permanent basis. This is for Hana Kim (hana.kim@cedarwavefoods.com), and the target account is also Hana Kim at hana.kim@cedarwavefoods.com.

Could you please update the following:
- Workday: currently None, requested User
- SAP: currently Display, requested User

Appreciate your help getting this in place before I fully ramp up.

Best,
Hana Kim
hana.kim@cedarwavefoods.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@cedarwavefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Patrick Ross&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;patrick.ross@cedarwavefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@cedarwavefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Hana Kim&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;hana.kim@cedarwavefoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Display&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: blake.turner@ironwillowmanufacturing.com
From: rocio.fernandez@ironwillowmanufacturing.com
Subject: Re: Access update approved

Hi Blake,

Your access change has been granted.

For Blake Turner (blake.turner@ironwillowmanufacturing.com), covering the project period from 15.09.2026 through 05.10.2026, we approved the following for Blake Turner at blake.turner@ironwillowmanufacturing.com:

- MES Portal: User to Supervisor
- Power BI: Viewer to Contributor

The temporary access will be set for that window only. If anything looks off once it lands, send me a note.

Regards,
Rocio Fernandez
rocio.fernandez@ironwillowmanufacturing.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rocio Fernandez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rocio.fernandez@ironwillowmanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Blake Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;blake.turner@ironwillowmanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Blake Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;blake.turner@ironwillowmanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Blake Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;blake.turner@ironwillowmanufacturing.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;MES Portal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Supervisor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Power BI&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Contributor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: faith.collins@suncrestventures.com
From: nikolai.ivanov@suncrestventures.com
Subject: Need temporary Tableau upgrade for project work

Hi Faith,

Could you help with a temporary access change for me? Im Nikolai Ivanov, and this request is for Nikolai Ivanov (nikolai.ivanov@suncrestventures.com). Please apply it to Nikolai Ivanov at nikolai.ivanov@suncrestventures.com for project work running from 16.09.2026 to 06.10.2026.

Right now in Tableau I have Viewer access, and I need Creator for that period.

Thanks,
Nikolai Ivanov
nikolai.ivanov@suncrestventures.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Nikolai Ivanov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;nikolai.ivanov@suncrestventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Faith Collins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;faith.collins@suncrestventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Nikolai Ivanov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;nikolai.ivanov@suncrestventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Nikolai Ivanov&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;nikolai.ivanov@suncrestventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Tableau&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Creator&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: tristan.gray@mistyshorelabs.com
From: aurelie.moreau@mistyshorelabs.com
Subject: Jira admin access approved for Celeste

Hi Tristan,

Approved on our side.

The request from Tristan Gray (tristan.gray@mistyshorelabs.com) for Celeste Gray, celeste.gray@mistyshorelabs.com, has been granted for the temporary assignment period of 17.09.2026 through 07.10.2026.

Details:
- Jira access will move from User to Admin

Once the assignment ends, that elevated access will expire with the temporary window.

Best regards,
Aurelie Moreau
aurelie.moreau@mistyshorelabs.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aurelie Moreau&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aurelie.moreau@mistyshorelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Tristan Gray&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;tristan.gray@mistyshorelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Tristan Gray&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;tristan.gray@mistyshorelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Celeste Gray&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;celeste.gray@mistyshorelabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.10</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: madison.ward@everfieldhomes.com
From: aarav.kapoor@everfieldhomes.com
Subject: Temporary coverage access request

Hi Madison,

I need some temporary elevated access while Im covering for the team later this month. Im Aarav Kapoor, writing for Aarav Kapoor (aarav.kapoor@everfieldhomes.com), and the changes should be applied to Aarav Kapoor at aarav.kapoor@everfieldhomes.com from 18.09.2026 to 30.09.2026.

Requested updates:
- Procore: from Viewer to Project Manager
- DocuSign: from Sender to Admin

This is only for coverage support during that period, not ongoing access.

Thanks,
Aarav Kapoor
aarav.kapoor@everfieldhomes.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aarav Kapoor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aarav.kapoor@everfieldhomes.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Madison Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;madison.ward@everfieldhomes.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Aarav Kapoor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;aarav.kapoor@everfieldhomes.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Aarav Kapoor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;aarav.kapoor@everfieldhomes.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Procore&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Project Manager&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;DocuSign&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Sender&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: derek.hayes@northbrookcharity.com
From: lina.farouk@northbrookcharity.com
Subject: Temporary Blackbaud access increase for audit week

Hi Derek,

Could you please review a temporary access change for Lina Farouk (lina.farouk@northbrookcharity.com)? I need Manager access in Blackbaud for the audit work scheduled from 19.09.2026 through 23.09.2026.

At the moment, Lina Farouk, lina.farouk@northbrookcharity.com, is set up as User in Blackbaud, and the request is to move that to Manager only for that period.

Thanks for taking a look.

Best,
Lina Farouk
lina.farouk@northbrookcharity.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Farouk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.farouk@northbrookcharity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Derek Hayes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;derek.hayes@northbrookcharity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Farouk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.farouk@northbrookcharity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Lina Farouk&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;lina.farouk@northbrookcharity.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Blackbaud&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Manager&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sadie.brooks@clearwaterrail.com
From: diego.mendez@clearwaterrail.com
Subject: Access update approved for SAP

Hi Sadie,

Your access change has been approved.

A quick summary below:
- Sadie Brooks (sadie.brooks@clearwaterrail.com)
- permanent change effective 20.09.2026
- SAP: from User to Operations Manager

This was approved in line with your role change, so your SAP profile will be updated permanently from that date. Sadie Brooks at sadie.brooks@clearwaterrail.com is the account being changed.

Regards,
Diego Mendez
diego.mendez@clearwaterrail.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Mendez&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.mendez@clearwaterrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sadie Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadie.brooks@clearwaterrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Sadie Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadie.brooks@clearwaterrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sadie Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sadie.brooks@clearwaterrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Operations Manager&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emma.clarke@verdantpixel.com
From: hiro.tanaka@verdantpixel.com
Subject: Access update request for Jira and Confluence

Hi Emma,

Could you please review an access change for Hiro Tanaka (hiro.tanaka@verdantpixel.com)? I’m taking on ongoing project administration work, so this is needed on a permanent basis starting 06.07.2026.

For Hiro Tanaka at hiro.tanaka@verdantpixel.com, the changes needed are:
- Jira: User to Admin
- Confluence: Viewer to User

This is tied to my current project responsibilities and will need to stay in place rather than being time-limited.

Thanks,
Hiro Tanaka
hiro.tanaka@verdantpixel.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@verdantpixel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emma Clarke&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emma.clarke@verdantpixel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@verdantpixel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;hiro.tanaka@verdantpixel.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Confluence&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: daniel.murphy@harborcrestmedia.com
From: camila.souza@harborcrestmedia.com
Subject: Temporary access adjustment request

Hi Daniel,

Can you help with a temporary access update for me as I move into expanded duties for the next couple of weeks?

Camila Souza
camila.souza@harborcrestmedia.com
for Camila Souza (camila.souza@harborcrestmedia.com)
11/07/2026 through 25/07/2026
Temporary only

Needed changes:
- Salesforce: Viewer to User
- Slack: User to Admin

This is connected to my role change coverage during that period, so I only need the higher access for those dates.

Best,
Camila Souza
camila.souza@harborcrestmedia.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Souza&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.souza@harborcrestmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Murphy&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;daniel.murphy@harborcrestmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Souza&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.souza@harborcrestmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Camila Souza&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;camila.souza@harborcrestmedia.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Slack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jonas.weber@ivorystreamfinance.com
From: aisha.khan@ivorystreamfinance.com
Subject: Re: Access request approved

Hi Jonas,

Your request has been granted.

We will update access for Jonas Weber (jonas.weber@ivorystreamfinance.com) to support coverage while the team is short-staffed. The temporary period approved is 09.07.2026 to 19.07.2026.

Approved changes:
- SAP: Viewer to User
- Workday: None to Viewer

If anything looks off once the changes are live, just reply here and we can check it.

Regards,
Aisha Khan
aisha.khan@ivorystreamfinance.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@ivorystreamfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Weber&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.weber@ivorystreamfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Weber&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.weber@ivorystreamfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Weber&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;jonas.weber@ivorystreamfinance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: maya.patel@bluehorizonretail.com
From: liam.oconnor@bluehorizonretail.com
Subject: Urgent temporary AWS Console access request

Hi Maya,

I need a temporary access increase for Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com) to help with an incident response issue. Please update Liam O&#39;Connor at liam.oconnor@bluehorizonretail.com from ReadOnly to PowerUser in AWS Console.

This would only be needed from 05.07.2026 through 08.07.2026 while we work through the problem. I’m the requester as well, Liam O&#39;Connor, and my email is liam.oconnor@bluehorizonretail.com.

Thank you,
Liam O&#39;Connor
liam.oconnor@bluehorizonretail.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Liam O&#<span style="color:#b5cea8;">39</span>;Connor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.oconnor@bluehorizonretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Maya Patel&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;maya.patel@bluehorizonretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Liam O&#<span style="color:#b5cea8;">39</span>;Connor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.oconnor@bluehorizonretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Liam O&#<span style="color:#b5cea8;">39</span>;Connor&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;liam.oconnor@bluehorizonretail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;AWS Console&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;ReadOnly&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;PowerUser&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: henry.adams@stoneharborfoods.com
From: yuki.nakamura@stoneharborfoods.com
Subject: Access request for new starter setup

Hi Henry,

I’d like to request permanent system access updates starting 13.07.2026 for Yuki Nakamura (yuki.nakamura@stoneharborfoods.com) as part of my onboarding.

For Yuki Nakamura at yuki.nakamura@stoneharborfoods.com, could you please arrange the following:
- Workday: Viewer to User
- Jira: None to User

These will be needed on an ongoing basis rather than for a limited period, since they’re part of my standard setup in the role.

Many thanks,
Yuki Nakamura
yuki.nakamura@stoneharborfoods.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Nakamura&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.nakamura@stoneharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Henry Adams&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;henry.adams@stoneharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Nakamura&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.nakamura@stoneharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Nakamura&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;yuki.nakamura@stoneharborfoods.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: grace.lee@mapleforgeindustries.com
From: rafael.costa@mapleforgeindustries.com
Subject: Re: Access update approved for Ethan Brooks

Hi Grace,

Approved.

The temporary access change you requested for Ethan Brooks (ethan.brooks@mapleforgeindustries.com) has been granted to support coverage while the team is stretched. For the period 14.07.2026 through 28.07.2026, ServiceNow will be moved from Viewer to User, and Okta from User to Admin.

This was submitted by Grace Lee, and I have it tied to your request from grace.lee@mapleforgeindustries.com. The access should be updated effective 14.07.2026 and then rolled back after 28.07.2026.

Best,
Rafael Costa</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Costa&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rafael.costa@mapleforgeindustries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Lee&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.lee@mapleforgeindustries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Grace Lee&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;grace.lee@mapleforgeindustries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.brooks@mapleforgeindustries.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Okta&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: marcus.hill@sunspireanalytics.com
From: elena.petrova@sunspireanalytics.com
Subject: Temporary Power BI access request for audit work

Hi Marcus,

Could you please arrange a temporary access update for me?

Elena Petrova
elena.petrova@sunspireanalytics.com
16.07.2026 to 20.07.2026
Permanent change: no, just for the audit window
Target is also Elena Petrova (elena.petrova@sunspireanalytics.com)
Power BI: currently Viewer, requested Contributor

I need the higher level access to complete audit-related checks and make the required updates in the reports during that period only.

Thanks,
Elena Petrova</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Petrova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.petrova@sunspireanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Marcus Hill&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;marcus.hill@sunspireanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Petrova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.petrova@sunspireanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Elena Petrova&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;elena.petrova@sunspireanalytics.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Power BI&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Contributor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lucas.bennett@redcanyonmobility.com
From: fatima.zahra@redcanyonmobility.com
Subject: Access increase needed for current project

Hi Lucas,

I’m requesting a permanent access update starting 18.07.2026 for my work on the current delivery project. Please update Fatima Zahra (fatima.zahra@redcanyonmobility.com) accordingly.

Right now I have Read in GitHub and need Write, and in Jenkins I’m at Viewer but need User. This is for ongoing project work, so it should be permanent rather than time-boxed.

Appreciate your help.

Best,
Fatima Zahra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@redcanyonmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Lucas Bennett&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;lucas.bennett@redcanyonmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@redcanyonmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@redcanyonmobility.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;GitHub&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Read&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Write&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jenkins&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sara.ahmed@everdawnbiotech.com
From: mikkel.hansen@everdawnbiotech.com
Subject: LIMS access approved

Hi Sara,

Your request has been approved.

Details:
- Request from Sara Ahmed, using sara.ahmed@everdawnbiotech.com
- Access applies to Sara Ahmed (sara.ahmed@everdawnbiotech.com)
- Effective 20.07.2026
- This is a permanent change tied to your role change
- LIMS: User to Supervisor

The update will be processed as granted on that basis. If anything looks off once it lands, send me a note.

Regards,
Mikkel Hansen</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mikkel Hansen&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mikkel.hansen@everdawnbiotech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Ahmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.ahmed@everdawnbiotech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Ahmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.ahmed@everdawnbiotech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sara Ahmed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sara.ahmed@everdawnbiotech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;LIMS&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Supervisor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: natalie.cooper@clearwaveinsurance.com
From: andrei.popescu@clearwaveinsurance.com
Subject: Temporary Salesforce access for Ioana Marin

Hi Natalie,

Please could you set up temporary Salesforce access for Ioana Marin (ioana.marin@clearwaveinsurance.com)? I’m requesting this on her behalf, Andrei Popescu, and the request is coming from andrei.popescu@clearwaveinsurance.com.

She is covering a temporary assignment, so the change is only needed from 21.07.2026 until 10.08.2026. At the moment Ioana has Viewer access in Salesforce and needs User access for the assignment period.

Thanks very much,
Andrei Popescu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Andrei Popescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrei.popescu@clearwaveinsurance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Natalie Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;natalie.cooper@clearwaveinsurance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Andrei Popescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;andrei.popescu@clearwaveinsurance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ioana Marin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ioana.marin@clearwaveinsurance.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: arjun.mehta@opalridgeventures.com
From: chloe.martin@opalridgeventures.com
Subject: Temporary access increase request for July coverage

Hi Arjun,

I need a temporary access change for me, Chloe Martin, while I cover finance and internal comms during leave coverage. Please set up the changes from 07.07.2026 through 17.07.2026 for Chloe Martin (chloe.martin@opalridgeventures.com).

Requested updates:
- NetSuite: change from User to Admin
- Slack: change from Member to Workspace Admin

This is only for the coverage period above, not a permanent change.

Thanks,
Chloe Martin
chloe.martin@opalridgeventures.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Martin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.martin@opalridgeventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Mehta&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;arjun.mehta@opalridgeventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Martin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.martin@opalridgeventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Martin&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;chloe.martin@opalridgeventures.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;NetSuite&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Slack&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Workspace Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jack.turner@wildpinehospitality.com
From: priya.nair@wildpinehospitality.com
Subject: Re: Tableau access request

Hi Jack,

I’ve reviewed your request and it has been denied.

For the record, this was the temporary Tableau change you submitted for Jack Turner (jack.turner@wildpinehospitality.com), with the access window requested from 22.07.2026 to 31.07.2026 for project work. The request was to move Tableau from Viewer to Creator for Jack Turner at jack.turner@wildpinehospitality.com.

If you want, you can resubmit later through the usual path.

Best,
Priya Nair
priya.nair@wildpinehospitality.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Priya Nair&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;priya.nair@wildpinehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jack Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jack.turner@wildpinehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Jack Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;jack.turner@wildpinehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Jack Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;jack.turner@wildpinehospitality.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Tableau&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Creator&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;denied&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: emily.scott@frostlineaero.com
From: diego.herrera@frostlineaero.com
Subject: Urgent temporary access request for incident work

Hi Emily,

Could you please adjust my access for the incident response work this week? I’m Diego Herrera, and the change is for Diego Herrera (diego.herrera@frostlineaero.com) from 06/07/2026 to 12/07/2026 only.

I currently have Reader in Azure Portal and need Contributor. In Splunk I’m at User and need Power User so I can investigate and follow through on the issue without delays.

Appreciate the quick help.

Regards,
Diego Herrera
chloe.martin@opalridgeventures.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Herrera&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.herrera@frostlineaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Emily Scott&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;emily.scott@frostlineaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Herrera&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.herrera@frostlineaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Diego Herrera&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;diego.herrera@frostlineaero.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Azure Portal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Reader&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Contributor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Splunk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Power User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: benjamin.reed@larkspurdesign.com
From: zanele.dlamini@larkspurdesign.com
Subject: Access removal for Musa Khumalo

Hi Benjamin,

Please process an offboarding change for Musa Khumalo (musa.khumalo@larkspurdesign.com). I’m submitting this as Zanele Dlamini, and my contact is zanele.dlamini@larkspurdesign.com.

Details:
- effective temporarily from 23.07.2026 to 24.07.2026
- Google Workspace Admin: move from Admin to Suspended
- Dropbox Business: move from User to Removed

Please make sure the updates are applied to Musa Khumalo at musa.khumalo@larkspurdesign.com within that window.

Thanks,
Zanele Dlamini
zanele.dlamini@larkspurdesign.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Zanele Dlamini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;zanele.dlamini@larkspurdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Benjamin Reed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;benjamin.reed@larkspurdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Zanele Dlamini&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;zanele.dlamini@larkspurdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Musa Khumalo&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;musa.khumalo@larkspurdesign.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;offboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Google Workspace Admin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Suspended&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Dropbox Business&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Removed&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: owen.price@driftstonecapital.com
From: helena.novak@driftstonecapital.com
Subject: Approval confirmed for temporary SAP and SharePoint access

Hi Owen,

Your request has been granted.

This confirms the temporary access update for Owen Price (owen.price@driftstonecapital.com), requested by Owen Price, for the audit work running from 24.07.2026 to 05.08.2026. The approved changes are:
- SAP: from User to Display All
- SharePoint: from Member to Owner

The access will be applied for the period above only.

Kind regards,
Helena Novak
helena.novak@driftstonecapital.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Helena Novak&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;helena.novak@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Owen Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;owen.price@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Owen Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;owen.price@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Owen Price&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;owen.price@driftstonecapital.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Display All&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SharePoint&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Owner&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: thomas.walker@copperleafsystems.com
From: leila.haddad@copperleafsystems.com
Subject: HubSpot access update request

Hi Thomas,

I’m writing to request a permanent change to my HubSpot access starting 26.07.2026, as my role is changing and I’ll be handling more direct updates in the platform.

Could you please update Leila Haddad (leila.haddad@copperleafsystems.com) from Viewer to Editor in HubSpot?

Current / requested:
- HubSpot: Viewer to Editor

Thanks for taking a look.

Best,
Leila Haddad
leila.haddad@copperleafsystems.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@copperleafsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Thomas Walker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;thomas.walker@copperleafsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@copperleafsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@copperleafsystems.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;HubSpot&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: hannah.moore@oakriverpharma.com
From: wei.chen@oakriverpharma.com
Subject: Access approved for Luca in Veeva

Hi Hannah,

This is confirmed.

For Luca Romano (luca.romano@oakriverpharma.com), the temporary access change in Veeva has been granted for the assignment period from 27/07/2026 through 18/08/2026.

Details:
Luca Romano - luca.romano@oakriverpharma.com
Requested by Hannah Moore - hannah.moore@oakriverpharma.com
Veeva: Viewer -&gt; User
Status: approved

The access will be set for the stated dates only.

Best regards,
Wei Chen
wei.chen@oakriverpharma.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Wei Chen&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;wei.chen@oakriverpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Hannah Moore&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.moore@oakriverpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Hannah Moore&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;hannah.moore@oakriverpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Luca Romano&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;luca.romano@oakriverpharma.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Veeva&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ethan.carter@brightmosaictech.com
From: sofia.papadopoulos@brightmosaictech.com
Subject: Temporary access needed for current project

Hi Ethan,

Could you help with a temporary access update for me for a project I’m joining? I need the changes in place from 28.07.2026 to 15.08.2026.

Please update Sofia Papadopoulos (sofia.papadopoulos@brightmosaictech.com) as follows:
- GitLab: Reporter to Developer
- Kubernetes Dashboard: None to Viewer

This is for project work only, not a permanent change. If anything else is needed from my side, let me know.

Thanks,
Sofia Papadopoulos
sofia.papadopoulos@brightmosaictech.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Papadopoulos&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.papadopoulos@brightmosaictech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ethan Carter&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ethan.carter@brightmosaictech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Papadopoulos&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.papadopoulos@brightmosaictech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Papadopoulos&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sofia.papadopoulos@brightmosaictech.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;GitLab&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Reporter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Developer&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Kubernetes Dashboard&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rachel.green@mistvalecomms.com
From: samuel.mensah@mistvalecomms.com
Subject: Request for permanent access increase

Hi Rachel,

I’d like to request a permanent access adjustment from 29.07.2026 onward, since I’m taking on ongoing cover responsibilities and need broader permissions to support the team properly.

For Samuel Mensah (samuel.mensah@mistvalecomms.com), please review these changes:

- Zendesk: Agent to Admin
- Salesforce: User to Power User

I’m the requester as well, Samuel Mensah, and my email is samuel.mensah@mistvalecomms.com. Let me know if you need manager confirmation before processing.

Kind regards,
Samuel Mensah
samuel.mensah@mistvalecomms.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Mensah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.mensah@mistvalecomms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rachel Green&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rachel.green@mistvalecomms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Mensah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.mensah@mistvalecomms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Mensah&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;samuel.mensah@mistvalecomms.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Zendesk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Agent&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Power User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: peter.evans@rivershadebank.com
From: anya.kowalski@rivershadebank.com
Subject: Re: CyberArk access request approved

Hi Peter,

Your request has been approved.

CyberArk access for Peter Evans (peter.evans@rivershadebank.com) has been granted on a temporary basis to support the incident response work, effective from 30.07.2026 until 02.08.2026.

Access change:
- CyberArk: None to Privileged User

This approval relates to the request submitted by Peter Evans, and the request email on file is peter.evans@rivershadebank.com.

Regards,
Anya Kowalski
anya.kowalski@rivershadebank.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Anya Kowalski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;anya.kowalski@rivershadebank.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Peter Evans&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.evans@rivershadebank.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Peter Evans&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.evans@rivershadebank.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Peter Evans&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;peter.evans@rivershadebank.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;CyberArk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Privileged User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: david.foster@pineharborlegal.com
From: mariana.silva@pineharborlegal.com
Subject: Access request for onboarding

Hi David,

As part of my onboarding, could you please arrange permanent access for Mariana Silva (mariana.silva@pineharborlegal.com), effective 31.07.2026? The account to update is Mariana Silva, mariana.silva@pineharborlegal.com.

Requested changes:
- iManage: None to User
- DocuSign: Viewer to Sender

If you need anything else from me before processing, let me know.

Best,
Mariana Silva
mariana.silva@pineharborlegal.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Silva&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.silva@pineharborlegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;David Foster&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;david.foster@pineharborlegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Silva&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.silva@pineharborlegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Silva&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;mariana.silva@pineharborlegal.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;iManage&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;DocuSign&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Sender&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: laura.jenkins@granitemeridian.com
From: tariq.hussain@granitemeridian.com
Subject: Temporary Asana access for Nina Flores

Hi Laura,

Could you please help with a temporary access change for Nina Flores (nina.flores@granitemeridian.com)? She needs this for project work from 01/08/2026 through 21/08/2026.

Tariq Hussain is submitting this request, and you can reach me at tariq.hussain@granitemeridian.com if anything needs clarifying.

For Asana, Nina currently has Viewer access and needs Editor during that period.

Thanks for taking a look.

Regards,
Tariq Hussain
tariq.hussain@granitemeridian.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Hussain&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.hussain@granitemeridian.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Laura Jenkins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;laura.jenkins@granitemeridian.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Hussain&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;tariq.hussain@granitemeridian.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Nina Flores&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;nina.flores@granitemeridian.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Asana&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mason.bell@solsticegrid.com
From: claire.dubois@solsticegrid.com
Subject: Re: Access update approved

Hi Mason,

Your access change has been granted.

Following your role change, the updates for Mason Bell (mason.bell@solsticegrid.com) will be applied permanently starting 02 Aug 2026. This covers your account, Mason Bell at mason.bell@solsticegrid.com.

Approved items are:
- Oracle ERP: User to Approver
- Power BI: Viewer to Member

If anything looks off after the change goes through, send me a note.

Best regards,
Claire Dubois
claire.dubois@solsticegrid.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Claire Dubois&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;claire.dubois@solsticegrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mason Bell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mason.bell@solsticegrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Mason Bell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;mason.bell@solsticegrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Mason Bell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;mason.bell@solsticegrid.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Oracle ERP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Approver&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Power BI&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: julian.brooks@quartzharbor.com
From: noor.alfarsi@quartzharbor.com
Subject: Access needed for audit work

Hi Julian,

I need a short-term access adjustment for an audit review. Please update Noor Al Farsi (noor.alfarsi@quartzharbor.com), with the temporary access active from 03.08.2026 until 17.08.2026.

Details below:
- SharePoint: Visitor to Member
- Box: Viewer to Editor

This is for Noor Al Farsi, noor.alfarsi@quartzharbor.com, so I can complete the required audit checks during that window.

Thank you,
Noor Al Farsi
noor.alfarsi@quartzharbor.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Noor Al Farsi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;noor.alfarsi@quartzharbor.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Julian Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;julian.brooks@quartzharbor.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Noor Al Farsi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;noor.alfarsi@quartzharbor.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Noor Al Farsi&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;noor.alfarsi@quartzharbor.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SharePoint&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Visitor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Box&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: alice.johnson@embercoastshipping.com
From: miguel.santos@embercoastshipping.com
Subject: SAP access approved for coverage period

Hi Alice,

Confirmed — your request has been granted.

For coverage support, Alice Johnson (alice.johnson@embercoastshipping.com) will have the SAP change in place temporarily from 04/08/2026 to 12/08/2026. On your account, Alice Johnson at alice.johnson@embercoastshipping.com, SAP will be updated from Display to User for that period.

Please check once active and let me know if there are any issues.

Regards,
Miguel Santos
miguel.santos@embercoastshipping.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Miguel Santos&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;miguel.santos@embercoastshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Alice Johnson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;alice.johnson@embercoastshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Alice Johnson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;alice.johnson@embercoastshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Alice Johnson&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;alice.johnson@embercoastshipping.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Display&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: george.baker@stellarbloom.com
From: ines.ferreira@stellarbloom.com
Subject: Temporary access update for design tools

Hi George,

Could you please adjust access for Ines Ferreira (ines.ferreira@stellarbloom.com)? Ill be covering a short design assignment from 05.08.2026 through 14.08.2026, so I need higher rights only for that period.

For Ines Ferreira at ines.ferreira@stellarbloom.com, the changes needed are:
- Figma: Viewer to Editor
- Miro: Member to Admin

This is just for the temporary assignment window above, not a permanent change.

Thanks a lot,
Ines Ferreira
ines.ferreira@stellarbloom.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Ferreira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.ferreira@stellarbloom.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;George Baker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;george.baker@stellarbloom.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Ferreira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.ferreira@stellarbloom.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ines Ferreira&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ines.ferreira@stellarbloom.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Figma&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Miro&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Member&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: samantha.reed@highmeadowlabs.com
From: kofi.boateng@highmeadowlabs.com
Subject: Access request for analytics work

Hi Samantha,

Please can you help with a permanent access change effective 06.08.2026?

Kofi Boateng
kofi.boateng@highmeadowlabs.com
For the same user, Kofi Boateng (kofi.boateng@highmeadowlabs.com), I need expanded access because my current project work now requires direct analysis in both platforms.

Databricks should move from Viewer to User, and Snowflake should move from Reader to Analyst. This is a permanent update rather than temporary coverage.

Appreciate your help.

Best,
Kofi Boateng
kofi.boateng@highmeadowlabs.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Boateng&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;kofi.boateng@highmeadowlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Samantha Reed&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;samantha.reed@highmeadowlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Boateng&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;kofi.boateng@highmeadowlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Boateng&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;kofi.boateng@highmeadowlabs.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Databricks&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Snowflake&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Reader&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Analyst&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: cole.harris@brookstoneaviation.com
From: yara.nasser@brookstoneaviation.com
Subject: Re: ServiceNow access request for Ava Mitchell

Hi Cole,

I reviewed the request submitted by Cole Harris concerning Ava Mitchell (ava.mitchell@brookstoneaviation.com).

The request is denied.

Specifically, this was the temporary access change for Ava Mitchell at ava.mitchell@brookstoneaviation.com from 07.08.2026 to 27.08.2026, asking to move ServiceNow access from User to Admin while she supports a short-term assignment.

If anything changes on the business side, you can send over a new request.

Regards,
Yara Nasser
yara.nasser@brookstoneaviation.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Yara Nasser&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;yara.nasser@brookstoneaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Cole Harris&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;cole.harris@brookstoneaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Cole Harris&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;cole.harris@brookstoneaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ava Mitchell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ava.mitchell@brookstoneaviation.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ServiceNow&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;denied&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: logan.wright@northstarcivic.com
From: rina.das@northstarcivic.com
Subject: Workday access change following my new role

Hi Logan,

Im writing to request a permanent Workday access update starting 08.08.2026 as part of my role change.

Please update Rina Das (rina.das@northstarcivic.com). My current Workday access is User, and it needs to be changed to HR Partner. The target for this change is also Rina Das at rina.das@northstarcivic.com.

Let me know if you need anything else from me to process it.

Thanks,
Rina Das
rina.das@northstarcivic.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Rina Das&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;rina.das@northstarcivic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Logan Wright&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;logan.wright@northstarcivic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Rina Das&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;rina.das@northstarcivic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Rina Das&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;rina.das@northstarcivic.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Workday&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;HR Partner&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: mia.collins@velvetoakstudio.com
From: tomasz.zielinski@velvetoakstudio.com
Subject: Temporary Adobe Admin Console access

Hi Mia,

Could you set up a temporary access change for Tomasz Zielinski (tomasz.zielinski@velvetoakstudio.com)? Im covering support while someone is out, so I need elevated access from 09.08.2026 until 24.08.2026.

For Tomasz Zielinski at tomasz.zielinski@velvetoakstudio.com, the request is:
- Adobe Admin Console: User to Admin

Once the coverage period ends, the access can revert.

Many thanks,
Tomasz Zielinski
tomasz.zielinski@velvetoakstudio.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Zielinski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.zielinski@velvetoakstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Mia Collins&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;mia.collins@velvetoakstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Zielinski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.zielinski@velvetoakstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Zielinski&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;tomasz.zielinski@velvetoakstudio.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Adobe Admin Console&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: ryan.cooper@ironcedarworks.com
From: noura.benali@ironcedarworks.com
Subject: Re: Access change approved for August project work

Hi Ryan,

Your request has been approved for the project period. This covers Ryan Cooper (ryan.cooper@ironcedarworks.com) from 10.08.2026 through 20.08.2026.

The approved changes are:
- GitHub: Read to Maintain
- AWS Console: Billing to AdministratorAccess

These are temporary elevations only and will run for the dates above. If anything looks off once applied, let me know.

Best,
Noura Benali
noura.benali@ironcedarworks.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Noura Benali&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;noura.benali@ironcedarworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.cooper@ironcedarworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.cooper@ironcedarworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Ryan Cooper&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;ryan.cooper@ironcedarworks.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;GitHub&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Read&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Maintain&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;AWS Console&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Billing&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;AdministratorAccess&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: nathan.kelly@seabrighttextiles.com
From: ana.ionescu@seabrighttextiles.com
Subject: Temporary access removal request for Vlad Georgescu

Hi Nathan,

Could you please arrange a short-term deactivation for an offboarding case?

Ana Ionescu (ana.ionescu@seabrighttextiles.com)
For: Vlad Georgescu (vlad.georgescu@seabrighttextiles.com)
Window: 11.08.2026 to 13.08.2026

Please update the following:
- ERPNext: User to Disabled
- Google Workspace: User to Suspended

This is only for the dates above while we complete the exit process and handover items. Please let me know if you need anything else from me to process it.

Regards,
Ana Ionescu
ana.ionescu@seabrighttextiles.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Ana Ionescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;ana.ionescu@seabrighttextiles.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Nathan Kelly&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;nathan.kelly@seabrighttextiles.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Ana Ionescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;ana.ionescu@seabrighttextiles.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Vlad Georgescu&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;vlad.georgescu@seabrighttextiles.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;offboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;ERPNext&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Disabled&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Google Workspace&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Suspended&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sienna.ward@cobalttrail.com
From: haruto.yamada@cobalttrail.com
Subject: Access request approved

Hi Sienna,

Approved.

Your onboarding access for Sienna Ward (sienna.ward@cobalttrail.com) will be updated as a permanent change starting 12.08.2026. Jira is moving from Viewer to User, and Confluence from None to User.

Please check both once the sync finishes and let me know if anything is missing.

Best regards,
Haruto Yamada
haruto.yamada@cobalttrail.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Haruto Yamada&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;haruto.yamada@cobalttrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Sienna Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;sienna.ward@cobalttrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Sienna Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;sienna.ward@cobalttrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Sienna Ward&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;sienna.ward@cobalttrail.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;onboarding&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Jira&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Confluence&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;None&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: aaron.powell@amberfieldrealty.com
From: gabriela.rojas@amberfieldrealty.com
Subject: Salesforce access request for audit review

Hi Aaron,

I need a temporary adjustment for an audit review I am supporting this month. The request is for Gabriela Rojas (gabriela.rojas@amberfieldrealty.com), and the account to be updated is also Gabriela Rojas (gabriela.rojas@amberfieldrealty.com).

Details:
- Salesforce
- current level: User
- requested level: Report Admin
- temporary period: 13.08.2026 to 28.08.2026

I only need the higher reporting permissions for the audit work during that window, not beyond it. If there is a standard form attached to this kind of change, I can complete that as well.

Thanks,
Gabriela Rojas
gabriela.rojas@amberfieldrealty.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriela Rojas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriela.rojas@amberfieldrealty.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Aaron Powell&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;aaron.powell@amberfieldrealty.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriela Rojas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriela.rojas@amberfieldrealty.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Gabriela Rojas&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;gabriela.rojas@amberfieldrealty.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;audit_requirement&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Salesforce&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Report Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: rebecca.hughes@meadowglenmotors.com
From: bilal.sheikh@meadowglenmotors.com
Subject: Urgent temporary access needed for incident work

Hi Rebecca,

Please can you raise a temporary access change for me for an active security issue.

Bilal Sheikh (bilal.sheikh@meadowglenmotors.com) needs the same temporary update on the Bilal Sheikh account, bilal.sheikh@meadowglenmotors.com, from 14.08.2026 to 18.08.2026 while I help with incident response.

Needed changes:
- CrowdStrike: Read to Responder
- Azure Portal: Reader to Security Admin

I only need the elevated rights for that period, and they can be rolled back after 18.08.2026. Appreciate the quick help on this.

Regards,
Bilal Sheikh
bilal.sheikh@meadowglenmotors.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Bilal Sheikh&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;bilal.sheikh@meadowglenmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Rebecca Hughes&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;rebecca.hughes@meadowglenmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Bilal Sheikh&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;bilal.sheikh@meadowglenmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Bilal Sheikh&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;bilal.sheikh@meadowglenmotors.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;incident_response&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;CrowdStrike&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Read&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Responder&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Azure Portal&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Reader&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Security Admin&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: connor.james@crystalharborhotels.com
From: elodie.laurent@crystalharborhotels.com
Subject: Access update approved for Opera PMS

Hi Connor,

Your access change has been approved and will be updated effective 15.08.2026.

For Connor James (connor.james@crystalharborhotels.com), Opera PMS will move from User to Supervisor on a permanent basis, in line with your new role.

If anything looks off once it is applied, let me know.

Best,
Elodie Laurent
elodie.laurent@crystalharborhotels.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Elodie Laurent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;elodie.laurent@crystalharborhotels.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Connor James&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;connor.james@crystalharborhotels.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Connor James&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;connor.james@crystalharborhotels.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Connor James&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;connor.james@crystalharborhotels.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Opera PMS&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Supervisor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: jason.white@silverbrooklearning.com
From: adjoa.mensima@silverbrooklearning.com
Subject: Temporary access request for upcoming project work

Hi Jason,

Could you please help with a temporary access increase for me? I, Adjoa Mensima, need the additional permissions to cover a short project window from 16.08.2026 through 29.08.2026.

A quick summary below:
- Adjoa Mensima / adjoa.mensima@silverbrooklearning.com
- Please apply this to Adjoa Mensima at adjoa.mensima@silverbrooklearning.com
- Moodle: Teacher to Manager
- Google Drive: Commenter to Editor
- Duration: temporary, 16.08.2026 to 29.08.2026

This is specifically needed for project coordination and content setup during that period.

Thanks very much,
Adjoa Mensima
adjoa.mensima@silverbrooklearning.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Adjoa Mensima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;adjoa.mensima@silverbrooklearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Jason White&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;jason.white@silverbrooklearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Adjoa Mensima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;adjoa.mensima@silverbrooklearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Adjoa Mensima&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;adjoa.mensima@silverbrooklearning.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;project_need&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Moodle&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Teacher&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Manager&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Google Drive&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Commenter&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Editor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: eli.turner@ridgefluent.com
From: giulia.conti@ridgefluent.com
Subject: Re: Zendesk access request

Hi Eli,

Approved.

Your temporary access change for coverage support has been granted for Eli Turner (eli.turner@ridgefluent.com). In Zendesk, your access will be adjusted from Light Agent to Agent from 17.08.2026 until 06.09.2026.

Please reach out if you still can&#39;t see the needed queues after the change goes through.

Regards,
Giulia Conti
 giulia.conti@ridgefluent.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;decision&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Giulia Conti&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;giulia.conti@ridgefluent.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Eli Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;eli.turner@ridgefluent.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Eli Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;eli.turner@ridgefluent.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Eli Turner&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;eli.turner@ridgefluent.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;coverage_support&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Zendesk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Light Agent&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Agent&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#ce9178;">&quot;granted&quot;</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: adam.brooks@skylineroasters.com
From: farah.rahman@skylineroasters.com
Subject: Access request for Nadia Rahman in NetSuite

Hi Adam,

Please can you arrange a temporary NetSuite access change for Nadia Rahman (nadia.rahman@skylineroasters.com)? She is covering a short assignment, so she needs a bit more than her usual permissions while that work is underway.

Details are below:

- Requested by Farah Rahman, farah.rahman@skylineroasters.com
- For Nadia Rahman, nadia.rahman@skylineroasters.com
- NetSuite: Viewer to User
- Needed from 18.08.2026 to 08.09.2026

This is only for the assignment period, not a permanent change.

Thanks,
Farah Rahman
farah.rahman@skylineroasters.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Rahman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.rahman@skylineroasters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Adam Brooks&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;adam.brooks@skylineroasters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Farah Rahman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;farah.rahman@skylineroasters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Nadia Rahman&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;nadia.rahman@skylineroasters.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;temporary_assignment&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;temporary&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;NetSuite&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;User&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: olivia.parker@harvestmoonagri.com
From: pavel.novik@harvestmoonagri.com
Subject: Permanent access update request following role move

Hi Olivia,

I’m writing to request a permanent access update for myself following my role change, effective 19.08.2026.

For Pavel Novik (pavel.novik@harvestmoonagri.com), please update the following:
- SAP: from Display to Purchasing User
- Power BI: from Viewer to Contributor

The target is also Pavel Novik, pavel.novik@harvestmoonagri.com, and these changes should remain in place permanently from that date onward.

Please let me know if you need anything else from me to process it.

Kind regards,
Pavel Novik
pavel.novik@harvestmoonagri.com</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;emailType&quot;</span>: <span style="color:#ce9178;">&quot;request&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderName&quot;</span>: <span style="color:#ce9178;">&quot;Pavel Novik&quot;</span>,
  <span style="color:#9cdcfe;">&quot;senderEmail&quot;</span>: <span style="color:#ce9178;">&quot;pavel.novik@harvestmoonagri.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientName&quot;</span>: <span style="color:#ce9178;">&quot;Olivia Parker&quot;</span>,
  <span style="color:#9cdcfe;">&quot;recipientEmail&quot;</span>: <span style="color:#ce9178;">&quot;olivia.parker@harvestmoonagri.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterName&quot;</span>: <span style="color:#ce9178;">&quot;Pavel Novik&quot;</span>,
  <span style="color:#9cdcfe;">&quot;requesterEmail&quot;</span>: <span style="color:#ce9178;">&quot;pavel.novik@harvestmoonagri.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetName&quot;</span>: <span style="color:#ce9178;">&quot;Pavel Novik&quot;</span>,
  <span style="color:#9cdcfe;">&quot;targetEmail&quot;</span>: <span style="color:#ce9178;">&quot;pavel.novik@harvestmoonagri.com&quot;</span>,
  <span style="color:#9cdcfe;">&quot;reasonCode&quot;</span>: <span style="color:#ce9178;">&quot;role_change&quot;</span>,
  <span style="color:#9cdcfe;">&quot;durationType&quot;</span>: <span style="color:#ce9178;">&quot;permanent&quot;</span>,
  <span style="color:#9cdcfe;">&quot;startDate&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
  <span style="color:#9cdcfe;">&quot;endDate&quot;</span>: <span style="color:#dcdcaa;">null</span>,
  <span style="color:#9cdcfe;">&quot;systems&quot;</span>: [
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;SAP&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Display&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Purchasing User&quot;</span>
    },
    {
      <span style="color:#9cdcfe;">&quot;systemName&quot;</span>: <span style="color:#ce9178;">&quot;Power BI&quot;</span>,
      <span style="color:#9cdcfe;">&quot;currentAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Viewer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;requestedAccessLevel&quot;</span>: <span style="color:#ce9178;">&quot;Contributor&quot;</span>
    }
  ],
  <span style="color:#9cdcfe;">&quot;decisionStatus&quot;</span>: <span style="color:#dcdcaa;">null</span>
}</pre></div>
</div>
</div>

</details>
