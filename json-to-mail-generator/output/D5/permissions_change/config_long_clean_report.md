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
| `e_length` | `5` |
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
Subject: Temporary access increase needed for July project work

Hi Sophie,

Could you please help with a temporary access change for me? I’m Amina El Idrissi, and I’m writing to request elevated permissions tied to a project deliverable window we have in July. The access is for Amina El Idrissi (amina.elidrissi@northquaylabs.com), and I’ll need it only for the period from 07.07.2026 through 22.07.2026.

The reason is straightforward: I’m covering several repository and workflow tasks directly for the project during that span, and my current permissions are a bit too limited for the work that has to be completed without handoffs.

Requested changes:
- GitLab: currently User, requested Maintainer
- Jira: currently Viewer, requested User

I’m the requester as well as the person the change applies to, so there isn’t a separate employee involved here. If it helps your review, the target remains Amina El Idrissi at amina.elidrissi@northquaylabs.com, with no need for the higher rights after 22.07.2026.

Please let me know if you need a manager confirmation or anything else from my side before processing.

Best regards,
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
Subject: Request for permanent ServiceNow access update

Hi Priya,

Please can you review a permanent access adjustment for Mateo Alvarez. Details below for the same user, Mateo Alvarez (mateo.alvarez@cedarbridgeenergy.com), as both requester and the person needing the change.

Name: Mateo Alvarez
Email: mateo.alvarez@cedarbridgeenergy.com
Applies to: Mateo Alvarez, mateo.alvarez@cedarbridgeenergy.com
Effective from: 10.07.2026
Duration: permanent
Reason: I’m taking on ongoing coverage support duties, so I need to work items directly rather than just monitor them.

System change needed:
- ServiceNow: Viewer to User

At the moment I can only view records, which is enough for visibility but not for day-to-day queue coverage. Since this support responsibility is becoming part of my standing remit, I’m asking for the update on a permanent basis starting 10.07.2026.

If there’s a form or approval trail you want attached first, I can send that across.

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
Subject: Access request approved for Salesforce and Workday

Hello Lucia,

Your access change request has been granted.

This confirmation relates to Lucia Bianchi (lucia.bianchi@auroraforge.io), and the approved updates will be applied for Lucia Bianchi, lucia.bianchi@auroraforge.io, on a permanent basis effective 12.07.2026. The request was reviewed in light of your role change, and the permissions listed below are approved as requested.

Approved changes:
- Salesforce: from User to Admin
- Workday: from Viewer to User

There is no end date associated with this update since it is being processed as a permanent change tied to your new responsibilities. Please allow the standard provisioning window for the changes to appear across both platforms. If one system reflects the update before the other, that can happen depending on sync timing.

For completeness, the original requester on this item was Lucia Bianchi, and the request came through under lucia.bianchi@auroraforge.io.

If anything looks off once the access is live, reply directly and we can verify the profile settings.

Best,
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
Subject: Access request for Thabo during temporary assignment

Hi Oliver,

I need to request SAP access for a colleague who is moving onto a temporary assignment with our team.

The requester is Nandi Okafor, and I’m raising this for Thabo Mbeki (thabo.mbeki@silvermeadowhealth.com). For the assignment period, from 08.07.2026 to 04.08.2026, Thabo will need enough access to work in the system directly rather than rely on others to enter items on his behalf.

At present, Thabo Mbeki has no SAP access at all, so the requested change is:
- SAP: None to User

This is only needed for the duration of the temporary placement, not beyond 04.08.2026. The request is coming from me, Nandi Okafor, and if you need the employee reference again the requester contact is nandi.okafor@silvermeadowhealth.com.

I’d appreciate it if you could take a look when you have a moment. Happy to send any assignment note if your side needs one before making the update.

Kind regards,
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
Subject: Re: ServiceNow admin access request approved

Hi Noah,

Approved — your temporary ServiceNow access increase has been granted.

A few details so you have it in one place:
- Requester: Noah Wilson, noah.wilson@glacierpathlogistics.com
- Applies to: Noah Wilson (noah.wilson@glacierpathlogistics.com)
- Reason: the access is being provided to support the audit work currently in scope
- Start: 15.07.2026
- End: 30.07.2026

System update confirmed:
- ServiceNow: current access User, approved change to Admin

This is set up as a temporary elevation only, so the higher level should remain in place through 30.07.2026 and then roll off afterward in line with the request window. If you do not see the admin functions right away, give it a little time and sign out/in once.

Please keep usage limited to the audit-related tasks for which the request was submitted.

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

I’ve reviewed your access change request and it has been approved.

For Dylan Ross (dylan.ross@bluestonetel.com), the temporary elevation is granted to support the current project work. The approved window is from 20.08.2026 through 22.09.2026.

The changes are as follows:
- Jira: move from User to Project Admin
- Bitbucket: move from Read to Write

This approval is only for the period noted above, after which the access should be reverted unless a follow-up extension is submitted. If anything in the scope changes before 22.09.2026, please send me a note so we can adjust it properly and keep the record aligned.

Also, just to keep the trail clean, this was submitted by you directly, Dylan Ross, and I’m responding back on that basis. If the platform updates do not appear right away, give it a little time and then check again.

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
Subject: New starter access setup request

Hi Kevin,

Could you please help with my setup as I’m getting onboarded into the team?

Luciana Pereira
luciana.pereira@redmaplecare.com
same user to be updated: Luciana Pereira (luciana.pereira@redmaplecare.com)
start date: 21/08/2026
this should be permanent

Access needed:
- Workday: currently None, please change to User
- ServiceNow: currently Viewer, please change to Requester

I’m trying to make sure everything is in place before I begin using the standard HR and support workflows day to day. If you need me to raise this somewhere else first, let me know, but I thought it would be quickest to send it directly.

Thank you,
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
Subject: Temporary SharePoint owner access for audit work

Hi Brooke,

I need a temporary change to my SharePoint permissions for an upcoming audit exercise.

Please update Tendai Moyo (tendai.moyo@winterbaymarine.com) from Member to Site Owner on SharePoint for the audit window only. The access is needed from 22.08.2026 until 01.09.2026, after that it can be removed again.

The reason is pretty straightforward: I’ll be coordinating document control and audit evidence collection, and I need owner-level rights during that short period so I can manage folders, permissions, and related site content without having to bounce every small change back to someone else. This is only for that requirement and not meant as a standing change.

If you’d like me to send any supporting note from the compliance side, I can do that, but hopefully this is enough to get it moving.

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
Subject: Re: Incident access request approved

Hi Wyatt,

Your temporary elevated access has been granted for the incident response work.

Details below:
- User covered: Wyatt Foster (wyatt.foster@primecircuit.com)
- Access period: 23.08.2026 to 25.08.2026
- AWS Console: ReadOnly to SecurityAudit
- PagerDuty: User to Admin

This is approved specifically to support the active response and review activities during that short window. Once the period ends on 25.08.2026, the elevated rights should be removed in line with the normal process.

I’m noting clearly that this decision is approved, so you can proceed with the work as needed inside the authorized timeframe. If you run into any issue seeing the new roles, wait a little for propagation and then try again; if it still looks off, reply here.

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
Subject: Temporary Xero access change request for coverage

