# Dataset Report

- Cases: **71**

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northquayanalytics.com
From: aisha.khan@northquayanalytics.com
Subject: Visitor expected on 05.07.2026 – Hiro Tanaka

Hello Reception Team,

Please expect Hiro Tanaka on 05.07.2026 for a visit scheduled from 09:00 to 11:30. He will be arriving with a passport ending 4821, so could you please check that document on arrival and issue access accordingly.

This visit requires escorted access. Hiro will need to be escorted at all times for the approved route only. Access is limited to Reception under escorted access and then Conference Room A under escorted access. He should not be given unescorted movement beyond the front desk.

I will escort him myself once he has checked in, but to be clear, an escort is required for this visit from start to finish. If he arrives a few minutes early, please have him wait at Reception and let me know.

Many thanks,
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
Subject: Access request for Mariana Costa, 06/07

Good afternoon,

Please add the following visitor for tomorrow:

Mariana Costa | 06/07/2026 | 13:15–15:15 | driver&#39;s license ending 1734
Approved areas: Lobby (unescorted) and Meeting Room 3B (unescorted).

She does not require an escort and can proceed directly within those approved spaces after check-in. If you need anything else on the booking, just let me know.

Kind regards,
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
Subject: Visitor notification for 7 July – Jonas Meyer

Hi team,

Could you please register the below visitor for 07.07.2026?

- Jonas Meyer, expected from 10:00 to 12:00
- ID card to be presented, ending in 6609
- Reception (escorted)
- Lab A (escorted)
- R&amp;D Floor 2 (escorted)

Please note that this visit requires escorted access throughout. Jonas must be escorted beyond Reception and should not move independently to the other approved areas. Peter Novak will be the named escort for the visit.

If he arrives before 10:00, please keep him at Reception until Peter is available to collect him. Much appreciated.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@harborstoneenergy.com
From: priya.raman@harborstoneenergy.com
Subject: Re: Daniel Okafor visit on 08.07.2026

Hello,

Please note an expected visitor on 08.07.2026: Daniel Okafor (passport ending 9245), here from 14:30 to 16:00. Access is approved for Lobby (escorted) and Conference Room C (escorted).

This visitor will need to be escorted for the duration of the visit, and escorted access is required beyond the initial check-in point. I will accompany him, so if Daniel arrives early, please have him remain in the Lobby until I come down.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@clearpathbiologics.com
From: sofia.petrova@clearpathbiologics.com
Subject: Miguel Herrera arriving 09.07.2026

Hello Reception,

Please expect Miguel Herrera on 09.07.2026 between 08:45 and 10:15. He will check in using an ID card ending 3187. He is only cleared for Reception, and that access is unescorted.

- Reception (unescorted)

Kind regards,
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

Please expect Kofi Asare on 19.08.2026 for a visit scheduled from 10:15 to 12:15. He will present a passport ending in 3908 at check-in. He will need to be escorted for the duration of the visit, including through the Lobby and into the Tasting Room. I will accompany him, as escorted access is required for both of those areas.

Kindly issue access accordingly and call up when he arrives so there is no delay getting him signed in. If it helps, the visit should conclude by 12:15 and he should not have unescorted movement beyond the agreed spaces. Thanks very much for handling this.

Best regards,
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
Subject: Re: Visitor access for 20/08

Good afternoon,

Please log the following expected guest for Thursday, 20.08.2026.

Rafael Lima | 14:00-16:30 | driver&#39;s license ending 8146
Escort is required beyond Reception, and Nadia El Mansouri will be the designated escort.
Access approved only for Reception and Bio Lab 1, both on an escorted basis.

Please contact the host team on arrival so he is not left waiting in the front area. Many thanks for your help with this.

Regards,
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

Please note one visitor expected on 21.08.2026.

- Stefan Petrov will arrive for an 11:00 to 12:00 visit.
- He will check in with a passport ending 2685.
- Access is fine for the Lobby without escort.
- He may also go to the Design Review Room without escort.

No escort is needed for this one, so once signed in he can proceed on his own to the approved rooms above. Please let me know if anything else is needed before the day.

Thank you,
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
Subject: Visitor booking for Yasmin Alami

Dear Reception,

Could you please expect Yasmin Alami on 22.08.2026, visiting from 09:45 until 13:15 (ID card ending 9437). She will require escorted access for the visit, including Reception, the Mobility Lab, and the Prototype Garage. I will be the escort, and she must be escorted in each of those areas rather than moving independently.

If you can notify me once she has checked in, that would be appreciated so I can come down promptly and keep the schedule on track. Please register her only for the approved spaces noted above and for the stated time window.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: site.security@bluecanyonmining.com
From: irena.markovic@bluecanyonmining.com
Subject: Access note for Sunil Peris on 23.08.2026

Hello Security,

Please add Sunil Peris to the visitor list for 23.08.2026, scheduled from 13:30 to 15:30. He will check in using a passport with the last four digits 1579. This visitor must be escorted during the approved visit period, and Radu Popescu is the assigned escort.

Approved movement is limited to:
- Reception - escorted
- Geology Briefing Room - escorted

