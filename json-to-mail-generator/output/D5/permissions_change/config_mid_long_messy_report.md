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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: sophie.martin@northquaylabs.com
From: amina.elidrissi@northquaylabs.com
Subject: quick access bump for the July sprint

Hi Sophie,

Could you set up a temporary access change for me for the release push? I’m Amina El Idrissi, and this request is for Amina El Idrissi (amina.elidrissi@northquaylabs.com) because I need a bit more room to handle the project work directly instead of routing everything through someone else.

Dates would be 07.07.2026 through 22.07.2026 only.

What needs changing:
- GitLab: currently User, requested Maintainer
- Jira: currently Viewer, requested User

That should cover the branch permissions and issue updates I need during this window. Sorry for the scrappy note, trying to get this in before standup.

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
Subject: access update needed from 10/07

Hi Priya,

Need a permanent access update from 10.07.2026.

Mateo Alvarez is the requester, and the access is also for Mateo Alvarez, mateo.alvarez@cedarbridgeenergy.com.

I’m picking up ongoing coverage for the support queue, so I need to work cases directly instead of read-only access.

ServiceNow
current: Viewer
needed: User

Please use mateo.alvarez@cedarbridgeenergy.com for the account change. Bit blunt email, sorry, just trying to get this moving before handover gets messy.

Thanks,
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
Subject: Re: access changes approved

Lucia,

Your access request has been granted.

As requested for Lucia Bianchi (lucia.bianchi@auroraforge.io), the permanent update will take effect from 12/07/2026 following your role change. We’ve approved the following:

- Salesforce: from User to Admin
- Workday: from Viewer to User

No end date is attached since this is a permanent change. If anything looks off once the permissions sync through, shout back — the odd delay happens sometimes.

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
Subject: SAP access for Thabo during interim assignment

Hi Oliver,

Please can you arrange SAP access for Thabo Mbeki (thabo.mbeki@silvermeadowhealth.com). I’m putting this through as Nandi Okafor, from nandi.okafor@silvermeadowhealth.com.

Thabo is covering a temporary assignment with the operations side, so he needs access for that period only. The window is 08.07.2026 to 04.08.2026.

Current setup is none at all in SAP, and what he needs is User access. Nothing fancy beyond that, just the standard level so he can actually do the work while he’s sitting in on the assignment. If there’s a form I forgot, send it over and I’ll sort it, but hopefully this mail is enough to start.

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
Subject: ServiceNow admin request approved for audit window

Hi Noah,

Confirming this one is approved.

For Noah Wilson (noah.wilson@glacierpathlogistics.com), we’ve granted the temporary elevation in ServiceNow to support the audit work. The access period runs from 15.07.2026 until 30.07.2026.

Approved change:
- ServiceNow: current level User, new level Admin

After 30.07.2026 the temporary admin access will be removed again, so if the audit wraps in a weird way just keep that in mind. But yes — decision is granted, and the update should be applied shortly.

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
Subject: Re: temporary access change approved

Hi Dylan,

Quick note to confirm this has been granted.

For Dylan Ross (dylan.ross@bluestonetel.com), the temporary increase is approved for project work from 20.08.2026 through 22.09.2026. In Jira, your access will move from User to Project Admin. In Bitbucket, it will be changed from Read to Write.

Nothing else needed from you right now unless something looks off once it lands. If the project wraps early, just ping me so we can roll it back sooner, no drama.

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
Subject: Access setup for my start onboarding items

Hi Kevin,

Could you help get my standard access updated as part of onboarding? I’m Luciana Pereira, and the account to update is Luciana Pereira (luciana.pereira@redmaplecare.com). This should be permanent starting 21/08/2026.

A quick summary below, sorry it&#39;s a bit scrappy:
- joining access needed now as I’m getting set up in the first week
- Workday: currently None, need User
- ServiceNow: currently Viewer, need Requester

If you need anything else from me before changing it, let me know. I’m trying to get ahead of the HR and IT queue before it gets silly.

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
Subject: Need temporary SharePoint owner access for audit window

Hi Brooke,

I need a temporary adjustment for an audit review that starts 22.08.2026 and runs until 01.09.2026. Please update Tendai Moyo (tendai.moyo@winterbaymarine.com) for that period only.

Right now I’m a Member in SharePoint, but I need Site Owner access during the audit window so I can manage permissions and pull the required material without bothering three different people every hour. Slightly messy request, sorry, but the audit team moved faster than expected.

If there’s a form I still need to do after this email, send it over and I’ll sort it.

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
Subject: Re: incident access approved

Hi Wyatt,

Approved.

Details below so we don&#39;t get wires crossed:

Wyatt Foster (wyatt.foster@primecircuit.com) has been granted the temporary elevated access requested for the incident response period, from 23.08.2026 to 25.08.2026.

- AWS Console: changing from ReadOnly to SecurityAudit
- PagerDuty: changing from User to Admin

This is a granted request, and the update should apply only for that short window. After 25.08.2026 it should be removed again under the normal cleanup process. If you hit any issue once it&#39;s active, reply here rather than opening five tickets by accident :)

Regards,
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
Subject: temporary Xero access while I cover finance work

Hi Lily,

Can you set up a temporary access uplift for me while I cover for the finance side? This is for Karim Ben Youssef, and the account is karim.benyoussef@goldenheath.com. I’ll need it from 24.08.2026 until 09.09.2026 only, just to support team coverage while a colleague is out.

The actual change is pretty small:
- Xero currently shows me as Standard
- I need Advisor for that temporary period

Target user is Karim Ben Youssef (karim.benyoussef@goldenheath.com). If there’s some approval chain attached, fine, send me whatever ugly form goes with it and I’ll do it.

Thanks a lot,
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
Subject: Re: access change approved for late Aug / mid Sept

Hi Jordan,

Quick update — your access request is approved.

This was for Jordan Perry (jordan.perry@echofieldsecurity.com), and the target account is also Jordan Perry, jordan.perry@echofieldsecurity.com. Since this is tied to a project you’re covering, we’ve approved it as a temporary change from 25.08.2026 through 14.09.2026.

The updates are:
- Splunk: from User to Admin
- ServiceNow: from Viewer to User

