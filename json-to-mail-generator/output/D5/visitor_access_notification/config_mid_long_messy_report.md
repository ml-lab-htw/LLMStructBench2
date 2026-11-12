# Dataset Report

- Cases: **71**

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
| `pEscortRequired` | `0.65` |
| `pEscortIsSender` | `0.7` |
| `pVisitorIdTypePassport` | `0.4` |
| `maxAreas` | `3` |
| `pIncludeUnescortedArea` | `0.35` |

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northquayanalytics.com
From: aisha.khan@northquayanalytics.com
Subject: Visitor in on 05/07 - Hiro Tanaka

Hi reception,

Please expect Hiro Tanaka on 05.07.2026, arriving for a 09:00 to 11:30 visit. He’ll be using a passport ending 4821 for check-in. Just flagging this ahead of time so there’s no hold-up at the desk when he gets in.

Important bit: he will need to be escorted for the visit. Access is only for Reception and Conference Room A, and both of those are on an escorted basis. I’ll escort him myself after he signs in, so if he comes a few mins early that’s fine, I can come down.

Could you please issue whatever temporary visitor pass is standard and note that he should not proceed unaccompanied beyond reception.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@verdantforge.com
From: luca.bianchi@verdantforge.com
Subject: Mariana Costa access for 6 July

Afternoon,

Mariana Costa | 06.07.2026 | 13:15-15:15 | driver&#39;s license ending 1734
Lobby - unescorted
Meeting Room 3B - unescorted

Please have her cleared for those two areas only. No escort is needed for this visit. If she asks where to go, Meeting Room 3B is the destination. thank you.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@silvercircuitlabs.com
From: nadia.elmansouri@silvercircuitlabs.com
Subject: FW: Visitor notice for 07.07

Hello team,

Could you please register Jonas Meyer for Tuesday, 07.07.2026? He is expected from 10:00 until 12:00 and will present an id card ending in 6609 at arrival.

A few access notes below:
- Reception (escorted only)
- Lab A (escorted only)
- R&amp;D Floor 2 (escorted only)
- He must be escorted for the full visit, not just signed in and sent up
- Peter Novak will be the escort once Jonas Meyer is checked in

If he turns up a little before 10:00 thats okay, but pls ask him to wait at reception until Peter Novak comes down. This one is for lab/R&amp;D access, so just making sure it stays tight.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@harborstoneenergy.com
From: priya.raman@harborstoneenergy.com
Subject: Daniel Okafor coming in 8 July

Hi Security,

Please note Daniel Okafor is expected on 08.07.2026 from 14:30 to 16:00 (passport ending 9245). He will require escorted access for the whole visit. Approved locations are Lobby (escorted) and Conference Room C (escorted), nothing else.

I’ll accompany him, but just to be crystal clear, he must be escorted beyond the lobby and should not be allowed to move around on his own. If the desk could ring me when he arrives, that would help. Sorry, bit of a last-min reminder.

Regards,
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
Subject: quick visitor heads-up - Miguel Herrera

Hi,

Please expect Miguel Herrera on 09.07.2026 between 08:45 and 10:15. He’ll check in with an id card ending 3187. No escort is needed for this one.

Allowed area:
- Reception (unescorted)

That should be all, unless the desk needs anything else from me. Thanks!!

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
Subject: visitor for 19/08 - Kofi Asare

Hi reception,

Please expect Kofi Asare on 19.08.2026, arriving for a visit from 10:15 to 12:15. He&#39;ll present a passport ending 3908 at check-in. He requires escorted access for the full visit, so please do not release him past the lobby unaccompanied.

Access needed is lobby (escorted) and then the Tasting Room (also escorted). I’ll escort him myself; escorted access is required throughout that time window.

If he shows a little early, that&#39;s fine, just keep him at the front desk and ring me.

Thanks,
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
Subject: FW: visitor access request 20 Aug

Please log this one for Thursday:

Rafael Lima | 20.08.2026 | 14:00-16:30 | driver&#39;s license ending 8146
Reception - escorted
Bio Lab 1 - escorted
Escort is required beyond the desk; Nadia El Mansouri will be the escort for the visit.

Sorry, sending a bit late. If he arrives before 14:00, please hold him at reception until Nadia El Mansouri picks him up.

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

Hello team,

Could you please register a guest for me on 21/08/2026?

- Stefan Petrov, in the building from 11:00 to 12:00
- passport ending in 2685 for ID check
- access for the Lobby (unescorted)
- access for the Design Review Room (unescorted)

No escort is needed for this one, so he can proceed on his own between the lobby and the Design Review Room during that hour. Please issue the usual visitor pass when he arrives. thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@northspiremobility.com
From: joao.pereira@northspiremobility.com
Subject: Re: visitor on 22.08

Hi Security,