Would you please hold him at Reception on arrival until Radu Popescu is available to collect him. Since escorted access is required, he should not proceed unaccompanied to the Geology Briefing Room or elsewhere. If there are any issues with timing that afternoon, feel free to reply here and we can coordinate ahead of time.

Best,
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

Good morning Reception,

Please expect Mateusz Zielinski on 24.08.2026, scheduled to arrive at 08:15 and remain on site until 10:15. He will present a driver&#39;s license ending in 4850 for ID check at sign-in.

Please note that escorted access is required for this visit. He must be escorted for all movement beyond the front desk. The approved route for this appointment is the Lobby under escorted access and then the Administration Wing under escorted access as well. I will meet him and accompany him, but I wanted the requirement stated clearly on the visitor record so there is no confusion when he checks in.

If he arrives a little early, please have him wait at reception and call through.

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

Hi Security,

Please add the following visitor for Tuesday, 25.08.2026.

Luis Andrade | 14:45-17:15 | passport ending 7021
Access approved: Reception (unescorted) and Screening Room (unescorted).

He does not require an escort, so once his passport is checked he can be allowed through for those two locations during that time window.

Many thanks for logging this in advance. If anything changes before the afternoon slot, I will let you know, but this should be the final plan as it stands.

Best,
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
Subject: Visitor access request for 26 August

Hello team,

Could you please register Nadia Farouk for a visit on 26.08.2026? A few details below so there is no issue at arrival:

- She is expected from 10:00 to 12:30.
- Identification will be a passport, last four digits 3349.
- She will need to be escorted for the full visit.
- Approved areas are Reception (escorted), Agronomy Lab (escorted), and Field Ops Office (escorted).
- Bogdan Stancu will be the escort for this appointment.

Please mark her as escorted access only, including movement after check-in. If she comes in before 10:00, kindly keep her at reception until I collect her. This one includes lab access, so I would appreciate it if the pass is noted accordingly and not issued for free movement.

Thanks very much for the help.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@harborpeakshipping.com
From: alina.stoica@harborpeakshipping.com
Subject: Javier Morales visiting on 27.08.2026

Good morning,

Please note an expected visitor: Javier Morales (ID card ending 9180), coming in on 27.08.2026 from 09:30 to 11:30. He requires escorted access for this visit, and must be escorted beyond the Lobby as well as in the Port Logistics Room. Kwame Mensah is the assigned escort.

For the record, the approved locations are the Lobby (escorted) and the Port Logistics Room (escorted). Please have him signed in on arrival and direct the desk to contact Kwame Mensah rather than releasing him onward independently.

Thank you for arranging this in advance. Much appreciated.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@solsticecapitaladvisors.com
From: nneka.eze@solsticecapitaladvisors.com
Subject: Please log visitor for 28 Aug

Hello,

Please log Ines Duarte for Friday, 28.08.2026, visiting from 11:15 to 13:45. She will check in with a passport ending 6517. No escort is needed for this booking.

Approved access only:
- Reception (unescorted)
- Investor Meeting Room (unescorted)

If the pass can be prepared in advance, that would help keep the midday desk line moving.

Thank you,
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
Subject: Visitor expected on 29.08.2026 - Keiko Matsuda

Hello Reception Team,

Please expect Keiko Matsuda on 29.08.2026 for an afternoon visit, scheduled from 15:00 to 18:00. For ID check, she will present a driver&#39;s license ending in 2794. She should be admitted to the Lobby on arrival and then taken onward to the Server Demo Room during that same visit window.

Important point: she will need to be escorted for the full visit, including beyond the Lobby, and escorted access is required in both approved locations. I will handle the escort personally, so if she arrives a little early please have her wait at reception and call through. The authorized route is Lobby (escorted) and Server Demo Room (escorted) only; no other areas are requested for this booking.

If there are any sign-in forms or a temporary badge to prepare in advance, that would be appreciated. Please also note the access window closes at 18:00.

Kind regards,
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
Subject: FW: Visitor access for 30/08

Good morning,

Please log the following expected guest for 30/08/2026, between 10:30 and 12:00.

Abdulrahman Saleh | passport ending 5432 | access window 10:30-12:00
Reception | escorted
Studio B | escorted

He must be escorted during the visit, including movement from Reception to Studio B. Priya Raman will be the designated escort, so if he arrives before she is available, please keep him at the desk until she can collect him.

Many thanks for setting this up. If a visitor badge is issued, please align it only to those two approved spaces and that time slot.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northgrovechemicals.com
From: sandeep.malhotra@northgrovechemicals.com
Subject: Visitor notification for 31.08.2026

Hello,

Please register the following visitor for the morning of 31.08.2026. The visit is booked from 08:45 to 11:45, and escorted access is required throughout.

- Eliska Novakova will arrive with an ID card ending 8069 for identification.
- She must be escorted beyond Reception and during all movements on site.
- Approved access points are Reception (escorted), Chemistry Lab 3 (escorted), and Safety Control Room (escorted).
- I will accompany her for the visit, so if she checks in before 08:45 or while I am in transit, kindly hold her at the front desk and call me.

