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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.martin@northquaylabs.com
From: amina.elidrissi@northquaylabs.com
Subject: quick access bump for July work

Hi Sophie,

Could you please put through a temporary access change for Amina El Idrissi (amina.elidrissi@northquaylabs.com)? It’s for a project I’m covering, and the target account is also Amina El Idrissi, amina.elidrissi@northquaylabs.com.

Needed window is 07.07.2026 through 22.07.2026 only.

- GitLab: currently User, need Maintainer
- Jira: currently Viewer, need User

I need the extra rights just for that delivery period so I can manage merges and move the related tickets without pinging someone every hour. After 22.07.2026 it can drop back.

Thanks — a bit last minute, sorry.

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
Subject: ServiceNow access change

Hi Priya,

Need a permanent access update starting 10/07/2026.

Mateo Alvarez, mateo.alvarez@cedarbridgeenergy.com
same person to be updated: Mateo Alvarez (mateo.alvarez@cedarbridgeenergy.com)
reason is ongoing coverage for the support queue, not just a short fill-in
system: ServiceNow
current level: Viewer
requested level: User

I’ve been backing up the team often enough that Viewer is no longer really workable. Please process when you can. Thanks.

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
Subject: Re: access update confirmed

Hi Lucia,

Your access change has been granted.

For Lucia Bianchi (lucia.bianchi@auroraforge.io), effective 12.07.2026 on a permanent basis, we approved the following:
Salesforce from User to Admin
Workday from Viewer to User

This was processed in line with your role change, so the elevated permissions will remain in place rather than expiring. The target record updated is Lucia Bianchi at lucia.bianchi@auroraforge.io.

If anything looks off after sync catches up, ping me back. どうぞよろしくお願いします。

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
Subject: access needed for Thabo while he covers assignment

Hi Oliver,

Can you set up SAP access for Thabo Mbeki (thabo.mbeki@silvermeadowhealth.com)? I’m asking on his behalf — requester is Nandi Okafor, and you can tie this to nandi.okafor@silvermeadowhealth.com if needed.

He’s moving onto a temporary assignment and needs the access from 08.07.2026 until 04.08.2026.

Right now in SAP he has no access at all, so current is None; what we need is User. Nothing fancy beyond that. It’s just so he can actually do the assigned work during that period without borrowing screenshots from other people, which is obv not ideal.

Please leave it as temporary and let it end after 04.08.2026.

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
Subject: ServiceNow admin request approved

Hi Noah,

Just confirming your request has been granted.

For Noah Wilson (noah.wilson@glacierpathlogistics.com), the temporary change in ServiceNow will run from 15/07/2026 to 30/07/2026 for the audit work. The target account updated is Noah Wilson at noah.wilson@glacierpathlogistics.com.

Details below:
- ServiceNow
- current access: User
- approved access: Admin

Because this is tied to the audit requirement, it is set only for that period and will not stay in place permanently. If you can’t see the Admin functions right away, give it a little bit and then try again.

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
Subject: Re: access change approved for the project window

Hi Dylan,

Quick update — your request is approved.

For Dylan Ross (dylan.ross@bluestonetel.com), tied to the current project work, we’ll apply the temporary access increase from 20.08.2026 through 22.09.2026.

- Jira: from User to Project Admin
- Bitbucket: from Read to Write

This was granted as requested. If anything looks off once it lands, shout. Sometimes Jira takes a bit to reflect the new role, annoyingly.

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
Subject: Need access setup for my start

Hi Kevin,

Could you please set up a couple of basics for me as part of onboarding? I’m Luciana Pereira, and this is for me as the user as well — Luciana Pereira (luciana.pereira@redmaplecare.com). Same target details here too: Luciana Pereira, luciana.pereira@redmaplecare.com.

Need this starting 21/08/2026, permanent access, not temp.

Current / requested:
Workday — none right now, need User
ServiceNow — currently Viewer, need Requester

Trying to get the account stuff sorted before I trip over it on day one. Thanks in advance.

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
Subject: SharePoint owner access needed for audit work

Hi Brooke,

I need a temporary change in SharePoint access for an upcoming audit review. The request is for Tendai Moyo, and the account to update is Tendai Moyo (tendai.moyo@winterbaymarine.com).

Right now my SharePoint access is Member, but I need Site Owner from 22.08.2026 until 01.09.2026 so I can manage the material and permissions required during the audit period. It shouldn’t be permanent; just for that window and then it can be rolled back.

If there’s a form I missed, let me know, but hopefully this note is enough to get it moving.

Thanks,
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
Subject: Re: incident access request completed

Hi Wyatt,

Approved and processed.

Details below for Wyatt Foster (wyatt.foster@primecircuit.com) in support of the incident response window:
- 23.08.2026 to 25.08.2026 only
- AWS Console: ReadOnly changed to SecurityAudit
- PagerDuty: User changed to Admin

So yes, the request was granted. These are temporary elevations only, just for the dates above. If you hit any weird caching issue after login, give it a minute and try again — AWS does that sometimes.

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
Subject: temporary Xero access while I cover support

Hi Lily,

Can you help with a temporary access bump for me while I’m covering support work? Karim Ben Youssef is the requester, and the user to update is also Karim Ben Youssef (karim.benyoussef@goldenheath.com).

I currently have Standard access in Xero and need Advisor access from 24.08.2026 to 09.09.2026. This is only for the coverage period, not something I need to keep afterward.

I’m filling in for a gap and will need the extra level to handle the finance bits without bouncing every small thing back to someone else. Sorry, a bit scrappy request, but that’s the situation.

Thanks,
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
Subject: Re: access change for your coverage window

Hi Jordan,

Approved.