Please allow a bit of time for propagation across both systems. If one of them looks unchanged after the usual sync window, send me a note and I’ll check it. No other changes were included on this one.

Regards,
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
Subject: Need a temporary access bump for Jae

Hi Sean,

Can you help with a temporary access change for Jae Park?

Jae Park (jae.park@hollowcreekstudio.com) is covering a short assignment for me, so I’m asking that the access be raised just for the period 26/08/2026 to 10/09/2026. I’m Mina Park, and if you need to match this back to the request, my address is mina.park@hollowcreekstudio.com.

What needs changing:

Mina Park / jae handling handoff work
26/08/2026 - 10/09/2026 only
short-term coverage, not permanent

- Figma should move from Viewer to Editor
- Adobe Experience Manager should move from Author to Admin

That should give Jae enough room to handle the site updates and design revisions while the assignment is active. After 10/09/2026, the elevated access can be removed again.

Sorry this is a bit scrappy, doing this between calls.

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
Subject: AutoCAD Vault access change needed

Hi Victoria,

I need my access updated because my role has changed and I’m now handling responsibilities that sit above my current permissions. This request is for me, Aleksandar Petrov, from aleksandar.petrov@brookvaleinfra.com, and the account to update is also Aleksandar Petrov at aleksandar.petrov@brookvaleinfra.com.

Please change AutoCAD Vault from Editor to Manager. The change should be effective from 27.08.2026 and remain permanent.

At the moment the Editor level is getting in the way of approvals and management tasks I’m expected to cover, so I’m trying to get this sorted before it starts causing more back-and-forth. Bit overdue, honestly.

If you need anything small from my side before processing it, send it over.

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
Subject: Re: SAP access request

Hi Tyler,

I’ve reviewed the request submitted by Tyler Bennett (tyler.bennett@silverquarrymining.com) for Tyler Bennett, tyler.bennett@silverquarrymining.com.

Decision: denied.

Details below, just so it’s clear what was reviewed:
- system: SAP
- current level: User
- requested level: Audit Display
- requested window: 28.08.2026 to 30.08.2026
- purpose noted: access needed for audit-related work

So at this time the change will not be applied. If you still need SAP visibility for the audit window, please resend through the usual route with whatever supporting context is required on your side. I know that’s annoying, sorry.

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
Subject: Reaching out for permanent access changes

Hi Evan,

Could you put through a permanent access update for me starting 29.08.2026?

This request is from Valentina Cruz, valentina.cruz@pinecrestliving.com, and the account that needs changing is also Valentina Cruz at valentina.cruz@pinecrestliving.com. I’m asking for it because of ongoing project work that now sits with me long-term, not just a temporary stretch.

The changes I need are:
- HubSpot: Viewer to Super Admin
- Google Analytics: Analyst to Editor

The current setup was fine when I was only reviewing materials, but for the project as it stands now I’m expected to manage configuration and make direct updates without waiting on somebody else every time. So this one should be permanent from 29.08.2026 onward.

If there’s a form hiding somewhere I missed, fair enough, point me at it and I’ll sort it.

Thanks,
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
Subject: Need a temp uplift in Oracle ERP

Hi Megan,

Could you please help with a temporary access increase for me? I’m Omar Khalil, and the account to be changed is Omar Khalil (omar.khalil@ashgroveholdings.com). I need the higher access while I’m covering support during the team gap, from 30.08.2026 through 11.09.2026.

Current setup in Oracle ERP is Approver, and what I’m asking for is Admin for that period only. After 11.09.2026 it should drop back, not meant to stay open.

Sorry, a bit last-minute. If you need anything else from me, shout.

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
Subject: Re: access update approved

Hi Caleb,

Approved.

Putting the details here so there’s no confusion:
- for Caleb Murphy, caleb.murphy@brightforgeauto.com
- this is a permanent change tied to your move into the new role, effective 31/08/2026
- SAP: User to Plant Supervisor
- Power BI: Viewer to Admin

So yes, both requested changes have been granted. The target account is Caleb Murphy (caleb.murphy@brightforgeauto.com), same as the request originator, and the permissions will be updated on that basis.

If something looks off once it lands, reply back and we’ll fix it. Tiny delay is possible depending on sync, but approval itself is done.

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
Subject: access setup for my start on 1 Sept

Hi Brandon,

I’m getting my setup squared away for onboarding and need a couple of access changes put through. This is for Priyanka Bose, and the account to update is Priyanka Bose (priyanka.bose@tidewaterbooks.com). Please make these permanent starting 01.09.2026.

Right now in Shopify Admin I only have Viewer access, but I need Staff. For Zendesk I currently have None and need Agent access added.

I’m sending this directly since I’ll be using both pretty much right away. If there’s a form I somehow missed, let me know and I’ll sort it, but figured email would be quicker.

Thanks,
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
Subject: Re: Sophia Reed Databricks request

Hi Isaac,

This one is approved.

For Sophia Reed (sophia.reed@cinderpath.ai), the temporary change in Databricks has been granted for the assignment window from 02.09.2026 to 22.09.2026. Her current level was Viewer and it will be raised to Workspace Admin for that period only.

Since you submitted it, I’m confirming back to you directly: requester was Isaac Ward, using isaac.ward@cinderpath.ai, and the approved change applies to Sophia’s account, not yours. Once the temporary assignment wraps, the elevated access should be removed again. Pretty standard, just saying it out loud so nobody gets surprised later.

Let me know if you hit any issue seeing the change come through.

Best,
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
Subject: urgent temp access for incident work

Hi Erin,

I need a temporary access change so I can help with an active incident response. I’m Jamal Abdi, and the account that needs the update is Jamal Abdi (jamal.abdi@northharborclinic.com). The window should be 03.09.2026 to 05.09.2026 only.

What needs changing:
- Epic: currently Viewer, requesting Clinical User
- Okta: currently User, requesting Admin

This is just for the incident coverage and cleanup, not a permanent role adjustment. Sorry the note is a bit scrappy, things are moving fast on this side.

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
Subject: Need temporary access bump for September project

Hi Trevor,