Please note expected visitor Yasmin Alami on 22.08.2026, here from 09:45 until 13:15, carrying an ID card with last four digits 9437. She must be escorted for the visit, including at reception and for all movement after that. Joao Pereira will be the escort.

Approved areas are Reception (escorted), Mobility Lab (escorted), and Prototype Garage (escorted). Please keep the pass restricted accordingly and don’t allow unaccompanied entry to the lab or garage. sorry if this is obvious, just putting it all in one place.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@bluecanyonmining.com
From: irena.markovic@bluecanyonmining.com
Subject: access note - Sunil Peris, 23 Aug

Hi,

Please add Sunil Peris to the visitor list for 23.08.2026, scheduled 13:30-15:30. He’ll check in with a passport ending 1579. He requires escorted access the whole time.

Areas:
- Reception (escorted)
- Geology Briefing Room (escorted)

Radu Popescu is the named escort, so please make sure Sunil waits at reception until Radu arrives and accompanies him onward. That&#39;s all from me.

Regards,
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
Subject: Visitor in on 24/08 - Mateusz Zielinski

Hi front desk,

Could you please expect Mateusz Zielinski on 24.08.2026, arriving for an 08:15 to 10:15 visit. He’ll be presenting a driver&#39;s license ending 4850 at sign-in. He will need to be escorted for the full visit, not just checked through reception.

Access needed is Lobby (escorted) and then Administration Wing (escorted). I’ll escort him myself, so if he arrives a few min early just have him wait there and ring me. Sorry, bit last minute.

Thanks,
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
Subject: Luis Andrade visit Thursday

Hi,

Luis Andrade | 25.08.2026 | 14:45-17:15 | passport ****7021
Reception - unescorted
Screening Room - unescorted

Please badge him through for those areas only. No escort is needed for this one. If he gets in a touch before 14:45 that&#39;s fine.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@clearbrookagri.com
From: bogdan.stancu@clearbrookagri.com
Subject: Please log Nadia Farouk for 26 Aug

Hello team,

Please put Nadia Farouk on the visitor list for 26.08.2026.

- passport ending 3349
- expected from 10:00 until 12:30
- she will require escorted access throughout
- Reception (escorted)
- Agronomy Lab (escorted)
- Field Ops Office (escorted)

I’ll be the one accompanying her, but to be clear she must be escorted beyond reception and between the approved spaces above. If there is any delay at the desk, please call through rather than send her on. Sorry if this is a bit clunky, doing this between meetings.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@harborpeakshipping.com
From: alina.stoica@harborpeakshipping.com
Subject: RE: expected visitor 27.08

Hi Reception,

Please expect Javier Morales on 27.08.2026 for a morning visit, 09:30-11:30. He’ll check in using an ID card (last four 9180). He requires escorted access, and must be escorted beyond the Lobby as well as into the Port Logistics Room.

Kwame Mensah is the assigned escort for this visit. Approved route/areas are Lobby (escorted) and Port Logistics Room (escorted) only. If Javier turns up a little early, no problem, just hold him at the desk until Kwame is available to collect him.

Many thanks,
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
Subject: Ines Duarte on 28/08

Hi, please expect Ines Duarte on 28.08.2026, here from 11:15 to 13:45, checking in with passport ****6517. She can come through unescorted for Reception and the Investor Meeting Room.

- Reception (unescorted)
- Investor Meeting Room (unescorted)

Thanks a lot — if she arrives a bit before 11:15 that should still be okay.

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
Subject: visitor coming in 29.08

Hi reception,

Please expect Keiko Matsuda on 29.08.2026, arriving for a visit from 15:00 to 18:00. She’ll be checking in with a driver’s license ending 2794. She will need to be escorted for the full visit, not just past the front desk.

Access is only for the Lobby and the Server Demo Room, both on an escorted basis. I’ll escort her myself, so if she arrives a few min early please have her wait in the Lobby and call through. Nothing else should be opened up for this visit.

Thanks — a bit last minute, sorry.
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

Morning,

Abdulrahman Saleh | 30/08/2026 | 10:30-12:00 | passport ****5432
This guest requires escorted access beyond Reception.
Escort will be Priya Raman.
Approved route: Reception (escorted), then Studio B (escorted).

If he shows up before 10:30, pls keep him at Reception until Priya Raman comes down. Thanks.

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
Subject: RE: visitor access for 31.08

Hi,

Please log a visitor for the morning of 31.08.2026:

- Eliska Novakova, presenting an ID card ending in 8069
- Expected on site from 08:45 until 11:45
- She must be escorted for the visit, including movement beyond Reception
- Escort will be handled by Sandeep Malhotra

Approved locations are:
- Reception (escorted)
- Chemistry Lab 3 (escorted)
- Safety Control Room (escorted)