For Jordan Perry (jordan.perry@echofieldsecurity.com), the temporary change has been granted for project coverage from 25.08.2026 through 14.09.2026.

Details below, just so we’re aligned:
- Splunk: User to Admin
- ServiceNow: Viewer to User

This is for Jordan Perry / jordan.perry@echofieldsecurity.com and only for that period, not beyond it. If something looks off once it lands, ping me and I’ll check it. A little delay can happen while it propagates, usual story.

Natalia Volkova</pre></div>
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
Subject: Need a temporary access uplift for Jae

Hi Sean,

Can you set up a temporary access change for Jae Park?

Jae Park &lt;jae.park@hollowcreekstudio.com&gt;
Mina Park &lt;mina.park@hollowcreekstudio.com&gt;
start 26/08/2026
end 10/09/2026
reason is a short-term assignment on the campaign team

What needs changing:
- Figma, from Viewer up to Editor
- Adobe Experience Manager, from Author up to Admin

This one is only needed for the assignment window above, not as a standing change. If there’s any formality I missed, tell me and I’ll fix it.

Thanks,
Mina Park</pre></div>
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
Subject: access update needed after my role move

Hi Victoria,

I need my access adjusted due to a role change that becomes effective 27.08.2026, and this one should be permanent.

At the moment I’m on Editor in AutoCAD Vault, but I need that moved to Manager going forward. The account is for Aleksandar Petrov, and the target for the update is also Aleksandar Petrov at aleksandar.petrov@brookvaleinfra.com.

If you need it noted explicitly, I’m the requester as well — Aleksandar Petrov, aleksandar.petrov@brookvaleinfra.com. Sorry, bit clunky, but wanted to make sure there’s no ambiguity on whose access should be changed.

Please let me know if anything else is needed from my side.

Thanks,
Aleksandar Petrov</pre></div>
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
Subject: Re: SAP access request

Hi Tyler,

Quick update on your request: it was denied.

Details:
Tyler Bennett (tyler.bennett@silverquarrymining.com) was requested to move in SAP from User to Audit Display for the temporary audit window, 28.08.2026 to 30.08.2026.

At this time I can only confirm the request has not been approved, so no change will be applied. If you want, send it back through the usual route once everything is lined up; sorry, I know that’s annoying.

Regards,
Nneka Obi</pre></div>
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
Subject: HubSpot / GA access change request

Hi Evan,

I’m putting in an access request for myself because I need broader platform control for an ongoing project, and it needs to be permanent from 29.08.2026 onward.

For Valentina Cruz (valentina.cruz@pinecrestliving.com), please update the same user account for Valentina Cruz at valentina.cruz@pinecrestliving.com with these changes:
- HubSpot: Viewer to Super Admin
- Google Analytics: Analyst to Editor

This is tied to project work that’s moving into day-to-day ownership rather than a short backup arrangement, so I’m asking for the change to remain in place. If there’s some extra approval step because of the HubSpot level, just let me know. Gracias.

Best,
Valentina Cruz</pre></div>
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
Subject: Need temporary Oracle ERP uplift while I cover leave

Hi Megan,

Can you help with a temporary change for me? I’m Omar Khalil, and I’ll be covering some approval/admin gaps for the team, so I need a bit more room in Oracle ERP than I normally have.

For Omar Khalil (omar.khalil@ashgroveholdings.com), please update the Oracle ERP access from Approver to Admin for the period 30.08.2026 through 11.09.2026 only. This is just to support coverage while people are out, not a permanent switch.

I know it’s a bigger permission than usual, but it should only be needed for that window. If there’s a form you want me to fill after the fact, I can do that too.

Thanks,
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
Subject: Re: Access update approved

Hi Caleb,

Approved.

A quick note so it’s all in one place:
Caleb Murphy is the requester, and the change is for Caleb Murphy (caleb.murphy@brightforgeauto.com) following the move into the new role. Effective 31/08/2026, this will be treated as a permanent access update.

Details:
- SAP: User -&gt; Plant Supervisor
- Power BI: Viewer -&gt; Admin

So yes, both items were granted. Provisioning may take a little bit to sync everywhere, usual story. If something looks off after the change lands, send me a note and we’ll chase it.

Best,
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
Subject: Access setup for my start next week

Hi Brandon,

I’m getting my accounts squared away and wanted to ask for the remaining access updates tied to my onboarding. I’m Priyanka Bose, and this is for Priyanka Bose (priyanka.bose@tidewaterbooks.com) as a permanent setup starting 01.09.2026.

Could you please adjust these:
- Shopify Admin: from Viewer to Staff
- Zendesk: from None to Agent

I need both as part of the standard ramp-up for my role. Nothing fancy, just the normal baseline to get moving without having to borrow logins or ask someone else every five minutes :) If there’s any issue with the Zendesk piece in particular, let me know and I’ll sort it with my manager.

Thanks a lot,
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
Subject: Re: Sophia Reed access request

Hi Isaac,

This one has been granted.

For the temporary assignment you noted, we approved the Databricks change for Sophia Reed (sophia.reed@cinderpath.ai). The requester on file is Isaac Ward, and I’m replying to your request here; your address in the request was isaac.ward@cinderpath.ai.

Details below, just so there’s no weirdness later:
- Databricks: Viewer -&gt; Workspace Admin
- active from 02.09.2026 to 22.09.2026
- temporary only, not staying in place after that window

Unless there’s some delay in sync, she should have the elevated rights for that assignment period. If access looks unchanged by then, ping me back and I’ll check where it got stuck.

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
Subject: urgent-ish access bump for incident work

Hi Erin,

I need a temporary permissions change so I can help with an incident response over the next couple of days. I’m Jamal Abdi, and the access is for Jamal Abdi (jamal.abdi@northharborclinic.com).