I&#39;m writing to ask for a temporary access change for me, Lucie Bernard. The target is also Lucie Bernard, lucie.bernard@meadowcresttravel.com, since I’ll be covering a chunk of the partner migration work and need a bit more room in the tools than I usually have.

Could you please set this up from 04.09.2026 through 24.09.2026 only, not permanent.

What needs changing:
- Amadeus: currently User, requested Supervisor
- Salesforce: currently Viewer, requested User

This is tied to project work on the travel account transition, so the extra access is only for that window. If there’s a form I forgot, send it over and I’ll fix it. Slightly last minute, sorry.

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
Subject: Re: Google Ads access change

Hi Hailey,

Approved.

For the handoff coverage next week, your temporary change has been granted for Hailey Scott at hailey.scott@redwillowmedia.com. Window is 05/09/2026 to 10/09/2026.

Google Ads
current: Standard
updated to: Admin

This is only for the coverage period, then it should roll back after 10/09/2026. If you notice the admin rights not showing up by the time you log in, ping me and I’ll chase it.

Takeshi Mori
Access &amp; Ops
hailey.scott@redwillowmedia.com</pre></div>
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
Subject: Dropbox admin access needed for audit work

Hi Colin,

Can you put through a temporary uplift for Sadia Noor, sadia.noor@ivorypeakdesign.com? It’s for me, and the target account is Sadia Noor at sadia.noor@ivorypeakdesign.com. We’ve got an audit review coming up and I need the admin controls to pull logs and verify folder permissions properly. My normal level won’t cover all of that.

Dates should be 06.09.2026 to 16.09.2026 only.

The change I need is just this one:
Dropbox Business, from Editor to Team Admin.

Once the audit piece is done, regular access is fine again. I know this is a bit bluntly written, just trying to get it in before I step into another call.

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
Subject: Access approved - LIMS and Veeva

Hi Ruby,

Your access change is approved and will be processed as a permanent update effective 07.09.2026.

Details below for Ruby Bennett, ruby.bennett@seastonebio.com:
- LIMS: Analyst to Lab Manager
- Veeva: User to Admin

This lines up with your move into the new role, so there is no end date attached. In other words, not a temporary elevation.

If anything looks off after the change lands, send me a note back. Sometimes one system updates faster than the other, annoyingly.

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
Subject: Permanent access update request

Hi Ian,

Need to get an access change submitted for me. I’m Marisol Vega, and the account to update is Marisol Vega at marisol.vega@crestpointadvisors.com. This is because of ongoing project responsibilities that have shifted pretty clearly into owner/oversight territory, so the current permissions are starting to block normal work rather than control it.

Please make the following changes effective 08.09.2026 on a permanent basis:
- Salesforce: User to Manager
- DocuSign: Sender to Admin

This isn’t for short-term cover or holiday backup, it’s meant to stay in place from that date onward. If there’s any approval routing you need from my side I can sort it, but wanted to send the specifics now while they’re fresh.

Appreciate it,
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
Subject: quick access change for Laleh while she covers shipping

Hi Paige,

Need a temporary change sorted for Laleh Hosseini (laleh.hosseini@stonebridgecargo.com). She’s stepping in on a short assignment for the shipping side, so her current SAP access won’t be enough.

Could you please update this for 09.09.2026 through 29.09.2026:
- SAP: move from Display to Shipping Coordinator

This is for Laleh only, not a broader team update. If there’s a form I missed, shout and I’ll fix it, but hoping you can just process it from here because timing is a bit tight.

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
Subject: Re: SCADA Portal elevation confirmed

Hi Gavin,

Approved.

Your temporary access change for the incident work has been granted for Gavin Hughes (gavin.hughes@aurorapointenergy.com). We’ve cleared the SCADA Portal change from Viewer to Operator for the period 10/09/2026 to 12/09/2026.

Small note below so we’re on the same page:
- person covered: Gavin Hughes, gavin.hughes@aurorapointenergy.com
- platform: SCADA Portal
- old level: Viewer
- new level: Operator
- window: 10.09.2026 through 12.09.2026 only

If you can’t see the new permissions right away, log out and back in again; the portal can be weird about refreshes.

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
Subject: need temporary NetSuite admin coverage

Justin,

I need my own access adjusted for a couple of weeks while I cover the finance apps side. I’m Elif Demir, and the account to update is Elif Demir (elif.demir@harborlinen.com).

Right now in NetSuite I only have User access, but for this coverage period I need Administrator. The dates are 11.09.2026 to 26.09.2026, temporary only — not asking for a permanent uplift or anything fancy.

A few folks are out and I’m picking up the approval queues, vendor corrections, and some setup tasks, so User won’t get me through half of it. Sorry this is a bit last-minute, yes I know.

If you need me to put it somewhere else first, tell me, otherwise please route it however you usually do.

Thanks,
Elif Demir
elif.demir@harborlinen.com</pre></div>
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
Subject: iManage access approved for audit week

Hi Micah,

This one is granted.

For the audit work, the temporary update for Micah Coleman (micah.coleman@clearforgelegal.com) has been approved. In iManage, your access will be changed from User to Records Manager for 12.09.2026 through 18.09.2026.

Details, just so there’s no confusion later:
- Micah Coleman / micah.coleman@clearforgelegal.com
- iManage
- current permission: User
- approved permission: Records Manager
- valid from 12.09.2026 until 18.09.2026

After 18.09.2026 it rolls off, so if the audit team somehow drags things longer than expected, send a new note before it expires. Not saying they will, but... you know how these things go.

Best,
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
Subject: permanent access update needed after role move

Hi Zoe,

Can you put through a permanent access change for me following my role change? I’m Ibrahim Diallo, and the account affected is Ibrahim Diallo (ibrahim.diallo@pinegroveworks.com).

My new responsibilities start 13/09/2026 and the changes should be permanent from that date onward.

What needs changing:
- in SAP, current access is User and it needs to become Team Lead
- in SharePoint, current access is Member and it needs to become Owner

This lines up with the new team lead scope I’m moving into, so I’ll need the broader permissions as part of normal work, not just for a short cover period. If there’s any manager confirmation you need on the back end, feel free to chase it up, but I wanted to get this in now before Monday gets messy.

Thanks,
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
Subject: Access setup for my start - Workday / SAP