This is a controlled visit because of the lab and control room portions, so please ensure the pass is limited to the areas listed above and only for the 08:45-11:45 window on 31.08.2026.

Thank you for your help.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@winterpathtravel.com
From: rosa.delgado@winterpathtravel.com
Subject: Re: visitor booking for 1 Sept

Hi team,

Please note an expected guest on 01.09.2026: Tendai Moyo (passport ending 1673), here from 13:00 to 14:30 for a meeting in Consultation Room 2. Access requested is Lobby (unescorted) and Consultation Room 2 (unescorted), so there is no escort arranged or needed for this visit.

If possible, please have a standard visitor pass ready that covers only those two spaces for that time period. He should be able to come through the Lobby and proceed to Consultation Room 2 without escorted handling. No other rooms are part of the booking, and the passport ending 1673 should be the ID reference at sign-in.

Thanks very much for helping keep the desk flow smooth.

Best regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@opalwaveelectronics.com
From: yusuf.demir@opalwaveelectronics.com
Subject: Visitor access request - Helena Gruber

Dear Reception,

Could you please prepare access for Helena Gruber on 02.09.2026, visiting from 09:15 until 12:15. She will check in using a driver&#39;s license with the last four digits 4958. This visit requires escorted access, and she must be escorted beyond Reception for the full approved route.

Areas requested:
- Reception - escorted
- Electronics Lab - escorted

I will accompany her once she arrives, so if she reaches the desk a few minutes before 09:15, please keep her at Reception and let me know. The access should remain limited to Reception and the Electronics Lab only, with the same escorted condition applying in both places during the 09:15-12:15 visit window on 02.09.2026.

Thanks in advance.

Kind regards,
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

Hello Reception Team,

Please expect Farid Jalili on 03.09.2026, arriving for a visit scheduled from 14:00 to 16:00. He will be presenting a passport for identification, ending in 7208. There is no escort requirement for this visit, so he may check in and proceed unescorted.

Approved access is limited to Reception and the Community Room, both on an unescorted basis. If you could please issue access accordingly for that time window only, I would appreciate it. If Farid arrives a little early, that is fine as long as entry to the approved spaces is kept within the scheduled visit period.

Please let me know if you need anything else logged in advance.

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
Subject: Access request for Ji Eun Park - 04/09

Hi Security,

Please log the following visitor for 04/09/2026.

Ji Eun Park | 10:00-13:30 | passport ending 3845
Escort is required for the full visit, and the visitor must be escorted in all approved spaces.
Escort assigned: Marek Wisniewski.

Access to be granted only as escorted access in these areas:
- Lobby
- Renewables Briefing Room
- Control Systems Lab

I will handle the escorting personally, but I wanted the requirement noted clearly with the front desk and security team so there is no confusion at arrival. If Ji Eun Park checks in before 10:00, please have them wait in the lobby area until I arrive and can accompany them onward, since access beyond that point must remain escorted throughout the visit.

Many thanks,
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
Subject: Please register visitor for 5 Sept

Hello,

Could you please add the following visitor for Friday, 05.09.2026? Damir Kovac is expected from 11:30 to 12:30 and will present an id card ending 9136.

- Access at Reception (escorted only)
- Access to the Merchandising Studio (escorted only)
- This visit requires an escort, and the visitor must be escorted beyond reception
- Adele Thompson will be the escort on record

Please note the pass should reflect escorted access only for those two areas during the above time slot. If there are any sign-in issues on the day, feel free to contact me, but Adele Thompson is the person escorting Damir Kovac through the building.

Thanks very much,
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
Subject: Re: visitor clearance for 06.09.2026

Good morning,

Please prepare access for Olga Karpova on 06.09.2026, scheduled from 08:30 to 10:30. She will check in with a passport (last four digits 2716). This visit requires escorted access, and she must be escorted for all movement beyond the initial check-in point.

Approved route/areas are Reception (escorted) and the Water Testing Lab (escorted). I will accompany her myself, so the escort on this booking is Andres Fuentes. If she arrives before I get downstairs, please have her remain at Reception until I can collect her, since the access approval is not for independent movement.

That should be everything needed from my side, but if an additional note needs to be placed on the day pass, please add that access is valid only during the 08:30-10:30 window and only while under escort.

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
Subject: Marco Bellini visiting on 07/09

Hi team, please expect Marco Bellini on 07/09/2026 between 15:15 and 17:15; he will show a driver&#39;s license ending 6451, and he is cleared to move unescorted in the approved spaces below.

- Lobby (unescorted)
- Partner Meeting Room (unescorted)

Please issue access only for those two areas and only for that visit window. No escort is needed for this one. If anything comes up at check-in, just give me a call or message and I can sort it quickly. Thanks for handling it.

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

Please expect Laila Rahimi on 08.09.2026 between 09:00 and 11:00. She will present a passport ending in 5320 when checking in. Her access is limited to Reception and Automation Cell 4, and both parts of the visit must be escorted. She will need to be escorted beyond Reception, and escorted access is required for Automation Cell 4 as well.