Hi Lily,

I’m writing to request a temporary access increase while I cover part of the finance workload.

Karim Ben Youssef (karim.benyoussef@goldenheath.com) is the user who needs the update, and in this case that’s me. I need the change in place from 24.08.2026 to 09.09.2026 only, because I’m providing support coverage during that period and will need the broader permissions to handle the tasks that normally sit with the regular owner.

Requested change:
- Xero: from Standard to Advisor

The temporary Advisor level is needed so I can step in properly rather than keep interrupting someone else for each action. Once the coverage window ends on 09.09.2026, the higher access can be rolled back.

If there’s a preferred form behind this, happy to do it, but I wanted to get the request over to you now so there isn’t a delay when the handover starts.

Many thanks,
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
Subject: Re: Access change approved for late August coverage

Hi Jordan,

I’ve reviewed your access change request and it has been approved.

For Jordan Perry (jordan.perry@echofieldsecurity.com), the temporary access adjustments will be in place from 25.08.2026 through 14.09.2026 to support the project work you outlined.

The approved changes are:
- Splunk: from User to Admin
- ServiceNow: from Viewer to User

Please note this is a temporary elevation only, starting on 25.08.2026 and ending on 14.09.2026. After that window, access should revert to the prior levels unless a follow-up request is submitted and separately reviewed.

If anything in the setup looks off once the updates are applied, reply here and I’ll have it checked. Otherwise, you’re good to proceed for the project period.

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
Subject: Access request for Jae while she covers the campaign handoff

Hi Sean,

Could you please help with a temporary access update for Jae Park? She’ll be taking on a short assignment during the handoff period, and she needs a bit more room in the tools than she has today.

A quick summary below:
Jae Park - jae.park@hollowcreekstudio.com
Requested by Mina Park - mina.park@hollowcreekstudio.com
Start: 26.08.2026
End: 10.09.2026
Duration: temporary, just for this assignment

Access changes needed:
- In Figma, move Jae from Viewer to Editor
- In Adobe Experience Manager, move Jae from Author to Admin

This is only to cover the temporary assignment window from 26.08.2026 to 10.09.2026, not an ongoing change. If you need anything else from me before processing it, just let me know and I’ll send it over.

Thanks very much,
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
Subject: Permanent access update request for AutoCAD Vault

Hi Victoria,

I’m writing to request a permanent access change tied to my role change effective 27.08.2026.

As part of the new responsibilities I’m taking on, I need expanded permissions in AutoCAD Vault beyond what I currently have. The access should be updated for Aleksandar Petrov, and the account to change is aleksandar.petrov@brookvaleinfra.com. For completeness, the target is also Aleksandar Petrov at aleksandar.petrov@brookvaleinfra.com.

Right now my level in AutoCAD Vault is Editor, and I’m requesting Manager access instead. This is meant to be a permanent change beginning 27.08.2026, not a temporary elevation.

I’ve held off asking until the new reporting line and responsibilities were formally confirmed, which they now are. If there’s a standard approval note you need attached because of the role transition, I can send that over, but I wanted to get the request in front of you today so it doesn’t slow down the next phase of work.

Thanks for taking a look.

Regards,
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

I’ve completed the review of your request.

The requested temporary SAP change for Tyler Bennett (tyler.bennett@silverquarrymining.com) has been denied.

Details:
- System: SAP
- Requested change: User to Audit Display
- Requested period: 28.08.2026 to 30.08.2026
- Purpose noted: support for an audit requirement

At this point no access update will be applied, so your current SAP level remains User. If you still need a review later, please submit a new request through the usual route and we can look at it again in context.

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
Subject: Request for permanent marketing platform access update

Hi Evan,

I’d like to request a permanent access update for my account starting 29.08.2026, based on the needs of the current project work I’m handling across marketing operations and reporting.

The change is for Valentina Cruz, valentina.cruz@pinecrestliving.com. Please apply the update to Valentina Cruz at valentina.cruz@pinecrestliving.com.

What I need is the following:
- HubSpot: currently Viewer, requested Super Admin
- Google Analytics: currently Analyst, requested Editor

This should be treated as a permanent change effective 29.08.2026 rather than a short-term elevation. The additional access is needed so I can manage the work directly instead of routing routine updates and configuration changes through other people every time something small comes up.

I know HubSpot access at that level is more sensitive than a standard change, so if you need manager confirmation in a separate step that’s fine. I mainly wanted to make sure the request is logged with the exact levels above and the correct start date.

Appreciate your help on this.

Best,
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
Subject: Temporary Oracle ERP access increase for coverage

Hi Megan,

I need to request a temporary change to my Oracle ERP access so I can cover the approval admin work while the team is short-handed. The access is for Omar Khalil, and the account is omar.khalil@ashgroveholdings.com. Please note the target user is Omar Khalil (omar.khalil@ashgroveholdings.com).

The dates I need this for are 30.08.2026 through 11.09.2026 only, after which my access can revert back.

Current/requested change:
- Oracle ERP: currently Approver, requested Admin

This is strictly for coverage support during that period so I can handle escalations and keep the queue moving without delays.

If you need manager confirmation or anything else before processing it, let me know and I can send it over.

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

Your access change request has been approved and will be processed as a permanent update effective 31.08.2026.

For our records, you are both the requester and the account holder on this change: Caleb Murphy, caleb.murphy@brightforgeauto.com. This confirmation also applies to Caleb Murphy (caleb.murphy@brightforgeauto.com).

Details below:
- SAP: changing from User to Plant Supervisor
- Power BI: changing from Viewer to Admin

The approval reflects your move into the new role, so both permissions have been granted on a permanent basis rather than as a timed exception.

Please allow the normal sync window for the changes to appear everywhere. If one system updates before the other, that is expected for a bit.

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
Subject: Access setup request for my onboarding

Hi Brandon,

Could you please help with my initial access setup as part of onboarding? I am Priyanka Bose, and my email is priyanka.bose@tidewaterbooks.com. The account to be updated is Priyanka Bose (priyanka.bose@tidewaterbooks.com).

I start on 01/09/2026, and these should be set up as permanent permissions rather than temporary access.

What I need:

Priyanka Bose / priyanka.bose@tidewaterbooks.com
Start date: 01/09/2026
Duration: permanent

System changes
- Shopify Admin: Viewer to Staff
- Zendesk: None to Agent

These are the standard tools my role will use day to day, so getting them in place from my start date would be really helpful. If there is a form I missed, happy to fill it out, but I wanted to send the request directly so nothing slips.

Thank you,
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
Subject: Re: Sophia Reed access request - approved

Hi Isaac,

Approved.

The temporary access change for Sophia Reed has been granted for the assignment period you requested. This is for Sophia Reed (sophia.reed@cinderpath.ai), submitted by Isaac Ward, isaac.ward@cinderpath.ai.

Details:
- Databricks: Viewer to Workspace Admin
- Effective from 02.09.2026 to 22.09.2026
- Reason: support for the temporary assignment

Once that period ends, the elevated permission should be removed and the account can return to its prior level unless a new request comes through.

Please have Sophia check access after provisioning lands. If anything looks off, reply on this note and we can review.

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
Subject: Urgent temporary access request for incident coverage