Could you set the following from 03.09.2026 until 05.09.2026:
- Epic: Viewer to Clinical User
- Okta: User to Admin

This is only for the incident window while we work through the issue and cover the necessary actions. After 05.09.2026 it should drop back, no need to keep anything elevated. Sorry for the short notice — things moved kind of fast this morning.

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
Subject: quick access change for September project

Hi Trevor,

Could you please put through a temporary access update for Lucie Bernard, lucie.bernard@meadowcresttravel.com? I&#39;m Lucie Bernard as well, and I need the higher permissions because I&#39;m covering a booking cleanup/project push for the group tours work over the next few weeks.

For Lucie Bernard (lucie.bernard@meadowcresttravel.com), the dates needed are 04.09.2026 through 24.09.2026 only.

- Amadeus: currently User, need Supervisor
- Salesforce: currently Viewer, need User

It should revert after 24.09.2026. Sorry this is a bit last minute.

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
Subject: Re: Google Ads access approved

Hi Hailey,

Approved.

A quick note so we&#39;re aligned:
Hailey Scott, hailey.scott@redwillowmedia.com, has been granted the temporary increase in Google Ads access to cover the team while others are out.
From 05/09/2026 to 10/09/2026, your Google Ads profile will move from Standard to Admin.

That approval is for Hailey Scott (hailey.scott@redwillowmedia.com) only and just for that coverage window. After 10/09/2026 it should roll back per normal process.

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
Subject: need temp Dropbox admin rights for audit

Hi Colin,

Can you help with a temporary change for me? We have an audit coming up and I need a bit more room to manage folder ownership and access checks during that window.

Please update Sadia Noor (sadia.noor@ivorypeakdesign.com). That&#39;s also the requester here — Sadia Noor, writing from sadia.noor@ivorypeakdesign.com.

The access period should be 06.09.2026 to 16.09.2026.
Right now in Dropbox Business I&#39;m set as Editor, and I need Team Admin for the audit work only.

If there&#39;s a form I forgot, send it over and I&#39;ll sort it, but if you can just action it directly that would be great.

Thanks,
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
Subject: access request approved for new role

Hi Ruby,

Your access change is approved and will be processed as a permanent update from 07.09.2026.

Details below, just so there isn&#39;t any confusion:
- For Ruby Bennett (ruby.bennett@seastonebio.com), LIMS will move from Analyst to Lab Manager.
- For Ruby Bennett (ruby.bennett@seastonebio.com), Veeva will move from User to Admin.

This approval is tied to your role change, so it&#39;s not temporary and there isn&#39;t an end date attached. Since you were the requester as well, I have this logged under Ruby Bennett, with the original request coming from ruby.bennett@seastonebio.com.

If anything looks off once the permissions land, ping me. Sometimes Veeva takes a little longer than the other one.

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
Subject: access update needed for ongoing client project

Hi Ian,

I need a permanent access adjustment starting 08.09.2026 for Marisol Vega, marisol.vega@crestpointadvisors.com. This is for a new stream of project work I&#39;m taking on, so the current levels are a bit too limited now.

For Marisol Vega (marisol.vega@crestpointadvisors.com), could you update the following:

- Salesforce: User to Manager
- DocuSign: Sender to Admin

I&#39;m the requester as well — Marisol Vega — and this came from marisol.vega@crestpointadvisors.com. No end date on this one, it should stay in place permanently from the start date above.

Appreciate it. If there&#39;s some annoying approval chain attached, let me know and I&#39;ll chase it.

Thanks,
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
Subject: Need temp SAP change for Laleh

Hi Paige,

Could you please arrange a temporary SAP access update for Laleh Hosseini (laleh.hosseini@stonebridgecargo.com)? She is covering a short assignment with the shipping side from 09.09.2026 through 29.09.2026, so she’ll need a bit more than her usual setup.

Right now in SAP she only has Display, and I’m asking that it be changed to Shipping Coordinator for that period only.

This request is coming from me, Amir Hosseini, and if you need it tied back to the requester details, it’s amir.hosseini@stonebridgecargo.com.

Sorry this is a bit last minute.

Thanks,
Amir Hosseini</pre></div>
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
Subject: Re: SCADA access for incident coverage

Hi Gavin,

Approved.

For the incident response window, your access in SCADA Portal will be raised temporarily from Viewer to Operator, effective 10/09/2026 through 12/09/2026.

A couple of details so we’re aligned:
- the access is for Gavin Hughes (gavin.hughes@aurorapointenergy.com)
- requester on this one is also Gavin Hughes, using gavin.hughes@aurorapointenergy.com
- it is temporary only, just for the response period above

If anything looks off once it lands, ping me back. Otherwise you should be set.

Regards,
Thandiwe Ncube</pre></div>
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
Subject: NetSuite admin access while I cover

Justin,

I need to put through a temporary access increase for myself, Elif Demir. I’m covering support work for part of the month and the normal permissions won’t cut it, basically.

Please update Elif Demir (elif.demir@harborlinen.com) in NetSuite from User to Administrator from 11.09.2026 until 26.09.2026. This is only for the coverage period, not a permanent change.

If you need the requester noted separately, that’s also me — Elif Demir, from elif.demir@harborlinen.com.

Appreciate it, and sorry for the scrappy email.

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
Subject: Access approval confirmed

Hi Micah,

Your request has been granted.

Details below, just so there’s no weird confusion later:

Micah Coleman (micah.coleman@clearforgelegal.com) has been approved for a temporary change in iManage from User to Records Manager. The access will run from 12.09.2026 to 18.09.2026 for the audit work you noted.

Since the requester and the person receiving the change are the same here, I’ve recorded it under Micah Coleman, and the request email on file is micah.coleman@clearforgelegal.com.