If there is any hold-up at sign-in, just ring through and keep her at Reception until I get there. Lab access should not be unaccompanied at any point. Sorry, bit messy sending this so close to the date.

Regards,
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
Subject: Tendai Moyo coming by on 1 Sept

Hi team,

Please expect Tendai Moyo on 01.09.2026 between 13:00 and 14:30, with passport (last four 1673). Access is fine without an escort. He can come through the Lobby and go to Consultation Room 2, both unescorted.

That should be all really. If he asks for me and I&#39;m tied up, he doesn&#39;t need to be held at the desk.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@opalwaveelectronics.com
From: yusuf.demir@opalwaveelectronics.com
Subject: Helena Gruber access 02/09

Hi,

Helena Gruber is expected on 02.09.2026 from 09:15 to 12:15. She’ll present a driver’s license ending 4958, and she will need to be escorted for all approved movement in the building.

Areas cleared:
- Reception - escorted
- Electronics Lab - escorted

I’ll accompany her once she checks in, so pls call me when she arrives. If I’m delayed for a minute, just keep her in Reception; she must be escorted beyond that point. thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@ridgepointnonprofit.com
From: chloe.martin@ridgepointnonprofit.com
Subject: visitor coming by thurs afternoon

Hi reception,

Could you please expect Farid Jalili on 03.09.2026, arriving for a 14:00 to 16:00 visit. He’ll be checking in with a passport ending 7208. No escort is needed for this one, so he can come through Reception on his own and head to the Community Room unescorted as well.

If there’s any issue finding the booking just call or ping me. Sorry, sending this a bit late. Please badge him for the two-hour window only.

Thanks,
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
Subject: Re: access setup for Ji Eun Park on 04/09

Need a visitor pass set up for Ji Eun Park.

Ji Eun Park | 04/09/2026 | 10:00-13:30 | passport ****3845
Escort is required for the full visit, and Marek Wisniewski will be the escort.
Lobby (escorted) | Renewables Briefing Room (escorted) | Control Systems Lab (escorted)

Please do not release access beyond the Lobby unless escorted. I know that sounds obvious, just putting it in writing because the lab side gets missed sometimes. thx.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@crestlineapparel.com
From: talia.cohen@crestlineapparel.com
Subject: FW: visitor for Friday late morning

Hello,

Please add the following visitor for 05.09.2026:

- Damir Kovac will be onsite from 11:30 until 12:30.
- He’ll present an ID card ending in 9136 at check-in.
- He requires escorted access for the visit.
- Adele Thompson is the assigned escort.
- Reception access should be escorted.
- Merchandising Studio access should also be escorted.

If he arrives a few minutes early that’s fine, but please keep him at Reception until Adele Thompson picks him up. We had a near-miss last month with someone wandering upstairs, so I’d rather overstate it than understate it.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: site.security@highcrestwater.com
From: andres.fuentes@highcrestwater.com
Subject: Olga Karpova visit - 6 Sept, morning

Morning,

Please log Olga Karpova for 06.09.2026, 08:30-10:30. She’ll check in using a passport (last four 2716). This visit requires escorted access, and she must be escorted beyond Reception; Andres Fuentes is the escort on record.

Access requested is Reception (escorted) and the Water Testing Lab (escorted). If she shows up before 08:30, no problem, but please hold her in Reception until the escort is there. Sorry for the scrappy note, sending between meetings.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@blueorchidventures.com
From: siti.rahman@blueorchidventures.com
Subject: Marco Bellini expected 7/9 afternoon

Hi team — Marco Bellini is expected on 07.09.2026 for a visit from 15:15 to 17:15, and he’ll show a driver’s license ending 6451 at the desk.

- Lobby (unescorted)
- Partner Meeting Room (unescorted)

No escort needed for this booking, so once checked in he can proceed on his own. If the name sounds familiar, yes, same Marco as before I think, just a new entry for that afternoon slot.

Thanks,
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
Subject: visitor tmrw - Laila Rahimi

Hi reception,

Please expect Laila Rahimi on 08.09.2026, coming in from 09:00 to 11:00. Her ID document is a passport ending 5320. She can be checked in at Reception only under escorted access, and after that she will need to be escorted to Automation Cell 4 as well. This is not an open badge visit, she must be escorted for the whole access window.

I&#39;ll pick her up, but just to be clear for the desk: escorted access is required beyond the front desk and also at Reception handling. If she gets in a bit early, please keep her there until I arrive. sorry if this is obvious, just dont want confusion on the day.

Areas approved:
- Reception (escorted)
- Automation Cell 4 (escorted)

Thanks,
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
Subject: Tommaso Ricci access block for 09/09

Need this logged for Wednesday.