Hi Patrick,

Could you please help get my access adjusted as part of onboarding? I&#39;m Hana Kim, and the account to update is also Hana Kim (hana.kim@cedarwavefoods.com). My own contact is hana.kim@cedarwavefoods.com in case you need to match it against the request.

I start on 14.09.2026 and this should be permanent, not just for a short cover period.

What I need changed:
- Workday: currently None, requested User
- SAP: currently Display, requested User

I think SAP may already be half-set up on my profile, but not enough to actually work in it, so if you can bump that from Display to User that should do it. For Workday I don&#39;t have anything yet.

Sorry if this is a bit blunt, just trying to get everything lined up before day one. Let me know if you need anything else from me.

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
Subject: Re: access change approved for MES Portal and Power BI

Hi Blake,

Approved.

A quick note so you have the exact scope on hand: your request for Blake Turner, at blake.turner@ironwillowmanufacturing.com, has been granted for the project work you mentioned. The target account is Blake Turner (blake.turner@ironwillowmanufacturing.com), and the elevated access will run temporarily from 15/09/2026 through 05/10/2026.

Details below, just so there’s no weird mismatch later:
- MES Portal: User to Supervisor
- Power BI: Viewer to Contributor

The changes will be applied for that temporary window only, then should roll back afterward per normal process. If something looks off once it lands, reply to me and I’ll check it. Gracias.

Best,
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
Subject: Need Tableau upgrade for current project

Hi Faith,

Need a temp access bump for me for the project we just kicked off. I’m Nikolai Ivanov, and this request is for Nikolai Ivanov (nikolai.ivanov@suncrestventures.com). You can use nikolai.ivanov@suncrestventures.com for my contact as well.

Right now in Tableau I only have Viewer. I need Creator from 16.09.2026 until 06.10.2026 so I can build and revise the dashboards myself instead of routing every change through someone else. This is only for the project period, not forever.

Sorry, sending this a bit last minute. If there’s a form after the fact I can do it, but if you can start the change that would help a lot.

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
Subject: Re: Jira admin access for Celeste Gray

Hi Tristan,

This one is approved.

We’ve granted the requested change for Celeste Gray (celeste.gray@mistyshorelabs.com) for the temporary assignment you submitted. For the record, the request came from Tristan Gray, and I have your address as tristan.gray@mistyshorelabs.com.

Access details:
- Jira will be updated from User to Admin
- effective 17.09.2026 through 07.10.2026 only

After 07.10.2026 the elevated rights should expire and revert in line with the normal temporary-access handling. If Celeste still needs admin rights after that, send over a fresh note before the end date because we can’t just let it drift, obviously.

If anything looks strange once the permission sync finishes, reply here and I’ll take another look. There can be a bit of lag sometimes, annoying but normal.

Regards,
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
Subject: Temporary coverage access needed for Procore and DocuSign

Hi Madison,

I need some temporary access changes while I’m covering for the team at month-end. This is for Aarav Kapoor (aarav.kapoor@everfieldhomes.com), and my contact is the same, aarav.kapoor@everfieldhomes.com.

From 18 Sep 2026 to 30 Sep 2026 only, could you please update the following:
- Procore: Viewer to Project Manager
- DocuSign: Sender to Admin

The reason is just coverage support while I’m filling in and handling approvals/project admin that usually sits elsewhere. No need to keep these levels after 30 Sep 2026.

I know the DocuSign jump is a bigger one than usual, but I’ll need the admin side during that coverage window or I’m stuck chasing basic setup changes all day. Procore also needs to move beyond Viewer so I can actually manage the jobs instead of only looking at them.

Sorry for the scrappy email, bit slammed this afternoon.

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
Subject: Need temp uplift in Blackbaud next week

Hi Derek,

I need to put through an access change for Lina Farouk (lina.farouk@northbrookcharity.com) because we have an audit review coming up and I need the higher permissions to get through the checks properly. Could you arrange a temporary increase for Lina Farouk at lina.farouk@northbrookcharity.com from 19.09.2026 through 23.09.2026 only?

The system bit is just one item:
- Blackbaud — currently User, needs Manager for that window

I&#39;m the requester on this as well, so yes, this is coming from me for my own account. If there&#39;s a form I missed, send it over and I&#39;ll fix it, no drama.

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
Subject: Re: SAP access change approved

Hi Sadie,

Approved.

Your SAP access update has been granted and will be processed as a permanent change effective 20.09.2026. This is tied to your move into the new role, so the profile for Sadie Brooks (sadie.brooks@clearwaterrail.com) will be changed from User to Operations Manager.

A couple quick details below, just so we&#39;re aligned:
- person affected: Sadie Brooks, sadie.brooks@clearwaterrail.com
- application: SAP
- old level: User
- new level: Operations Manager
- effective date: 20.09.2026
- duration: permanent

No action needed from you right now unless something looks off once it lands. If the menus still look the same after the change goes through, ping me back and I’ll check it.

Gracias,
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
Subject: Need access bumped for new project setup

Hi Emma,

I need an access change putting through for me as I’m taking on the new project setup work and I’ll be owning some of the admin side going forward. This is for Hiro Tanaka (hiro.tanaka@verdantpixel.com) — same person requesting it, just noting it clearly so nothing gets crossed.

Can you make this effective from 06/07/2026 and keep it permanent?

The changes I need are:
- Jira: currently User, requested Admin
- Confluence: currently Viewer, requested User

The target account is Hiro Tanaka, hiro.tanaka@verdantpixel.com. Main reason is project need; I’ll be maintaining boards, permissions, and some page spaces myself instead of routing every little thing through Ops.

Sorry for the slightly blunt note, just trying to get this moving before the work kicks off properly.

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

Could you help with a temporary access update for me? I’ve shifted into some different responsibilities for the next couple of weeks, so I need a bit more room in the tools than I normally have.

Camila Souza (camila.souza@harborcrestmedia.com)
Same target: Camila Souza, camila.souza@harborcrestmedia.com
Window: 11.07.2026 to 25.07.2026 only
Reason: role change / temporary cover setup

Needed changes:
- Salesforce from Viewer to User
- Slack from User to Admin