I will handle the escort personally once she arrives, but please note clearly at sign-in that she is not to move through the site unaccompanied at any point during the visit window. If there is any delay at the desk, a quick call to me is fine and I can come down immediately. Please issue whatever temporary visitor pass is appropriate for escorted movement only.

Thanks for your help with this.

Best regards,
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
Subject: Re: Visitor booking for 09/09

Hi Security,

Please log the following visitor for 09.09.2026:

Tommaso Ricci | 13:45-16:15 | ID card ending 8801
Escort required throughout the visit; Mila Jovanovic will be the escort.
Access points: Lobby (escorted) and Materials Lab (escorted).

He should not be allowed through on his own, including past the Lobby. If anything is unclear at check-in, please contact Mila Jovanovic directly through the usual internal line so the handoff is clean and there is no waiting around at the desk longer than needed. A standard temporary badge for escorted movement should be enough.

Many thanks,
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
Subject: Visitor access for 10 September

Good morning,

Could you please prepare access for Nikhil Joshi on 10.09.2026. A few details below so the desk has everything in one place:

- Arriving for a 10:15 to 12:15 visit
- He will show a passport with the last four digits 4172
- Entry at Reception (unescorted)
- Access to the Supplier Review Room (unescorted)

No escort is required for this visit, so he can be signed in and directed onward without someone accompanying him. Please issue the usual visitor pass covering Reception and the Supplier Review Room only for that time window.

If he comes a little early, that is still fine as long as the pass remains valid for the planned meeting period. Appreciate your help in keeping this one straightforward.

Kind regards,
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
Subject: Visitor clearance request - Sebastian Muller

Hello Security,

Please arrange visitor access for Sebastian Muller on 11.09.2026, scheduled from 14:30 to 17:30. He will check in using a driver&#39;s license ending 7639. This visit requires escorted access for the full duration, and he must be escorted beyond the Lobby as well as in every approved destination afterward.

The approved route is as follows: Lobby (escorted), Game Testing Room (escorted), and Creative Studio (escorted). No unaccompanied movement should be permitted between those points. I will accompany him personally once he has been signed in, so if he arrives before I reach the desk, please keep him at the Lobby area until I come down.

If helpful, you can note on the pass that all movement is escort-only. That should avoid any confusion if he is seen between spaces during the afternoon. Thank you for keeping this one tight, since the visit includes areas where we prefer controlled access at all times.

Best,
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
Subject: Please expect visitor on 12.09.2026

Hi team,

Please expect Aarav Mehta on 12.09.2026 from 08:45 to 10:15. He&#39;ll check in with a passport ending 2048, and this is an escorted visit only.

Approved access:
- Reception (escorted)
- Packaging Line Viewing Area (escorted)

He must be escorted beyond Reception, and I will accompany him myself for the visit to the Packaging Line Viewing Area. If he arrives a few minutes before 08:45, please have him wait at Reception until I get there rather than sending him through. A normal temporary badge marked for escorted movement should be fine.

Thanks a lot,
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

Hello Reception Team,

Please note that Moussa Diop will be arriving at our office on 13.09.2026 for a visit scheduled from 11:00 to 13:00. For check-in, the identification he will present is an ID card ending in 5914.

He should be allowed unescorted access for the duration of that visit. The approved locations are the Lobby and the Design Workshop, both on an unescorted basis, so there is no escort required for this booking.

If you need anything else logged ahead of time, please let me know. Thank you for helping make sure his arrival goes smoothly and that access is set correctly at the desk.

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
Subject: Visitor expected on 10/07

Hello Reception Team,

Please expect Amina Yusuf on 10.07.2026 between 11:00 and 13:30 for a scheduled visit. She will present a passport ending in 5512 when she checks in.

She requires escorted access for the duration of her time on site, so please do not release her beyond Reception unless accompanied. The approved route for this visit is Reception under escorted access, followed by Engineering Bay 1 under escorted access as well. I will escort her personally once she arrives and sign her through to the next area.

If there are any delays at the desk, please give me a quick call and I will come down right away. Thanks for making sure the access is handled as escorted throughout.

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
Subject: Wei Chen arrival - 11.07.2026

Hi Security,

Please log the following visitor for Saturday, 11.07.2026:

Wei Chen | 15:00-17:00 | driver&#39;s license ending 4076
Escort is required for this visit, and Mateo Alvarez will be the escort.
Access approved: Lobby (escorted) and Warehouse Office (escorted).

Could you please have a temporary pass ready at the desk and hold the visitor in the Lobby until Mateo Alvarez arrives? This one should not proceed unaccompanied at any point, as the access for both approved locations is escorted only.

Appreciate the help.

Kind regards,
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
Subject: Please register visitor for 12 July

Good morning,

Could you please prepare for Elena Ionescu arriving on 12.07.2026. Details below for the desk team:

- expected on site from 09:30 to 12:30
- ID document will be a passport ending 2863
- escorted access is required for the entire visit
- first stop: Reception (escorted)
- then Boardroom 2 (escorted)

