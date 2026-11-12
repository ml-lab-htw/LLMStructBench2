# Dataset Report

- Cases: **71**

## Configuration

### Ground truth object generation (`configs.gt`)

| Key | Value |
|---|---|
| **tier_id** | |
| `tier_id` | `config_mid_long_clean` |
| **tier_name** | |
| `tier_name` | `Mid Long Clean Configuration` |
| **general** | |
| `base_date` | `05.07.2026` |
| `name_diversity` | `1` |
| `p_recipient_name_null` | `0.5` |
| `p_sender_name_null` | `0` |
| `number_of_jsons` | `70` |
| `output_format` | `0` |
| **scenario** | |
| `pEscortRequired` | `0.65` |
| `pEscortIsSender` | `0.7` |
| `pVisitorIdTypePassport` | `0.4` |
| `maxAreas` | `3` |
| `pIncludeUnescortedArea` | `0.35` |

### JSON-to-email message generation (`configs.json_message`)

| Key | Value |
|---|---|
| **general** | |
| `e_tone` | `1` |
| `e_length` | `4` |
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northquayanalytics.com
From: aisha.khan@northquayanalytics.com
Subject: Visitor expected on 05.07.2026

Hello Reception Team,

Please expect Hiro Tanaka on 05.07.2026, arriving for a visit from 09:00 to 11:30. He will present a passport ending 4821 for ID check-in. He requires escorted access, and he must be escorted for the approved areas during the visit. Access is limited to Reception and Conference Room A, both under escorted access only.

I will accompany him after check-in, so if he arrives a few minutes early, please have him wait at Reception and give me a call. Thanks for helping make sure the access notes are followed correctly.

Best regards,
Aisha Khan</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;aisha.khan@northquayanalytics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Hiro Tanaka&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4821</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Aisha Khan&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room A&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@verdantforge.com
From: luca.bianchi@verdantforge.com
Subject: Mariana Costa visit - 06/07

Hi Front Desk,

Please log the following visitor for 06/07/2026.

Mariana Costa | 13:15-15:15 | driver&#39;s license ending 1734
Approved access: Lobby (unescorted) | Meeting Room 3B (unescorted)

She does not need an escort and can be directed straight through to the approved spaces once checked in. If anything is unclear on arrival, feel free to ring me.

Thanks,
Luca Bianchi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Luca Bianchi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;luca.bianchi@verdantforge.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Mariana Costa&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1734</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room 3B&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@silvercircuitlabs.com
From: nadia.elmansouri@silvercircuitlabs.com
Subject: Please register visitor for 7 July

Good morning Security,

Could you please register Jonas Meyer for a visit on 07.07.2026 between 10:00 and 12:00?

- ID for check-in will be an ID card ending in 6609
- He will need to be escorted for the duration of the visit
- Peter Novak is the designated escort
- Approved route/areas: Reception (escorted), Lab A (escorted), and R&amp;D Floor 2 (escorted)

Please keep him at Reception until Peter Novak collects him, as access beyond that point is not unescorted. This is a fairly straightforward visit, but I wanted to make sure the escort requirement is clearly noted in advance so there is no confusion at the desk.

Many thanks,
Nadia El Mansouri</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Nadia El Mansouri&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;nadia.elmansouri@silvercircuitlabs.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Jonas Meyer&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6609</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Peter Novak&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lab A&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;R&amp;D Floor <span style="color:#b5cea8;">2</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@harborstoneenergy.com
From: priya.raman@harborstoneenergy.com
Subject: Re: visitor access for 8th of July

Hello,

Please expect Daniel Okafor on 08.07.2026 for an afternoon meeting, scheduled from 14:30 to 16:00. He will check in using a passport ending 9245. This visitor requires escorted access and must be escorted beyond the Lobby; the approved locations are Lobby (escorted) and Conference Room C (escorted).

I will escort him myself after arrival, so if he reaches the desk before 14:30, please ask him to wait in the Lobby area until I come down. Kindly issue access in line with the escorted restriction only.

Appreciate the help.

Best,
Priya Raman</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Priya Raman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;priya.raman@harborstoneenergy.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Daniel Okafor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9245</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Priya Raman&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room C&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@clearpathbiologics.com
From: sofia.petrova@clearpathbiologics.com
Subject: Visitor note for 09.07.2026

Hi team,

Please add Miguel Herrera to tomorrow morning&#39;s visitor list for 09.07.2026, scheduled 08:45-10:15. He&#39;ll check in with an ID card ending 3187. No escort is needed for this visit.

Approved area only:
- Reception (unescorted)

That&#39;s the full access scope for him, so if he asks to go anywhere beyond Reception, please check with me first. Thank you for handling it.

Regards,
Sofia Petrova</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Petrova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;sofia.petrova@clearpathbiologics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Miguel Herrera&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3187</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@frostlinebeverages.com
From: luciana.rocha@frostlinebeverages.com
Subject: Visitor expected on 19.08.2026

Hello Reception Team,

Please expect Kofi Asare on 19.08.2026 for a visit scheduled from 10:15 to 12:15. He will present a passport ending in 3908 at check-in. He requires escorted access for the duration of the visit, and I need that noted clearly on the pass.

Access requested is limited to the Lobby under escorted access and the Tasting Room under escorted access. I will accompany him myself, but to be explicit, he must be escorted beyond arrival and while moving between approved spaces.

If anything else is needed in advance, feel free to reply here.

Kind regards,
Luciana Rocha</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Rocha&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;luciana.rocha@frostlinebeverages.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Kofi Asare&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3908</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Luciana Rocha&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Tasting Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@hightidebiotech.com
From: daria.ivanova@hightidebiotech.com
Subject: Access request for Rafael Lima - 20/08

Good afternoon,

Please log the following visitor for 20/08/2026:

Rafael Lima | 14:00-16:30 | driver&#39;s license ending 8146
Reception | escorted
Bio Lab 1 | escorted
Escort required throughout the visit | Nadia El Mansouri

He will need to be escorted, including from Reception onward, before entering Bio Lab 1. Please issue access accordingly and let Nadia know once he has arrived if that is your usual process.

Best,
Daria Ivanova</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Daria Ivanova&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;daria.ivanova@hightidebiotech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Rafael Lima&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8146</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Nadia El Mansouri&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Bio Lab <span style="color:#b5cea8;">1</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@marblegrovearchitects.com
From: farah.noor@marblegrovearchitects.com
Subject: Stefan Petrov visiting on 21 August

Hi team,

Could you please expect the visitor below on 21.08.2026?

- Stefan Petrov will arrive for an 11:00 to 12:00 visit.
- He&#39;ll check in with a passport, last four digits 2685.
- Access should cover the Lobby on an unescorted basis.
- He is also cleared for the Design Review Room, likewise unescorted.

No escort is needed for this one, so once he is checked in he can proceed to the approved spaces above without accompaniment.

Thanks very much for helping with this.

Regards,
Farah Noor</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Farah Noor&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;farah.noor@marblegrovearchitects.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Stefan Petrov&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2685</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Design Review Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northspiremobility.com
From: joao.pereira@northspiremobility.com
Subject: Re: visitor access for 22.08.2026

