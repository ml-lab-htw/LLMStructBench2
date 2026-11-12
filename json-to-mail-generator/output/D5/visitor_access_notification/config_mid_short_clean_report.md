# Dataset Report

- Cases: **71**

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northquayanalytics.com
From: aisha.khan@northquayanalytics.com
Subject: Visitor expected on 05.07.2026

Hello Reception,

Please expect Hiro Tanaka on 05.07.2026, visiting from 09:00 to 11:30. He will present a passport ending 4821. He will need to be escorted for the full visit; escorted access applies at Reception and through to Conference Room A. I&#39;ll accompany him from arrival.

Best,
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
Subject: Re: Visitor access for 06/07

Hi Security,

Please log the following for tomorrow afternoon.

Mariana Costa | 06.07.2026 | 13:15-15:15 | driver&#39;s license ending 1734
Access approved for Lobby (unescorted) and Meeting Room 3B (unescorted).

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@silvercircuitlabs.com
From: nadia.elmansouri@silvercircuitlabs.com
Subject: Visitor notice - 7 July

Good morning,

Could you please prepare access for the following guest on 07.07.2026?

- Jonas Meyer, expected 10:00-12:00
- ID card ending 6609
- He will need to be escorted beyond Reception for the entire visit
- Approved route is Reception (escorted), Lab A (escorted), and R&amp;D Floor 2 (escorted)
- Peter Novak will be the escort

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
Subject: Daniel Okafor visit on 08.07.2026

Hello,

Please note Daniel Okafor is due in on 08.07.2026 from 14:30 to 16:00 (passport ending 9245). He requires escorted access and must be escorted for movement through the Lobby and into Conference Room C. I&#39;ll handle the escort on the day.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@clearpathbiologics.com
From: sofia.petrova@clearpathbiologics.com
Subject: Quick visitor heads-up for 09.07.2026

Hi team,

Please expect Miguel Herrera on 09.07.2026 between 08:45 and 10:15. He&#39;ll check in with an ID card ending 3187.

- Reception (unescorted)

Thank you,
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

Hello Reception,

Please expect Kofi Asare on 19.08.2026, scheduled from 10:15 to 12:15. He will present a passport ending 3908 at check-in. He requires escorted access for the full visit, and I will accompany him.

Access needed: Lobby (escorted) and Tasting Room (escorted).

Best,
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
Subject: Access request for Rafael Lima

Hi Security,

Rafael Lima | 20.08.2026 | 14:00-16:30 | driver&#39;s license ending 8146
Escorted access is required throughout the visit.
Reception (escorted) | Bio Lab 1 (escorted)
Escort on file: Nadia El Mansouri.

Thanks,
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
Subject: Stefan Petrov visiting 21/08

Good morning,

Please add Stefan Petrov to the visitor list for 21.08.2026.

- expected between 11:00 and 12:00
- passport ending 2685
- access to Lobby (unescorted)
- access to Design Review Room (unescorted)

No escort is needed for this visit.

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
Subject: Re: visitor access for Saturday morning

Hello,

Please expect Yasmin Alami on 22.08.2026, 09:45-13:15, carrying an ID card ending 9437. She will need to be escorted beyond reception for the duration of the visit; escorted access is required for Reception, Mobility Lab, and Prototype Garage. Joao Pereira will be the escort.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@bluecanyonmining.com
From: irena.markovic@bluecanyonmining.com
Subject: Sunil Peris - access note for 23.08.2026

Hi team,

Please register Sunil Peris for a visit on 23.08.2026 from 13:30 to 15:30. He&#39;ll check in with a passport ending 1579. This visitor must be escorted at all times, with Radu Popescu assigned as escort.

Areas:
- Reception (escorted)
- Geology Briefing Room (escorted)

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
Subject: Visitor expected on 24.08.2026

Hello Reception,

Please expect Mateusz Zielinski on 24.08.2026, arriving for access between 08:15 and 10:15. He will present a driver&#39;s license ending 4850. He requires escorted access for the full visit and must be escorted in both the Lobby and the Administration Wing. I will handle the escort on arrival.