Hi Erin,

I&#39;m writing to request temporary elevated access tied to an active incident response effort. The request is for me, Jamal Abdi, and my account is jamal.abdi@northharborclinic.com. Please update Jamal Abdi (jamal.abdi@northharborclinic.com) if this can be arranged.

I only need the change for 03.09.2026 through 05.09.2026 while we work through the issue. After 05.09.2026, the extra access should no longer be needed.

Requested changes:
- Epic: currently Viewer, requested Clinical User
- Okta: currently User, requested Admin

The reason is operational incident handling. I need enough access to investigate, coordinate fixes, and complete the necessary actions without waiting on handoffs for each step. I realize both systems are sensitive, so I want to be clear that this is intended as a short-term exception for the response window only.

If there is any approval chain you want attached before moving it forward, send me the list and I’ll get it sorted quickly.

Thank you,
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
Subject: Temporary access adjustment request for September project work

Hi Trevor,

I’m writing to request a temporary access change for an upcoming stretch of project work I’m covering in the operations stream. The requester is Lucie Bernard, and the access should be applied to Lucie Bernard at lucie.bernard@meadowcresttravel.com. I’ll need the higher permissions only for the project window, from 04.09.2026 through 24.09.2026.

Could you please review the following changes:

- Amadeus: currently User, requested Supervisor
- Salesforce: currently Viewer, requested User

This is tied to a specific project need rather than a permanent role update. During that period I’ll be handling work that normally sits a bit above my usual day-to-day access, especially around booking exceptions and follow-up coordination in CRM, so the temporary uplift should cover what’s needed and no more.

If there’s a formality I’ve missed on this one, I’m happy to send anything else over, but I wanted to get the request in early so there’s enough lead time before 04.09.2026.

Thanks for taking a look.

Best regards,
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
Subject: Re: Google Ads access change approved

Hi Hailey,

Your temporary access request has been granted.

A quick summary below for the record:
Hailey Scott will receive the update for Hailey Scott at hailey.scott@redwillowmedia.com.
Request submitted by Hailey Scott.
Coverage support period: 05.09.2026 to 10.09.2026.
System affected: Google Ads.
Current level: Standard.
Approved level: Admin.

This approval is only for the temporary coverage window noted above, so the elevated permission is being treated as time-bound rather than ongoing. If anything looks off once the change is visible on your side, send me a note and I’ll check with the platform admin.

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
Subject: Request for temporary Dropbox Business admin access

Hello Colin,

Could you please help with a temporary permissions change for me? I’m the requester, Sadia Noor, and the change is also for Sadia Noor at sadia.noor@ivorypeakdesign.com.

We have an audit coming up, and I need a higher level of access for the review period so I can manage the workspace settings and respond quickly if anything is requested by compliance. Specifically, in Dropbox Business I currently have Editor access and need Team Admin access from 06.09.2026 until 16.09.2026 only.

I’m not asking for this as a permanent change, just for the audit window. Once that wraps, my normal access can remain as it is.

If there’s anything else you need attached before you process it, let me know and I’ll send it over.

Kind regards,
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
Subject: Access update approved for LIMS and Veeva

Hi Ruby,

This is to confirm that your access change has been approved and will be set up as a permanent update starting 07.09.2026.

Details:
- For Ruby Bennett at ruby.bennett@seastonebio.com
- Requested by Ruby Bennett
- Reason: this aligns with your role change
- LIMS: current access Analyst, approved change to Lab Manager
- Veeva: current access User, approved change to Admin

So, to be clear, the request is granted in full for both systems above. Because this is tied to your new role rather than short-term coverage, the change is being treated as ongoing rather than temporary.

Please allow a little time for the updates to appear everywhere consistently. If one application reflects the new rights before the other, that can happen briefly while provisioning finishes.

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
Subject: Permanent access request tied to new project responsibilities

Hi Ian,

I’d like to request a permanent permissions update connected to a change in the scope of work I’m covering on the advisory side. The requester is Marisol Vega, and the access changes should be made for Marisol Vega at marisol.vega@crestpointadvisors.com, effective 08.09.2026.

This is being requested because of an ongoing project need, not as a temporary backfill. I’m taking on a broader share of client pipeline management and document execution oversight, so my current permissions are starting to be a bit limiting.

The changes I need are:

- Salesforce: move from User to Manager
- DocuSign: move from Sender to Admin

Since the need is expected to continue, I’m asking for these updates on a permanent basis starting 08.09.2026. There isn’t an end date associated with it.

If you want me to route this through any additional approval step, that’s fine, but I wanted to send the full request with the exact levels needed so it’s easy to review.

Thank you,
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
Subject: Temporary SAP access update for Laleh Hosseini

Hi Paige,

I’d like to request a temporary access change for Laleh Hosseini. She will be covering a short-term assignment with the shipping team, and she needs a higher level of access for that period so she can handle the day-to-day coordination work without delays.

For reference, the target user is Laleh Hosseini, laleh.hosseini@stonebridgecargo.com. I’m submitting this as Amir Hosseini, and if you need to tie it back to the request, my address is amir.hosseini@stonebridgecargo.com.

Could you please arrange the following in SAP:
- current access: Display
- requested access: Shipping Coordinator

This change is only needed temporarily, from 09.09.2026 through 29.09.2026. After that window, her access can return to the usual level unless you hear otherwise from us.

I appreciate your help with this. Please let me know if you need manager confirmation or anything else to process it.

Best regards,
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
Subject: Access approved for SCADA Portal

Hello Gavin,

Your request has been approved.

Please see the confirmed details below:

Gavin Hughes will be updated under gavin.hughes@aurorapointenergy.com.
Reason for the change: support for incident response work.
Access period: temporary, from 10.09.2026 to 12.09.2026.

System update:
- SCADA Portal
- current level: Viewer
- approved level: Operator

The access adjustment will be applied for the requested window only. If you still need elevated rights after 12.09.2026, send a fresh request and we can review it.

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
Subject: Request for temporary NetSuite administrator access

Hi Justin,

I’m writing to ask for a temporary change to my NetSuite access while I cover additional responsibilities for the team. We’re short on coverage for part of the month, and I need the broader permissions to keep approvals, corrections, and user support moving while the regular owner is away.

The account to update is mine: Elif Demir, elif.demir@harborlinen.com. Please also note this request concerns Elif Demir at elif.demir@harborlinen.com, since I’m both the requester and the person needing the change.

In NetSuite, my current level is User, and I’m requesting Administrator access.

This should be temporary only, starting 11.09.2026 and ending 26.09.2026. I don’t need the elevated access beyond that period.

If there’s a form or manager note you want attached before you action it, I can send it over quickly. Thanks in advance for taking a look.

Best,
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
Subject: Re: iManage access request approved

Hi Micah,

This is confirmed: your temporary access request has been granted.

Details for the update:
- user: Micah Coleman
- email on the account: micah.coleman@clearforgelegal.com
- business need: support for the audit review now underway
- timing: 12.09.2026 through 18.09.2026 only

Approved change:
- iManage
- current access: User
- new access during the approved period: Records Manager

Once the audit window closes on 18.09.2026, the elevated permissions should expire and your access should revert in line with the temporary approval. If anything looks off once the change lands, reply to this note and I’ll check it from my side.