Tommaso Ricci | 09.09.2026 | 13:45-16:15 | id card ending 8801
Lobby - escorted
Materials Lab - escorted
Escort is required for the visit, and Mila Jovanovic will be the escort.

Please don&#39;t release him unaccompanied past the lobby; he needs escorted access for both approved areas during that whole window. If he&#39;s early, just seat him there and ping Mila. thx.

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
Subject: Please register Nikhil Joshi on 10 Sept

Hi,

Could you please have Nikhil Joshi on the visitor list for 10.09.2026, expected from 10:15 until 12:15.

- passport ending 4172
- access at Reception (unescorted)
- access to the Supplier Review Room (unescorted)

No escort is needed for this visit, so he can be signed in and directed through on his own for the approved areas above. If anything looks off with the document, just call me, otherwise it should be straightforward. Bit of a routine supplier meeting, nothing fancy.

Thanks,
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
Subject: FW: visitor for Friday afternoon

Please note Sebastian Muller is booked in for 11.09.2026, 14:30-17:30 (driver&#39;s license ending 7639). Access should be limited to Lobby (escorted), Game Testing Room (escorted), and Creative Studio (escorted). He requires escorted access for the entire visit and must be escorted beyond the lobby; Mouna Trabelsi is the assigned escort.

If he lands a little before 14:30 that&#39;s fine, just hold him in the lobby area until pickup. Not a public walkaround, so pls no solo wandering through the studio side.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception.security@northcoastpackaging.com
From: daniela.ibarra@northcoastpackaging.com
Subject: Aarav Mehta coming in 12/09 early

Morning — please expect Aarav Mehta on 12.09.2026 between 08:45 and 10:15, travelling on a passport ending 2048. He will need to be escorted for the visit, including Reception handling and then the Packaging Line Viewing Area.

Approved spots only:
- Reception (escorted)
- Packaging Line Viewing Area (escorted)

I&#39;ll accompany him once checked in, so if he shows up before me just keep him at the desk. Gracias,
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
Subject: visitor coming by 13.09.2026

Hi reception,

Please expect Moussa Diop on 13.09.2026, here from 11:00 to 13:00. He’ll check in with an id card ending 5914. Access is fine without an escort — he can go unescorted in the Lobby and also unescorted in the Design Workshop.

If anything looks off at sign-in just call me, thx. I may be in and out of the workshop around then but he is expected for that full window. Sorry, sending this a bit late.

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
Subject: Visitor coming in 10/07 - Amina Yusuf

Hi reception,

Please expect Amina Yusuf on 10.07.2026, arriving for an 11:00 to 13:30 visit. She’ll be checking in with a passport ending 5512. She requires escorted access, and must be escorted beyond Reception; I’ll handle that part when she arrives, though if she&#39;s early pls give me a quick ring.

Access needed is Reception (escorted) and then Engineering Bay 1 (also escorted). If anything on the sign-in desk needs confirming just call out. Thanks.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@brightharborfoods.com
From: helena.sousa@brightharborfoods.com
Subject: Re: visitor for Saturday afternoon

Need this logged for 11/07 please.

Wei Chen | 15:00-17:00 | driver&#39;s license ****4076
Lobby access - escorted
Warehouse Office - escorted
This visitor requires escorted access the whole time, and Mateo Alvarez is the escort assigned.

If Wei shows up a bit before 3, that&#39;s okay, just have security hold him in the lobby until Mateo Alvarez picks him up. thank you.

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

Hey team,

Can you set up access for Elena Ionescu on 12.07.2026? A few details below so there’s no mix-up:

- coming in 09:30 and out by 12:30
- passport ending in 2863
- Reception only on an escorted basis
- Boardroom 2 also escorted
- she will need to be escorted at all times beyond the desk

I’ll pick her up myself, but just to be clear the visit is not unaccompanied access at any point. If she arrives while I’m stuck upstairs for a minute, please keep her at Reception and call me. Sorry, bit messy this morning.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@redcedarlogistics.com
From: isabelle.moreau@redcedarlogistics.com
Subject: Ravi Menon on 13.07

Please note Ravi Menon is expected on 13.07.2026 from 10:15 to 11:45 (ID card, last four 7740). He can be checked in for Lobby access (unescorted) and Meeting Room 2A (unescorted).

No special handling needed apart from the usual sign-in. If someone asks where he is headed, it&#39;s just Meeting Room 2A after the lobby. Merci.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@atlasmereholdings.com
From: mateo.alvarez@atlasmereholdings.com
Subject: FW: Yuki Nakamura access Tuesday

Please add Yuki Nakamura to the visitor list for 14/07/2026, 13:00-16:30, passport ending 1905. This guest requires escorted access and must be escorted beyond Reception.

Areas for the pass:
- Reception - escorted
- Data Center Viewing Room - escorted

I’ll accompany her, just dont release access beyond the front unless I’m there or security has eyes on it first. Thanks.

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
Subject: visitor coming in 15/07 early

Hi reception,

Please expect Omar Haddad on 15.07.2026, arriving for an 08:30 to 10:30 visit. He’ll check in using a driver&#39;s license ending 6318. He will need to be escorted for the whole visit, not cleared to move around on his own. Fatima Zahra is the assigned escort.

Access should be limited to Reception and then Lab B, both on an escorted basis only. If he gets there a few mins early that’s fine, just have him wait at front desk until Fatima Zahra picks him up. Sorry, bit of a clunky note, but wanted it clear.

Thanks,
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
Subject: Re: Carlos Mendez visitor access 16 July

Morning,

Carlos Mendez | 16.07.2026 | 11:45–14:15 | passport ending 8457
This visitor requires escorted access throughout the visit.
Escort on record: Fatima Zahra.
Please allow entry to Lobby, Conference Room B, and Executive Floor Reception, all escorted only.

He should not be sent upstairs alone btw. If there’s any hold-up, just keep him in the lobby and ring me. thx.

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
Subject: Linh Nguyen coming by Friday afternoon

Hi team,

Could you please register Linh Nguyen for a visit on 17/07/2026 from 14:00 to 15:00.

- bringing an ID card, last four 2591
- access for Reception (unescorted)
- access for Training Room 1 (unescorted)

No escort is needed for this one, so once checked in she can proceed on her own to the approved rooms above. If anything on the badge print looks off, just call me, but it should be straightforward enough.

Best,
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
Subject: FW: guest access for Saturday demo

Hello,

Please note Samuel Boateng is expected on 18.07.2026 from 09:15 to 11:15 (passport ending 5026). He requires escorted access for the duration of the visit, and I’ll accompany him after check-in.

Approved route/areas are: Lobby (escorted) and Product Demo Suite (escorted). Please don’t release him past the lobby unless I’m there; escorted access is mandatory in this case. If he arrives a touch before 9:15, no problem, just seat him in the lobby and I’ll collect him. Sorry for the slightly last-minute send.

Regards,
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
Subject: Aya Suzuki visit - please log

Hi,

Please set up access for Aya Suzuki on 19 July 2026, 16:00 to 18:00. She’ll present a driver&#39;s license ending in 1148, and she must be escorted beyond reception.

Areas approved:
- Reception — escorted
- Quality Lab — escorted

Elena Ruiz is the escort for this visit, so if Aya arrives before Elena gets downstairs, pls keep her at the desk area until pickup. That should be it, I think.

Thanks,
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
Subject: Visitor in on 20/07 - Ahmed El Sayed

Hi reception,

Please expect Ahmed El Sayed on 20.07.2026, coming in between 10:30 and 12:30. He’ll be checking in with a passport ending 9384. No escort is required for this visit, so after check-in he can proceed as approved.

Access is as follows: the Lobby is escorted access only at entry/check-in, and Meeting Room 5C is cleared for him without escort. If you need to ring up when he arrives that’s fine too, but there isn’t an escort requirement on this one.

thanks,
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
Subject: Re: Sofia Rossi visit 21.07

Sofia Rossi | 21.07.2026 | 13:30-17:00 | id card ending 3612
Please badge her in at Reception only; from there she will need to be escorted for the full visit.
Assembly Floor Viewing Deck - escorted access only
Conference Room D - escorted access only
Escort on record: Tariq Rahman, I&#39;ll pick her up. yeah sorry sending this a bit rough.

Best,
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
Subject: Quick heads-up for Wednesday morning visitor

Hello,

Can you please log Bongani Dlamini for a short visit on 22/07/2026. He should arrive around 09:00 and be out by 09:45, and he’ll present a passport with the last four digits 7203.

A few details so there’s no confusion:
- reception access is unescorted
- only Reception is needed for this visit
- no escort is required

It should be a straightforward check-in/check-out. If he arrives a few mins early that’s okay.

Gracias,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@ivoryharborlegal.com
From: hana.lee@ivoryharborlegal.com
Subject: Petar Dimitrov arriving 23 July

Hi,

Please expect Petar Dimitrov on 23.07.2026 for an afternoon meeting, 15:15 to 17:15. He’ll check in using a drivers license (last 4: 4471).

This visitor must be escorted beyond the front area. Lobby access is escorted, and the Client Meeting Suite is also escorted access only. I’ll handle the escort personally when he arrives, but just to be clear for the desk: he requires an escort for the visit and shouldn’t be sent through alone.

If there’s any issue reaching me at the exact minute he comes in, please keep him in the Lobby until I come down.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@sunwardmarine.com
From: kwame.mensah@sunwardmarine.com
Subject: Claire Dubois visitor access for 24.07

Morning — please have Claire Dubois on the list for 24.07.2026, expected 08:00-10:00. She’ll show a passport ending 8065. This visit requires escorted access, and Joseph Carter is the assigned escort.

Areas approved:
- Reception (escorted)
- Dock Operations Office (escorted)

Please do not release her onward without Joseph Carter; she must be escorted for the full movement between Reception and the Dock Operations Office. bit early, sorry for the choppy note.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@emberlinretail.com
From: camila.torres@emberlinretail.com
Subject: heads-up for Saturday visitor

Hi reception,

Could you please expect Ivan Horvat on 25.07.2026, sometime between 12:00 and 14:00. He’ll be checking in with an ID card ending 2950. He does not need an escort, so unescorted access is fine for the Lobby and the Showroom.

If you need to note it differently on the desk sheet, that’s okay too — just making sure he isn’t held up downstairs. Thanks.

Camila Torres
camila.torres@emberlinretail.com</pre></div>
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
Subject: Visitor on 26/07 - Mina Park

Please log the following for tomorrow, thanks.

Mina Park | 26.07.2026 | 10:00-13:00 | passport ending 5789
Escorted access is required for the full visit.
Reception (escorted)
Conference Room E (escorted)
Executive Briefing Center (escorted)
Arjun Patel will be the escort.

Bit of a tight schedule on my side, so if there are any issues at check-in please ring me directly.

Arjun Patel
arjun.patel@bluehollowfinance.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@crestpointhealth.com
From: zanele.mokoena@crestpointhealth.com
Subject: Please register visitor for 27 July

Hi team,

Can you put this one on the list for Monday. Tomasz Nowak is due in on 27.07.2026, arriving for a 09:45 to 11:45 visit, and he’ll present a driver’s license ending 1346 at check-in.

- Reception access should be escorted
- Clinical Lab access should also be escorted
- He will need to be escorted beyond reception for the whole visit
- Lebo Nkosi is the assigned escort

Sorry, sending this a bit later than planned. Please make sure the pass isn’t issued as free movement by mistake.

Thanks,
Zanele Mokoena
zanele.mokoena@crestpointhealth.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: guestaccess@westharboraviation.com
From: emre.yilmaz@westharboraviation.com
Subject: re: Natalia Silva visit - 28.07

Reception/security,

Please expect Natalia Silva on 28.07.2026 for a visit running 14:15 to 16:45, passport (last four 6624). She requires escorted access for the duration and must be escorted beyond the Lobby; from there she is cleared only for the Hangar Conference Room (escorted as well). I’ll escort her myself, so if she arrives a little early just keep her at the front until I get down.

Small chance I’m coming from another meeting so maybe 2-3 mins behind, but escorted access is still required and she shouldn’t be waved through alone. Thanks for catching that if it gets busy.

Emre Yilmaz
emre.yilmaz@westharboraviation.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@granitewaveit.com
From: aoife.murphy@granitewaveit.com
Subject: visitor booking for 29th - Khalid Mansoor

Hi,

Please expect Khalid Mansoor on 29.07.2026 between 11:30 and 12:30. He’ll check in using an ID card ending 8892. No escort is needed for this one.

Areas approved:
- Reception, unescorted
- Interview Room 4, unescorted

That should be everything, unless the desk needs anything else from me. If he turns up a few mins early that’s fine. Cheers,

Aoife Murphy
aoife.murphy@granitewaveit.com</pre></div>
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@everpineproperties.com
From: leila.haddad@everpineproperties.com
Subject: visitor coming in Thurs afternoon

Hi reception,

Could you please expect Jin Woo Kim on 30.07.2026, arriving for a 13:00 to 15:30 visit. He’ll be presenting a passport ending 2475 at check-in. This one definitely requires escorted access, so please do not send him onward alone — he must be escorted for the whole visit.

Access needed is only for the Lobby and then the Property Viewing Suite, both on an escorted basis. I’ll escort him myself once he arrives, but if he’s early just have him wait in the lobby area and give me a call. sorry if this is a bit last minute.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security.desk@opalbridgemanufacturing.com
From: radu.popescu@opalbridgemanufacturing.com
Subject: FW: early visitor on 31/07

Reception / Security,

Lucia Fernandez | 31/07/2026 | 08:30-11:00 | driver&#39;s license ending 5119.
She will need to be escorted for the full visit, not unaccompanied beyond reception. Escort will be Radu Popescu.
Please allow escorted access to Reception, the Production Floor Corridor, and the Safety Briefing Room only.

If she shows up a little before 08:30 that&#39;s fine, just keep her at front desk until I get there. thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@ironvaleconstruction.com
From: mei.lin@ironvaleconstruction.com
Subject: George Papadopoulos visit - 1 Aug

Hello,

Please add the following visitor for Saturday:

- George Papadopoulos, coming in on 01.08.2026 from 09:00 until 10:30
- ID will be a passport, last four digits 3760
- He must be escorted beyond Reception; escorted access is required for the entire appointment
- Victor Hughes will be the escort on the day
- Approved route/areas: Reception (escorted) and Site Planning Office (escorted)

Would you mind checking him in and contacting Victor Hughes on arrival. If there are any issues with the passport details at the desk just ring me, though it should be straightforward enough.

Regards,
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
Subject: Re: guest for Seminar Room 2 this Sunday

Hi team,

Felix Schneider is expected on 02/08/2026 between 14:00 and 16:00 (ID card ending 6034). He can be checked in and allowed through for Lobby and Seminar Room 2, both unescorted, so no host pickup is needed from the desk.

Please just point him the right way after sign-in. It&#39;s a pretty simple visit, nothing special on access for this one.

Best,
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
Subject: please log visitor for 03 Aug

Morning — please expect Noura Al Farsi on 03.08.2026, here from 10:45 to 12:15, carrying a passport ending 9183. She requires escorted access and must be escorted beyond Reception at all times.

Areas approved:
- Reception (escorted)
- Security Operations Center (escorted)

I’ll take the escort piece when she arrives. If I&#39;m tied up for a few mins, pls keep her at the desk until I come down.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@highmeadowpublishing.com
From: anika.das@highmeadowpublishing.com
Subject: visitor coming in tues afternoon

Hi reception,

Please expect Matej Kral on 04.08.2026, arriving for a 15:30-17:30 visit. He’ll be using a driver&#39;s license ending 4407 for check-in. He will need to be escorted for the full visit, including through the Lobby and up to the Editorial Suite, both on an escorted basis. Sara Bennett is the assigned escort, so please contact her when he arrives rather than sending him onward alone.

I know that sounds obvious, just noting it clearly because we had a mix-up last month. If he comes a few mins early, that should still be fine, but he should remain at the front until Sara is there since the access is escorted only. If anything odd with the ID, ring me.

Thanks,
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
Subject: Re: Valeria Ortiz access 05/08

Morning,

Valeria Ortiz | 05.08.2026 | 09:15-12:45 | passport ending 1258
Escorted access required the entire time.
Reception (escorted) -&gt; Robotics Lab 2 (escorted) -&gt; Testing Corridor (escorted)
I’ll escort her myself, but noting plainly that she must be escorted beyond reception and not given unaccompanied access anywhere on that route.

If she arrives before me, pls keep her at the desk and call. Usual badge print is fine.

Regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@riverstoneinsurance.com
From: adele.thompson@riverstoneinsurance.com
Subject: Chen Hao on 6 Aug

Hello team,

Could you please log a visitor for me on 06.08.2026?

- Chen Hao will be in from 11:00 to 13:00.
- He’ll check in using an ID card ending 7341.
- Access is for Reception and Meeting Room 7.
- Both of those areas are unescorted, so he can proceed without an escort once signed in.

This is a straightforward meeting booking, nothing special needed apart from the usual pass. If there’s a queue and he mentions my meeting, that’s the one. Sorry, slightly rushed note here.

Thanks much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@meadowlarktextiles.com
From: joseph.carter@meadowlarktextiles.com
Subject: FW: guest for Friday morning

Hi,

Please note Amara Obi is expected on 07.08.2026 for an 08:45-10:45 visit (passport ending 8610). She requires escorted access throughout; Lobby (escorted) and Design Studio (escorted) only. I’ll accompany her myself, but just to be clear she must be escorted beyond the front area and should not be waved through on her own.

If she gets there a bit before 08:45, no problem, just have her wait in the Lobby until I come down. We had a contractor wander once because of assumptions, so I am probably over-writing this, sorry. Anyway that’s the setup for Friday.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@silvergrovebank.com
From: lebo.nkosi@silvergrovebank.com
Subject: Julien Martin visitor access

Please expect Julien Martin on 08.08.2026 between 13:15 and 14:45, checking in with a driver&#39;s license ending 2087. He will need to be escorted for this visit.

- Reception (escorted)
- Client Advisory Room (escorted)
- Escort assigned: Clara Evans

Could you keep him at reception until Clara Evans is available? He should not go through alone. thank you, and apologies for the scrappy email, in back-to-back calls.

Regards,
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
Subject: Visitor in on 09/08 - Haruto Watanabe

Hi front desk,

Please expect Haruto Watanabe on 09.08.2026, here from 10:00 to 12:00. He&#39;ll be using a passport ending 6922 for check-in. This visit requires escorted access, so he must be escorted beyond the Lobby, and I&#39;ll take him through from there. Approved route is Lobby (escorted) and then the Control Room Briefing Area (escorted).

If he shows a few mins early that&#39;s fine, just have him wait in the lobby area and call me. Sorry, bit last-minute.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@goldenreedconsulting.com
From: victor.hughes@goldenreedconsulting.com
Subject: Salma Benali visiting Thursday afternoon

Need a pass set up for Salma Benali.

10.08.2026 | 14:30-17:30 | id card ending 3154
Reception - unescorted
Meeting Room 4D - unescorted

No escort needed for this one, she can come through reception and head up to 4D on her own. Thx.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@stoneharborrealty.com
From: clara.evans@stoneharborrealty.com
Subject: Please register visitor for 11 Aug

Hey,

Can you log Bogdan Iliev for the morning of 11.08.2026? He is due in from 09:30 until 11:00 and will present a passport ending in 5496.

A couple things for access:
- the visit requires escorted access throughout
- Lobby (escorted)
- Sales Gallery (escorted)
- he must be escorted beyond the entrance area

I&#39;ll collect him after check-in. If there&#39;s any hiccup with the passport details, ring me, cheers.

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
Subject: FW: visitor access request - Priyanka Sen

Reception,

Please note Priyanka Sen is expected on 12.08.2026 from 16:00 to 18:30, with a drivers license ending 8720. Access is not open movement; she requires escorted access for the full visit. Marta Zielinska will be the escort, and the visitor must be escorted both in Reception and in the Network Operations Room.

So the allowed areas are: Reception (escorted) and Network Operations Room (escorted). If she arrives before Marta Zielinska is downstairs, please keep her at reception and give Marta a call rather than sending her through. Bit clunky, I know, but that&#39;s the setup for this one.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@oakwellhospitality.com
From: marta.zielinska@oakwellhospitality.com
Subject: Diego Paredes access on 13th Aug

Hi,

Please add Diego Paredes to the visitor list for 13.08.2026, 11:15-13:15. He&#39;ll check in with a passport ending 4613. This one requires escorted access the whole time, so he must be escorted beyond the Lobby and into the Banquet Planning Office.

Areas:
- Lobby (escorted)
- Banquet Planning Office (escorted)

I&#39;ll accompany him once he&#39;s signed in. Gracias.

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
Subject: Visitor coming in Friday morning

Hi reception,

Please expect Andrei Marin on 14.08.2026, arriving for a visit from 10:30 to 12:30. He&#39;ll be showing an ID card ending 1004 at check-in. He does not need an escort, so after reception you can allow him through unescorted access to the Demo Theater as well. Reception access is also unescorted.

I may be a couple mins tied up when he gets there, but he should be fine to proceed once signed in. If anything looks off just call me, thanks.

Best,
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
Subject: Early visitor - please log

Morning,

Noah Mensima | 15/08/2026 | 08:30-10:00 | passport ending 9842
Reception - escorted
Vendor Meeting Room - escorted

He will need to be escorted for the visit, not just checked in. Please keep him at reception until I arrive; Elif Kaya will escort him through to the Vendor Meeting Room. Sorry, bit terse, sending this between calls.

Thanks,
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
Subject: FW: visitor for Dev Pod 6

Hello team,

Could you please expect Takeshi Mori on 16.08.2026 for an afternoon visit, 13:45 to 15:15.

- He&#39;ll present a driver&#39;s license ending in 2368.
- Access at the Lobby is escorted.
- Access to Development Pod 6 is also escorted.
- He must be escorted beyond the entry point for the full visit.
- Owen Walsh is the assigned escort.

Small note, he may arrive a few mins early. If he does, please have him wait rather than sending him through, since this one requires escorted access all the way from the Lobby onward. Appreciate the help.

Regards,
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
Subject: Re: Monday visitor access for Zahra

Hi Security,

Please log Zahra Rahimi for 17.08.2026, 09:00-11:30 (passport ending 7544). She requires escorted access for the whole visit and must be escorted beyond Reception. I&#39;ll handle the escort personally, but pls note the requirement on the pass so there&#39;s no confusion at check-in.

Areas on this one are: Reception (escorted), Analytics War Room (escorted), and Client Demo Lab (escorted). If she arrives before 9, kindly keep her at Reception until I come down. We have a fairly tight schedule that morning and I don&#39;t want her wandering around trying to find the room — happened once before, not ideal.

Thank you,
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
Subject: Ana Milosevic visiting on 18 Aug

Hi,

Please add Ana Milosevic to the visitor list for 18.08.2026, here from 15:00 until 17:00. She&#39;ll check in using an ID card with the last four digits 6271. This one is straightforward: unescorted access at Reception, and unescorted access to the Sample Review Room.

Mini list so it doesn&#39;t get lost:
- Reception - unescorted
- Sample Review Room - unescorted

If she gets in a little before 3 that&#39;s okay, just sign her in and point her the right way. No special handling needed on this one.

Thanks,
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