Hello reception,

Please register Yasmin Alami for Saturday, 22.08.2026, from 09:45 to 13:15 (ID card ending 9437). She will require escorted access for the full visit. Reception should be handled as escorted, and the approved internal locations are the Mobility Lab (escorted) and the Prototype Garage (escorted).

I will be the escort on record, and escorted access is required before she proceeds past the front area. If helpful for the desk team, the easiest setup would be a temporary badge held to those locations only, with the note that she must remain accompanied while moving through Reception, the Mobility Lab, and the Prototype Garage.

Please let me know if you need anything else added to the visitor log beforehand.

Thank you,
Joao Pereira</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Joao Pereira&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;joao.pereira@northspiremobility.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Yasmin Alami&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9437</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Joao Pereira&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Mobility Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Prototype Garage&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@bluecanyonmining.com
From: irena.markovic@bluecanyonmining.com
Subject: Visitor notice - Sunil Peris

Good afternoon,

Please add Sunil Peris to tomorrow&#39;s visitor list for 23/08/2026, scheduled from 13:30 to 15:30. He will check in using a passport ending 1579. This visit requires escorted access, and the assigned escort is Radu Popescu.

Approved areas only:
- Reception - escorted
- Geology Briefing Room - escorted

He must be escorted from Reception onward and should not be admitted to the Geology Briefing Room without Radu Popescu present.

Many thanks,
Irena Markovic</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Irena Markovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;irena.markovic@bluecanyonmining.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Sunil Peris&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1579</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Radu Popescu&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Geology Briefing Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@greenhearthospital.com
From: laila.hassan@greenhearthospital.com
Subject: Visitor expected on 24.08.2026

Good morning,

Please expect Mateusz Zielinski on 24.08.2026, scheduled to arrive at 08:15 and remain on site until 10:15. He will present a driver&#39;s license ending in 4850 for identification.

This visitor requires escorted access for the full visit. He is approved for the Lobby and the Administration Wing, both on an escorted basis only. Please have him checked in at arrival and held at the desk until I come down, as he must be escorted beyond the public area.

I will accompany him during the visit and handle movement between the approved spaces.

Kind regards,
Laila Hassan</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Laila Hassan&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;laila.hassan@greenhearthospital.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Mateusz Zielinski&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4850</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Laila Hassan&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Administration Wing&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@rivermintstudios.com
From: tomoko.arai@rivermintstudios.com
Subject: Luis Andrade visit - 25/08

Hello Security,

Please log the following visitor for the afternoon of 25/08/2026.

Luis Andrade | 14:45-17:15 | passport ending 7021
Access cleared for Reception (unescorted) and the Screening Room (unescorted).

No escort is needed for this visit, so he can be checked in and directed through once ID is confirmed. If anything on timing shifts slightly, I&#39;ll update you, but at present the window remains 14:45 to 17:15.

Thanks,
Tomoko Arai</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Tomoko Arai&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;tomoko.arai@rivermintstudios.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Luis Andrade&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7021</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Screening Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@clearbrookagri.com
From: bogdan.stancu@clearbrookagri.com
Subject: Please register visitor for 26 August

Hi team,

Could you please add the below visitor to the list for 26.08.2026?

- Nadia Farouk, visiting from 10:00 to 12:30
- She will present a passport with the last four digits 3349
- Her access is approved for Reception, the Agronomy Lab, and the Field Ops Office
- All three of those locations are escorted access only
- She will need to be escorted for the duration of the visit, including beyond Reception
- Bogdan Stancu is the assigned escort

Please check her in on arrival and notify me so I can collect her promptly. Thanks for helping keep this one straightforward.

Best regards,
Bogdan Stancu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Bogdan Stancu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;bogdan.stancu@clearbrookagri.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Nadia Farouk&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3349</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Bogdan Stancu&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Agronomy Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Field Ops Office&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@harborpeakshipping.com
From: alina.stoica@harborpeakshipping.com
Subject: Visitor access for Javier Morales

Good morning,

Please note an expected guest on 27.08.2026: Javier Morales (ID card ending 9180), due in from 09:30 to 11:30. He is cleared for the Lobby (escorted) and the Port Logistics Room (escorted).

This visit requires escorted access throughout, and he must be escorted beyond the Lobby as well. Kwame Mensah will be the designated escort, so if Javier arrives a few minutes early, please keep him at the desk and contact Kwame directly or route the message to the operations floor.

Many thanks for arranging the check-in.

Kind regards,
Alina Stoica</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Alina Stoica&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;alina.stoica@harborpeakshipping.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Javier Morales&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9180</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Mensah&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Port Logistics Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@solsticecapitaladvisors.com
From: nneka.eze@solsticecapitaladvisors.com
Subject: Ines Duarte arriving 28 August

Hello Reception,

Please expect Ines Duarte on 28.08.2026 between 11:15 and 13:45. She&#39;ll check in using her passport, ending 6517. No escort is needed for this appointment.

Approved areas:
- Reception (unescorted)
- Investor Meeting Room (unescorted)

If she arrives a little before 11:15, that&#39;s fine to seat her after sign-in.

Best,
Nneka Eze</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Nneka Eze&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;nneka.eze@solsticecapitaladvisors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ines Duarte&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6517</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Investor Meeting Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@meridiancloudworks.com
From: hassan.qureshi@meridiancloudworks.com
Subject: Visitor expected on 29.08.2026

Hello Reception Team,

Please expect Keiko Matsuda on 29.08.2026, arriving for a visit scheduled from 15:00 to 18:00. She will be presenting a driver&#39;s license ending in 2794 for check-in. Please note that she will need to be escorted for the duration of the visit, including through the Lobby and into the Server Demo Room, both on an escorted basis. I will accompany her personally, as escorted access is required beyond arrival.

If she arrives a little early, kindly have her wait at the front desk and call me.

Best regards,
Hassan Qureshi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Hassan Qureshi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;hassan.qureshi@meridiancloudworks.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Keiko Matsuda&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2794</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Hassan Qureshi&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Server Demo Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@seabrightmedia.com
From: milena.vukovic@seabrightmedia.com
Subject: Abdulrahman Saleh visit - 30/08

Hi Security,

Please log the following visitor for the morning of 30/08/2026.

Abdulrahman Saleh | 10:30-12:00 | passport ending 5432
Escorted access is required for this visit, and Priya Raman will be the assigned escort.
Allowed route: Reception (escorted) -&gt; Studio B (escorted)

If he checks in before 10:30, please keep him at Reception until Priya Raman comes down, since he must be escorted beyond that point.

Thanks,
Milena Vukovic</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Milena Vukovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;milena.vukovic@seabrightmedia.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Abdulrahman Saleh&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5432</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Priya Raman&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Studio B&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@northgrovechemicals.com
From: sandeep.malhotra@northgrovechemicals.com
Subject: Please prepare pass for Eliska Novakova

Good morning,