Once 25.07.2026 passes, it should roll off since this is only temporary. If there’s a form I missed, send it over and I’ll sort it, no drama.

Thanks a lot,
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

To be specific, this approval is for Jonas Weber (jonas.weber@ivorystreamfinance.com), and the target account we are updating is Jonas Weber, jonas.weber@ivorystreamfinance.com. The access is being provided on a temporary basis to support coverage while another team member is away.

Dates approved: from 09.07.2026 through 19.07.2026.

Details:
- SAP: current access Viewer, updated to User
- Workday: current access None, updated to Viewer

Please use the above access only for the coverage period. After 19.07.2026 it should expire per the temporary approval window. If you notice anything not reflecting correctly by later today, reply back and I’ll have it checked. 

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
Subject: urgent - temporary AWS Console uplift

Hi Maya,

Bit of a rush one. We’re dealing with an active incident and I need higher access for the response window so I can work directly instead of waiting on handoffs.

Please update Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com). The target user is Liam O&#39;Connor at liam.oconnor@bluehorizonretail.com.

For AWS Console, I currently have ReadOnly and need PowerUser access.

This should be temporary only, starting 05.07.2026 and ending 08.07.2026. It’s specifically for incident response, nothing longer-term. If there’s some extra box to tick because it’s elevated, fine, but if possible please process first because the timing is rough and we’re already behind a bit.

Thanks,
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
Subject: Access request for onboarding setup

Hi Henry,

I’m sending over an access request tied to my onboarding. I’ve started settling in and realized a couple of systems still need to be adjusted before I can work normally without borrowing screenshots from other people, which is... not ideal.

This request is from Yuki Nakamura, and my email is yuki.nakamura@stoneharborfoods.com. The account to update is also Yuki Nakamura (yuki.nakamura@stoneharborfoods.com).

Please make the following changes effective from 13.07.2026 on a permanent basis:
- Workday: change from Viewer to User
- Jira: change from None to User

The need here is straightforward onboarding access so I can handle standard day-to-day tasks in both tools going forward. No end date on this one, it should stay in place permanently once applied.

If you need me to re-send anything or if I missed a step, let me know. どうぞよろしくお願いします.

Best,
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
Subject: Re: access change for Ethan Brooks

Hi Grace,

Approved.

I’ve granted the temporary uplift you asked for to cover the support gap. For the window 14/07/2026 through 28/07/2026, Ethan Brooks (ethan.brooks@mapleforgeindustries.com) will be moved as follows:
- ServiceNow: Viewer to User
- Okta: User to Admin

This was requested by Grace Lee, and I’m noting your contact as grace.lee@mapleforgeindustries.com in the record. Since this is only for coverage while the team is stretched, the access should roll back after 28/07/2026 unless there’s a fresh ask.

A small heads-up: Okta admin rights can take a little bit to show everywhere, so if Ethan sees odd caching stuff for a bit, that’s normal.

Thanks,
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
Subject: Need temp Power BI change for audit week

Hi Marcus,

Could you please set up a short-term access change for me? I’m Elena Petrova, writing from elena.petrova@sunspireanalytics.com, and the access is for Elena Petrova (elena.petrova@sunspireanalytics.com).

A quick summary below, sorry a bit scrappy:
Elena Petrova / elena.petrova@sunspireanalytics.com
16.07.2026 to 20.07.2026 only
for the audit work we have next week
Power BI: currently Viewer, need Contributor

This does not need to stay in place after 20.07.2026. I only need the added capability to update and organize the reporting items the auditors will be reviewing. If there’s any formality I missed, send it back and I’ll fix it.

Thanks,
Elena</pre></div>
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
Subject: access update needed for current build work

Hi Lucas,

I need a permanent access adjustment starting 18 July 2026 for my current project work. I’m Fatima Zahra, and this request is for Fatima Zahra (fatima.zahra@redcanyonmobility.com) as well.

Right now I’m blocked a bit by read-only / view-only permissions while handling the implementation pieces. Could you please review these changes:

- GitHub: move from Read to Write
- Jenkins: move from Viewer to User

Both are needed on an ongoing basis, not just for a short handover. The dev stream has shifted and I’m expected to contribute changes directly and work in the pipeline instead of just observing it, which is why I’m asking now. Sorry, should have raised this earlier probably.

If anything else is required on your side, let me know.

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

Your request is granted.

Details below, just to keep it tidy-ish:
Sara Ahmed (sara.ahmed@everdawnbiotech.com)
LIMS access change: User -&gt; Supervisor
Effective from 20.07.2026
Permanent change tied to your new role

I’ve updated the approval on my side, so the access should reflect the move from User to Supervisor in LIMS. Since this is connected with your role change, there isn’t an end date attached.

If the menu options don’t appear right away, give it a little time and then log out/in again. If it still looks wrong after that, send me a note back.

Best,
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

Could you help with a temporary Salesforce change for a team assignment? I’m putting this in as Andrei Popescu, from andrei.popescu@clearwaveinsurance.com.

We need Ioana Marin (ioana.marin@clearwaveinsurance.com) to have broader access while she covers a short assignment from 21.07.2026 until 10.08.2026. At the moment her Salesforce access is Viewer, and what’s needed for that period is User.

This is only for the assignment window, not a permanent move. She’ll be handling work that normally sits with another desk, so view-only won’t be enough for the updates she has to make. Sorry, a bit last minute.

Please let me know if you need anything else from me, but hopefully this is enough to process.

Thanks,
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
Subject: Quick access bump needed while I cover finance ops

Hi Arjun,

I need a temporary access change for me, Chloe Martin, while I cover support gaps during the team overlap next week. The account to update is Chloe Martin (chloe.martin@opalridgeventures.com). I know this is a bit of a jump, but it&#39;s only for the coverage window from 07.07.2026 through 17.07.2026.

Could you please queue the following changes:
- NetSuite: from User to Admin
- Slack: from Member to Workspace Admin

This is tied to day-to-day coverage while people are out, not a permanent role change. If there&#39;s a form I missed, happy to backfill it after the fact — sorry, slightly rushed this morning.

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

Following review, your request has been denied.