The change is temporary only and should expire after 18.09.2026.

Gracias,
Beatriz Moreno</pre></div>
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
Subject: Permanent access update tied to new role

Hi Zoe,

I’m writing to request a permanent permissions update for me, Ibrahim Diallo, starting 13.09.2026. I moved into a new role, so the old access levels are a bit behind where they need to be now.

For Ibrahim Diallo (ibrahim.diallo@pinegroveworks.com), could you update the following:

- SAP: change from User to Team Lead
- SharePoint: change from Member to Owner

This is a permanent change connected to the role move, not a temporary arrangement.

In case you need the requester noted clearly, it’s Ibrahim Diallo and the request comes from ibrahim.diallo@pinegroveworks.com.

Let me know if there’s some form I forgot, wouldnt be the first time.

Thanks,
Ibrahim Diallo</pre></div>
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
Subject: access setup for my start

Hi Patrick,

Could you help get my access sorted as I come onboard? This is for Hana Kim (hana.kim@cedarwavefoods.com), and the account to update is also Hana Kim at hana.kim@cedarwavefoods.com. I need this starting 14/09/2026 and it should be permanent, not just for a short handover.

A couple items:
- Workday: I have None right now, need User
- SAP: currently Display, need User

I’m still getting the rest of my setup done so sorry if this is a bit bare-bones. If you need anything else from me, send it over.

Thanks,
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
Subject: Re: access change approved

Hi Blake,

Approved.

For Blake Turner (blake.turner@ironwillowmanufacturing.com), your temporary access change has been granted for the project work window from 15.09.2026 through 05.10.2026.

Quick details below, just so we&#39;re lined up:
Blake Turner / blake.turner@ironwillowmanufacturing.com
MES Portal: User to Supervisor
Power BI: Viewer to Contributor

The updates are being applied for that period only. If anything looks off once it lands, ping me back and I’ll check, no drama.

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
Subject: need Tableau bumped for project work

Hi Faith,

I need a temporary access change for an upcoming project. The request is from Nikolai Ivanov, and my email is nikolai.ivanov@suncrestventures.com. Please update Nikolai Ivanov (nikolai.ivanov@suncrestventures.com) for the period 16.09.2026 to 06.10.2026.

Right now in Tableau I only have Viewer access, but for this piece of work I need Creator so I can build and adjust the outputs directly instead of routing every little change through someone else. That would save a lot of back-and-forth, honestly.

Let me know if you want me to file this somewhere else too.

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
Subject: Jira admin access for Celeste Gray - approved

Hi Tristan,

This one is granted.

The temporary assignment access request you submitted has been approved for Celeste Gray (celeste.gray@mistyshorelabs.com). Coverage will run from 17/09/2026 until 07/10/2026.

Details:
- Request came from Tristan Gray, tristan.gray@mistyshorelabs.com
- Person being updated: Celeste Gray, celeste.gray@mistyshorelabs.com
- Jira: current level User, approved change to Admin

We’ll process it as a temporary elevation only for that window. If Celeste still can’t reach the admin functions after the change goes through, reply here and we’ll have another look. Merci.

Best,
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
Subject: quick access request while I cover the team

Hi Madison,

I’m covering part of the team for a short stretch, so I need a temporary bump in access. This request is from Aarav Kapoor (aarav.kapoor@everfieldhomes.com), and the account to change is also Aarav Kapoor at aarav.kapoor@everfieldhomes.com. Please set it from 18.09.2026 through 30.09.2026 only.

What needs changing:
- Procore: currently Viewer, need Project Manager
- DocuSign: currently Sender, need Admin

This is just so I can handle the extra support work without dragging somebody else in for every approval or project update. Kinda messy timing, I know.

Thanks a lot,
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
Subject: Need a temp uplift in Blackbaud next week

Hi Derek,

Can you put through a temporary access change for me? We’ve got an audit review coming up and I need a bit more room in Blackbaud than I normally have.

For Lina Farouk (lina.farouk@northbrookcharity.com) — same person as the access target, Lina Farouk at lina.farouk@northbrookcharity.com — please change:
- Blackbaud: from User to Manager

This is only needed from 19.09.2026 through 23.09.2026, then it can drop back after that. Sorry, bit last-minute.

Thanks,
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
Subject: Re: SAP access change confirmed

Hi Sadie,

Approved.

Your SAP access has been granted on a permanent basis effective 20/09/2026 to reflect your move into the new role. For Sadie Brooks (sadie.brooks@clearwaterrail.com), who is also the account being updated, Sadie Brooks at sadie.brooks@clearwaterrail.com, the change is:

Current level: User
New level: Operations Manager

So yes, this one is granted and will stay in place permanently from that date. If it looks weird when you first log in, give it a little time and then poke me.

Thanks,
Diego Mendez
Clearwater Rail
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
Subject: Need access updated for upcoming project work

Hi Emma,

Could you help with a perm access change for me starting 06.07.2026? I&#39;m moving into the build/admin side of the new project, so my current access is a bit too limited now.

Please update Hiro Tanaka (hiro.tanaka@verdantpixel.com) as follows:
- Jira: currently User, need Admin
- Confluence: currently Viewer, need User

This is for permanent access, not just for a short cover period. If you need anything else from me, shout. Slightly urgent because I need to sort project boards and page permissions this week.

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
Subject: Temporary access adjustment while I cover new responsibilities

Hi Daniel,

Can you set up a temporary change for me? I’ve stepped into a slightly different role for the next couple of weeks, so I need a bit more room in a couple systems than I normally have.

Camila Souza / camila.souza@harborcrestmedia.com
Please make the update for Camila Souza at camila.souza@harborcrestmedia.com
From 11.07.2026 until 25.07.2026 only
Reason is the temporary role shift

