# Dataset Report

- Cases: **77**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_short_messy` |
| **tier_name** | |
| `tier_name` | `Short Messy Configuration` |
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
| `e_length` | `1` |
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
Subject: quick access bump for July project

Hi Sophie,

Can you set up a temporary access change for Amina El Idrissi (amina.elidrissi@northquaylabs.com)? That&#39;s me, also target is Amina El Idrissi at amina.elidrissi@northquaylabs.com. I need it for a project push from 07.07.2026 to 22.07.2026.

- GitLab: User -&gt; Maintainer
- Jira: Viewer -&gt; User

Please process when you can. Thanks,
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

Need a permanent change starting 10/07/2026 for Mateo Alvarez. My email is mateo.alvarez@cedarbridgeenergy.com, and please update Mateo Alvarez (mateo.alvarez@cedarbridgeenergy.com) since I&#39;m covering more support work going forward.

Current / needed:
ServiceNow - Viewer to User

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
Subject: Re: access update approved

Hi Lucia,

Approved.

Your access change for Lucia Bianchi (lucia.bianchi@auroraforge.io) has been granted as part of your role change, permanent from 12.07.2026.

Salesforce: User -&gt; Admin
Workday: Viewer -&gt; User

Should be reflected shortly, if not, ping me I guess.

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
Subject: SAP access for Thabo

Oliver,

Please arrange temporary SAP access for Thabo Mbeki (thabo.mbeki@silvermeadowhealth.com). Nandi Okafor is requesting this; my email is nandi.okafor@silvermeadowhealth.com. Thabo is covering a temporary assignment, so the access is needed from 08.07.2026 until 04.08.2026.

Details:
- SAP: currently None, requested User

Appreciate it.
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
Subject: approved - ServiceNow admin access

Hi Noah,

This one&#39;s granted. For Noah Wilson (noah.wilson@glacierpathlogistics.com), the temporary elevation is approved for audit work from 15.07.2026 through 30.07.2026.

ServiceNow will move from User to Admin for that period.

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
Subject: Re: access change approved

Hi Dylan,

Approved. For Dylan Ross (dylan.ross@bluestonetel.com), the temporary uplift is granted for project work from 20.08.2026 to 22.09.2026.

- Jira: User -&gt; Project Admin
- Bitbucket: Read -&gt; Write

We’ll set it up for the window above and roll it back after. a bit boring admin stuff, but done.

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
Subject: Need my starter access sorted

Hi Kevin,

Can you please set up access for Luciana Pereira, email luciana.pereira@redmaplecare.com? I&#39;m newly joining and need the usual onboarding bits in place from 21/08/2026 onward, permanently.

Luciana Pereira will need:
Workday — currently None, please change to User
ServiceNow — currently Viewer, please change to Requester

Target is me as well, Luciana Pereira (luciana.pereira@redmaplecare.com). Sorry if this is a bit scrappy, just trying to get ahead of day one.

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
Subject: SharePoint owner access for audit window

Hi Brooke,

I need a temporary change for an upcoming audit. Please update Tendai Moyo (tendai.moyo@winterbaymarine.com) from Member to Site Owner in SharePoint.

This is for Tendai Moyo, same address tendai.moyo@winterbaymarine.com, only from 22.08.2026 until 01.09.2026. After that it can go back. The owner level is needed so I can manage the audit materials and permissions during the review period.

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
Subject: FW: emergency access granted

Hi Wyatt,

Granted.

For Wyatt Foster (wyatt.foster@primecircuit.com), your temporary incident-response access has been approved for 23.08.2026 through 25.08.2026.

Details:
AWS Console: ReadOnly -&gt; SecurityAudit
PagerDuty: User -&gt; Admin

The changes will be active for that short window only. Please shout if something looks off once you log in.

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
Subject: quick access bump while I cover finance

Hi Lily,

Could you sort a temporary change for Karim Ben Youssef (karim.benyoussef@goldenheath.com)? I’m covering for a colleague, so I need a bit more access than usual.

Window is 24.08.2026 to 09.09.2026 only.
System needed:
- Xero: Standard to Advisor

Please apply it to Karim Ben Youssef at karim.benyoussef@goldenheath.com for that coverage period, then remove it after. Thanks — a little last minute, sorry.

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
Subject: Re: access change approved

Hi Jordan,

Quick note — your access update is granted.

For Jordan Perry (jordan.perry@echofieldsecurity.com): Splunk will go from User to Admin, and ServiceNow from Viewer to User. This is approved for the project work window only, from 25.08.2026 through 14.09.2026.

Please check after the change lands and ping me if anything looks off.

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

Can you please set this up for a short assignment Jae is covering?

Mina Park, mina.park@hollowcreekstudio.com
Jae Park, jae.park@hollowcreekstudio.com
Start 26/08/2026, end 10/09/2026
Temporary only, not permanent
Figma: Viewer to Editor
Adobe Experience Manager: Author to Admin

It’s for handoff coverage while work is moving, a bit messy rn. If you can process it, that’d help a lot.

Thanks,
Mina</pre></div>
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
Subject: AutoCAD Vault access update

Hi Victoria,

I need my own access adjusted because my role has changed. Please update Aleksandar Petrov (aleksandar.petrov@brookvaleinfra.com) in AutoCAD Vault from Editor to Manager, effective 27.08.2026, on a permanent basis.

I’m the requester as well, just sending directly so it doesn’t get lost. Sorry if this is a bit blunt.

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
Subject: Re: SAP audit access request

Hi Tyler,

This one was denied, so no access change will be made.

Details:
- For Tyler Bennett (tyler.bennett@silverquarrymining.com)
- SAP: User requested to Audit Display
- Requested for the audit period 28.08.2026 to 30.08.2026

I know that’s probly not the answer you wanted, sorry.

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
Subject: access request for marketing systems

Hi Evan,

I’m requesting a permanent access change starting 29.08.2026 because I need broader access for ongoing project work. The target is me, Valentina Cruz, and the account is valentina.cruz@pinecrestliving.com.

Current/requested changes:
- HubSpot: Viewer to Super Admin
- Google Analytics: Analyst to Editor

If you need me to put it somewhere else too, I can, but hoping email is fine.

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
Subject: Need temp Oracle ERP access bump

Hi Megan,

Can you please raise Oracle ERP for Omar Khalil (omar.khalil@ashgroveholdings.com) from Approver to Admin for coverage while Sam is out? This is for me, Omar Khalil, and only temporary from 30.08.2026 through 11.09.2026.

If there&#39;s a form i missed, shout and I’ll fix it.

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

For Caleb Murphy (caleb.murphy@brightforgeauto.com), the permanent change starting 31/08/2026 is granted due to your move into the new role. We’ll update SAP from User to Plant Supervisor, and Power BI from Viewer to Admin.

This applies to you, Caleb Murphy, same account caleb.murphy@brightforgeauto.com. Should be reflected shortly unless the sync lags a bit.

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
Subject: Access setup for my start on 01.09.2026

Hi Brandon,

I&#39;m getting my onboarding bits lined up and need a permanent access update from 01.09.2026.

Please set up Priyanka Bose (priyanka.bose@tidewaterbooks.com) and yes, the target is also Priyanka Bose at priyanka.bose@tidewaterbooks.com.

Shopify Admin: Viewer to Staff
Zendesk: None to Agent

That should cover what I need to get moving. sorry if this came a little late.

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
Subject: Re: Sophia Reed access request

Hi Isaac,

Granted — the temporary assignment request is approved.

Details:
- For Sophia Reed (sophia.reed@cinderpath.ai)
- Requested by Isaac Ward, isaac.ward@cinderpath.ai
- Databricks: Viewer -&gt; Workspace Admin
- Window: 02.09.2026 to 22.09.2026 only

We’ll have the change put in place for that period and then it should roll back after. Let me know if anything looks off.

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
Subject: urgent access change for incident coverage

Hi Erin,

Need a temporary uplift for incident work, 03.09.2026 to 05.09.2026. Please update Jamal Abdi (jamal.abdi@northharborclinic.com) — that&#39;s me, Jamal Abdi, same account jamal.abdi@northharborclinic.com.

Needed changes:
- Epic: Viewer to Clinical User
- Okta: User to Admin

This is to help with the live response and cleanup. Kinda urgent, sorry.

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
Subject: Need temp access bump for Sept project

Hi Trevor,

Could you please set up a temporary access change for Lucie Bernard (lucie.bernard@meadowcresttravel.com)? That&#39;s me, just putting it clearly because the form tends to bounce things back. This is for a project need from 04.09.2026 through 24.09.2026 only.

Needed changes for Lucie Bernard at lucie.bernard@meadowcresttravel.com:
- Amadeus: User to Supervisor
- Salesforce: Viewer to User

Requester is Lucie Bernard, and I need it just for the project window above. Thanks — slightly urgent.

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

Approved. Your temporary increase for coverage while the team is out has been granted for Hailey Scott (hailey.scott@redwillowmedia.com), from 05.09.2026 to 10.09.2026.

Details below:
Hailey Scott / hailey.scott@redwillowmedia.com
Google Ads — Standard to Admin
term: temporary, 05.09.2026 to 10.09.2026

It should be updated in the system shortly if not already. If anything looks off, ping me.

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
Subject: Dropbox admin access needed for audit work

Hi Colin,

I need a temporary change for Sadia Noor (sadia.noor@ivorypeakdesign.com) because of an audit requirement coming up. Please update Sadia Noor at sadia.noor@ivorypeakdesign.com from Editor to Team Admin in Dropbox Business for 06/09/2026 through 16/09/2026.

I&#39;m the requester as well — Sadia Noor — and this is only for that audit period, not ongoing. Sorry, bit last minute.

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
Subject: Access change approved

Hi Ruby,

This is confirmed: your permanent access update has been granted effective 07.09.2026 following your role change.

Small summary so we both have the same thing on file:
- Ruby Bennett (ruby.bennett@seastonebio.com)
- LIMS: Analyst to Lab Manager
- Veeva: User to Admin
- permanent from 07.09.2026

So yes, approved for Ruby Bennett at ruby.bennett@seastonebio.com. If one system lags behind the other for a bit, give it a nudge and let me know.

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
Subject: permanent access update request

Hi Ian,

Sending this through for Marisol Vega (marisol.vega@crestpointadvisors.com) — same person requesting it, just me. I need a permanent access increase starting 08.09.2026 for ongoing project work that now sits with me.

Changes needed for Marisol Vega at marisol.vega@crestpointadvisors.com:
- Salesforce: User to Manager
- DocuSign: Sender to Admin

Please treat it as permanent from 08.09.2026 onward. Thanks, and sorry for the scrappy note.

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
Subject: quick access change for Laleh

Hi Paige,

Can you set up a temporary SAP change for Laleh Hosseini (laleh.hosseini@stonebridgecargo.com)? She’s covering a short assignment from 09.09.2026 to 29.09.2026, so she needs SAP moved from Display to Shipping Coordinator for that period only.

This is for Amir Hosseini, amir.hosseini@stonebridgecargo.com, and I’m sending it through now before I forget. Thanks.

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
Subject: Re: SCADA access approved

Hi Gavin,

Approved.

For the incident response window, your SCADA Portal access for Gavin Hughes (gavin.hughes@aurorapointenergy.com) is being raised from Viewer to Operator on a temporary basis from 10.09.2026 until 12.09.2026. So yes, granted.

Requester on this one is Gavin Hughes, gavin.hughes@aurorapointenergy.com. If anything looks off after the change lands, shout.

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
Subject: need temporary NetSuite admin

Justin,

I need my own access bumped while I cover the team for a couple weeks. Please update Elif Demir (elif.demir@harborlinen.com) in NetSuite from User to Administrator, temporary only, from 11/09/2026 through 26/09/2026.

It’s for coverage while others are out, nothing permanent. Request is coming from Elif Demir, and yeah same person as the target here. Bit awkward but you get it.

Thanks,
Elif Demir</pre></div>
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
Subject: iManage request granted

Hi Micah,

Your access change has been granted.

Details below, just so it’s clear:
- Micah Coleman (micah.coleman@clearforgelegal.com)
- iManage: User to Records Manager
- temporary for the audit work
- active 12.09.2026 to 18.09.2026

Since you’re both the requester and the person receiving the access, I’ll note it plainly: requester was Micah Coleman, micah.coleman@clearforgelegal.com. Should be all set now, more or less.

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
Subject: access update tied to my new role

Hi Zoe,

Sending this over because my role changed effective 13.09.2026 and the access needs to be updated permanently from that date.

For Ibrahim Diallo (ibrahim.diallo@pinegroveworks.com), please change:
- SAP from User to Team Lead
- SharePoint from Member to Owner

This is related to moving into a new role, not short-term cover or anything like that. Request is from Ibrahim Diallo, same address as above. Let me know if you need me to fill some annoying form after the fact.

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
Subject: Need my access fixed for onboarding

Hi Patrick,

I just started getting set up, so can you update access for Hana Kim (hana.kim@cedarwavefoods.com) from 14.09.2026 on a permanent basis? For Hana Kim at hana.kim@cedarwavefoods.com, Workday is currently None and needs to be User. SAP is currently Display and needs to be changed to User too.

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
Subject: Re: access update approved

Hi Blake,

Approved.

For Blake Turner / blake.turner@ironwillowmanufacturing.com, and specifically for Blake Turner at blake.turner@ironwillowmanufacturing.com, the temporary increase tied to the project work is granted from 15/09/2026 through 05/10/2026.

MES Portal: User to Supervisor
Power BI: Viewer to Contributor

We’ll have that in place for the requested period. Gracias,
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
Subject: Tableau access for project work

Faith,

Can you please put through a temporary Tableau change for me? Nikolai Ivanov (nikolai.ivanov@suncrestventures.com) needs the higher level for a project, for Nikolai Ivanov at nikolai.ivanov@suncrestventures.com from 16.09.2026 to 06.10.2026. Right now Tableau is Viewer and I need Creator.

Sorry, bit rushed today.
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
Subject: Jira admin request approved for Celeste

Hi Tristan,

Quick update: the request is granted.

Details below, just so we&#39;re aligned:
- Request came from Tristan Gray, tristan.gray@mistyshorelabs.com
- Access is for Celeste Gray at celeste.gray@mistyshorelabs.com
- Reason is her temporary assignment
- Window: 17.09.2026 to 07.10.2026
- Jira will move from User to Admin

It should be handled for that temporary period, no drama.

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
Subject: need temp cover access, pls

Hi Madison,

I’m covering for part of the team, so I need temporary access changes for Aarav Kapoor (aarav.kapoor@everfieldhomes.com). Please update Aarav Kapoor at aarav.kapoor@everfieldhomes.com from 18.09.2026 until 30.09.2026.

- Procore: Viewer to Project Manager
- DocuSign: Sender to Admin

This is just for coverage support while things are a bit messy.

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
Subject: Need temp Blackbaud access bump next week

Hi Derek,

Could you please put through a temporary access change for Lina Farouk (lina.farouk@northbrookcharity.com)? I need it for an audit review window, just from 19.09.2026 to 23.09.2026. In Blackbaud I currently have User access and need Manager for those dates only.

Thanks — not urgent urgent, but needed before the 19th.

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

For the record: Sadie Brooks (sadie.brooks@clearwaterrail.com) will be moved in SAP from User to Operations Manager, effective 20/09/2026. This is a permanent change tied to your role change.

Should be reflected shortly. If it looks weird after sync, ping me.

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
Subject: Need Jira/Confluence access bumped

Hi Emma,

Can you change access for Hiro Tanaka (hiro.tanaka@verdantpixel.com)? It&#39;s for an ongoing project need and should be permanent from 06.07.2026.

Need these changes:
- Jira: User to Admin
- Confluence: Viewer to User

Target is also Hiro Tanaka, same address: hiro.tanaka@verdantpixel.com. Thanks — trying to get this sorted a bit quickly.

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
Subject: temp access change while I cover new duties

Hi Daniel,

Need a temporary update for Camila Souza / camila.souza@harborcrestmedia.com. I&#39;m moving into a different role for a couple weeks, so this is just for that coverage window.

Camila Souza
same user: camila.souza@harborcrestmedia.com
from 11/07/2026 to 25/07/2026

Salesforce should go Viewer -&gt; User.
Slack should go User -&gt; Admin.

Please apply it to Camila Souza (camila.souza@harborcrestmedia.com) for that period only. Sorry, bit scrappy email.

Camila</pre></div>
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
Subject: Re: access update confirmed

Hi Jonas,

Approved.

The temporary access request for Jonas Weber (jonas.weber@ivorystreamfinance.com) has been granted for coverage while someone is out. This applies from 09.07.2026 through 19.07.2026.

Access being updated for Jonas Weber at jonas.weber@ivorystreamfinance.com:
- SAP: Viewer to User
- Workday: None to Viewer

Should be reflected shortly. If it looks weird after sync, ping me.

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
Subject: quick one - AWS Console uplift needed

Hi Maya,

Can you sort a temporary access change for Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com)? We need it for incident response only, from 05.07.2026 to 08.07.2026.

Right now AWS Console is ReadOnly, needs to be PowerUser for Liam O&#39;Connor at liam.oconnor@bluehorizonretail.com. That&#39;s the only change.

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
Subject: access for onboarding

Hi Henry,

Please help with access setup for Yuki Nakamura (yuki.nakamura@stoneharborfoods.com) as part of onboarding. This should be permanent starting 13.07.2026.

Requested changes:
- Workday: Viewer to User
- Jira: None to User

The account to update is Yuki Nakamura, yuki.nakamura@stoneharborfoods.com. Appreciate it, and sorry for the plain email.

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
Subject: Re: Ethan access change approved

Hi Grace,

Approved. For Ethan Brooks (ethan.brooks@mapleforgeindustries.com), the temporary uplift is granted from 14.07.2026 through 28.07.2026 to cover the support gap.

Details:
- ServiceNow: Viewer -&gt; User
- Okta: User -&gt; Admin

This was requested by Grace Lee, and I have it tied to grace.lee@mapleforgeindustries.com on my side. Please shout if anything looks off.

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
Subject: Need short-term Power BI access bump

Hi Marcus,

Could you please arrange a temporary change for me, Elena Petrova, tied to elena.petrova@sunspireanalytics.com?

Elena Petrova / elena.petrova@sunspireanalytics.com
same person is the one needing it: Elena Petrova (elena.petrova@sunspireanalytics.com)
for the audit work, just 16/07/2026 to 20/07/2026
Power BI now = Viewer, needed = Contributor

Only for the audit window, not longer. Thanks.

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
Subject: Access update needed for current project

Hi Lucas,

Can you sort a permanent access increase for me starting 18.07.2026? I&#39;m Fatima Zahra, and the account is fatima.zahra@redcanyonmobility.com. Please update Fatima Zahra (fatima.zahra@redcanyonmobility.com) because I need it for the new project work, finally doing more than read-only stuff.

GitHub should go from Read to Write, and Jenkins from Viewer to User. That&#39;s the whole ask, nothing fancy. Thanks.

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
Subject: Re: LIMS supervisor access

Hi Sara,

Done — your request is granted.

Small recap below so we dont cross wires:
Sara Ahmed (sara.ahmed@everdawnbiotech.com) is both the requester and the account being changed. Because of your role change, LIMS will be updated permanently effective 20.07.2026, from User to Supervisor.

If it doesn&#39;t show up right away, give it a bit and try again.

/Mikkel Hansen</pre></div>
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
Subject: Access request for Ioana during temporary cover

Hi Natalie,

Please set up temporary access for Ioana Marin (ioana.marin@clearwaveinsurance.com). I&#39;m Andrei Popescu, sending this on behalf of the assignment she&#39;s covering; my address is andrei.popescu@clearwaveinsurance.com.

Needed period is 21.07.2026 to 10.08.2026 while she handles the temporary assignment. Only one change: Salesforce from Viewer to User.

If you need me to re-send in a cleaner format, happy to, bit rushed today. Thanks,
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
Subject: Need temp admin cover next week

Hi Arjun,

Can you bump my access for coverage while Nina is out? This is for Chloe Martin (chloe.martin@opalridgeventures.com), target user Chloe Martin at chloe.martin@opalridgeventures.com, temporary only from 07.07.2026 to 17.07.2026.

- NetSuite: User to Admin
- Slack: Member to Workspace Admin

Just need enough access to keep things moving during the cover period. Thanks — bit last minute, sorry.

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

Quick update on your request.

Jack Turner (jack.turner@wildpinehospitality.com) asked for temporary Tableau access for project work, for Jack Turner at jack.turner@wildpinehospitality.com, from 22/07/2026 through 31/07/2026.

Current/requested:
Tableau — Viewer to Creator

This request was denied, so no access change will be made for that period. If you still need something, send over a revised ask later.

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
Subject: urgent access lift for incident work

Emily,

Need a temporary increase for the incident response work, pretty urgent. Please update Diego Herrera at diego.herrera@frostlineaero.com from 06.07.2026 to 12.07.2026 only.

Right now I have Azure Portal Reader and need Contributor. In Splunk I&#39;m User and need Power User. Request is from me, Diego Herrera, same email diego.herrera@frostlineaero.com.

Thanks, and sorry for the scramble.

Diego Herrera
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
Subject: Musa account removal for offboarding

Hi Benjamin,

Please action a short offboarding change for Musa Khumalo (musa.khumalo@larkspurdesign.com). I&#39;m sending this as Zanele Dlamini, zanele.dlamini@larkspurdesign.com. The change window is temporary, 23.07.2026 to 24.07.2026.

Need the following done for Musa:
- Google Workspace Admin: Admin to Suspended
- Dropbox Business: User to Removed

That&#39;s all from my side, just want to make sure his access is shut down cleanly.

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
Subject: Re: temporary access approved

Owen,

Approved.

For the audit work, the temporary access change you requested for Owen Price (owen.price@driftstonecapital.com) has been granted for 24.07.2026 through 05.08.2026. This applies to Owen Price at owen.price@driftstonecapital.com.

- SAP: User to Display All
- SharePoint: Member to Owner

We’ll have the access updated for that window only.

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
Subject: HubSpot access bump

Hi Thomas,

Could you please update access for Leila Haddad (leila.haddad@copperleafsystems.com)? I’m Leila Haddad and my role changed, so from 26.07.2026 I need this permanently.

- HubSpot: Viewer -&gt; Editor

Thanks — sorry, bit blunt, just trying to get this sorted.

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

For Luca Romano (luca.romano@oakriverpharma.com), the Veeva change has been granted for the temporary assignment window from 27/07/2026 through 18/08/2026.
Current / requested: Viewer -&gt; User.

This was submitted by Hannah Moore, and I’m replying to your request here. If anything looks off, shout.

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
Subject: need temp access for project work

Hi Ethan,

Can you sort temporary access for Sofia Papadopoulos? That’s me — sofia.papadopoulos@brightmosaictech.com. Please update Sofia Papadopoulos (sofia.papadopoulos@brightmosaictech.com) from 28.07.2026 to 15.08.2026 since I need it for the current project.

GitLab is Reporter -&gt; Developer, and Kubernetes Dashboard is None -&gt; Viewer.

Thanks,
Sofia</pre></div>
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
Subject: Access changes needed

Rachel,

Please set this up for Samuel Mensah (samuel.mensah@mistvalecomms.com). I’m taking on ongoing cover duties, not just for a week or whatever, so from 29.07.2026 this needs to be permanent.

Details:
- Zendesk: Agent -&gt; Admin
- Salesforce: User -&gt; Power User

Target is Samuel Mensah, same email: samuel.mensah@mistvalecomms.com.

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
Subject: Re: CyberArk request approved

Hi Peter,

Your request is granted.

CyberArk access for Peter Evans (peter.evans@rivershadebank.com) has been approved for incident response coverage from 30.07.2026 until 02.08.2026, temporary only.

Access change:
- CyberArk: None -&gt; Privileged User

I have this against the request from Peter Evans. Let me know if the access isn’t visible by later today.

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
Subject: access for my start

Hi David,

Could you set up permanent access for me from 31/07/2026? I’m Mariana Silva (mariana.silva@pineharborlegal.com), and the account to update is Mariana Silva, mariana.silva@pineharborlegal.com, as part of my onboarding.

Need:
- iManage: None to User
- DocuSign: Viewer to Sender

Sorry if this is too blunt, just trying to get ahead before day one.

Mariana Silva</pre></div>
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
Subject: Nina Flores access bump for August project

Hi Laura,

Can you please change Nina Flores&#39; access for a short project run? Target user is Nina Flores (nina.flores@granitemeridian.com). I’m submitting this, Tariq Hussain, from tariq.hussain@granitemeridian.com.

01.08.2026 to 21.08.2026 only.
Asana currently sits at Viewer and needs to be Editor for the project work. Nothing permanent, just while the team is closing out this phase.

Thanks — a bit last minute, I know.

Tariq Hussain</pre></div>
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
Subject: Re: access change approved

Hi Mason,

Approved.

For Mason Bell (mason.bell@solsticegrid.com), requested by Mason Bell at mason.bell@solsticegrid.com, the permanent role-related access change will go in from 02 Aug 2026.

Oracle ERP: User to Approver
Power BI: Viewer to Member

So yes, granted on both items. If anything looks off after sync, shout.

Claire Dubois</pre></div>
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
Subject: short-term file access needed for audit work

Hi Julian,

I need a temporary access change tied to audit support. It’s for me — Noor Al Farsi, noor.alfarsi@quartzharbor.com — and please update Noor Al Farsi (noor.alfarsi@quartzharbor.com) from 03/08/2026 through 17/08/2026.

Details:
- SharePoint: Visitor to Member
- Box: Viewer to Editor

Only for that review window, not ongoing. Sorry, bit scrappy email but wanted to send it before I forgot.

Noor Al Farsi</pre></div>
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
Subject: SAP access approved

Hi Alice,

Your request is granted. For Alice Johnson (alice.johnson@embercoastshipping.com), submitted by Alice Johnson at alice.johnson@embercoastshipping.com, SAP will be updated from Display to User for coverage while someone is out.

Timing is temporary only: 04.08.2026 through 12.08.2026.

Should be all set shortly.

Miguel Santos</pre></div>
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
Subject: quick access bump for my cover stint

Hi George,

I need my own access raised while I’m covering a short assignment from 05.08.2026 to 14.08.2026. Please update Ines Ferreira (ines.ferreira@stellarbloom.com): in Figma, Viewer to Editor; in Miro, Member to Admin. If it helps, target is also Ines Ferreira, same email, ines.ferreira@stellarbloom.com.

thx,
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
Subject: access change needed for analytics work

Hi Samantha,

Could you sort this for me, permanently from 06.08.2026 onward?

Kofi Boateng
kofi.boateng@highmeadowlabs.com
for Kofi Boateng (kofi.boateng@highmeadowlabs.com)

Need the higher access because I’m now doing hands-on project work instead of just reading outputs. Databricks should go from Viewer to User, and Snowflake from Reader to Analyst. The account to update is Kofi Boateng, kofi.boateng@highmeadowlabs.com.

Cheers,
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
Subject: Re: ServiceNow admin request for Ava

Hi Cole,

I checked the request from Cole Harris regarding Ava Mitchell (ava.mitchell@brookstoneaviation.com). The request is denied.

Details: temporary coverage period was 07.08.2026 through 27.08.2026; ServiceNow change asked for User to Admin; target account remains Ava Mitchell, ava.mitchell@brookstoneaviation.com.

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
Subject: Workday access update

Hi Logan,

Can you change my Workday access permanently starting 08.08.2026? I’ve moved into a different role and need the HR Partner level instead of User. Please update Rina Das at rina.das@northstarcivic.com; the target account is Rina Das, rina.das@northstarcivic.com.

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
Subject: Adobe admin access while I cover

Hi Mia,

Need a temp change while I’m backing someone up, 09.08.2026 to 24.08.2026. Please switch Tomasz Zielinski (tomasz.zielinski@velvetoakstudio.com) in Adobe Admin Console from User to Admin. The account to update is Tomasz Zielinski, tomasz.zielinski@velvetoakstudio.com. Bit last-minute, sorry.

Thanks,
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
Subject: Re: access update approved

Hi Ryan,

Approved. For Ryan Cooper (ryan.cooper@ironcedarworks.com), temporary access is granted from 10.08.2026 to 20.08.2026 for the project work.
- GitHub: Read -&gt; Maintain
- AWS Console: Billing -&gt; AdministratorAccess

Please use it only for what you asked, and it should roll back after 20.08.2026.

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
Subject: access change needed for Vlad

Hi Nathan,

Need your help with a short offboarding step for Vlad Georgescu (vlad.georgescu@seabrighttextiles.com). I&#39;m Ana Ionescu, ana.ionescu@seabrighttextiles.com, and this change should only be in place from 11/08/2026 to 13/08/2026.

Please set:
Vlad Georgescu / ERPNext / User -&gt; Disabled
Vlad Georgescu / Google Workspace / User -&gt; Suspended

Just temporary while we finish the handover bits. Thanks.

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
Subject: your setup is approved

Sienna,

Your onboarding access was granted, permanent from 12 Aug 2026. For Sienna Ward (sienna.ward@cobalttrail.com): Jira goes from Viewer to User, and Confluence goes from None to User.

All set on my side. If something looks weird after sync, ping me.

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
Subject: quick access request for audit work

Hi Aaron,

Can you change my Salesforce access for an audit review? It&#39;s for Gabriela Rojas (gabriela.rojas@amberfieldrealty.com), temporary only, from 13.08.2026 through 28.08.2026.

Details:
- Salesforce: User -&gt; Report Admin

Need it just to pull and manage the reporting side during the audit window, nothing fancy. Gracias,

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
Subject: need elevated access for incident

Rebecca,

Requesting temporary elevation for Bilal Sheikh (bilal.sheikh@meadowglenmotors.com) because we&#39;re handling an active security incident. Please cover 14.08.2026 to 18.08.2026.
- CrowdStrike: Read -&gt; Responder
- Azure Portal: Reader -&gt; Security Admin

Target user is Bilal Sheikh, same account bilal.sheikh@meadowglenmotors.com. Sorry, bit rushed here.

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

Approved. Your Opera PMS access for Connor James (connor.james@crystalharborhotels.com) will be changed from User to Supervisor, effective 15.08.2026, on a permanent basis, reflecting your move into the new role.

If anything looks off after the change, ping me.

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
Subject: Need temporary access bump for curriculum project

Hi Jason,

Could you help with a short-term access change for me, Adjoa Mensima? My email is adjoa.mensima@silverbrooklearning.com, and the same update should be applied to Adjoa Mensima (adjoa.mensima@silverbrooklearning.com).

16.08.2026 to 29.08.2026 only.
Moodle: Teacher to Manager
Google Drive: Commenter to Editor

This is for a project sprint with the curriculum ops group, so I need a bit more room to manage files and course setup during that window. Not forever, just those dates.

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
Subject: Zendesk coverage access - approved

Eli,

Your temporary Zendesk upgrade is approved for coverage while the team is stretched. For Eli Turner (eli.turner@ridgefluent.com), access will move from Light Agent to Agent from 17/08/2026 through 06/09/2026.

Should be live by start of that period, give or take a little sync delay.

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
Subject: access request for Nadia while she covers finance tasks

Hi Adam,

Please can you set up a temporary change for Nadia Rahman (nadia.rahman@skylineroasters.com). She is taking on a short assignment with the finance side, so she needs NetSuite moved from Viewer to User from 18.08.2026 until 08.09.2026.

I’m submitting this as Farah Rahman, from farah.rahman@skylineroasters.com. If there&#39;s a form I missed, sorry, send it over and I’ll sort it.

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
Subject: Permanent access change request

Hi Olivia,

I need my access updated due to my role changing in procurement. For Pavel Novik (pavel.novik@harvestmoonagri.com), please make the following permanent from 19.08.2026:

- SAP: Display to Purchasing User
- Power BI: Viewer to Contributor

I’m Pavel Novik, sending from pavel.novik@harvestmoonagri.com. Same person is the target here as well, just to avoid mixups.

Best,
Pavel</pre></div>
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