Just so we&#39;re aligned, this was the temporary request for Jack Turner, jack.turner@wildpinehospitality.com, covering the period 22.07.2026 to 31.07.2026. The account named in the request was also Jack Turner (jack.turner@wildpinehospitality.com).

Details on the access change that will not be applied:
- Tableau
- current level: Viewer
- requested level: Creator

I understand this was needed for project work, but the outcome on this one is still a no. If you want, you can resubmit later through the usual path. Sorry I don&#39;t have better news.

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
Subject: Need temp uplift for incident work this week

Emily —

Can you help with a short-term access uplift for me? I&#39;m Diego Herrera, and the account that needs the change is Diego Herrera (diego.herrera@frostlineaero.com). This is for incident response only, from 06/07/2026 until 12/07/2026, while we&#39;re working through the current issue set.

Right now I have Reader in Azure Portal and need Contributor there so I can actually make the required changes instead of just checking status. I also currently have User access in Splunk and need that moved to Power User for the same temporary period, mainly to work faster during triage and follow-up.

Not looking for anything beyond that window, and definitely not asking for a standing elevation. If you need me to send this in another format, I can, but figured this was quickest. Gracias.

Diego Herrera
Diego Herrera | diego.herrera@frostlineaero.com</pre></div>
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
Subject: Please process Musa&#39;s access removal next week

Hi Benjamin,

Please can you handle a short offboarding change for Musa Khumalo (musa.khumalo@larkspurdesign.com). I&#39;m sending this through as the requester — Zanele Dlamini, zanele.dlamini@larkspurdesign.com — and I need the updates carried out for the temporary offboarding window on 23.07.2026 through 24.07.2026.

The specific changes are below:
- Google Workspace Admin: currently Admin, change to Suspended
- Dropbox Business: currently User, change to Removed

This is only about closing things down as Musa exits; nothing else needs adjusting from my side right now. If there&#39;s any snag with timing, let me know asap because we really need those two items done in that date range and not left hanging.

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
Subject: Access request approved for audit period

Hi Owen,

Approved — the temporary access change you asked for has been granted.

This is for Owen Price, owen.price@driftstonecapital.com, and the target account is also Owen Price (owen.price@driftstonecapital.com). The approval covers the audit window from 24.07.2026 to 05.08.2026.

What will be updated:
- SAP: User to Display All
- SharePoint: Member to Owner

Since this was requested for audit work, the elevated access is being treated as time-bound to those dates. If anything looks off once the changes land, send me a note back and we can check it. Otherwise you should be set.

Best,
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
Subject: HubSpot access change for my new responsibilities

Hi Thomas,

I need a change to my HubSpot permissions because my role has shifted and I’m now handling updates directly instead of just reviewing them. This is for Leila Haddad, leila.haddad@copperleafsystems.com, and please update Leila Haddad (leila.haddad@copperleafsystems.com) from Viewer to Editor in HubSpot.

Could you make this effective from 26.07.2026 as a permanent change? I know this is a pretty straightforward one, just sending it over before I forget.

Current / needed:
- HubSpot: Viewer -&gt; Editor

Thanks,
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

For the temporary backfill assignment, access for Luca Romano (luca.romano@oakriverpharma.com) has been granted as requested. Effective 27/07/2026 through 18/08/2026, Veeva will be updated from Viewer to User.

Quick summary below so we’re aligned:
- request came from Hannah Moore
- account concerned: Luca Romano, luca.romano@oakriverpharma.com
- Veeva: Viewer -&gt; User
- access window: 27/07/2026 to 18/08/2026 only

If anything looks off, send me a note back before end of day and I’ll recheck. Otherwise this one is done.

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
Subject: Need temp access bump for rollout work

Hey Ethan,

Can you sort a temporary permissions update for me for the release work? I’m Sofia Papadopoulos, sofia.papadopoulos@brightmosaictech.com, and the changes are for Sofia Papadopoulos (sofia.papadopoulos@brightmosaictech.com). I only need them for the project window, from 28.07.2026 to 15.08.2026.

Right now I’ve got Reporter in GitLab, but I need Developer so I can push fixes directly instead of bouncing everything through someone else. Also I currently have no access at all to the Kubernetes Dashboard, and I need Viewer there to verify deployments after merge. Bit scrappy ask, sorry, this came together late.

So in short:
- GitLab: Reporter -&gt; Developer
- Kubernetes Dashboard: None -&gt; Viewer

Please set it up for that temporary period only.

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
Subject: Access request - Zendesk and Salesforce

Hi Rachel,

I’m sending over a permissions request for me, Samuel Mensah, since I’m picking up ongoing cover duties across the support side and a bit more queue ownership than before. Please update Samuel Mensah (samuel.mensah@mistvalecomms.com) starting 29.07.2026, and this should be permanent rather than for a short-term cover window.

Details below:

Samuel Mensah
samuel.mensah@mistvalecomms.com
From 29.07.2026 onward, permanently

Needed changes:
- Zendesk: currently Agent, requested Admin
- Salesforce: currently User, requested Power User

The Zendesk change is mainly so I can handle the extra coverage properly without having to ask around for admin actions every day. Same idea for Salesforce — not glamorous, but necessary. Sorry this is a little blunt, trying to clear my backlog before lunch.

Cheers,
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
Subject: Re: CyberArk privileged access

Hi Peter,

Your access request has been granted.

Because this is tied to incident response work, CyberArk access for Peter Evans (peter.evans@rivershadebank.com) will be enabled on a temporary basis from 30.07.2026 until 02.08.2026. The approved change is from None to Privileged User.

Small details section, just so there’s no confusion later:
- request submitted by Peter Evans
- account to be updated: Peter Evans, peter.evans@rivershadebank.com
- CyberArk: None -&gt; Privileged User
- valid only for 30.07.2026 to 02.08.2026

After that window it should roll back per normal handling. Let me know if you hit any issue when trying to use it.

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
Subject: access setup for my start date

Hi David,

I’m getting the last bits sorted before I come fully online on 31.07.2026, and I need a couple of access changes put through for me. This is for onboarding and should be permanent, not just a short-term setup.

For the record, the person needing the change is Mariana Silva (mariana.silva@pineharborlegal.com), and the account to update is also Mariana Silva at mariana.silva@pineharborlegal.com.