Needed changes:
Salesforce — Viewer now, should be User
Slack — User now, should be Admin

After 25.07.2026 it can go back to normal. Sorry this is a bit last minute.

Thanks,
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
Subject: Re: Access update approved

Hi Jonas,

Your access request has been granted.

For coverage while the team is out, we’ve approved the temporary changes for Jonas Weber (jonas.weber@ivorystreamfinance.com) from 09.07.2026 through 19.07.2026.

That means:
- SAP: Viewer to User
- Workday: None to Viewer

Please just use the additional access for the support window above, then it’ll be rolled back after 19.07.2026. If something looks off once it hits, ping me and we’ll check it. Should be all set shortly.

Best,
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
Subject: Quick one - AWS access for incident work

Hi Maya,

Need a temporary uplift for incident handling. I&#39;m on the response side for a live issue and ReadOnly isn&#39;t enough to do the cleanup bits.

Please change Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com) in AWS Console from ReadOnly to PowerUser, from 05.07.2026 to 08.07.2026 only. This is just for incident response, not a permanent change.

Sorry, bit rushed here.

Cheers,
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
Subject: Access setup request for my onboarding

Hi Henry,

I’m still getting settled in, and I need the usual tools opened up properly as part of onboarding. Can you arrange permanent access from 13.07.2026 onward?

Please update Yuki Nakamura (yuki.nakamura@stoneharborfoods.com) with these changes:
- Workday: Viewer to User
- Jira: None to User

This is for me, Yuki Nakamura, and it should stay in place permanently once applied. I can get by for now, but I’m blocked on a few basic tasks without it, esp. Jira.

Thanks a lot,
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
Subject: Re: access update for Ethan Brooks

Hi Grace,

Approved.

I’ve granted the temporary access change you asked for for Ethan Brooks (ethan.brooks@mapleforgeindustries.com) to cover support coverage while the team is stretched.

For the period 14.07.2026 through 28.07.2026:
- ServiceNow: Viewer -&gt; User
- Okta: User -&gt; Admin

This came through from Grace Lee, and I’m noting your request under grace.lee@mapleforgeindustries.com. Access should reflect shortly; if Okta lags a bit, give it a little time and poke me again.

Best,
Rafael Costa
rafael.costa@mapleforgeindustries.com</pre></div>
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
Subject: Need temporary Power BI access bump

Hi Marcus,

Could you please arrange a temporary change for me? I’m Elena Petrova, writing from elena.petrova@sunspireanalytics.com, and the access is for Elena Petrova (elena.petrova@sunspireanalytics.com).

A short audit is happening next week, so I need Power BI moved from Viewer to Contributor from 16/07/2026 to 20/07/2026 only. After that it can go back, no issue.

If there’s a form I missed, sorry - send it over and I’ll do it. Just trying to get ahead of the audit window before things go sideways.

Thanks,
Elena Petrova
elena.petrova@sunspireanalytics.com</pre></div>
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
Subject: access change request for current project work

Hi Lucas,

I need a permanent access adjustment starting 18 July 2026 for some dev work I’ve been pulled into. I’m Fatima Zahra, and this request is for Fatima Zahra (fatima.zahra@redcanyonmobility.com) as well.

Right now I only have Read in GitHub and Viewer in Jenkins, which is not enough for the project team’s day-to-day stuff. Please change:
- GitHub from Read to Write
- Jenkins from Viewer to User

This is tied to ongoing project needs, not just a short handover, so please set it up as permanent from 18.07.2026 onward.

Sorry this is a bit blunt, typing between calls.

Thanks,
Fatima Zahra
fatima.zahra@redcanyonmobility.com</pre></div>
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
Subject: Re: LIMS supervisor access

Hi Sara,

Quick update - this one is granted.

Details below, just so it’s all in one place:

Sara Ahmed (sara.ahmed@everdawnbiotech.com) requested the change for Sara Ahmed (sara.ahmed@everdawnbiotech.com) following your role change. Effective 20.07.2026, the LIMS profile will be updated permanently from User to Supervisor.

Nothing else needed from you right now. If the new permissions look odd after sync, send me a note and I’ll check, LIMS can be fussy sometimes.

Regards,
Mikkel Hansen
mikkel.hansen@everdawnbiotech.com</pre></div>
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
Subject: temporary Salesforce access for Ioana Marin

Hi Natalie,

Can you help with a temporary access change for coverage on an assignment?

I’m Andrei Popescu and I’m requesting this for Ioana Marin (ioana.marin@clearwaveinsurance.com). She’ll need Salesforce moved from Viewer to User from 21.07.2026 until 10.08.2026 while she is handling a temporary assignment with the client servicing group.

For reference, the request is coming from me, Andrei Popescu, and if you need the contact on file it’s andrei.popescu@clearwaveinsurance.com. Please set up the change only for that window; after 10.08.2026 it shouldn’t stay elevated.

Appreciate it,
Andrei Popescu
andrei.popescu@clearwaveinsurance.com</pre></div>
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
Subject: Quick access change for next week

Hi Arjun,

I need a temporary bump in access while I cover the finance/admin queue. This is for me, Chloe Martin, and the account to update is Chloe Martin (chloe.martin@opalridgeventures.com). My own contact is also chloe.martin@opalridgeventures.com, just so there’s no mix-up.

Could you set this up from 07.07.2026 through 17.07.2026 only?
- NetSuite: currently User, requested Admin
- Slack: currently Member, requested Workspace Admin

It’s just coverage while the usual owner is out, nothing permanent. If anything needs to be split by system that’s fine too.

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

A quick update on the access request you submitted for yourself, Jack Turner, using jack.turner@wildpinehospitality.com.