Please keep her at Reception on arrival, as she must be escorted beyond that point. I will collect her there and remain the escort for the visit. If she reaches the building a little early, that is fine, but she should still wait in Reception until I come down.

Many thanks for arranging this.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@redcedarlogistics.com
From: isabelle.moreau@redcedarlogistics.com
Subject: Visitor booking for 13/07

Hello,

Please expect Ravi Menon on 13.07.2026, due in from 10:15 to 11:45. He will check in with an ID card (last four digits 7740). Access has been approved for Lobby (unescorted) and Meeting Room 2A (unescorted), so a standard visitor pass is fine for this appointment.

There is no escort requirement attached to this visit. Once signed in, he can proceed under the approved unescorted access for the Lobby and Meeting Room 2A. If the desk needs any confirmation when he arrives, feel free to contact me, but everything should be straightforward.

Thank you,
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
Subject: Yuki Nakamura visit on 14 July

Hi team,

Please add Yuki Nakamura to tomorrow&#39;s visitor list for 14.07.2026, scheduled from 13:00 to 16:30. She&#39;ll be presenting a passport ending in 1905.

This visit requires escorted access throughout, and she must be escorted beyond Reception at all times.

Approved areas:
- Reception (escorted)
- Data Center Viewing Room (escorted)

I&#39;ll collect her from Reception and accompany her for the full visit.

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

Hello Reception Team,

Please expect Omar Haddad on 15.07.2026 for a morning visit from 08:30 to 10:30. He will be presenting a driver&#39;s license for identification, with the last four digits 6318. Please issue access only in line with escorted visitor handling, as he will need to be escorted for the duration of this visit.

Access requested is limited to Reception and Lab B, and both locations are to be visited under escorted access only. Fatima Zahra is the designated escort, so please contact her on arrival or hold the visitor at Reception until she is available. He should not proceed onward unaccompanied.

If there are any sign-in steps or a temporary badge process that needs to be completed first, please have that done at check-in before he is taken through. I would appreciate it if the desk could note his arrival time as well.

Thanks very much for your help with this.

Best regards,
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

Good morning Security,

Please log the following visitor for Thursday, 16/07:

Carlos Mendez | 11:45-14:15 | passport ending 8457
Lobby | escorted
Conference Room B | escorted
Executive Floor Reception | escorted

This visitor requires escorted access throughout the visit and must be escorted beyond the Lobby at all times. I will be the assigned escort for Carlos Mendez, so please call me when he arrives and I will collect him. Until then, kindly keep him at the Lobby check-in point after badge issuance and ID verification.

For clarity, the approved route is only the Lobby, Conference Room B, and Executive Floor Reception, all on an escorted basis. There is no other area access requested for this booking. If your team needs the details repeated at the desk, the identifying document is a passport and the final four digits are 8457.

Many thanks,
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
Subject: Please admit Linh Nguyen on 17 July

Hello Front Desk,

Could you please expect Linh Nguyen on 17.07.2026 for a short visit between 14:00 and 15:00.

- Linh will check in using an ID card ending in 2591.
- Access is approved for Reception (unescorted).
- Access is also approved for Training Room 1 (unescorted).

No escort is required for this visit, so once the sign-in process is complete and the ID card details are matched, Linh may proceed without an accompanying employee to the permitted spaces listed above. Please limit the visit to Reception and Training Room 1 only during the 14:00-15:00 window.

If your team needs to note it manually, the visitor name is Linh Nguyen and the identifying document is an ID card with the last four digits 2591. Thanks for helping keep this one smooth at arrival.

Regards,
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
Subject: Visitor arrangement for Samuel Boateng

Hi team,

Please note an incoming guest, Samuel Boateng, on 18.07.2026 from 09:15 to 11:15, carrying a passport (last four digits 5026). The approved stops are Lobby (escorted) and Product Demo Suite (escorted), and he requires escorted access throughout the visit.

I will accompany him personally, but to be explicit for the desk process, he must be escorted beyond the Lobby and should not be released for independent movement inside the building. Once he checks in, please call me and I will meet him there.

If helpful, the visit is only for that two-hour window, 09:15-11:15, and only for the Lobby and the Product Demo Suite, both under escorted access. If he arrives a little early, that is fine, but please keep him at the Lobby until I come down. Thanks in advance for handling it carefully.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@mapleridgepharma.com
From: diego.romero@mapleridgepharma.com
Subject: Aya Suzuki visit on 19th of July

Hello Reception,

Please register Aya Suzuki for a late afternoon visit on 19.07.2026, scheduled from 16:00 to 18:00. She will present a driver&#39;s license ending in 1148 at check-in. This visit requires escorted access, and Aya Suzuki must be escorted beyond Reception for the full duration.

Approved areas only:
- Reception - escorted
- Quality Lab - escorted

Elena Ruiz is the assigned escort for this visit, so please contact Elena Ruiz when Aya arrives and keep the visitor at Reception until the escort is present. No unaccompanied movement should be allowed to the Quality Lab.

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
Subject: Visitor expected on 20 July

Hello Reception,

Please expect Ahmed El Sayed on 20.07.2026 between 10:30 and 12:30 for a meeting in Meeting Room 5C. He will present a passport ending 9384 for identification at check-in.