Thank you,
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

Please log the following visitor for 25/08:
Luis Andrade | 14:45-17:15 | passport ending 7021
Access approved for Reception and the Screening Room, both unescorted.

Many thanks,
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
Subject: Visitor clearance for Nadia Farouk

Good morning,

Could you please prepare a pass for Nadia Farouk on 26.08.2026.

- Visit window: 10:00 to 12:30
- She will present a passport ending in 3349
- Escorted access is required throughout the visit
- Approved route: Reception (escorted), Agronomy Lab (escorted), and Field Ops Office (escorted)
- Bogdan Stancu will be the escort

Please have her wait at reception until collected.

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
Subject: Javier Morales coming in 27.08.2026

Hello,

Please expect Javier Morales on 27.08.2026 from 09:30 to 11:30, carrying an ID card (last four digits 9180). He requires escorted access beyond the lobby, and the escort assigned is Kwame Mensah. Approved areas are the Lobby (escorted) and Port Logistics Room (escorted).

Regards,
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
Subject: Ines Duarte visitor pass

Hi team, please register Ines Duarte for 28.08.2026, 11:15-13:45. She&#39;ll be using a passport ending 6517 and can access Reception and the Investor Meeting Room without escort.

- Reception (unescorted)
- Investor Meeting Room (unescorted)

Thanks,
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

Hello Reception,

Please expect Keiko Matsuda on 29.08.2026 between 15:00 and 18:00. She will present a driver&#39;s license ending 2794. She will need to be escorted for the full visit. Access is limited to the Lobby and the Server Demo Room, both on an escorted basis. I will accompany her beyond the front desk.

Best,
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

Hi team,

Abdulrahman Saleh | 30.08.2026 | 10:30-12:00 | passport ending 5432.
Please note he requires escorted access throughout. Reception and Studio B are both to be accessed only while escorted, and Priya Raman will be the escort.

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
Subject: Please log visitor for 31.08.2026

Good morning,

Please register the following visitor for Monday:

- Eliska Novakova, arriving 31.08.2026
- Visit window: 08:45 to 11:45
- ID card ending in 8069
- She must be escorted beyond reception for the entire visit
- Approved route/areas: Reception (escorted), Chemistry Lab 3 (escorted), and Safety Control Room (escorted)

I will escort her personally.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@winterpathtravel.com
From: rosa.delgado@winterpathtravel.com
Subject: Visitor on 1 Sept

Hello,

Tendai Moyo is expected on 01.09.2026 from 13:00 to 14:30, with passport (last four digits 1673). Access approved for the Lobby (unescorted) and Consultation Room 2 (unescorted). No escort is required for this visit.

Thanks,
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
Subject: Reception notice - Helena Gruber

Hi,

Please expect Helena Gruber on 02.09.2026, arriving at 09:15 and finishing around 12:15. She&#39;ll check in using a driver&#39;s license ending 4958. She requires escorted access and must be escorted beyond Reception.

Areas approved:
- Reception (escorted)
- Electronics Lab (escorted)

Regards,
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

Please expect Farid Jalili on 03.09.2026 from 14:00 to 16:00. He will be arriving with passport ending 7208. He is cleared for unescorted access to Reception and the Community Room, so no escort is required.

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
Subject: Re: Access request for visitor tomorrow

Hi Security,

Please log the following visitor for 04/09/2026:
Ji Eun Park | 10:00-13:30 | passport ending 3845
Escorted access is required for the full visit, and Marek Wisniewski will act as escort.
Approved route: Lobby (escorted), Renewables Briefing Room (escorted), and Control Systems Lab (escorted).

Regards,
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
Subject: Visitor access for 5 Sept

Good morning,

Please add Damir Kovac to the visitor list for 05.09.2026.

- Scheduled from 11:30 to 12:30
- ID card ending 9136
- Access is limited to Reception and the Merchandising Studio
- He will need to be escorted at both points
- Adele Thompson is the assigned escort