For the record, the account in scope is Jack Turner (jack.turner@wildpinehospitality.com).

Dates requested were 22.07.2026 to 31.07.2026, temporary only, and the change asked for was:
- Tableau from Viewer to Creator

This request has been denied.

Sorry, not the answer you wanted. If the project still needs it, please resend through the usual route with any extra business context.

Regards,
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
Subject: Need temporary elevation for incident work

Emily,

Can you please help with a temporary access increase for an incident response item? I’m the requester, Diego Herrera, and you can tie it to diego.herrera@frostlineaero.com. The user being updated is also Diego Herrera, diego.herrera@frostlineaero.com.

I need the extra rights only from 06/07/2026 until 12/07/2026 while we work through the issue and cleanup. Specifically:

- Azure Portal: Reader right now, need Contributor
- Splunk: User right now, need Power User

I know it’s a bit last minute, sorry. Once the response window is over the temporary access can end as requested.

Thanks,
Diego Herrera
Diego Herrera | frostlineaero
 diego.herrera@frostlineaero.com</pre></div>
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
Subject: Offboarding access removal for Musa

Hi Benjamin,

Please process a temporary offboarding change for Musa Khumalo (musa.khumalo@larkspurdesign.com). I’m sending this as the requester, Zanele Dlamini, from zanele.dlamini@larkspurdesign.com.

The window is just 23.07.2026 to 24.07.2026, basically immediate wrap-up and lockout.

Details below:
- Google Workspace Admin: currently Admin, change to Suspended
- Dropbox Business: currently User, change to Removed

This is specifically for Musa Khumalo at musa.khumalo@larkspurdesign.com, not for my account. If you hit any issue with timing, please still start with Google first and then Dropbox right after.

Thank you,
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
Subject: Access approved for audit review

Hi Owen,

Your temporary access request is approved.

This was the request you, Owen Price, submitted for your own account at owen.price@driftstonecapital.com, and the updates will apply to Owen Price (owen.price@driftstonecapital.com).

For the audit review period, from 24.07.2026 through 05.08.2026, the approved changes are:
- SAP: User to Display All
- SharePoint: Member to Owner

So yes, granted as requested for that date range only. If anything looks off once it lands, ping back and we’ll check.

Best,
Helena Novak
priya.nair@wildpinehospitality.com</pre></div>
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
Subject: HubSpot access change for me

Hi Thomas,

Could you please update my HubSpot rights from Viewer to Editor, starting 26.07.2026, on a permanent basis? I’ve moved into a role where I need to actively maintain campaign records and clean up contact data instead of just checking it.

Just so it’s all in one place: this is for Leila Haddad, leila.haddad@copperleafsystems.com, and the account to update is also Leila Haddad at leila.haddad@copperleafsystems.com.

Current / needed:
- HubSpot: Viewer -&gt; Editor

Thanks — appreciate it.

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
Subject: Re: Veeva access for Luca Romano

Hi Hannah,

Approved.

For Luca Romano (luca.romano@oakriverpharma.com), the Veeva change from Viewer to User has been granted for the temporary assignment period you requested. Coverage will run from 27/07/2026 through 18/08/2026 only.

Quick details below, just so we dont lose the thread:
Luca Romano / luca.romano@oakriverpharma.com
Veeva: Viewer to User
Access window: 27.07.2026 - 18.08.2026
Requested by Hannah Moore, hannah.moore@oakriverpharma.com

We’ll have the temporary access set accordingly.

Best,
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
Subject: Need a short-term access bump for the deployment work

Hey Ethan,

I need a temporary access change for a project I’m on, starting 28.07.2026 and ending 15.08.2026. It’s for Sofia Papadopoulos, sofia.papadopoulos@brightmosaictech.com — same person as the account being updated, Sofia Papadopoulos at sofia.papadopoulos@brightmosaictech.com.

For the work itself I need to push code changes and also be able to look at the cluster state during rollout.

So the changes are:
- GitLab: Reporter -&gt; Developer
- Kubernetes Dashboard: None -&gt; Viewer

If you can queue that up, great. Doesn’t need to be permanent, just for that project window. sorry this is a bit last minute.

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
Subject: access changes needed - support coverage

Hi Rachel,

Please can you put through a permanent change for me from 29.07.2026. I’m taking on broader support coverage now, incl. handling escalations when the leads are out, so my current rights are a bit too limited.

This request is from Samuel Mensah, samuel.mensah@mistvalecomms.com, and the updates should be applied to Samuel Mensah (samuel.mensah@mistvalecomms.com).

Requested changes:
- Zendesk: Agent -&gt; Admin
- Salesforce: User -&gt; Power User

I know Admin on Zendesk is a bigger jump than usual, but I do need the additional controls for queue maintenance and coverage support. Permanent request, no planned rollback.

Thanks,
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
Subject: Re: CyberArk emergency access

Hi Peter,

This is confirmed: your request has been granted.

CyberArk access for Peter Evans (peter.evans@rivershadebank.com) will be enabled as Privileged User, from 30.07.2026 until 02.08.2026, to support the incident response work. Current access on the account was None.

In short:
- Peter Evans / peter.evans@rivershadebank.com
- CyberArk: None -&gt; Privileged User
- Temporary window: 30.07.2026 to 02.08.2026
- Requested by Peter Evans, peter.evans@rivershadebank.com

Please use it only for the response period and it’ll roll off after that.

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
Subject: Access setup for my start date

Hi David,

I’m getting my accounts sorted before I come fully online on 31.07.2026, and I need a permanent update to a couple of tools. This is for me, Mariana Silva, and the account to update is Mariana Silva (mariana.silva@pineharborlegal.com). For reference, my own contact is mariana.silva@pineharborlegal.com.