Access for this visit is as follows: entry through the Lobby under escorted handling on arrival, and then unescorted access to Meeting Room 5C once checked in. No ongoing escort is required for the meeting portion of the visit.

If anything comes up on arrival, please call or email me.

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
Subject: Please register visitor for 21/07

Hi Security,

Sofia Rossi | 21.07.2026 | 13:30-17:00 | id card ending 3612
Escort requirement: she will need to be escorted for the full visit, with Tariq Rahman as escort.
Areas requested: Reception (escorted), Assembly Floor Viewing Deck (escorted), Conference Room D (escorted).

Please issue access accordingly and hold her at Reception until the escort is there.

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
Subject: Guest arrival Wednesday morning

Good morning,

Please note the following visitor expected on 22.07.2026:

- Bongani Dlamini, arriving for a short visit from 09:00 to 09:45
- Identification will be a passport, last four digits 7203
- Access is only for Reception, and that area is unescorted

No additional room access has been requested. If he arrives a few minutes early, that is perfectly fine.

Thank you,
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
Subject: Re: Visitor access for 23 July

Hello,

Please add Petar Dimitrov to the visitor list for 23.07.2026, scheduled from 15:15 to 17:15. He will check in with a drivers license (ending 4471).

This visit requires escorted access throughout. Petar Dimitrov must be escorted beyond the Lobby and into the Client Meeting Suite, and Hana Lee will be the escort for the visit. For clarity, the approved route/locations are Lobby (escorted) and Client Meeting Suite (escorted).

Please let me know if you need anything else in advance.

Kind regards,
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
Subject: Visitor for dock office on 24 July

Morning,

Please register Claire Dubois for 24.07.2026, 08:00-10:00. She will present a passport ending 8065. This visit requires escorted access, and Joseph Carter is the designated escort.

Areas:
- Reception (escorted)
- Dock Operations Office (escorted)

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
Subject: Visitor expected on 25/07 - Ivan Horvat

Hello Reception,

Please note that Ivan Horvat is expected at the building on 25.07.2026 from 12:00 to 14:00. He may check in using his ID card ending 2950. This is a straightforward visit and he does not require an escort at any stage.

Access should be allowed to the Lobby on an unescorted basis, and he may also proceed to the Showroom unescorted during that same window. If he arrives a little before noon, that&#39;s fine to hold him briefly at the desk until the visit start time, but there are no special handling requirements beyond the usual sign-in.

If anything changes on the day, feel free to reach out.

Best regards,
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
Subject: Mina Park visit - 26.07.2026

Good morning,

Mina Park | 26.07.2026 | 10:00-13:00 | passport ending 5789
Escorted access is required for the full visit.
She may enter Reception escorted, and from there proceed only under escort to Conference Room E and the Executive Briefing Center.
I will be the escort for Mina Park throughout the visit.

Please issue access accordingly and contact me if she arrives early.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@crestpointhealth.com
From: zanele.mokoena@crestpointhealth.com
Subject: Please expect Tomasz Nowak on 27/07

Hi team,

Could you please expect Tomasz Nowak on 27.07.2026 for a visit running from 09:45 to 11:45. He&#39;ll be checking in with a driver&#39;s license ending 1346, and he must be escorted beyond reception for the entire visit.

- Reception access should be escorted
- Clinical Lab access should also be escorted
- Lebo Nkosi is the designated escort for Tomasz Nowak

Please keep him at the desk until Lebo Nkosi is available to collect him. Many thanks for helping this run smoothly.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitorcontrol@westharboraviation.com
From: emre.yilmaz@westharboraviation.com
Subject: Re: Visitor access for Natalia Silva

Hello Security,

Please register Natalia Silva for 28.07.2026, visiting from 14:15 to 16:45, with passport (ending 6624). She requires escorted access for the duration of the visit, including arrival through the Lobby (escorted) and onward movement to the Hangar Conference Room (escorted). I&#39;ll accompany her myself, but to be clear, she must be escorted and should not be released for independent access.

If she arrives a few minutes early, please have her wait at the desk and call through.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@granitewaveit.com
From: aoife.murphy@granitewaveit.com
Subject: Visitor for 29 July - Khalid Mansoor

Hi,

Please expect Khalid Mansoor on 29.07.2026 between 11:30 and 12:30. He&#39;ll sign in with an ID card ending 8892. No escort is needed for this visit.

Areas approved:
- Reception - unescorted
- Interview Room 4 - unescorted

Thanks for arranging access.

Regards,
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

Please expect Jin Woo Kim on 30.07.2026, arriving for a visit between 13:00 and 15:30. He will present a passport ending 2475 at check-in. This visitor will need to be escorted for the duration of access, including through the Lobby and into the Property Viewing Suite, both on an escorted basis. Please do not release access beyond the front desk unless the escort is in place.

I will accompany him myself, and escorted access is required throughout the visit. If he arrives a little early, kindly have him wait in the Lobby area until I come down.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@opalbridgemanufacturing.com
From: radu.popescu@opalbridgemanufacturing.com
Subject: Morning visitor clearance for 31/07