Could you please arrange:
- iManage: currently None, requested User
- DocuSign: currently Viewer, requested Sender

If there’s anything else you need from me, let me know. I may have missed a form somewhere.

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

Can you help with a temporary update for a project? We need Nina Flores (nina.flores@granitemeridian.com) to have a bit more room in Asana while this piece of work is active.

Quick details below, sorry for the scrappy format:
Nina Flores / nina.flores@granitemeridian.com
requested by Tariq Hussain
my email is tariq.hussain@granitemeridian.com
window: 01.08.2026 to 21.08.2026 only
reason: project work, not a permanent role change
Asana access: Viewer now, needs Editor

Please set it up just for that period and let it roll off after 21.08.2026.

Appreciate it,
Tariq Hussain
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
Subject: Re: your access request has been approved

Hi Mason,

Just confirming your request has been granted.

This was the one for Mason Bell (mason.bell@solsticegrid.com), requested by Mason Bell, and it’s being applied as a permanent update effective 02/08/2026 due to your role change.

The approved changes are:
- Oracle ERP: User to Approver
- Power BI: Viewer to Member

So yes, both items are approved and should be reflected on your account shortly if they aren’t already. If one system lags behind the other a bit, that can happen sometimes.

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
Subject: temporary access needed for audit review

Hi Julian,

I need a temporary access adjustment tied to an audit review we’re supporting. The request is for me — Noor Al Farsi, and my email is noor.alfarsi@quartzharbor.com. Please update Noor Al Farsi (noor.alfarsi@quartzharbor.com) from 03.08.2026 through 17.08.2026 only.

What needs changing:
- SharePoint is currently Visitor, requested level is Member
- Box is currently Viewer, requested level is Editor

This is only for the audit window, not permanent access. Sorry this is a bit bluntly written, I’m sending it between calls. If there’s some extra approval step I forgot, ping me back and I’ll sort it.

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
Subject: FW: temporary SAP access approved

Hi Alice,

Your request is approved.

This is for Alice Johnson (alice.johnson@embercoastshipping.com), requested by Alice Johnson at alice.johnson@embercoastshipping.com, to cover support during the absence window from 04.08.2026 to 12.08.2026.

Approved change:
- SAP: Display to User

The access is granted on a temporary basis only for that period. After 12.08.2026 it should revert in line with the normal setup. If you don’t see the update right away, give it a little bit and then shout.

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
Subject: quick access bump while I cover design handoff

Hi George,

Could you sort an access change for me? I’m Ines Ferreira, and the account to update is also mine, Ines Ferreira (ines.ferreira@stellarbloom.com). Please apply it only for the period 05.08.2026 through 14.08.2026, while I’m filling in on a short assignment for the product design side.

What I need is:
- Figma: currently Viewer, please change to Editor
- Miro: currently Member, please change to Admin

For completeness, the user impacted is Ines Ferreira at ines.ferreira@stellarbloom.com. It’s temporary only, not a standing change. I know Miro Admin is a bit higher than usual, but I need it during the cover window to manage boards and permissions without pinging someone every hour :)

If you need anything else from me, shout.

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
Subject: Access request for data tools

Hi Samantha,

Need a permanent update starting 06.08.2026 for some project work that’s now part of my regular scope.

Kofi Boateng
kofi.boateng@highmeadowlabs.com
same user to update: Kofi Boateng (kofi.boateng@highmeadowlabs.com)
permanent from 06.08.2026

Please change these if you can:
- Databricks — Viewer to User
- Snowflake — Reader to Analyst

This is for me directly, not on behalf of someone else, and the target account is Kofi Boateng at kofi.boateng@highmeadowlabs.com. The team’s expecting me to work in both environments going forward, so I need the higher level on a permanent basis, not just for a one-off task. Sorry, bit blunt here, typing between calls.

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
Subject: Re: access request for Ava Mitchell

Hi Cole,

I reviewed the request you submitted and I need to confirm that it was denied.

This was the request concerning Ava Mitchell (ava.mitchell@brookstoneaviation.com), submitted by Cole Harris, for temporary elevated access during the period 07.08.2026 to 27.08.2026 while she covers a short assignment.

The specific change requested was:
- ServiceNow: User to Admin

For the record, the requester on this one is Cole Harris, and the request related to Ava Mitchell at ava.mitchell@brookstoneaviation.com. Again, the ServiceNow Admin change has been denied, so no update will be made for that date range.

If you want to put through a revised ask later, that can be looked at separately.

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
Subject: Workday profile access change

Hi Logan,

Can you help with a Workday access update for me. I’ve moved into a new role and need the profile adjusted permanently from 08.08.2026 onward.

The account to change is Rina Das (rina.das@northstarcivic.com). Right now I’m listed in Workday as User, and I need that changed to HR Partner. This is a permanent change tied to the role move, not temporary cover.

Just so it’s all in one place: I, Rina Das, am making the request, and the affected account is also Rina Das at rina.das@northstarcivic.com. If there’s a form I forgot, send it over and I’ll do it, no drama. I’m trying to get this lined up before I’m blocked on approvals next week-ish, so sooner is better, but whenever you can take a look is appreciated.

Best,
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
Subject: temporary admin access needed in Adobe Admin Console

Hi Mia,

I need a temporary permissions change while I’m covering support for someone out, so sending this over a bit scrappily.

Please update Tomasz Zielinski (tomasz.zielinski@velvetoakstudio.com) from 09.08.2026 until 24.08.2026 only. The requested change is in Adobe Admin Console, where my current access is User and I need Admin for that cover period. The account affected is Tomasz Zielinski at tomasz.zielinski@velvetoakstudio.com.

I’m the requester as well — Tomasz Zielinski, emailing from tomasz.zielinski@velvetoakstudio.com — and this is just to handle coverage while the regular admin is away. After 24.08.2026 it should no longer be needed, so definitely not meant as a permanent uplift.

If there’s some weird approval path for Adobe, just point me at it. Thanks a lot.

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
Subject: Re: access change approved for the sprint window

Hi Ryan,

Done on my side — your access change is approved for the project work you mentioned.