Thank you,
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
Subject: Olga Karpova visit - 06.09.2026

Hello,

Please expect Olga Karpova on 06.09.2026, 08:30-10:30, presenting a passport (last four digits 2716). She requires escorted access and must be escorted beyond Reception; approved areas are Reception (escorted) and the Water Testing Lab (escorted). Andres Fuentes will be the escort for the visit.

Best,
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
Subject: Marco Bellini visitor note

Hi team, please expect Marco Bellini on 07/09/2026 between 15:15 and 17:15. He&#39;ll check in with a driver&#39;s license ending 6451.

Areas approved:
- Lobby - unescorted
- Partner Meeting Room - unescorted

Regards,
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

Hello Reception,

Please expect Laila Rahimi on 08.09.2026 between 09:00 and 11:00. She will present a passport ending 5320. She requires escorted access and must be escorted beyond Reception; access is limited to Reception and Automation Cell 4, both escorted. I will handle the escort on arrival.

Best,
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
Subject: Access request for Tommaso Ricci

Hi Security,

Tommaso Ricci | 09.09.2026 | 13:45-16:15 | ID card ending 8801
Escorted access required for the full visit.
Please allow entry via Lobby only, then onward to the Materials Lab under escort.
Escort assigned: Mila Jovanovic.

Regards,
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
Subject: Nikhil Joshi visiting 10/09

Good morning,

Please add the following visitor for 10.09.2026:
- Nikhil Joshi, arriving 10:15 and leaving by 12:15
- passport ending 4172
- access at Reception (unescorted)
- access to the Supplier Review Room (unescorted)

No escort is needed for this visit.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@cinderpathgaming.com
From: mouna.trabelsi@cinderpathgaming.com
Subject: Re: Visitor access for Friday afternoon

Hello team,

Please expect Sebastian Muller on 11.09.2026, here from 14:30 to 17:30, carrying a driver&#39;s license ending 7639. He requires escorted access for the duration of the visit. Entry will be through the Lobby (escorted), with onward access to the Game Testing Room (escorted) and the Creative Studio (escorted). Mouna Trabelsi will be the escort.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@northcoastpackaging.com
From: daniela.ibarra@northcoastpackaging.com
Subject: Aarav Mehta - morning visitor on 12.09.2026

Hi,

Please register Aarav Mehta for 12.09.2026, 08:45-10:15. He&#39;ll have a passport ending 2048 and will need to be escorted for the visit.

Areas:
- Reception (escorted)
- Packaging Line Viewing Area (escorted)

I&#39;ll accompany him.

Gracias,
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

Please expect Moussa Diop on 13.09.2026, arriving for an 11:00 to 13:00 visit. He will present an ID card ending in 5914 at check-in. Access is approved without escort, and he may move unescorted in the Lobby and the Design Workshop during that time.

Thanks,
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

Hi Reception,

Please expect Amina Yusuf on 10.07.2026 from 11:00 to 13:30. She’ll be arriving with passport ending 5512. She will need to be escorted beyond Reception, and access is limited to Reception and Engineering Bay 1, both on an escorted basis. I’ll accompany her during the visit.

Thanks,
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
Subject: Please register visitor for 11.07

Hello Security,

Wei Chen is due on site on 11.07.2026, 15:00–17:00 | driver&#39;s license ending 4076.
Escorted access is required for the full visit.
Approved route: Lobby (escorted) and Warehouse Office (escorted).
Mateo Alvarez will be the escort.

Best,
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

Could you please log the following arrival for Sunday, 12.07.2026:

- Elena Ionescu, arriving between 09:30 and 12:30
- passport ending 2863
- access at Reception (escorted)
- onward access to Boardroom 2 (escorted)
- she will need to be escorted throughout the visit

I’ll collect her on arrival and stay with her for the escorted portions.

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

Hi team,

Please issue access for Ravi Menon on 13.07.2026, expected from 10:15 to 11:45, presenting an ID card (last four digits 7740). He can proceed unescorted in the Lobby and also to Meeting Room 2A without escort. If anything else is needed at check-in, let me know.