Could you please arrange the following:
- iManage: change from None to User
- DocuSign: change from Viewer to Sender

This is part of my onboarding, so I’ll need the access in place from 31.07.2026 onward on a permanent basis. Sorry if this is a bit blunt, just trying to get ahead of day one.

Thanks,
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
Subject: Nina Flores access change for August project

Hi Laura,

Need a temporary adjustment for Nina Flores as she’s helping on a project sprint. Details below, messy but hopefully clear:

Tariq Hussain is requesting this, from tariq.hussain@granitemeridian.com.
Please update Nina Flores (nina.flores@granitemeridian.com).
Window: 01/08/2026 through 21/08/2026 only.
Reason is project work, just for that period.

System change needed:
Asana - currently Viewer, should be Editor.

If anything else is needed let me know, otherwise please process when you can. don’t want her blocked at kickoff.

Thanks,
Tariq Hussain
Granite Meridian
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
Subject: Re: access request approved

Hi Mason,

Your access change has been granted.

Following your role change, we’ve approved the permanent updates for Mason Bell (mason.bell@solsticegrid.com), effective 02.08.2026. For the record, this request came from Mason Bell, and I have your contact as mason.bell@solsticegrid.com.

The approved changes are:
- Oracle ERP: User to Approver
- Power BI: Viewer to Member

Those updates should now be moving through, or already done depending on sync timing. If something still looks off by later today, reply back and we’ll check it. A little clunky, but yes, approval is complete.

Regards,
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
Subject: short-term access needed for audit review

Hi Julian,

I need some temporary access expanded for an audit review I’m supporting. The access is for me, Noor Al Farsi, and the account to update is Noor Al Farsi (noor.alfarsi@quartzharbor.com). You can also reach me at noor.alfarsi@quartzharbor.com if anything’s unclear.

From 03.08.2026 until 17.08.2026 only, could you change:

Details:
- SharePoint: Visitor to Member
- Box: Viewer to Editor

This is only because the audit team needs me to work directly in the files during that period; after 17.08.2026 it does not need to continue. Sorry, bit last-minute on my side.

Best,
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
Subject: SAP coverage access approved

Hi Alice,

Approved — the temporary SAP change is granted.

This is for Alice Johnson (alice.johnson@embercoastshipping.com), requested by Alice Johnson, contact noted as alice.johnson@embercoastshipping.com. Because you’re covering support duties, the higher access will apply from 04.08.2026 through 12.08.2026.

Access detail:
- SAP: Display to User

After 12.08.2026 the temporary coverage period ends, so the extra access won’t be treated as permanent. If SAP still shows the old profile for a little while, give it a bit and then ping me back. Should be straightforward.

Thanks,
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
Subject: quick access bump while I cover design work

Hi George,

Could you help me with a temporary access change while I’m filling in on the design side? I’m Ines Ferreira, and this request is for Ines Ferreira (ines.ferreira@stellarbloom.com) during a short assignment from 05.08.2026 through 14.08.2026.

Need these updated just for that window:
- Figma: currently Viewer, need Editor
- Miro: currently Member, need Admin

It’s basically so I can keep things moving without pinging others every hour. If there’s a form I forgot, sorry — send it over and I’ll sort it.

Thanks,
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
Subject: Access update request for analytics work

Hi Samantha,

Can you please review this for me.

Kofi Boateng
kofi.boateng@highmeadowlabs.com
Same person to be updated: Kofi Boateng, kofi.boateng@highmeadowlabs.com
Effective from 06/08/2026, permanent change
Reason is project work; I’m now doing more hands-on analysis and need the proper level instead of read-only style access.

Changes needed:
Databricks — Viewer to User
Snowflake — Reader to Analyst

I’ve been getting blocked on a few tasks, so this should fix that going forward. Let me know if you need manager confirmation or some extra clicky approval on the side.

Thanks,
Kofi</pre></div>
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
Subject: Re: ServiceNow access for Ava Mitchell

Hi Cole,

I checked the request you submitted, and it was denied.

This was for Ava Mitchell (ava.mitchell@brookstoneaviation.com), with you, Cole Harris, as the requester on file. The access asked for was a temporary change from 07.08.2026 to 27.08.2026.

Requested update was:
- ServiceNow: User to Admin

So just to be clear, no change will be made and Ava Mitchell will remain at the current User level in ServiceNow.

If you want to try again later, please resend through the usual route. Sorry, a bit blunt maybe, but wanted to keep it clear.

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
Subject: Workday access change needed

Hi Logan,

I need an update to my Workday access because my role has changed. I’m Rina Das, and the account to update is also Rina Das (rina.das@northstarcivic.com). This should be a permanent change starting 08.08.2026.

Right now I’m sitting at User in Workday, but I need HR Partner going forward. The current access is too limited for the responsibilities I’ve moved into, especially for daily people ops work.

Please process it when you can. If there’s some annoying internal step I missed, fine, I’ll do it.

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
Subject: temp admin access for Adobe Admin Console

Hi Mia,

Could you set up a temporary permission change for me while I’m covering someone else’s admin workload? I’m Tomasz Zielinski, writing for Tomasz Zielinski (tomasz.zielinski@velvetoakstudio.com). The coverage period is 09.08.2026 to 24.08.2026 only, not permanent.

What I need changed:
- Adobe Admin Console
  current level: User
  requested level: Admin

This is just so I can handle license/admin tasks during the support period without bouncing requests around. Bit scrappy ask, I know, but it would really help.

Best,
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
Subject: Re: access update for the August project window

Hi Ryan,

Approved.

Your request for Ryan Cooper (ryan.cooper@ironcedarworks.com) tied to the project work has been granted for the temporary period 10.08.2026 through 20.08.2026.