Hi Security,

Please log the following expected visitor for Friday, 31.07.2026.

Lucia Fernandez | 08:30-11:00 | driver&#39;s license ending 5119
Escorted access is required for the full visit, and she must be escorted beyond Reception by Radu Popescu.
Approved route: Reception (escorted) -&gt; Production Floor Corridor (escorted) -&gt; Safety Briefing Room (escorted).

She should only be admitted within that time window. If there is any delay at the desk, please call through and keep her at Reception until I arrive to take her onward, since the access is not unescorted at any point.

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

Good morning,

Could you please expect the below visitor on 01.08.2026 and issue access accordingly?

- George Papadopoulos will be on site from 09:00 to 10:30.
- He will check in using a passport with the last four digits 3760.
- Access is by escort only; he must be escorted for the visit.
- Reception (escorted)
- Site Planning Office (escorted)
- Victor Hughes is the assigned escort for this appointment.

Please keep him at Reception until Victor Hughes collects him, as he should not proceed alone to the Site Planning Office. Appreciate the help.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@willowcresteducation.com
From: yara.nasser@willowcresteducation.com
Subject: Visitor note for 02/08

Hello,

Please note Felix Schneider is expected on 02.08.2026 from 14:00 to 16:00 (ID card ending 6034). Access is approved for the Lobby (unescorted) and Seminar Room 2 (unescorted). He can be checked in and directed onward without an escort, as there is no escorted access requirement for this visit.

If needed, just ask him to sign in at the desk first and then point him toward Seminar Room 2. Thank you for helping with this.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: desk@tidalcrestsecurity.com
From: bruno.almeida@tidalcrestsecurity.com
Subject: Expected visitor Monday morning

Please expect Noura Al Farsi on 03.08.2026, between 10:45 and 12:15, checking in with a passport ending 9183. She will require escorted access throughout.

- Reception (escorted)
- Security Operations Center (escorted)

I will handle the escort.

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

Please expect Matej Kral on 04.08.2026 for a visit from 15:30 to 17:30. He will present a driver&#39;s license ending 4407 at check-in. He requires escorted access for the duration of the visit, and Sara Bennett is the assigned escort.

Access requested is limited to the Lobby and the Editorial Suite, both on an escorted basis. Please issue access accordingly and note that he must be escorted beyond the front desk.

If anything needs confirming when he arrives, feel free to call Editorial and we can coordinate quickly from our side. Thanks for helping keep this smooth.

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
Subject: Re: Morning visitor clearance for 05/08

Good morning,

Valeria Ortiz | 05.08.2026 | 09:15-12:45 | passport ending 1258
Escorted access is required throughout the visit.
Escort on record: Nikos Georgiou.
Approved route: Reception (escorted), Robotics Lab 2 (escorted), and Testing Corridor (escorted).

Please have her checked in at arrival and note that she must be escorted beyond Reception before entering the lab side. If there is any delay at the desk, just ring through and it will be picked up promptly.

Kind regards,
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
Subject: Visitor booking for 6 August

Hi team,

Could you please log the following visitor for Thursday, 06.08.2026:

- Chen Hao, arriving 11:00 and departing 13:00
- ID card ending 7341 for check-in
- Access for Reception (unescorted)
- Access for Meeting Room 7 (unescorted)

No escort is needed for this visit, so standard guest handling is fine. He should be able to move between Reception and Meeting Room 7 without an accompanying staff member.

Please let me know if you need anything else added to the booking, but this should cover it. Many thanks for sorting this ahead of time.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@meadowlarktextiles.com
From: joseph.carter@meadowlarktextiles.com
Subject: FW: Guest access Friday morning

Hello Security,

Please note an expected visitor on 07.08.2026: Amara Obi, here from 08:45 to 10:45, presenting a passport ending in 8610.

This visit requires escorted access. Joseph Carter will be the escort, and the visitor must be escorted beyond the Lobby for the full visit. Requested access is to the Lobby (escorted) and the Design Studio (escorted).

If you could have the pass ready at arrival, that would help keep us on schedule. Thank you for your assistance with this.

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
Subject: Please expect Julien Martin this afternoon

Hello Reception,

Please expect Julien Martin on 08.08.2026 between 13:15 and 14:45. He will check in with a driver&#39;s license ending 2087, and this visit requires escorted access throughout. Clara Evans is the designated escort.

Areas approved:
- Reception - escorted
- Client Advisory Room - escorted

Please make sure he is not allowed through except under escort, and kindly direct him to wait at Reception until Clara Evans collects him.

Thank you,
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

Hi Reception,

Please expect Haruto Watanabe on 09.08.2026 for a visit scheduled from 10:00 to 12:00. He will be presenting a passport ending in 6922 for check-in. Please note that he will need to be escorted for the duration of the visit, including beyond the lobby.

Access requested is limited to the Lobby under escorted access and the Control Room Briefing Area under escorted access as well. I will meet him on arrival and accompany him, but to be clear, this visit requires an escort and he should not be permitted to proceed unaccompanied.