Could you please arrange entry for Eliska Novakova on 31.08.2026. The visit runs from 08:45 until 11:45, and she will check in using an ID card with the last four digits 8069.

A few access notes:
- She will need to be escorted at all times during the visit.
- Reception is to be handled on an escorted basis.
- Chemistry Lab 3 is approved, escorted only.
- Safety Control Room is also approved, escorted only.
- Escorted access will be handled by Sandeep Malhotra.

Please do not release her unaccompanied to any of those locations, as she must be escorted beyond Reception and throughout the site.

Many thanks,
Sandeep Malhotra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sandeep Malhotra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;sandeep.malhotra@northgrovechemicals.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Eliska Novakova&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8069</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sandeep Malhotra&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Chemistry Lab <span style="color:#b5cea8;">3</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Safety Control Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@winterpathtravel.com
From: rosa.delgado@winterpathtravel.com
Subject: Visitor booking for 1 Sept

Hello team,

Please expect Tendai Moyo on 01.09.2026 for a meeting from 13:00 to 14:30. He will present a passport ending in 1673 at check-in. Access is approved for the Lobby (unescorted) and Consultation Room 2 (unescorted), so he can be directed there without an escort once signed in.

If anything is unclear on arrival, just ring through to my extension.

Gracias,
Rosa Delgado</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Rosa Delgado&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;rosa.delgado@winterpathtravel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Tendai Moyo&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1673</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Consultation Room <span style="color:#b5cea8;">2</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security.desk@opalwaveelectronics.com
From: yusuf.demir@opalwaveelectronics.com
Subject: Helena Gruber access request for 02.09.2026

Hi Security,

Please expect Helena Gruber on 02.09.2026 between 09:15 and 12:15. She will check in with a driver&#39;s license ending 4958. This visit requires escorted access, and she must be escorted beyond Reception. I will handle the escort personally.

Approved locations:
- Reception (escorted)
- Electronics Lab (escorted)

Please issue the pass accordingly and have her remain at Reception until I collect her.

Best,
Yusuf Demir</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Yusuf Demir&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;yusuf.demir@opalwaveelectronics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Helena Gruber&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4958</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Yusuf Demir&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Electronics Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@ridgepointnonprofit.com
From: chloe.martin@ridgepointnonprofit.com
Subject: Visitor expected on 03.09.2026

Hello Reception,

Please expect Farid Jalili on 03.09.2026 between 14:00 and 16:00. He will be arriving with passport ending 7208 for identification. He should be allowed unescorted access through Reception and to the Community Room during that time window.

There is no escort required for this visit, so once his ID is checked and he is signed in, he can proceed on his own to the approved spaces noted above. If anything comes up when he arrives, please give me a call and I can assist.

Thank you for your help with this.

Best regards,
Chloe Martin</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Chloe Martin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;chloe.martin@ridgepointnonprofit.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Farid Jalili&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7208</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Community Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@suncliffrenewables.com
From: marek.wisniewski@suncliffrenewables.com
Subject: Access arrangement for visitor 04/09

Hi Security,

Please log the following expected visitor for 04.09.2026:

Ji Eun Park | 10:00-13:30 | passport ending 3845
Access points: Lobby (escorted), Renewables Briefing Room (escorted), Control Systems Lab (escorted)
Escort status: escorted access is required for the full visit; Marek Wisniewski will escort the visitor.

Please issue entry accordingly and hold the visitor at the Lobby until the escort is present before any onward movement. This one includes the lab, so the escort requirement applies beyond arrival as well, not just at check-in.

Thanks,
Marek Wisniewski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Marek Wisniewski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;marek.wisniewski@suncliffrenewables.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ji Eun Park&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3845</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Marek Wisniewski&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Renewables Briefing Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Control Systems Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@crestlineapparel.com
From: talia.cohen@crestlineapparel.com
Subject: Please register visitor for Friday

Good morning,

Could you please note the below visitor for 05.09.2026?

- Damir Kovac, arriving 11:30 and departing 12:30
- ID card ending 9136
- Reception (escorted)
- Merchandising Studio (escorted)
- The visitor will need to be escorted throughout the visit, and Adele Thompson will be the escort.

Please keep him at Reception until Adele Thompson collects him. Access should be limited to the areas above only, both under escort.

Many thanks,
Talia Cohen</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Talia Cohen&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;talia.cohen@crestlineapparel.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Damir Kovac&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9136</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Adele Thompson&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Merchandising Studio&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@highcrestwater.com
From: andres.fuentes@highcrestwater.com
Subject: FW: Visitor access for 6 Sept

Hello Security Team,

Please expect Olga Karpova on 06.09.2026 from 08:30 to 10:30. She will present a passport (ending 2716) on arrival. Access is for Reception (escorted) and the Water Testing Lab (escorted).

This visitor must be escorted beyond reception, and escorted access is required for the full appointment. Andres Fuentes is the assigned escort for the visit.

Please admit her to Reception on check-in and hold there until the escort is available to accompany her onward to the Water Testing Lab. If there are any issues verifying the document or timing on arrival, please contact me.

Regards,
Andres Fuentes</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Andres Fuentes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;andres.fuentes@highcrestwater.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Olga Karpova&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2716</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Andres Fuentes&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Water Testing Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@blueorchidventures.com
From: siti.rahman@blueorchidventures.com
Subject: Marco Bellini visiting 07.09

Hi team,

Please add one visitor for the afternoon of 07.09.2026: Marco Bellini, expected from 15:15 to 17:15, bringing a driver&#39;s license ending 6451.

Approved areas:
- Lobby (unescorted)
- Partner Meeting Room (unescorted)

No escort is needed for this visit, so after sign-in he may proceed on his own within those approved spaces. If you need anything else before then, let me know.

Best,
Siti Rahman</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Siti Rahman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;siti.rahman@blueorchidventures.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Marco Bellini&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6451</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Partner Meeting Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@greenridgeautomation.com
From: anton.mihailov@greenridgeautomation.com
Subject: Visitor expected on 08.09.2026

Hello Reception Team,

Please expect Laila Rahimi on 08.09.2026 between 09:00 and 11:00. She will be arriving with a passport ending in 5320. Please note that she requires escorted access and must be escorted for the duration of the visit.

Access requested is for Reception (escorted) and Automation Cell 4 (escorted). I will handle the escort personally once she has checked in, so please call through when she arrives and hold her at Reception until I come down.

If anything needs to be logged in advance, please add her to the visitor list for that window.

Kind regards,
Anton Mihailov</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Anton Mihailov&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;anton.mihailov@greenridgeautomation.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Laila Rahimi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5320</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Anton Mihailov&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Automation Cell <span style="color:#b5cea8;">4</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@riverquartzlabs.com
From: naledi.phiri@riverquartzlabs.com
Subject: Tommaso Ricci visit - 09.09.2026

Hi Security,

Please log the below for tomorrow afternoon:

Tommaso Ricci | 09.09.2026 | 13:45-16:15 | id card ending 8801
Escort is required for this visit, and Mila Jovanovic will be the designated escort.
Permitted route: Lobby (escorted) and Materials Lab (escorted).