Details below, just so we&#39;re on the same page:
- GitHub: from Read to Maintain
- AWS Console: from Billing to AdministratorAccess

This is set up as time-bound and should roll back after 20.08.2026 unless there’s a follow-up. If anything looks off once it lands, ping me.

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
Subject: access change needed for Vlad before separation

Hi Nathan,

Could you please process a short-term access shutoff for Vlad Georgescu (vlad.georgescu@seabrighttextiles.com)? I&#39;m Ana Ionescu, ana.ionescu@seabrighttextiles.com, and I&#39;m sending this because he&#39;s in the offboarding queue and we need the accounts locked down during 11/08/2026 to 13/08/2026.

A quick summary:
Ana Ionescu asked this for Vlad Georgescu.
Window: 11.08.2026 - 13.08.2026 only.
Reason is employee exit handling, nothing fancy.

Please change:
- ERPNext from User to Disabled
- Google Workspace from User to Suspended

Sorry it&#39;s a bit abrupt. Let me know if you need me to file it another way.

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
Subject: Re: starter access in Jira / Confluence

Sienna,

Done from my side — your access request is granted.

Starting 12 Aug 2026, the changes for Sienna Ward (sienna.ward@cobalttrail.com) are permanent as part of your onboarding setup. Jira will move from Viewer to User, and Confluence will move from None to User.

Should show up shortly. If one of the apps still looks stuck on the old level, give it a little bit and then chase me again.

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
Subject: need temporary Salesforce reporting rights

Hi Aaron,

I need a temporary bump in Salesforce for an audit we’re working through. The request is for me, Gabriela Rojas, and the account to update is Gabriela Rojas (gabriela.rojas@amberfieldrealty.com). My own email is gabriela.rojas@amberfieldrealty.com.

Can you set this for 13.08.2026 through 28.08.2026 only?

Right now in Salesforce I’m at User, and I need Report Admin while the auditors are pulling exceptions and asking for reruns. After that window it can go back, no issue.

Bit messy timing on this, sorry. Thanks.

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
Subject: urgent-ish access escalation needed for security work

Hi Rebecca,

I&#39;m putting in a temporary access change for incident handling. Bilal Sheikh is the requester here, and the target is also Bilal Sheikh (bilal.sheikh@meadowglenmotors.com). My email is bilal.sheikh@meadowglenmotors.com.

We need the higher rights from 14.08.2026 to 18.08.2026 while we work through the security response items.

Please update:
- CrowdStrike: currently Read, requested Responder
- Azure Portal: currently Reader, requested Security Admin

This is only for the active response window, not meant to stay around after 18.08.2026. Sorry for the rushed note, bit of a fire drill today.

Thanks,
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
Subject: Re: Opera access update

Hi Connor,

Approved.

Following your move into the new role, the change for Connor James (connor.james@crystalharborhotels.com) has been granted as a permanent update starting 15.08.2026.

- Opera PMS: User -&gt; Supervisor

This is for Connor James, connor.james@crystalharborhotels.com, and the profile will be updated accordingly. If it looks odd in the system at first, give it a little time to sync.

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
Subject: Need temporary access bump for course rollout

Hi Jason,

Could you help with a temporary access change for me? I&#39;m Adjoa Mensima, and for the curriculum migration project I need higher access from 16.08.2026 through 29.08.2026 only.

Adjoa Mensima
adjoa.mensima@silverbrooklearning.com
same person to be updated: Adjoa Mensima (adjoa.mensima@silverbrooklearning.com)

What needs changing:
- Moodle from Teacher to Manager
- Google Drive from Commenter to Editor

This is just for the project window while I&#39;m coordinating content moves and permissions across the teaching folders. After 29.08.2026 it can go back. Sorry, bit of a scramble this week.

Thanks,
Adjoa</pre></div>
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
Subject: Zendesk request approved

Hi Eli,

Your access change is approved for the support coverage period.

We&#39;ll update Eli Turner (eli.turner@ridgefluent.com) in Zendesk from Light Agent to Agent, effective 17.08.2026 through 06.09.2026. Since you&#39;re covering the queue during that stretch, the temporary increase makes sense and has been granted. After 06.09.2026 the added access will lapse off again.

Requester was Eli Turner, and this approval applies to the same account, eli.turner@ridgefluent.com. If you don&#39;t see the Agent options right away, log out and back in — Zendesk can be annoying like that.

Best,
Giulia Conti
Operations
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
Subject: access request for Nadia while she covers the assignment

Adam,

Need a change put through for Nadia Rahman (nadia.rahman@skylineroasters.com). She&#39;s taking on a temporary assignment, so from 18.08.2026 until 08.09.2026 she needs NetSuite moved from Viewer to User.

Small details bit:
Nadia Rahman / nadia.rahman@skylineroasters.com
requested by Farah Rahman
from farah.rahman@skylineroasters.com
just temporary, not permanent

I&#39;m sending this over because she&#39;ll be handling work that needs more than read-only access during that period. Once the assignment wraps, the extra level can be removed again. Let me know if you want me to submit it another way, the process keeps changing a little.

thanks,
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
Subject: Re: permanent access update needed for new role

Hi Olivia,

I need my access adjusted because I&#39;ve moved into a different role on the purchasing side.

Please update Pavel Novik (pavel.novik@harvestmoonagri.com) as a permanent change starting 19.08.2026. The account to update is mine, Pavel Novik at pavel.novik@harvestmoonagri.com.

Changes needed:
- SAP: from Display to Purchasing User
- Power BI: from Viewer to Contributor

The SAP piece is the main one since I now need to work directly in purchasing rather than just look things up, and the Power BI contributor access is for maintaining the team reporting instead of only viewing it. Sorry if this is a bit blunt, doing three things at once here.

Regards,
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