Kind regards,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@atlasmereholdings.com
From: mateo.alvarez@atlasmereholdings.com
Subject: Re: Visitor access on 14 July

Hi Reception,

Please expect Yuki Nakamura on 14.07.2026 from 13:00 to 16:30, passport ending 1905. She requires escorted access and must be escorted for both approved locations.

- Reception (escorted)
- Data Center Viewing Room (escorted)

I’ll handle the escorting.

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

Please expect Omar Haddad on 15.07.2026 between 08:30 and 10:30. He will present a driver&#39;s license ending in 6318. He will need to be escorted for the full visit, with Fatima Zahra assigned as escort.

Access is limited to Reception (escorted) and Lab B (escorted).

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
Subject: Re: Carlos Mendez visitor access

Hi Security,

Carlos Mendez | 16/07/2026 | 11:45-14:15 | passport ending 8457.
Please issue access for Lobby, Conference Room B, and Executive Floor Reception, all on an escorted basis.
He requires escorted access throughout the visit, and I will be the escort.

Best,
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
Subject: Linh Nguyen visiting Friday afternoon

Hello,

Please note the following visitor for 17.07.2026, from 14:00 to 15:00:

- Linh Nguyen (ID card ending 2591)
- Access for Reception, unescorted
- Access for Training Room 1, unescorted

No escort is needed for this visit.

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
Subject: Visitor access request for 18 July

Good morning,

Could you please expect Samuel Boateng on 18.07.2026 for a visit from 09:15 to 11:15 (passport ending 5026)? He requires escorted access for the duration. Entry should cover the Lobby (escorted) and Product Demo Suite (escorted). I will accompany him, as the escort is Noemi Farkas.

Many thanks,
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
Subject: Aya Suzuki expected Sunday

Hi team,

Please log Aya Suzuki for 19.07.2026, arriving 16:00 and leaving by 18:00. She&#39;ll be showing a driver&#39;s license ending 1148, and she must be escorted beyond reception.

Areas approved:
- Reception - escorted
- Quality Lab - escorted

Escort will be Elena Ruiz.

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
Subject: Visitor expected on 20.07.2026

Hello Reception,

Please expect Ahmed El Sayed on 20.07.2026, arriving for a visit from 10:30 to 12:30. He will present a passport ending 9384. Access is approved for the Lobby with escorted handling on arrival, and for Meeting Room 5C on an unescorted basis after check-in.

Please issue access accordingly.

Best,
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
Subject: Sofia Rossi visit - 21/07

Hi Security,

Please log this visitor for 21/07/2026:
Sofia Rossi | 13:30-17:00 | ID card ending 3612.
She will need to be escorted for the full visit, including Reception, the Assembly Floor Viewing Deck, and Conference Room D. I will be the escort throughout.

Thanks,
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
Subject: Morning visitor on 22.07.2026

Good morning,

Please note the following arrival for Wednesday:

- Bongani Dlamini
- 22.07.2026, 09:00-09:45
- Passport ending 7203
- Reception only, with unescorted access

That should be the only access needed.

Kind regards,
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
Subject: Re: Visitor access for 23 July

Hello,

Please expect Petar Dimitrov on 23.07.2026 from 15:15 to 17:15. He will check in with a driver&#39;s license (last four digits 4471). He must be escorted beyond the Lobby, and escorted access is required for both the Lobby and the Client Meeting Suite. Hana Lee will be the escort for the visit.

Many thanks,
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
Subject: Claire Dubois arriving 24.07.2026

Hi team,

Please add Claire Dubois to the visitor list for 24.07.2026, 08:00-10:00. She&#39;ll check in using a passport ending 8065 and will need to be escorted for the visit by Joseph Carter.

Areas:
- Reception (escorted)
- Dock Operations Office (escorted)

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
Subject: Visitor expected on 25/07

Hello Reception,

Please expect Ivan Horvat on 25.07.2026 between 12:00 and 14:00. He will present an ID card ending 2950. He has unescorted access for the Lobby and the Showroom, so no escort is required.