Please keep him at the Lobby on arrival until Mila Jovanovic collects him. Thanks for helping make sure access stays limited to those escorted areas only during the visit window.

Best,
Naledi Phiri</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Naledi Phiri&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;naledi.phiri@riverquartzlabs.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Tommaso Ricci&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8801</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mila Jovanovic&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Materials Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@harborlinen.com
From: karolina.nowicka@harborlinen.com
Subject: Supplier visitor on 10/09

Good morning,

Could you please prepare access for Nikhil Joshi on 10.09.2026? Details below:

- arriving between 10:15 and 12:15
- passport ending in 4172
- access for Reception (unescorted)
- access for Supplier Review Room (unescorted)

This visit does not require an escort, so he can be checked in and directed through the approved areas once his document is verified. If there are any sign-in steps you want completed ahead of time, send them over and I can pass them on.

Thank you,
Karolina Nowicka</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Karolina Nowicka&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;karolina.nowicka@harborlinen.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Nikhil Joshi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4172</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Supplier Review Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@cinderpathgaming.com
From: mouna.trabelsi@cinderpathgaming.com
Subject: Re: visitor access for Friday afternoon

Hello team,

Please expect Sebastian Muller on 11.09.2026 from 14:30 to 17:30 (driver&#39;s license ending 7639). He will require escorted access throughout the visit, and I will accompany him after check-in.

The approved locations are Lobby (escorted), Game Testing Room (escorted), and Creative Studio (escorted). If he arrives a little early, please keep him in the Lobby until I come down, as he must be escorted beyond that point as well.

I would appreciate it if his pass could be marked accordingly so there is no confusion when he moves between the testing space and the studio. Thanks in advance for covering this.

Regards,
Mouna Trabelsi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mouna Trabelsi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;mouna.trabelsi@cinderpathgaming.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Sebastian Muller&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7639</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mouna Trabelsi&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Game Testing Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Creative Studio&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northcoastpackaging.com
From: daniela.ibarra@northcoastpackaging.com
Subject: Visitor access request - Aarav Mehta

Hi Reception,

Please set up entry for Aarav Mehta on 12.09.2026, scheduled for 08:45-10:15. He&#39;ll present a passport ending in 2048. This visit requires escorted access, and he must be escorted at Reception and through the Packaging Line Viewing Area.

Areas approved:
- Reception (escorted)
- Packaging Line Viewing Area (escorted)

I&#39;ll collect him after sign-in, so please give me a call once he arrives.

Many thanks,
Daniela Ibarra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Daniela Ibarra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;daniela.ibarra@northcoastpackaging.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Aarav Mehta&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2048</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Daniela Ibarra&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Packaging Line Viewing Area&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@silverbranchdesign.com
From: hye.jin.seo@silverbranchdesign.com
Subject: Visitor expected on 13.09.2026

Hello Reception,

Please note that Moussa Diop will be arriving on 13.09.2026 for a visit between 11:00 and 13:00. For check-in, he will present an ID card ending in 5914.

He should be allowed unescorted access in the Lobby and also unescorted access to the Design Workshop during that time window. No escort is required for this visit.

If anything comes up when he arrives, please give me a call.

Best regards,
Hye Jin Seo</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Hye Jin Seo&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;hye.jin.seo@silverbranchdesign.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Moussa Diop&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5914</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.09</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Design Workshop&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@copperleafsystems.com
From: kenji.sato@copperleafsystems.com
Subject: Visitor expected on 10.07.2026

Hello Reception Team,

Please expect Amina Yusuf on 10.07.2026 for a visit scheduled from 11:00 to 13:30. She will present a passport ending in 5512 for check-in. She requires escorted access for the duration of the visit and must be escorted beyond Reception.

Approved access is limited to Reception and Engineering Bay 1, both on an escorted basis. I will meet her on arrival and accompany her through the permitted areas.

Please issue access accordingly and call me if she arrives early.

Best regards,
Kenji Sato</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Sato&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;kenji.sato@copperleafsystems.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Amina Yusuf&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5512</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Kenji Sato&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Engineering Bay <span style="color:#b5cea8;">1</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@brightharborfoods.com
From: helena.sousa@brightharborfoods.com
Subject: Please register visitor for 11/07

Hi Security,

Could you please log the following expected visitor for Saturday, 11/07/2026?

Wei Chen | 15:00-17:00 | driver&#39;s license ending 4076
Escort is required for this visit, and Mateo Alvarez will be the escort.
Permitted route/areas: Lobby (escorted) and Warehouse Office (escorted).

Please have the pass ready on arrival and note that access should not be granted unaccompanied past the front area.

Thank you,
Helena Sousa</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Helena Sousa&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;helena.sousa@brightharborfoods.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Wei Chen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4076</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Warehouse Office&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@orchidpeakmedia.com
From: thabo.ndlovu@orchidpeakmedia.com
Subject: Elena Ionescu visit - 12 July

Good morning,

Please note an expected guest on 12 July 2026:

- Elena Ionescu will be arriving for a visit running 09:30 to 12:30.
- Identification will be a passport, last four digits 2863.
- She will need to be escorted during the visit.
- Reception access is approved on an escorted basis.
- Boardroom 2 is also approved on an escorted basis.

I will collect her from Reception and accompany her, as escorted access is required for both approved areas. If she reaches the desk before 09:30, please ask her to wait there and give me a call.

Regards,
Thabo Ndlovu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Ndlovu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;thabo.ndlovu@orchidpeakmedia.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Elena Ionescu&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2863</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Thabo Ndlovu&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Boardroom <span style="color:#b5cea8;">2</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@redcedarlogistics.com
From: isabelle.moreau@redcedarlogistics.com
Subject: Ravi Menon coming in on 13.07.2026

Hello,

Please expect Ravi Menon on 13.07.2026 between 10:15 and 11:45. He&#39;ll check in with an ID card (ending 7740). Access is approved for the Lobby (unescorted) and Meeting Room 2A (unescorted).

No escort is needed for this visit, so he can be directed straight to Meeting Room 2A after sign-in.

Many thanks,
Isabelle Moreau</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Isabelle Moreau&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;isabelle.moreau@redcedarlogistics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ravi Menon&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7740</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room 2A&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@atlasmereholdings.com
From: mateo.alvarez@atlasmereholdings.com
Subject: Access notice for Yuki Nakamura

Hi team,

Please add one visitor for 14.07.2026. Yuki Nakamura is expected from 13:00 to 16:30 and will check in using a passport ending in 1905. This visitor requires escorted access and must be escorted beyond Reception throughout the approved visit window.

Areas cleared:
- Reception - escorted
- Data Center Viewing Room - escorted

I&#39;ll meet the visitor at Reception and accompany them to the Data Center Viewing Room.

Thanks,
Mateo Alvarez</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;mateo.alvarez@atlasmereholdings.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Yuki Nakamura&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1905</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mateo Alvarez&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Data Center Viewing Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@lakespanhardware.com
From: grace.kim@lakespanhardware.com
Subject: Visitor expected on 15.07.2026

Hello Reception,

Please expect Omar Haddad on 15.07.2026, arriving for a visit from 08:30 to 10:30. He will be presenting a driver&#39;s license ending in 6318 for check-in. He will need to be escorted for the duration of the visit, and Fatima Zahra is the assigned escort.

Access requested is limited to Reception and Lab B, both on an escorted basis. Please have him held at Reception until Fatima Zahra is available to accompany him onward.

Thank you,
Grace Kim</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Grace Kim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;grace.kim@lakespanhardware.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Omar Haddad&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6318</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lab B&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@novafieldcapital.com
From: fatima.zahra@novafieldcapital.com
Subject: Carlos Mendez visit - 16/07

Hi Security,

Please log the following visitor for Thursday, 16/07.

Carlos Mendez | 11:45-14:15 | passport ending 8457
Escort is required for this visit, and I will accompany him throughout.
Approved locations: Lobby (escorted), Conference Room B (escorted), and Executive Floor Reception (escorted).

If he arrives a few minutes early, please keep him in the Lobby until I come down.

Regards,
Fatima Zahra</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;fatima.zahra@novafieldcapital.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Carlos Mendez&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8457</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Fatima Zahra&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room B&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Executive Floor Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@stonebridgeaero.com
From: jakub.kowalski@stonebridgeaero.com
Subject: Visitor registration for 17 July

Good afternoon,

Could you please register Linh Nguyen for a short visit on 17.07.2026.

- arriving 14:00 and departing 15:00
- ID card ending 2591 for verification
- approved for Reception (unescorted)
- approved for Training Room 1 (unescorted)

No escort is required for this visit, so Linh may proceed directly within those approved areas after sign-in.

Many thanks,
Jakub Kowalski</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Jakub Kowalski&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;jakub.kowalski@stonebridgeaero.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Linh Nguyen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2591</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Training Room <span style="color:#b5cea8;">1</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@aurorastacktech.com
From: noemi.farkas@aurorastacktech.com
Subject: Samuel Boateng coming in 18.07.2026

Hello team,

Please note that Samuel Boateng is expected on 18.07.2026 between 09:15 and 11:15, with passport (last four 5026). This visit requires escorted access, and I will be the escort from arrival through departure. He should only be admitted to the Lobby (escorted) and the Product Demo Suite (escorted).

If he checks in before 09:15, please have him wait in the Lobby and call me; he must be escorted beyond that point.

Best,
Noemi Farkas</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Noemi Farkas&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;noemi.farkas@aurorastacktech.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Samuel Boateng&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5026</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Noemi Farkas&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Product Demo Suite&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@mapleridgepharma.com
From: diego.romero@mapleridgepharma.com
Subject: Access request for visitor on 19th of July

Hi Security,

Please add Aya Suzuki to the visitor list for 19th of July, 16:00-18:00. She will check in using a driver&#39;s license ending 1148. This guest will need to be escorted, and Elena Ruiz is the designated escort.

Approved areas:
- Reception (escorted)
- Quality Lab (escorted)

Please make sure she is not released past Reception unless Elena Ruiz is with her.

Thank you,
Diego Romero</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Diego Romero&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;diego.romero@mapleridgepharma.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Aya Suzuki&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1148</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">19.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Elena Ruiz&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Quality Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@pinecrestventures.com
From: mila.jovanovic@pinecrestventures.com
Subject: Visitor expected on 20.07.2026

Hello Reception Team,

Please expect Ahmed El Sayed on 20.07.2026, scheduled to arrive at 10:30 and remain until 12:30. He will present a passport ending in 9384 for identification. He can come through the Lobby under escorted entry procedures, and after check-in he may proceed to Meeting Room 5C on an unescorted basis.

There is no escort requirement for this visit beyond the normal handling at the front entrance. If anything comes up on arrival, please call through to my extension.

Kind regards,
Mila Jovanovic</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mila Jovanovic&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;mila.jovanovic@pinecrestventures.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ahmed El Sayed&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9384</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">20.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room 5C&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@glacierbaymotors.com
From: tariq.rahman@glacierbaymotors.com
Subject: Re: Visitor access for Sofia Rossi on 21/07

Hi Security,

Please register the following visitor for Tuesday, 21/07/2026:

Sofia Rossi | 13:30-17:00 | ID card ending 3612
Reception - escorted
Assembly Floor Viewing Deck - escorted
Conference Room D - escorted

She will need to be escorted for the full visit, including beyond reception. I will be the assigned escort for her access throughout the afternoon, so please direct her to reception on arrival and hold there until I collect her.

Thanks very much,
Tariq Rahman</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Rahman&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;tariq.rahman@glacierbaymotors.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Sofia Rossi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3612</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">21.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Tariq Rahman&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Assembly Floor Viewing Deck&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room D&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@quartzriverdesign.com
From: elena.ruiz@quartzriverdesign.com
Subject: Bongani Dlamini visiting 22 July

Good morning,

Could you please expect Bongani Dlamini on 22.07.2026 for a short visit in the morning.

- arrival window: 09:00 to 09:45
- identification will be a passport ending 7203
- access needed: Reception only
- Reception access is unescorted

No special handling is needed apart from the usual sign-in at the desk. If there are any issues locating me when he arrives, please ring through.

Many thanks,
Elena Ruiz</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Elena Ruiz&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;elena.ruiz@quartzriverdesign.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Bongani Dlamini&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7203</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">22.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@ivoryharborlegal.com
From: hana.lee@ivoryharborlegal.com
Subject: Please log visitor for 23.07.2026

Hello,

Please add Petar Dimitrov to the visitor list for 23.07.2026, from 15:15 to 17:15. He will arrive with a driver&#39;s license (last four digits 4471). Access requested is for the Lobby (escorted) and the Client Meeting Suite (escorted).

This visitor must be escorted during the visit, including from the Lobby onward. I will handle the escort personally, so please have him checked in and kept at the front until I come down.

Appreciate it,
Hana Lee</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Hana Lee&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;hana.lee@ivoryharborlegal.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Petar Dimitrov&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4471</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">23.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Hana Lee&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Client Meeting Suite&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@sunwardmarine.com
From: kwame.mensah@sunwardmarine.com
Subject: Visitor notice - Claire Dubois, 24 July

Morning team,

Please expect Claire Dubois on 24.07.2026 between 08:00 and 10:00. She&#39;ll present a passport ending 8065 at check-in. This visit requires escorted access, and Joseph Carter is the designated escort, so she must be escorted beyond Reception.

Areas approved for her are:
- Reception - escorted
- Dock Operations Office - escorted

Please contact Joseph Carter when she arrives so she can be met promptly and accompanied for the full visit.

Regards,
Kwame Mensah</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Kwame Mensah&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;kwame.mensah@sunwardmarine.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Claire Dubois&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8065</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">24.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Joseph Carter&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Dock Operations Office&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@emberlinretail.com
From: camila.torres@emberlinretail.com
Subject: Visitor expected on 25.07.2026

Hi Reception,

Please expect Ivan Horvat on 25.07.2026 between 12:00 and 14:00. He may be checked in against his ID card ending 2950. He has unescorted access for the Lobby and the Showroom during that window, so no escort is needed for this visit.

If he arrives a little early, that&#39;s fine, but the planned access window is still 12:00-14:00. Please issue the pass accordingly and direct him on to the Showroom after check-in.

Thanks,
Camila Torres</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Camila Torres&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;camila.torres@emberlinretail.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ivan Horvat&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2950</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">25.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Showroom&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@bluehollowfinance.com
From: arjun.patel@bluehollowfinance.com
Subject: Mina Park visit - 26/07 access request

Hello Security,

Mina Park | 26/07/2026 | 10:00-13:00 | passport ending 5789
Escorted access required for the full visit.
Reception (escorted) | Conference Room E (escorted) | Executive Briefing Center (escorted)
I will escort her personally from reception and throughout the approved areas.

Please have her checked in on arrival and call through if needed.

Regards,
Arjun Patel</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Patel&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;arjun.patel@bluehollowfinance.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Mina Park&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5789</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">26.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Arjun Patel&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Conference Room E&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Executive Briefing Center&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@crestpointhealth.com
From: zanele.mokoena@crestpointhealth.com
Subject: Please register visitor for Monday morning

Good morning,

Could you please prepare for Tomasz Nowak coming in on 27.07.2026, scheduled for 09:45 to 11:45? He&#39;ll be presenting a driver&#39;s license ending 1346 at check-in.

For access, this one must be escorted beyond reception. Lebo Nkosi will be the designated escort, and the visitor should only be admitted to the approved areas below:

- Reception (escorted access)
- Clinical Lab (escorted access)

Please make sure the pass reflects escorted status only, as he should not move through the site unaccompanied. If Tomasz arrives a few minutes before 09:45, reception can hold him until Lebo Nkosi is available.

Thank you very much,
Zanele Mokoena</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Zanele Mokoena&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;zanele.mokoena@crestpointhealth.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Tomasz Nowak&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1346</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">27.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Lebo Nkosi&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Clinical Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@westharboraviation.com
From: emre.yilmaz@westharboraviation.com
Subject: Re: Visitor access for 28 July

Hi team,

Please log Natalia Silva for a visit on 28.07.2026 from 14:15 to 16:45. She&#39;ll check in with her passport (last four digits 6624). This visit requires escorted access, and she must be escorted for movement past the Lobby. I&#39;ll accompany her for the duration.

Approved route/locations are the Lobby (escorted) and the Hangar Conference Room (escorted) only. If helpful, you can issue the badge on arrival, but please note clearly that the access is not unaccompanied at any point.

Many thanks,
Emre Yilmaz</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Emre Yilmaz&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;emre.yilmaz@westharboraviation.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Natalia Silva&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6624</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">28.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Emre Yilmaz&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Hangar Conference Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@granitewaveit.com
From: aoife.murphy@granitewaveit.com
Subject: Visitor booking for 29.07.2026

Hello,

Please expect Khalid Mansoor on 29.07.2026 from 11:30 to 12:30. He&#39;ll be checking in with an ID card ending 8892. No escort is needed for this appointment.

Approved areas:
- Reception (unescorted)
- Interview Room 4 (unescorted)

Please send him through once signed in.

Kind regards,
Aoife Murphy</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Aoife Murphy&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;aoife.murphy@granitewaveit.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Khalid Mansoor&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8892</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">29.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Interview Room <span style="color:#b5cea8;">4</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@everpineproperties.com
From: leila.haddad@everpineproperties.com
Subject: Visitor expected on 30.07.2026

Hello Reception,

Please expect Jin Woo Kim on 30.07.2026, arriving for a visit between 13:00 and 15:30. He will present a passport ending 2475 for check-in. He will need to be escorted for the duration of his access, including through the Lobby and into the Property Viewing Suite, both on an escorted basis. I will accompany him after sign-in and remain the designated escort.

If he arrives a little early, please ask him to wait at the desk and call me once he is checked in. Thanks for logging him as an expected visitor and issuing access accordingly.

Best regards,
Leila Haddad</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;leila.haddad@everpineproperties.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Jin Woo Kim&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2475</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">30.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Leila Haddad&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Property Viewing Suite&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@opalbridgemanufacturing.com
From: radu.popescu@opalbridgemanufacturing.com
Subject: 31/07 visitor access request

Morning,

Lucia Fernandez | 31/07/2026 | 08:30-11:00 | driver&#39;s license ending 5119
Escorted access is required throughout the visit, and Radu Popescu will be the escort.
Please allow entry at Reception, then escorted movement only through the Production Floor Corridor and into the Safety Briefing Room.
Kindly note she must be escorted beyond reception at all times.

Regards,
Radu Popescu</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Radu Popescu&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;radu.popescu@opalbridgemanufacturing.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Lucia Fernandez&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5119</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">31.07</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Radu Popescu&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Production Floor Corridor&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Safety Briefing Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@ironvaleconstruction.com
From: mei.lin@ironvaleconstruction.com
Subject: Please register visitor for 1 August

Hi team,

Could you please expect George Papadopoulos on 01.08.2026 for a morning appointment running from 09:00 to 10:30?

- He will check in using a passport with the last four digits 3760.
- Access should be escorted only.
- Reception is included as escorted access.
- He may then go to the Site Planning Office, also escorted.
- Victor Hughes is the assigned escort, and the visitor must be escorted for the full visit.

Please keep him at reception until Victor Hughes arrives to collect him. Much appreciated for setting this up in advance.

Best,
Mei Lin</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mei Lin&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;mei.lin@ironvaleconstruction.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;George Papadopoulos&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3760</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">01.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Victor Hughes&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Site Planning Office&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@willowcresteducation.com
From: yara.nasser@willowcresteducation.com
Subject: Seminar visitor on 02/08

Hello,

Please add Felix Schneider to the visitor list for 02/08/2026, expected from 14:00 to 16:00. He&#39;ll check in with an ID card (last four digits 6034). Access is unescorted for the Lobby and Seminar Room 2, so he does not need to be met or accompanied after sign-in unless there is a separate desk procedure on the day.

If possible, please direct him straight onward once verified, as he is expected for a scheduled session and should be able to move between the Lobby and Seminar Room 2 without escort.

Thank you,
Yara Nasser</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Yara Nasser&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;yara.nasser@willowcresteducation.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Felix Schneider&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6034</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">02.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Seminar Room <span style="color:#b5cea8;">2</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@tidalcrestsecurity.com
From: bruno.almeida@tidalcrestsecurity.com
Subject: Expected guest - 03.08.2026

Hi Reception,

Please register Noura Al Farsi for a visit on 03.08.2026 from 10:45 to 12:15. She will present a passport ending in 9183. This visit requires escorted access, and she must be escorted beyond Reception for the full duration.

Areas approved:
- Reception - escorted
- Security Operations Center - escorted

I&#39;ll take care of the escorting once she has checked in.

Thanks,
Bruno Almeida</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Bruno Almeida&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;bruno.almeida@tidalcrestsecurity.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Noura Al Farsi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9183</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">03.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Bruno Almeida&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Security Operations Center&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@highmeadowpublishing.com
From: anika.das@highmeadowpublishing.com
Subject: Visitor expected on 04.08.2026

Hello Reception,

Please expect Matej Kral on 04.08.2026 for a visit from 15:30 to 17:30. He will present a driver&#39;s license ending 4407 at check-in. He will need to be escorted for the duration of the visit.

Access approved is limited to the Lobby with escorted access, and the Editorial Suite with escorted access. Sara Bennett is the assigned escort, so please contact her on arrival and ensure Matej is not allowed beyond the front area without accompaniment.

If you could issue the appropriate temporary pass and note the escort requirement on arrival, that would be appreciated.

Best regards,
Anika Das</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Anika Das&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;anika.das@highmeadowpublishing.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Matej Kral&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4407</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">04.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sara Bennett&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Editorial Suite&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@northfieldrobotics.com
From: nikos.georgiou@northfieldrobotics.com
Subject: Re: Visitor access for 05/08

Hi Security,

Please log the following for tomorrow morning:

Valeria Ortiz | 05.08.2026 | 09:15-12:45 | passport ending 1258
Reception (escorted)
Robotics Lab 2 (escorted)
Testing Corridor (escorted)

She requires escorted access throughout the visit and must be escorted beyond reception. I will be the escort for the full time window, so please ring through when she arrives and I’ll come down to collect her.

Thanks,
Nikos Georgiou</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Nikos Georgiou&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;nikos.georgiou@northfieldrobotics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Valeria Ortiz&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1258</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">05.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Nikos Georgiou&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Robotics Lab <span style="color:#b5cea8;">2</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Testing Corridor&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@riverstoneinsurance.com
From: adele.thompson@riverstoneinsurance.com
Subject: Chen Hao visiting on 6 Aug

Good morning,

Could you please note the following visitor for 06.08.2026:

- Chen Hao will be arriving for a meeting between 11:00 and 13:00.
- He will check in using an ID card ending 7341.
- Access is approved for Reception and Meeting Room 7.
- Both areas are unescorted, so he can proceed without an escort once signed in.

Please issue the usual guest pass on arrival and direct him to Meeting Room 7 after check-in.

Kind regards,
Adele Thompson</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Adele Thompson&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;adele.thompson@riverstoneinsurance.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Chen Hao&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7341</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">06.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room <span style="color:#b5cea8;">7</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@meadowlarktextiles.com
From: joseph.carter@meadowlarktextiles.com
Subject: FW: Visitor booking for Friday morning

Hello team,

Please expect Amara Obi on 07.08.2026, scheduled from 08:45 to 10:45, carrying a passport (ending 8610). She requires escorted access and must be escorted beyond the Lobby. Approved areas are the Lobby (escorted) and the Design Studio (escorted).

I’ll accompany her myself once she signs in, so if she arrives a few minutes early that’s fine, just keep her at the front until I come down.

Regards,
Joseph Carter</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Joseph Carter&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;joseph.carter@meadowlarktextiles.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Amara Obi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8610</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">07.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Joseph Carter&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Design Studio&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@silvergrovebank.com
From: lebo.nkosi@silvergrovebank.com
Subject: Visitor for 08/08 - Julien Martin

Hi Reception,

Please add Julien Martin to the visitor list for 08.08.2026, from 13:15 to 14:45. He’ll be checking in with a driver&#39;s license ending 2087 and will require escorted access for the visit.

Approved areas only:
- Reception (escorted)
- Client Advisory Room (escorted)

Clara Evans is the designated escort, so please contact her when Julien arrives and make sure he is escorted before moving past reception.

Many thanks,
Lebo Nkosi</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Lebo Nkosi&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;lebo.nkosi@silvergrovebank.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Julien Martin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2087</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">45</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Clara Evans&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Client Advisory Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@cobaltvistaenergy.com
From: sara.bennett@cobaltvistaenergy.com
Subject: Visitor expected on 09.08.2026

Hello Reception Team,

Please expect Haruto Watanabe on 09.08.2026 for a visit scheduled from 10:00 to 12:00. He will present a passport ending in 6922 at check-in. Please note that he requires escorted access for the duration of the visit and must be escorted beyond the lobby.

Access approved for the Lobby under escorted access, and the Control Room Briefing Area under escorted access as well. I will accompany him, but please mark the visit clearly as escort-required when he arrives.

If there are any issues locating me at arrival time, feel free to call.

Best regards,
Sara Bennett</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sara Bennett&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;sara.bennett@cobaltvistaenergy.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Haruto Watanabe&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6922</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Sara Bennett&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Control Room Briefing Area&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@goldenreedconsulting.com
From: victor.hughes@goldenreedconsulting.com
Subject: Salma Benali visiting this afternoon

Hi team,

Please register the following visitor for 10.08.2026.

Salma Benali | 14:30-17:30 | ID card ending 3154
Access: Reception (unescorted) | Meeting Room 4D (unescorted)

She does not require an escort, so she can proceed directly through reception and on to Meeting Room 4D once signed in. Please issue the usual visitor pass for that time window.

Many thanks,
Victor Hughes</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Victor Hughes&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;victor.hughes@goldenreedconsulting.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Salma Benali&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">3154</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Meeting Room 4D&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@stoneharborrealty.com
From: clara.evans@stoneharborrealty.com
Subject: Please log visitor for 11/08

Good morning,

Could you please add the following visitor to tomorrow morning&#39;s list:

- Bogdan Iliev, arriving on 11.08.2026
- Visit window: 09:30 to 11:00
- Passport presented at entry, ending 5496
- Access covers the Lobby and the Sales Gallery, both on an escorted basis

This visit requires escorted access throughout, and the visitor must be escorted beyond the lobby. I will be the escort for the appointment, so if he arrives a little early, please have him wait until I come down.

Thanks very much for your help with this.

Kind regards,
Clara Evans</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Clara Evans&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;clara.evans@stoneharborrealty.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Bogdan Iliev&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">5496</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Clara Evans&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Sales Gallery&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@everstreamtelecom.com
From: peter.novak@everstreamtelecom.com
Subject: Re: Visitor access request for Priyanka Sen

Hello,

Please note an expected visitor, Priyanka Sen, on 12.08.2026 from 16:00 to 18:30. She will check in using a driver&#39;s license (last four digits 8720). Her access is limited to Reception (escorted) and the Network Operations Room (escorted).

This visit requires escorted access, and she must be escorted for entry beyond reception. Marta Zielinska is the designated escort for the appointment, so please direct Priyanka to wait at Reception until Marta Zielinska arrives to collect her.

If you need anything else added to the visitor log, please let me know.

Regards,
Peter Novak</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Peter Novak&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;peter.novak@everstreamtelecom.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Priyanka Sen&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">8720</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Marta Zielinska&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Network Operations Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: lobbydesk@oakwellhospitality.com
From: marta.zielinska@oakwellhospitality.com
Subject: Visitor arriving 13 August

Hi,

Please expect Diego Paredes on 13.08.2026, scheduled from 11:15 to 13:15. He&#39;ll check in with a passport ending 4613. This visit requires escorted access, so he must be escorted during the approved visit period.

Areas approved:
- Lobby (escorted)
- Banquet Planning Office (escorted)

I&#39;ll meet him after check-in.

Best,
Marta Zielinska</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Marta Zielinska&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;marta.zielinska@oakwellhospitality.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Diego Paredes&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">4613</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">15</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Marta Zielinska&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Banquet Planning Office&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@horizonforgeai.com
From: lina.ibrahim@horizonforgeai.com
Subject: Visitor expected on 14/08

Hello Reception Team,

Please expect Andrei Marin on 14/08/2026 from 10:30 to 12:30. He will present an ID card ending in 1004 at check-in. His visit is straightforward and he does not require an escort for this appointment.

Please allow him unescorted entry to Reception and the Demo Theater during that time window. If anything changes when he arrives, please give me a call, but as scheduled he should be able to proceed on his own to those two locations.

Many thanks for your help with this.

Best regards,
Lina Ibrahim</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Lina Ibrahim&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;lina.ibrahim@horizonforgeai.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Andrei Marin&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">1004</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">14.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">12</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Demo Theater&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@baysideprocurement.com
From: elif.kaya@baysideprocurement.com
Subject: Please register visitor for 15.08.2026

Good morning,

Please register the following visitor for the morning of 15.08.2026.

Noah Mensima | 08:30-10:00 | passport ending 9842
Reception | escorted
Vendor Meeting Room | escorted

This visitor will need to be escorted for the full visit. Elif Kaya will be the escort, and access should be limited to Reception and the Vendor Meeting Room only during the booked time.

Thank you,
Elif Kaya</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Elif Kaya&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;elif.kaya@baysideprocurement.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Noah Mensima&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">9842</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">08</span>:<span style="color:#b5cea8;">30</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">10</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Elif Kaya&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Vendor Meeting Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@wildpinesoftware.com
From: rina.perera@wildpinesoftware.com
Subject: Visitor access request for 16 Aug

Hi Front Desk,

Could you please note an expected visitor for the afternoon of 16 Aug 2026?

- Takeshi Mori will be arriving between 13:45 and 15:15.
- He will check in with a driver&#39;s license ending in 2368.
- Access is to the Lobby and Development Pod 6.
- Both of those areas are escorted access only.
- He must be escorted beyond the Lobby, and Owen Walsh is the designated escort for the visit.

Please have him signed in on arrival and held at the front until Owen Walsh collects him. Appreciate the support.

Kind regards,
Rina Perera</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Rina Perera&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;rina.perera@wildpinesoftware.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Takeshi Mori&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;drivers_license&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">2368</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">16.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">13</span>:<span style="color:#b5cea8;">45</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">15</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Owen Walsh&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Lobby&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Development Pod <span style="color:#b5cea8;">6</span>&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@greystoneanalytics.com
From: owen.walsh@greystoneanalytics.com
Subject: Monday visitor - Zahra Rahimi

Hello Security,

Please expect Zahra Rahimi on 17.08.2026, scheduled from 09:00 to 11:30, arriving with a passport ending 7544. She will require escorted access for the entire visit, including Reception, the Analytics War Room, and the Client Demo Lab (all escorted areas).

Please sign her in at Reception and keep her there until collected. Escorted access is required beyond the entry point, and I&#39;ll accompany her through the approved spaces during the meeting window.

Thanks very much for arranging this.

Best,
Owen Walsh</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Owen Walsh&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;owen.walsh@greystoneanalytics.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Zahra Rahimi&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;passport&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">7544</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">09</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">11</span>:<span style="color:#b5cea8;">30</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">true</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Owen Walsh&quot;</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Analytics War Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Client Demo Lab&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;escorted&quot;</span>
          }
        ]
      }
    }
  }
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@cedarstoneimports.com
From: mpho.dube@cedarstoneimports.com
Subject: Visitor booking for Ana Milosevic