If there are any issues locating me when he arrives, please call my extension and keep him at reception until I come down.

Many thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@goldenreedconsulting.com
From: victor.hughes@goldenreedconsulting.com
Subject: Salma Benali visit - 10/08

Hello Security,

Please log the following visitor for 10.08.2026:

Salma Benali | 14:30-17:30 | ID card ending 3154
Access requested: Reception (unescorted) | Meeting Room 4D (unescorted)

She can check in at Reception and proceed to Meeting Room 4D without an escort. No special handling needed beyond the usual sign-in procedure.

Thanks,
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
Subject: Please register visitor for 11 August

Good morning,

Could you please add the below visitor to tomorrow&#39;s list?

- Bogdan Iliev, arriving on 11.08.2026
- Expected time on site: 09:30 to 11:00
- He will present a passport ending 5496
- Access is for the Lobby and the Sales Gallery
- Both of those areas are to be under escorted access only
- He must be escorted beyond reception for the full visit

I will collect him and accompany him myself, but the important part is that he should not be allowed through unaccompanied at any point. If he comes a little early, please have him wait in the lobby area until I arrive.

Thank you for your help with this.

Best regards,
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

Hi team,

Please arrange entry for Priyanka Sen on 12.08.2026, expected from 16:00 to 18:30. She will check in using a driver&#39;s license ending in 8720. Access requested is Reception (escorted) and the Network Operations Room (escorted).

This visit requires escorted access throughout. Marta Zielinska will be the escort, and Priyanka Sen must be escorted beyond reception before being taken to the Network Operations Room. Please do not release a badge for independent movement in the building.

If she arrives before Marta Zielinska is available, please have her remain at Reception until she can be collected. I would appreciate it if the desk could note the arrival time for me as well, just in case the meeting runs close to the start time.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@oakwellhospitality.com
From: marta.zielinska@oakwellhospitality.com
Subject: Visitor for 13th of August

Hello,

Please expect Diego Paredes on 13.08.2026 between 11:15 and 13:15. He&#39;ll check in with a passport ending in 4613, and he will need to be escorted for the visit.

Areas approved:
- Lobby (escorted)
- Banquet Planning Office (escorted)

I&#39;ll pick him up from the lobby, but just to be explicit, he requires escorted access and should stay with me while in the building.

Thank you,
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
Subject: Visitor expected on 14.08.2026

Hello Reception Team,

Please note that Andrei Marin is expected on 14.08.2026 for a visit from 10:30 to 12:30. He will present an ID card ending in 1004 on arrival. The visit is straightforward and does not require an escort, so he can check in at Reception and continue unescorted to the Demo Theater during that time window.

If there are any issues locating his booking when he arrives, please call or email me and I can confirm right away. Otherwise, he should be allowed access to Reception and the Demo Theater without accompaniment.

Many thanks,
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
Subject: Please register visitor for 15/08

Good morning,

Noah Mensima | 15/08/2026 | 08:30-10:00 | passport ending 9842
Reception access: escorted
Vendor Meeting Room access: escorted
Escorted access is required for the full visit, and the visitor must be escorted beyond reception by Elif Kaya.

Please have him checked in on arrival and held at Reception until the escort is available. He should not proceed unaccompanied to the Vendor Meeting Room.

Kind regards,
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
Subject: Visitor notice for 16 August

Hi team,

Could you please expect the following guest on 16.08.2026:

- Takeshi Mori, arriving for a visit from 13:45 to 15:15
- He will show a driver&#39;s license ending in 2368
- Lobby access is escorted
- Development Pod 6 access is escorted
- He will need to be escorted for this visit, and Owen Walsh is the assigned escort

Please keep him at the Lobby area until Owen Walsh picks him up, since he must be escorted beyond that point and should not head to Development Pod 6 alone. If anything changes on the day, let me know and I will coordinate from my side.

Thanks very much,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@greystoneanalytics.com
From: owen.walsh@greystoneanalytics.com
Subject: Re: Visitor access for Monday morning

Hello Reception,

Please be advised that Zahra Rahimi is expected on 17.08.2026, with planned access from 09:00 until 11:30. She will arrive using a passport (last four digits 7544). This visit requires escorted access throughout, so she must be escorted beyond Reception.

The approved route for the visit is Reception (escorted), then the Analytics War Room (escorted), and also the Client Demo Lab (escorted). I will escort her personally, but please still hold her at Reception on arrival since escorted access is mandatory for all listed areas.

If she arrives slightly early, that is fine, but she should remain at Reception until I collect her. Thank you for helping make the check-in smooth.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@cedarstoneimports.com
From: mpho.dube@cedarstoneimports.com
Subject: Visitor booking for 18th of August

Hi there,

Please log Ana Milosevic for the afternoon of 18.08.2026, scheduled from 15:00 to 17:00. She will check in with an ID card ending 6271.

Areas approved:
- Reception - unescorted
- Sample Review Room - unescorted

No escort is needed for this visit, so once she has checked in at Reception she can proceed unescorted to the Sample Review Room within the booked time slot. If your team needs anything else added before the day, just let me know.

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