Kind regards,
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
Subject: Permanent access change request following role transition

Hello Zoe,

I’m reaching out to request a permanent update to my access following a role change. I’ve moved into a team lead position, so my current permissions no longer line up with the responsibilities I’m expected to handle on an ongoing basis.

The user account to be updated is Ibrahim Diallo, ibrahim.diallo@pinegroveworks.com. This request is also being submitted by Ibrahim Diallo, and the same address, ibrahim.diallo@pinegroveworks.com, is the one tied to the access.

Please update the following effective 13.09.2026, on a permanent basis:

- SAP: current access is User, requested access is Team Lead
- SharePoint: current access is Member, requested access is Owner

There is no end date for this change, as it is meant to reflect the new role going forward rather than a short coverage need.

If you need the manager approval note or the org update before making the change, I can send that across. Thank you for your help getting this aligned.

Best regards,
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
Subject: Access setup request for my start on 14/09/2026

Hi Patrick,

I’m reaching out to request the remaining access I need as part of my onboarding at Cedarwave Foods. I’m the requester here, Hana Kim, and this is also for me as the access target: Hana Kim (hana.kim@cedarwavefoods.com). My own contact is hana.kim@cedarwavefoods.com in case you need it tied back to the setup note.

The change should be effective from 14.09.2026 and it is intended to be permanent rather than just for a short assignment.

Could you please arrange the following updates?

- Workday: currently I have no access, and I need User access.
- SAP: I currently have Display access, and I need that changed to User.

I’m still getting my accounts aligned with the standard setup for the role, so I’d appreciate your help getting this in place. If there’s a form or any manager confirmation you want attached, I can send that over pretty quickly.

Thanks very much,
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
Subject: Re: Access change approved for MES Portal and Power BI

Hi Blake,

This is confirmed and approved.

For your request, Blake Turner (blake.turner@ironwillowmanufacturing.com), the access changes for Blake Turner, at blake.turner@ironwillowmanufacturing.com, have been granted to support the project work you noted. The temporary access window will run from 15.09.2026 through 05.10.2026.

Details below:

Blake Turner / blake.turner@ironwillowmanufacturing.com
Temporary access dates: 15.09.2026 to 05.10.2026
Purpose: additional access needed for project activity

Approved changes:
- MES Portal: from User to Supervisor
- Power BI: from Viewer to Contributor

The updates should be reflected shortly through the normal provisioning cycle. If anything still looks unchanged after that, reply back and I’ll check the queue from our side.

Best regards,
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
Subject: Temporary Tableau access request

Hi Faith,

Could you help with a temporary access adjustment for me? I’m Nikolai Ivanov, and the request is for Nikolai Ivanov (nikolai.ivanov@suncrestventures.com). You can also match it to my contact, nikolai.ivanov@suncrestventures.com.

I need the change because of project work coming up, and I only need it for a limited period: from 16.09.2026 through 06.10.2026.

At the moment, my Tableau access is Viewer. I’m asking for that to be raised to Creator for the duration above so I can build and revise the material directly rather than routing every update through someone else.

If there’s anything else required before you process it, please let me know and I’ll send it across.

Kind regards,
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
Subject: Granted: Jira admin access for Celeste Gray

Hi Tristan,

Your request has been granted.

We’ve approved the temporary access change you submitted, Tristan Gray (tristan.gray@mistyshorelabs.com), for Celeste Gray at celeste.gray@mistyshorelabs.com. This is being provided for the temporary assignment you referenced.

Details:
- Access period: 17.09.2026 to 07.10.2026
- Application: Jira
- Current level: User
- Approved level: Admin

The adjustment is approved specifically for that temporary window and should be applied accordingly. If Celeste does not see the updated Jira permissions once the change completes, just reply to this email and I can have the provisioning record checked.

Thanks,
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
Subject: Request for temporary elevated access during coverage period

Hi Madison,

I need to request temporary expanded access while I’m covering for part of the team later this month. I’m Aarav Kapoor, and this request is for me as well, Aarav Kapoor (aarav.kapoor@everfieldhomes.com). My contact for the request is aarav.kapoor@everfieldhomes.com.

The support coverage runs from 18.09.2026 through 30.09.2026, so the higher access is only needed for that period.

The changes I’m asking for are:

- Procore: I currently have Viewer access and need Project Manager access.
- DocuSign: I currently have Sender access and need Admin access.

This is strictly to handle coverage responsibilities while others are out and to keep approvals and project admin work moving without delays. Once the period ends, the temporary elevation can roll off in line with the standard process.

Please let me know if you need manager confirmation or anything else attached before you action it.

Thank you,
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

Could you please review a temporary access change for Lina Farouk? I’m writing as the requester for my own account, lina.farouk@northbrookcharity.com, because I need the higher level during our audit work next week.

The account to be updated is Lina Farouk (lina.farouk@northbrookcharity.com). This is needed to meet an audit requirement and to let me complete the manager-side checks and approvals that won’t be available with my current setup.

A quick summary below:
- Blackbaud: currently User, requested Manager
- Access period: from 19.09.2026 through 23.09.2026
- Duration: temporary only

If there is any formality I’ve missed, happy to send it over, but ideally I’d like to have this lined up before the audit sessions begin. Please let me know if you need anything else from me to process it.

Many thanks,
Lina Farouk
Development Operations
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

As confirmed, this is for Sadie Brooks (sadie.brooks@clearwaterrail.com), requested by Sadie Brooks, and it will be set up as a permanent change effective 20.09.2026. The update reflects your role change, so in SAP your access will move from User to Operations Manager.

For reference, the requester on the record is Sadie Brooks and the contact tied to it is sadie.brooks@clearwaterrail.com. No further action is needed from you right now; the permissions update will be applied accordingly. If something looks off once it is live, just reply here and we can check it.

Best,
Diego Mendez
Enterprise Applications
Diego.Mendez@clearwaterrail.com</pre></div>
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

I hope you&#39;re well. I&#39;m writing to request an access change for Hiro Tanaka (hiro.tanaka@verdantpixel.com) as I’ve taken on additional ownership for the current delivery workstream and need broader rights to support the team properly going forward. This is for a continuing project need rather than a short-term exception, so I’m asking for the change to be permanent effective 06.07.2026.

For completeness, the account to be updated is also Hiro Tanaka (hiro.tanaka@verdantpixel.com).

Could you please arrange the following adjustments:

- Jira: currently User, requested Admin
- Confluence: currently Viewer, requested User

The Jira change is needed so I can manage project settings, workflows, and admin-level configuration without having to route every small update through someone else. For Confluence, moving from Viewer to User would allow me to maintain documentation directly instead of relying on others to publish edits.

If you need any manager confirmation or an internal form from my side, I can send it over quickly.

Best regards,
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
Subject: Temporary access request during role transition

Hi Daniel,

Could you help with a temporary permissions update for Camila Souza (camila.souza@harborcrestmedia.com)? I’m moving into a different set of responsibilities for the next two weeks, and I need the extra access only for that coverage period.

A quick summary below:
Camila Souza
camila.souza@harborcrestmedia.com
Access window: 11/07/2026 to 25/07/2026
Duration: temporary only
Reason: short-term role change while I cover the new function