Hi team,

Please add Ana Milosevic to the visitor list for 18.08.2026, from 15:00 to 17:00. She&#39;ll check in using an ID card ending 6271.

Approved areas:
- Reception - unescorted
- Sample Review Room - unescorted

No escort is needed for this visit, so she can proceed independently within those approved spaces once signed in. Thanks for taking care of it.

Regards,
Mpho Dube</pre></div>
</div>
<div style="flex:1 1 520px; min-width:320px;">
<h4>Ground truth (JSON)</h4>
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:12px; background:rgba(127,127,127,0.08);"><pre style="margin:0; overflow:auto; white-space:pre; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">{
  <span style="color:#9cdcfe;">&quot;sender&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#ce9178;">&quot;Mpho Dube&quot;</span>,
    <span style="color:#9cdcfe;">&quot;email&quot;</span>: <span style="color:#ce9178;">&quot;mpho.dube@cedarstoneimports.com&quot;</span>
  },
  <span style="color:#9cdcfe;">&quot;visit&quot;</span>: {
    <span style="color:#9cdcfe;">&quot;who&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;visitor&quot;</span>: <span style="color:#ce9178;">&quot;Ana Milosevic&quot;</span>,
      <span style="color:#9cdcfe;">&quot;id&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;type&quot;</span>: <span style="color:#ce9178;">&quot;id_card&quot;</span>,
        <span style="color:#9cdcfe;">&quot;last4&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">6271</span>&quot;</span>
      }
    },
    <span style="color:#9cdcfe;">&quot;details&quot;</span>: {
      <span style="color:#9cdcfe;">&quot;when&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;date&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">18.08</span>.<span style="color:#b5cea8;">2026</span>&quot;</span>,
        <span style="color:#9cdcfe;">&quot;time&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;start&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">15</span>:<span style="color:#b5cea8;">00</span>&quot;</span>,
          <span style="color:#9cdcfe;">&quot;end&quot;</span>: <span style="color:#ce9178;">&quot;<span style="color:#b5cea8;">17</span>:<span style="color:#b5cea8;">00</span>&quot;</span>
        }
      },
      <span style="color:#9cdcfe;">&quot;access&quot;</span>: {
        <span style="color:#9cdcfe;">&quot;escort&quot;</span>: {
          <span style="color:#9cdcfe;">&quot;required&quot;</span>: <span style="color:#dcdcaa;">false</span>,
          <span style="color:#9cdcfe;">&quot;name&quot;</span>: <span style="color:#dcdcaa;">null</span>
        },
        <span style="color:#9cdcfe;">&quot;areas&quot;</span>: [
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Reception&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          },
          {
            <span style="color:#9cdcfe;">&quot;area&quot;</span>: <span style="color:#ce9178;">&quot;Sample Review Room&quot;</span>,
            <span style="color:#9cdcfe;">&quot;mode&quot;</span>: <span style="color:#ce9178;">&quot;unescorted&quot;</span>
          }
        ]
      }
    }
  }
}</pre></div>
</div>
</div>

</details>