Thank you,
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

Please log the following visitor for 26.07.2026, 10:00-13:00.

Mina Park | passport ending 5789 | escorted access required
Reception (escorted)
Conference Room E (escorted)
Executive Briefing Center (escorted)

She must be escorted beyond reception, and Arjun Patel will be the escort.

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
Subject: Visitor access for Monday morning

Hi team,

Please expect Tomasz Nowak on 27/07/2026. A few details below:

- arriving for a 09:45-11:45 visit
- bringing a driver&#39;s license ending in 1346
- access is limited to Reception and the Clinical Lab, both on an escorted basis
- escorted access is required throughout, with Lebo Nkosi as the escort

Please check him in on arrival and direct him accordingly.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@westharboraviation.com
From: emre.yilmaz@westharboraviation.com
Subject: Natalia Silva access request

Good afternoon,

Please arrange entry for Natalia Silva on 28.07.2026 from 14:15 to 16:45, passport (last four digits 6624). She requires escorted access and must be escorted for both the Lobby and the Hangar Conference Room. I&#39;ll escort her myself.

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
Subject: Khalid Mansoor coming in on 29 July

Hi,

Khalid Mansoor is expected on 29.07.2026 from 11:30 to 12:30. He&#39;ll have an ID card ending 8892 and can move unescorted.

Areas approved:
- Reception (unescorted)
- Interview Room 4 (unescorted)

Thanks,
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

Please expect Jin Woo Kim on 30.07.2026 from 13:00 to 15:30. He will present a passport ending 2475 on arrival. Escorted access is required for this visit, and I will accompany him. Please allow escorted entry to the Lobby and the Property Viewing Suite only.

Kind regards,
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
Subject: Friday visitor access

Hi Security,

Lucia Fernandez | 31.07.2026 | 08:30-11:00 | driver&#39;s license ending 5119
Escorted access is required throughout the visit.
Please admit her to Reception, then the Production Floor Corridor, and the Safety Briefing Room, all under escort.
Escort on record: Radu Popescu.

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
Subject: Please register visitor for 01/08

Good morning,

Could you please log the following visitor for Saturday, 01/08/2026:

- George Papadopoulos, passport ending 3760
- Expected between 09:00 and 10:30
- He will need to be escorted beyond Reception
- Approved access is to Reception and the Site Planning Office, both escorted
- Escort for the visit will be Victor Hughes

Thank you,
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
Subject: Visitor for Seminar Room 2 on 2 August

Hello,

Please expect Felix Schneider on 02.08.2026, arriving for a visit from 14:00 to 16:00 (ID card ending 6034). He can have unescorted access to the Lobby and Seminar Room 2.

Many thanks,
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
Subject: Expected visitor Monday morning

Please add Noura Al Farsi to the visitor list for 03.08.2026, 10:45-12:15. She will arrive with a passport ending 9183 and requires escorted access for the full visit; I will handle the escort.

Areas approved:
- Reception (escorted)
- Security Operations Center (escorted)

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

Please expect Matej Kral on 04.08.2026 from 15:30 to 17:30. He will present a driver&#39;s license ending 4407 at check-in. He requires escorted access, with Sara Bennett assigned as escort.

Please allow escorted entry to the Lobby and the Editorial Suite only.

Best,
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
Subject: Re: Morning visitor access for 5/08

Hi Security,

Valeria Ortiz | 05.08.2026 | 09:15-12:45 | passport ending 1258
Escorted access is required throughout the visit.
Reception, Robotics Lab 2, and the Testing Corridor should all be treated as escorted areas.
I will be the escort for the visit.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@riverstoneinsurance.com
From: adele.thompson@riverstoneinsurance.com
Subject: Guest arrival on 06.08.2026

Good morning,

Please register the following visitor for 06.08.2026:

- Chen Hao, arriving between 11:00 and 13:00
- ID card ending 7341
- Access approved for Reception and Meeting Room 7
- Both locations are unescorted for this visit

Thank you,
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
Subject: Visitor access - Amara Obi