Requested changes:
- Salesforce: Viewer to User
- Slack: User to Admin

The Salesforce change will let me update records directly rather than just review them, and the Slack change is needed so I can manage channels and membership while handling the temporary team coordination work. Once 25/07/2026 passes, the elevated access can be rolled back.

Please let me know if you want approval from my manager attached before you process it.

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
Subject: Re: Access request approved

Hi Jonas,

Your request has been approved.

We will proceed with the temporary access updates for Jonas Weber (jonas.weber@ivorystreamfinance.com) to support coverage while the team is being backed up. The approved access period is from 09.07.2026 through 19.07.2026, after which the account should revert in line with the original setup.

Details of the approved changes are below:

- SAP: current level Viewer, approved to User
- Workday: current level None, approved to Viewer

This approval applies to the account for Jonas Weber (jonas.weber@ivorystreamfinance.com) only and only for the dates noted above. If you find that anything is missing once the update has been completed, reply to this message and I’ll check with the access team.

Please allow a little processing time on the backend, but the request itself is granted.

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
Subject: Urgent temporary AWS Console access request

Hi Maya,

I need a temporary uplift on my AWS Console access for an incident investigation that the ops side is actively working through. Please update Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com) for the period 05.07.2026 to 08.07.2026 only; this is not intended to be kept in place after the incident work is finished.

At the moment, Liam O&#39;Connor (liam.oconnor@bluehorizonretail.com) has ReadOnly access in AWS Console, and I’m requesting PowerUser for that limited window so I can assist with remediation actions directly instead of just reviewing logs and configurations. The need is tied specifically to incident response, so a temporary change is all that’s required.

I know this is a higher level than usual, but it should help us move faster while the issue is still open. If there’s any standard approval trail you want me to complete in parallel, send it over and I’ll turn it around right away.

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
Subject: New starter access request for Workday and Jira

Hi Henry,

I’m sending through an access request for Yuki Nakamura (yuki.nakamura@stoneharborfoods.com). This is for my own account as part of onboarding, and the changes should be set up as permanent from 13 July 2026.

Please update Yuki Nakamura (yuki.nakamura@stoneharborfoods.com) with the following:

- Workday: currently Viewer, requested User
- Jira: currently None, requested User

The Workday update would let me handle the day-to-day tasks expected in my role rather than staying read-only, and Jira access is needed so I can actually join the project workflow, pick up tickets, and collaborate with the rest of the team from the start. Since this is tied to joining the role properly, there’s no planned end date for either change.

If there’s an onboarding checklist item or approval note I’ve missed, happy to provide it. Otherwise, please process when convenient.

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

I’ve reviewed your access change request and it has been approved.

For the record, the request came from Grace Lee, and the access changes are for Ethan Brooks (ethan.brooks@mapleforgeindustries.com). I’m noting your contact as grace.lee@mapleforgeindustries.com in the request trail as well.

The approved access is temporary to provide coverage while the team is supported during the stated period. The access window will run from 14.07.2026 through 28.07.2026, after which the elevated permissions should roll back through the normal process.

Approved changes:
- ServiceNow: Viewer to User
- Okta: User to Admin

Please make sure Ethan Brooks is aware that the Okta elevation is limited to the above dates and should be used only for the support coverage need discussed.

If anything needs correcting before the change is applied, send me a note today and I can amend it before provisioning closes.

Best,
Rafael Costa
Identity &amp; Access Administration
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
Subject: Temporary Power BI access needed for audit review

Hi Marcus,

Could you please arrange a temporary access change for me? I’m Elena Petrova, and I’m sending this request on my own behalf because I need a higher level in Power BI to complete an audit review that is scheduled for next week.

A quick summary below so it’s easy to process:

Elena Petrova
elena.petrova@sunspireanalytics.com
Access needed for Elena Petrova (elena.petrova@sunspireanalytics.com)
Temporary period: 16.07.2026 to 20.07.2026
Reason: support for an internal audit requirement

System change requested:
- Power BI: from Viewer to Contributor

This only needs to be in place for that audit window, not beyond it. My current Viewer access lets me inspect the reports, but I also need Contributor rights to make controlled updates and prepare the materials the auditors asked for.

If you need anything else from me before you can queue it, let me know and I’ll send it over quickly.

Thanks,
Elena Petrova
Data Governance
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
Subject: Access request for ongoing project work

Hi Lucas,

I need to request a permanent access adjustment starting 18.07.2026 for my own account. I’m Fatima Zahra, writing from fatima.zahra@redcanyonmobility.com, and the changes should be applied to Fatima Zahra (fatima.zahra@redcanyonmobility.com).

This is tied to current project work; my responsibilities have shifted enough that the existing levels are slowing things down a bit. On GitHub I currently have Read access, but I need Write so I can contribute directly instead of routing each change through someone else. On Jenkins I’m at Viewer and need User access so I can handle routine build and job activity as part of the same project.

To keep it clear, the requested updates are:
- GitHub: Read to Write
- Jenkins: Viewer to User

This is intended to be permanent from 18.07.2026 onward, not a short-term elevation.

If there’s a standard form you still want attached, I can send it after this email, but I wanted to get the request in front of you today.

Thank you,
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
Subject: LIMS permission change approved

Hi Sara,

Your request has been approved.

Details below:

The request submitted by Sara Ahmed for Sara Ahmed (sara.ahmed@everdawnbiotech.com) has been granted as a permanent access change effective 20.07.2026. We have recorded your contact on the request as sara.ahmed@everdawnbiotech.com.

Approved system update:
- LIMS: User to Supervisor

This aligns with your move into the updated role, so the higher level will be set on a permanent basis rather than for a fixed window. Once the change is completed in provisioning, you should see the new LIMS capabilities on your account without any further action from your side.

If anything looks off after the update lands, reply here and I’ll have the team check the assignment.

Regards,
Mikkel Hansen
Access Control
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
Subject: Temporary Salesforce access for Ioana Marin

Hi Natalie,

I’d like to request a temporary access increase for a team member who is covering a short assignment with us. I’m Andrei Popescu, reaching out from andrei.popescu@clearwaveinsurance.com, and the change is needed for Ioana Marin (ioana.marin@clearwaveinsurance.com).

The need is tied to a temporary assignment running from 21.07.2026 until 10.08.2026. During that period, Ioana will need to work more directly in Salesforce than her usual setup allows.

Requested change:
- Salesforce: Viewer to User

At the moment she only has Viewer access, which is fine for reference, but not enough for the day-to-day work she’ll be handling while assigned to this coverage. Please set this up only for the stated dates, and it can return to the current level after 10.08.2026.

If you need manager confirmation as part of the process, I can forward it, but I wanted to log the request with you first so there’s no delay.

Thanks very much,
Andrei Popescu
Operations Support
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
Subject: Temporary access increase needed for July coverage

Hi Arjun,

I’m writing to request a temporary access change for me, Chloe Martin. I’ll be covering a broader slice of the finance and internal comms workload while a teammate is out, so I need elevated access for a short window only. For reference, the account to be updated is Chloe Martin, chloe.martin@opalridgeventures.com.

Could you please arrange the following from 07.07.2026 through 17.07.2026?