For Ryan Cooper (ryan.cooper@ironcedarworks.com), temporary elevated rights will be active from 10.08.2026 through 20.08.2026.

Systems covered:
- GitHub: from Read to Maintain
- AWS Console: from Billing to AdministratorAccess

So yes, granted. Please use the elevated access only for the current project need, and it should roll back after 20.08.2026. If anything looks off once it propagates, ping me again, sometimes AWS is a bit weird for the first few mins.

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
Subject: Need a short access shutdown for Vlad

Hi Nathan,

Can you please arrange a temporary access removal for Vlad Georgescu (vlad.georgescu@seabrighttextiles.com) as part of his offboarding steps? I’m Ana Ionescu, and I’m sending this from ana.ionescu@seabrighttextiles.com.

Need it in place from 11/08/2026 until 13/08/2026 only.

A few specifics below:
Vlad Georgescu / vlad.georgescu@seabrighttextiles.com
window: 11.08.2026 - 13.08.2026
reason: he is being offboarded, so we need things locked down during the exit process
ERPNext: User -&gt; Disabled
Google Workspace: User -&gt; Suspended

If there’s any admin step I missed, let me know, but please don’t leave this hanging. Thanks.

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
Subject: Access request approved - Jira and Confluence

Hi Sienna,

Your onboarding access request has been granted.

Starting 12 Aug 2026, the setup for Sienna Ward (sienna.ward@cobalttrail.com) will be permanent rather than time-limited. On Jira, your access is being moved from Viewer to User. On Confluence, it is being created from None to User.

That should give you the standard working access you need to get moving with the team docs and tickets. If you still hit any permission wall after sync finishes, send me a note and I’ll check it, no problem.

Regards,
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
Subject: Salesforce reporting access request for audit work

Aaron,

I need a temporary permissions change for me, Gabriela Rojas, because I’m supporting an audit review and the standard profile won’t cut it.

Please update Gabriela Rojas (gabriela.rojas@amberfieldrealty.com) in Salesforce from User to Report Admin for the period 13.08.2026 to 28.08.2026. This is only for the audit requirement, not a standing role change.

I know this is a bit last minute, sorry. I just need enough access to pull and manage the reporting set the auditors asked for, nothing broader than that. If there’s a cleaner way to handle it under policy, fine by me, but for now this is the level needed.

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
Subject: urgent-ish: elevated security access needed for incident work

Hi Rebecca,

I’m asking for a temporary uplift for Bilal Sheikh (bilal.sheikh@meadowglenmotors.com) so I can help with an active security incident. It’s just for the response window, from 14.08.2026 until 18.08.2026.

What needs changing:
- CrowdStrike: Read -&gt; Responder
- Azure Portal: Reader -&gt; Security Admin

This is tied to incident response, so I need enough permission to investigate and take containment actions if required. Not asking for a permanent role change, and honestly I’d rather not keep this access one day longer than needed.

If there’s a form behind this, send it over and I’ll fill it in, but could you at least queue the request now? We’re a bit under pressure here.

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
Subject: Re: Opera PMS access update

Hi Connor,

Your access change has been approved.

Since Connor James (connor.james@crystalharborhotels.com) is moving into a new role, the Opera PMS profile for Connor James, connor.james@crystalharborhotels.com, will be updated from User to Supervisor. This is a permanent change effective 15.08.2026.

Nothing else needed from you at the moment. If anything looks off after the change goes through, just ping me and we’ll sort it.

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
Subject: Need temporary access uplift for upcoming course rollout

Hi Jason,

Could you help with a short-term access change for me? I’m Adjoa Mensima, and I need higher access while I’m covering the curriculum migration work for the next two weeks. My email is adjoa.mensima@silverbrooklearning.com.

A quick summary below:
Adjoa Mensima / adjoa.mensima@silverbrooklearning.com
Please update Adjoa Mensima at adjoa.mensima@silverbrooklearning.com
From 16.08.2026 to 29.08.2026 only
Reason is project work tied to the rollout

Needed changes:
- Moodle: from Teacher to Manager
- Google Drive: from Commenter to Editor

It’s just for that temporary window, not ongoing. I know this is a bit last minute, sorry, but I’d really appreciate it if you can process it when you get a sec.

Thanks,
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
Subject: Zendesk access approved for coverage period

Hi Eli,

Approved on my side.

To support the team while others are out, we’re granting temporary Zendesk access for Eli Turner (eli.turner@ridgefluent.com). The profile for Eli Turner, eli.turner@ridgefluent.com, will move from Light Agent to Agent starting 17.08.2026 and it will stay that way through 06.09.2026.

After that period, it should roll back in line with normal coverage rules. If you don&#39;t see the new permissions right away, give it a little bit and then shout if still weird.

Best,
Giulia Conti
Giulia Conti
el i mean, Giulia Conti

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
Subject: Access request for Nadia while she covers finance tasks

Hi Adam,

Can you set up a temporary increase for Nadia? She’s picking up part of the operational finance workload for a few weeks, so she’ll need enough access to actually process things instead of just looking at them.

Details are below, messy but all there:
- person to update: Nadia Rahman (nadia.rahman@skylineroasters.com)
- requested by Farah Rahman, farah.rahman@skylineroasters.com
- system: NetSuite
- change from Viewer to User
- start 18.08.2026
- end 08.09.2026

This is only for the temporary assignment period, not meant to be kept after that. If there’s some small form I forgot, send it over and I’ll sort it.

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
Subject: Permanent access update request after role move

Hi Olivia,

I need to request a permanent access change following my move into the purchasing side of the team. I’m Pavel Novik, and this request is for Pavel Novik (pavel.novik@harvestmoonagri.com) — same person, just sending directly so it’s quicker.

Because the role has changed effective 19.08.2026, my current access is no longer enough for the day-to-day work. Could you please update these two items for Pavel Novik at pavel.novik@harvestmoonagri.com:

- SAP: change from Display to Purchasing User
- Power BI: change from Viewer to Contributor

This should be permanent from 19.08.2026 onward, not a short-term uplift.

I’ve tried to keep this simple, hopefully no weird back-and-forth needed. If you need manager confirmation anyway, let me know and I’ll chase it.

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