Hello,

Amara Obi is due in on 07/08/2026 from 08:45 to 10:45, carrying a passport (last four 8610). She will need to be escorted for the duration of the visit, and escorted access is required for both the Lobby and the Design Studio. I will escort her myself.

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@silvergrovebank.com
From: lebo.nkosi@silvergrovebank.com
Subject: Please log expected guest for 8 Aug

Please log Julien Martin for 08.08.2026, 13:15-14:45, with driver&#39;s license ending 2087. He must be escorted beyond Reception, and Clara Evans will be the escort.

Areas approved:
- Reception (escorted)
- Client Advisory Room (escorted)

Kind regards,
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
Please expect Haruto Watanabe on 09.08.2026 from 10:00 to 12:00. He will present a passport ending 6922 at check-in. Escorted access is required for this visit, and I will accompany him.

Please allow escorted entry to the Lobby and the Control Room Briefing Area only.

Best,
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
Subject: Salma Benali visiting 10/08

Hello Security,

Please note the following visitor booking for 10/08:
Salma Benali | 14:30-17:30 | ID card ending 3154
Access approved: Reception (unescorted) and Meeting Room 4D (unescorted).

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@stoneharborrealty.com
From: clara.evans@stoneharborrealty.com
Subject: Please register visitor for 11 August

Good morning,

Could you please register Bogdan Iliev for a visit on 11.08.2026, scheduled from 09:30 to 11:00?

- He will check in with a passport ending 5496.
- Escorted access is required for the full visit.
- Approved route is Lobby (escorted).
- Sales Gallery also on an escorted basis.

I will meet him and remain the escort throughout.

Regards,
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
Subject: Re: Visitor access request for Thursday

Hi team,

Please expect Priyanka Sen on 12.08.2026, arriving for a visit from 16:00 to 18:30. She&#39;ll be checking in with a driver&#39;s license ending 8720. This visitor must be escorted beyond reception, with Marta Zielinska assigned as the escort.

Access should be limited to Reception (escorted) and the Network Operations Room (escorted).

Thanks,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@oakwellhospitality.com
From: marta.zielinska@oakwellhospitality.com
Subject: Visitor for 13/08

Hello,
Please add Diego Paredes to the visitor list for 13/08/2026, 11:15-13:15. He will arrive with a passport ending 4613, and this visit requires escorted access throughout.

Areas:
- Lobby (escorted)
- Banquet Planning Office (escorted)

I will be the escort.

Kind regards,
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

Hello Reception,

Please expect Andrei Marin on 14/08/2026 from 10:30 to 12:30. He will present an ID card ending in 1004 at check-in. He is cleared for unescorted access to Reception and the Demo Theater.

Thank you,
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

Hi Security,

Noah Mensima | 15.08.2026 | 08:30-10:00 | passport ending 9842
Escorted access only.
Reception (escorted)
Vendor Meeting Room (escorted)
Elif Kaya will escort him throughout the visit.

Best,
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

Good afternoon,

Could you please log the following visitor for Saturday, 16 Aug 2026?

- Takeshi Mori, bringing a driver&#39;s license ending in 2368
- Expected from 13:45 to 15:15
- He will need to be escorted for the full visit
- Lobby (escorted)
- Development Pod 6 (escorted)
- Owen Walsh is the assigned escort

Many thanks,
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
Subject: Re: Monday visitor - Zahra Rahimi

Hello team,

Please note Zahra Rahimi is expected on 17.08.2026, 09:00-11:30, and will check in with a passport (last four digits 7544). She requires escorted access and must be escorted beyond Reception. Access requested is Reception (escorted), Analytics War Room (escorted), and Client Demo Lab (escorted). I&#39;ll accompany her during the visit.

Regards,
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
Subject: Visitor booking for 18/08

Hi Reception,

Please expect Ana Milosevic on 18/08/2026 between 15:00 and 17:00. She&#39;ll sign in with an ID card ending 6271. Access is unescorted.

Areas:
- Reception (unescorted)
- Sample Review Room (unescorted)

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