- NetSuite: change from User to Admin
- Slack: change from Member to Workspace Admin

This is only for coverage support during that period, not an ongoing change. If there’s any formality you want me to complete before you action it, just send it over and I’ll take care of it quickly.

I know Admin in NetSuite and Workspace Admin in Slack are both fairly broad, but I’ll be stepping in on approvals, user coordination, and a few workspace settings tasks that normally sit elsewhere, so standard access won’t be enough for those ten days.

Please let me know if you need anything else to process it.

Best,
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

I’ve reviewed your request for temporary Tableau access changes and wanted to close the loop.

Jack Turner (jack.turner@wildpinehospitality.com), your request for your own account, Jack Turner at jack.turner@wildpinehospitality.com, has been denied.

Details below:
- Period requested: 22.07.2026 to 31.07.2026
- Tableau: from Viewer to Creator
- Purpose noted: project work requiring expanded capabilities for a limited period

At this stage, the access will remain as Viewer and no update will be made for that 22.07.2026–31.07.2026 window.

If your team still needs output for the project, please work through the existing route with someone who already has Creator permissions, or send over a revised request later if circumstances change.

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
Subject: Urgent temporary access request for incident work

Hi Emily,

Could you please help with a temporary access uplift for me? I’m involved in incident response this week and need more than my usual level in a couple of tools so I can investigate and make the required changes without waiting on handoffs.

The access should be applied to Diego Herrera, diego.herrera@frostlineaero.com, from 06.07.2026 to 12.07.2026 only. I’m the requester as well — Diego Herrera, and you can treat this note from diego.herrera@frostlineaero.com as the formal ask.

What I need is:
- Azure Portal from Reader to Contributor
- Splunk from User to Power User

This is strictly tied to the incident window, not a standing elevation. If there’s a standard control step you want documented before making the change, send it across and I’ll turn it around right away.

Appreciate the quick help on this.

Best regards,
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
Subject: Access removal for Musa Khumalo

Hi Benjamin,

Please process a short offboarding-related access change for Musa Khumalo (musa.khumalo@larkspurdesign.com). I’m sending this request as Zanele Dlamini from zanele.dlamini@larkspurdesign.com, and I need the updates completed during the 23.07.2026 to 24.07.2026 window.

For Musa Khumalo, musa.khumalo@larkspurdesign.com, the changes needed are:

- In Google Workspace Admin, move the account from Admin to Suspended.
- In Dropbox Business, move the account from User to Removed.

This is part of the offboarding process, so the timing matters. I’d appreciate it if you could make sure both systems are handled within that temporary period and let me know once done, or if anything blocks it on your side.

Thanks very much,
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

Your request has been approved.

I’ve confirmed the temporary access change for Owen Price, requested from owen.price@driftstonecapital.com, and the updates will apply to Owen Price at owen.price@driftstonecapital.com for the audit work period running from 24.07.2026 through 05.08.2026.

Approved changes:
- SAP: User to Display All
- SharePoint: Member to Owner

This approval is temporary and tied to the audit requirement only, so the elevated access is for that stated date range rather than an ongoing entitlement. After 05.08.2026, the expectation is that access will revert in line with the usual controls.

If you run into any issue once the permissions are live, send me a note and I can check status on my side.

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

I’m writing to request an access change for me following a recent shift in responsibilities on the marketing operations side. As of 26.07.2026, the change would be permanent rather than a short-term adjustment, since the work is becoming part of my regular scope.

At the moment, Leila Haddad (leila.haddad@copperleafsystems.com) has Viewer access in HubSpot. I need that updated to Editor so I can maintain campaign assets and make content changes directly instead of routing every small update through someone else.

For ease of review:
- HubSpot: current access is Viewer
- Requested access: Editor
- Effective date: 26.07.2026
- Duration: permanent

If you need anything else from me before processing it, just let me know. I’m the requester on this as well, so happy to confirm details if needed.

Best regards,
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

Your request has been approved.

Please see the confirmed setup below for Luca Romano (luca.romano@oakriverpharma.com):

Employee: Luca Romano
Request submitted by: Hannah Moore
Contact on file: hannah.moore@oakriverpharma.com
System: Veeva
Change: Viewer to User
Reason: temporary support assignment
Access window: 27.07.2026 through 18.08.2026

We’ll have the Veeva access updated for that temporary period only. After 18.08.2026, the elevated access should expire in line with the request unless a new extension is submitted.

If anything in the above needs correcting, send me a note and I can review it before the change is finalized in the queue.

Regards,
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
Subject: Temporary access request for current project work

Hi Ethan,

Could you please help with a temporary access adjustment for me for the upcoming project cycle? I’ll need the higher permissions from 28/07/2026 until 15/08/2026 to cover implementation and deployment tasks that are now sitting with me.

For reference, the account to update is Sofia Papadopoulos (sofia.papadopoulos@brightmosaictech.com). Since I’m handling parts of the build and rollout directly, my current levels are a bit too limited for what I need to do during that period.

Specifically:
- In GitLab, I currently have Reporter access and need Developer access.
- In Kubernetes Dashboard, I currently have no access and need Viewer access.

This is only for the project window above, not a permanent change. If there’s a form or internal approval step you want attached first, I can sort that quickly.

Thanks a lot,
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
Subject: Access change request for ongoing support coverage

Hi Rachel,

I’d like to request a permanent access update effective 29.07.2026, as I’m now providing broader day-to-day cover across both customer support and account handling. The added permissions are needed as part of regular coverage, not as a temporary backfill.

The account to be updated is for Samuel Mensah (samuel.mensah@mistvalecomms.com). At present I can work in both platforms, but some escalations and admin-level tasks still have to be passed on, which is slowing response time a bit.

Requested changes:

System details
- Zendesk: currently Agent, requested Admin
- Salesforce: currently User, requested Power User

This should be treated as an ongoing change from 29.07.2026 onward. I’m submitting the request myself, Samuel Mensah, and I’m happy to provide manager confirmation if you need it before making the update.

Thanks for taking a look.

Best,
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
Subject: Approved: temporary CyberArk privileged access

Hi Peter,

This is to confirm that your request has been granted.

We’ve approved temporary CyberArk access for Peter Evans (peter.evans@rivershadebank.com) to support the incident response work you referenced. The approved window is 30.07.2026 to 02.08.2026 only, and the change covers the following:
- CyberArk: current access None
- Approved access: Privileged User

As requested, this is a temporary elevation rather than a permanent entitlement. Once the incident response window closes on 02.08.2026, the privileged access should be removed as part of the normal rollback process.

I have the request logged under Peter Evans, with your contact recorded as peter.evans@rivershadebank.com. If you notice any mismatch in the dates or access level, reply back before the change is executed.

Kind regards,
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
Subject: Access setup request for my start date

Hi David,

I hope you’re well. I’m writing to request the access needed for my onboarding ahead of my start date. This is for me, Mariana Silva, and the account to be updated is Mariana Silva (mariana.silva@pineharborlegal.com). Please treat this as a permanent access change effective 31.07.2026.

For the systems involved, I currently have no access in iManage and need that moved to User so I can begin working with matter files and internal document organization from day one. In DocuSign, my current level is Viewer, and I need that changed to Sender so I can prepare and send documents as part of the intake and execution process.

To summarize:
- iManage: None to User
- DocuSign: Viewer to Sender

If there’s anything else you need from me to process it, I’m happy to provide it. My details are Mariana Silva, mariana.silva@pineharborlegal.com.

Best regards,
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
Subject: Temporary Asana access change for Nina Flores

Hi Laura,

Could you please arrange a temporary update for Nina Flores (nina.flores@granitemeridian.com) for an upcoming project assignment? I’m requesting this on her behalf — Tariq Hussain, tariq.hussain@granitemeridian.com.

A quick summary below:
- access needed from 01.08.2026 through 21.08.2026
- temporary only, tied to the project window
- Asana should be changed from Viewer to Editor

Nina only needs the higher level during that period so she can actively maintain task plans and status items rather than just review them. Once the project wraps, the temporary change can expire on 21.08.2026.

Please let me know if you need anything else from me before you process it.

Thanks,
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
Subject: Approval confirmed for your access update

Hi Mason,

Your access change request has been granted.

Following your role change, the updates for Mason Bell (mason.bell@solsticegrid.com) have been approved as permanent, effective 02.08.2026. This applies to your account, Mason Bell, and covers the systems listed in your request.

Oracle ERP will be updated from User to Approver, and Power BI will be updated from Viewer to Member. Those are the only changes included in this approval, and they are being processed as permanent access adjustments rather than a time-limited exception.

For reference, the request came from Mason Bell, and the contact details on file are mason.bell@solsticegrid.com. If you do not see the new permissions after the change is applied, please reply to this email and I can check the status from my side.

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
Subject: Temporary document access needed for audit work

Hi Julian,

I need to request a short-term access adjustment for some audit preparation work. The request is for me, Noor Al Farsi, and the account to update is Noor Al Farsi (noor.alfarsi@quartzharbor.com). My own contact for this request is noor.alfarsi@quartzharbor.com.

Because of the audit requirement, I need expanded access only for the review window from 03.08.2026 to 17.08.2026. This should be temporary rather than permanent.

Details:
- SharePoint: currently Visitor, requested Member
- Box: currently Viewer, requested Editor

The added access is needed so I can work directly in the audit folders, organize supporting material, and make updates where required during the review period. After 17.08.2026, the temporary access can be removed in line with the normal process.

Please let me know if you want me to submit anything else alongside this note.

Many thanks,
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
Subject: Re: SAP access request approved

Hi Alice,

This is to confirm that your request has been granted.

The temporary access change for Alice Johnson (alice.johnson@embercoastshipping.com) has been approved to provide coverage while support is needed. The approved period runs from 04.08.2026 through 12.08.2026 only.

In SAP, your current level of Display will be updated to User for that temporary window. After 12.08.2026, the elevated access is expected to end unless a separate request is submitted.

For completeness, the request was submitted by Alice Johnson, and the contact email recorded with it is alice.johnson@embercoastshipping.com. If the change does not appear in time for your coverage duties, send me a note and I’ll follow up.

Best,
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
Subject: Temporary access update request for design tools

Hi George,

I’m writing to request a temporary access change for me, Ines Ferreira. I’ll be covering a short assignment from 05.08.2026 through 14.08.2026 and need a bit more room to work directly in the shared design spaces during that period.

For the record, the account to be updated is Ines Ferreira, ines.ferreira@stellarbloom.com. Please apply the changes to Ines Ferreira at ines.ferreira@stellarbloom.com for the dates above only, since this is not meant to be permanent access.

The changes I need are:
- Figma: currently Viewer, requested Editor
- Miro: currently Member, requested Admin

The temporary assignment involves stepping in on active concept revisions and maintaining the collaboration boards while the usual owners are out, so the existing read-only or limited settings won’t be enough for the work I need to do. I should only need the higher permissions during the stated window, and after 14.08.2026 the access can revert.

If there’s any formality you need from my side before you can process it, just let me know and I’ll send it across.

Best regards,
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

Could you help with a permanent permissions update for Kofi Boateng, kofi.boateng@highmeadowlabs.com? This is for Kofi Boateng at kofi.boateng@highmeadowlabs.com, effective 06.08.2026.

I’ve moved deeper into the current analytics stream for one of our ongoing projects, and the access I have now is too limited for the day-to-day work. I need the change to stay in place going forward rather than as a short-term exception.

A quick summary below:

Name: Kofi Boateng
Email: kofi.boateng@highmeadowlabs.com
Start date: 06.08.2026
Duration: permanent

Requested changes:
- Databricks from Viewer to User
- Snowflake from Reader to Analyst

At the moment I can review outputs, but I can’t properly run through the workflow myself or work efficiently with the project data in the way the role now requires. This request is specifically tied to that ongoing project need and should be set up as a lasting change.

Please let me know if you need manager confirmation added, but otherwise I’d appreciate you processing it when you have a moment.

Thanks,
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
Subject: Re: ServiceNow admin request for Ava Mitchell

Hi Cole,

I’ve reviewed the access change you submitted, and I need to confirm that the request has been denied.

The request came from Cole Harris, and it concerns Ava Mitchell at ava.mitchell@brookstoneaviation.com. The account identified for the update was Ava Mitchell, ava.mitchell@brookstoneaviation.com, with a temporary change requested from 07.08.2026 to 27.08.2026.

Details on the request we reviewed:
- ServiceNow
- current level: User
- requested level: Admin

Because the request outcome is a denial, no update will be made and Ava Mitchell will remain at User access in ServiceNow for now. If you still need support for the temporary assignment during 07.08.2026 to 27.08.2026, please send through a revised path if appropriate, but this specific admin request was not approved.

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

I’m reaching out to ask for a permanent update to my Workday access starting 08.08.2026, following a change in my role.

I’m Rina Das, and the account that needs to be updated is also mine: Rina Das, rina.das@northstarcivic.com. Please make the change on Rina Das at rina.das@northstarcivic.com effective from 08.08.2026 onward. Since this is tied to my new responsibilities, I’m looking for a lasting change rather than a temporary adjustment.

Right now my Workday access is set at User, but I need it changed to HR Partner. My previous level worked fine for general use, but it no longer matches the responsibilities I’ve taken on. I’m now expected to handle tasks that sit on the HR side of the platform, so the existing access is a bit too narrow.

To keep it simple, the request is just this one item:
- Workday: User to HR Partner

If you need any supporting note from my manager or HRBP, I can send that over, although I wanted to put the request in front of you now so it can start moving.

Many thanks,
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
Subject: Temporary Adobe Admin Console access for coverage

Hi Mia,

Could you please arrange a temporary permissions change for me while I’m covering part of the admin workload? I’m Tomasz Zielinski, and this request is for Tomasz Zielinski at tomasz.zielinski@velvetoakstudio.com.

The temporary cover runs from 09.08.2026 to 24.08.2026. During that period I’ll be handling support and continuity tasks for someone else’s area, so I need access that matches the coverage responsibility, but only for that window.

The specific change is in Adobe Admin Console:
- current access: User
- requested access: Admin

At the moment my standard user level is fine for normal day-to-day work, but it won’t allow me to manage the actions I may need to take while providing backup support. Once the coverage period ends on 24.08.2026, the elevated access can be removed again.

For reference, the requester is Tomasz Zielinski, and my email is tomasz.zielinski@velvetoakstudio.com. If there’s any internal step I’ve missed, happy to sort it out.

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
Subject: Re: Access update approved for August project work

Hi Ryan,

Your access change request has been approved for the upcoming project work window.

For Ryan Cooper (ryan.cooper@ironcedarworks.com), the temporary changes will be active from 10.08.2026 through 20.08.2026. This is approved specifically for the project need you outlined, and the access should be treated as time-bound rather than ongoing.

The approved updates are:
- GitHub: from Read to Maintain
- AWS Console: from Billing to AdministratorAccess

We will proceed with the change for Ryan Cooper (ryan.cooper@ironcedarworks.com) for the dates above. Once the period ends on 20.08.2026, the elevated access should be reviewed and rolled back in line with standard practice unless a new request is submitted.

If anything in the scope has changed since you sent it over, please reply before the start date so we can correct it.

Best regards,
Noura Benali
Access Governance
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
Subject: Access suspension request for Vlad Georgescu

Hi Nathan,

Could you please arrange a temporary access shutdown for Vlad Georgescu during his offboarding window?

Ana Ionescu here, and I’m submitting this request from ana.ionescu@seabrighttextiles.com. The account to be updated is Vlad Georgescu (vlad.georgescu@seabrighttextiles.com).

A few essentials below:
- Effective period: 11.08.2026 to 13.08.2026
- This is temporary, tied to his offboarding steps
- ERPNext should move from User to Disabled
- Google Workspace should move from User to Suspended

If you need me to attach the HR confirmation I can send that over, but the main thing is to have the changes applied in that date range and not as a permanent closure at this stage.

Please let me know if there’s anything missing from my side.

Kind regards,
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
Subject: Your onboarding access has been approved

Hello Sienna,

This is to confirm that your onboarding access request has been granted.

Starting 12/08/2026, the following updates are approved for Sienna Ward (sienna.ward@cobalttrail.com) on a permanent basis:

- Jira will be changed from Viewer to User
- Confluence will be changed from None to User

As requested, these are not temporary permissions and there is no planned expiry attached to them. We’ll treat the access as part of your standard setup going forward.

For completeness, the approval covers the request submitted by Sienna Ward, and it applies directly to Sienna Ward (sienna.ward@cobalttrail.com). Provisioning should complete through the normal internal flow, but if you still see the old rights after the change window, send me a note and I’ll check where it’s stuck.

Welcome aboard, and どうぞよろしくお願いします.

Best,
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
Subject: Temporary Salesforce reporting access request

Hi Aaron,

I need to request a temporary permissions change for my own account to support an internal audit review.

The request is for Gabriela Rojas, using gabriela.rojas@amberfieldrealty.com, and it applies to Gabriela Rojas (gabriela.rojas@amberfieldrealty.com). I only need the additional access for the audit period, from 13.08.2026 until 28.08.2026.

On Salesforce, my current level is User, and I’m requesting Report Admin for that temporary window. The reporting team flagged a few items that I can’t validate properly with my existing access, so I need the broader report controls while the audit work is underway. Once the review is finished, the account can go back to the present baseline.

Details:
- System: Salesforce
- Current access: User
- Requested access: Report Admin
- Dates needed: 13.08.2026 to 28.08.2026
- Reason: support for audit work

If there’s a preferred form for this kind of short-term change, I’m happy to complete it as well.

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
Subject: Urgent: temporary elevated access needed for incident handling

Hi Rebecca,

I’m requesting temporary elevated access so I can work an active security incident without waiting on someone else for each step.

This request is from Bilal Sheikh, bilal.sheikh@meadowglenmotors.com, and the access should be applied to Bilal Sheikh (bilal.sheikh@meadowglenmotors.com). The need is strictly tied to incident response, so I only need it from 14.08.2026 through 18.08.2026.

Requested changes:
- CrowdStrike: current access is Read; requested change is Responder
- Azure Portal: current access is Reader; requested change is Security Admin

I’m trying to keep the window as narrow as possible. At the moment I can review data, but I can’t take the response actions or make the security-side changes we may need if the investigation confirms impact. Having the above levels in place for those dates would let me contain and verify things directly rather than bouncing actions through another admin queue.

Please treat it as temporary only for the incident period noted above.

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

This is to confirm that your access change has been approved following your move into the new position.

For Connor James (connor.james@crystalharborhotels.com), the Opera PMS profile will be updated from User to Supervisor effective 15.08.2026. This change is being set up as permanent, so there is no planned rollback date on the access.

I have recorded the request against your account and the update should reflect in the system once provisioning completes. If you notice anything not lining up after the effective date, send me a note and I can check whether the role sync needs a manual push.

Best regards,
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

Could you please help with a temporary access uplift for me while I cover the curriculum rollout project?

Adjoa Mensima
adjoa.mensima@silverbrooklearning.com
Target for the change: Adjoa Mensima (adjoa.mensima@silverbrooklearning.com)
Needed from: 16.08.2026 to 29.08.2026
Reason: I need the higher permissions to manage project tasks and shared materials during that period.

Requested changes:
- Moodle: from Teacher to Manager
- Google Drive: from Commenter to Editor

The access only needs to stay in place for those dates, not beyond. If you need me to raise this through any other approval path as well, I can do that.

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
Subject: Re: Zendesk access for coverage period

Hi Eli,

Approved on my side.

Your request for temporary coverage support has been granted for Eli Turner, using eli.turner@ridgefluent.com as the account to update. In Zendesk, the access will move from Light Agent to Agent starting 17.08.2026 and remain active through 06.09.2026.

This is a temporary change only, tied to the support coverage window you mentioned, so it should end after 06.09.2026. If the rota changes and you need the dates reviewed, just let me know before the end of the period.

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
Subject: Access request for Nadia Rahman during temporary assignment

Hi Adam,

Can you arrange an access change for Nadia Rahman (nadia.rahman@skylineroasters.com)? She is taking on a temporary assignment with the finance operations workstream, so she needs a bit more than read-only access while that cover period is active.

Please update NetSuite from Viewer to User for the dates 18.08.2026 through 08.09.2026. This should be temporary only and can drop back after 08.09.2026.

I’m submitting this request as Farah Rahman, and if you need anything else from me just reply here. You can also tie it back to my account at farah.rahman@skylineroasters.com if needed for tracking.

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
Subject: Permanent access adjustment request following role change

Hi Olivia,

I’d like to request permanent access updates for my account due to my role changing within the procurement side of the business.

As the requester, I’m Pavel Novik, and my email is pavel.novik@harvestmoonagri.com. The account that needs to be updated is also for Pavel Novik (pavel.novik@harvestmoonagri.com). Please make the changes effective from 19.08.2026 onward as a permanent setup.

The access changes I need are:
- SAP: change from Display to Purchasing User
- Power BI: change from Viewer to Contributor

The SAP update is needed because I now have direct purchasing responsibilities rather than just visibility, and the Power BI change is so I can work with the reporting content attached to that function instead of only viewing it.

If there is an approval step you need me to complete separately, feel free to send it over and I’ll turn it around quickly.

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
