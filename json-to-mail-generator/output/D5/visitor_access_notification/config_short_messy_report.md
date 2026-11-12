# Dataset Report

- Cases: **71**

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@northquayanalytics.com
From: aisha.khan@northquayanalytics.com
Subject: Visitor tomorrow - Hiro Tanaka

Hi reception,

Expecting Hiro Tanaka on 05.07.2026, here 09:00-11:30. Passport ending 4821. He will need to be escorted the whole time, incl. Reception and then Conference Room A, both escorted access only. I&#39;ll handle it.

thanks,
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
Subject: Mariana Costa access 06/07

Mariana Costa | 06/07/2026 | 13:15-15:15 | driver&#39;s license ****1734
Please allow access to Lobby and Meeting Room 3B, both unescorted.
No escort needed.

Regards,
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
Subject: Re: visitor for 7 July

Morning,
please log Jonas Meyer for 07.07.2026, 10:00-12:00.
- id card ending 6609
- he will need to be escorted, this is required beyond Reception
- areas are Reception (escorted), Lab A (escorted), and R&amp;D Floor 2 (escorted)
- Peter Novak is the assigned escort

thx,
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
Subject: Daniel Okafor coming in Thurs

Hi,
Daniel Okafor is due in on 08.07.2026 from 14:30 to 16:00 (passport ending 9245). He must be escorted beyond the Lobby, and the visit is for Lobby (escorted) plus Conference Room C (escorted). I&#39;ll accompany him, just pls have him checked in when he arrives.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@clearpathbiologics.com
From: sofia.petrova@clearpathbiologics.com
Subject: quick heads-up: Miguel Herrera

Please expect Miguel Herrera on 09/07/2026, 08:45-10:15, with an id card ending 3187.
- Reception (unescorted)

No escort arranged or needed.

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
Subject: visitor on 19/08

Hi reception,
Please expect Kofi Asare on 19.08.2026, arriving 10:15 and leaving around 12:15. Passport ending 3908. He will need to be escorted the whole time; access is escorted in the Lobby and escorted in the Tasting Room. I&#39;ll handle the escort, so please call Luciana Rocha when he arrives.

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
Subject: Rafael Lima access request

Please log this one:
Rafael Lima | 20.08.2026 | 14:00-16:30 | driver&#39;s license ****8146
Escorted access required, incl. Reception and Bio Lab 1.
Nadia El Mansouri will be the escort beyond reception.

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
Subject: Stefan Petrov visiting Friday

Hello,
Could you please expect the following visitor on 21/08/2026:
- Stefan Petrov (passport ending 2685)
- expected from 11:00 to 12:00
- access is unescorted in the Lobby
- also unescorted for the Design Review Room
No escort is needed for this visit.

thx,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@northspiremobility.com
From: joao.pereira@northspiremobility.com
Subject: FW: visitor for 22 Aug

Yasmin Alami is due in on 22.08.2026, 09:45-13:15 (ID card ending 9437). She requires escorted access and must be escorted in Reception, the Mobility Lab, and the Prototype Garage. Joao Pereira is the assigned escort for the visit, pls badge accordingly.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception.security@bluecanyonmining.com
From: irena.markovic@bluecanyonmining.com
Subject: Sunil Peris - access on 23.08

Please add Sunil Peris for 23.08.2026, 13:30 to 15:30, passport ending 1579. He will require escorted access during the visit.
- Reception (escorted)
- Geology Briefing Room (escorted)
Escort will be Radu Popescu.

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
Subject: Visitor in on 24/08

Hi,
Mateusz Zielinski is due in on 24.08.2026, 08:15-10:15. He&#39;ll show a driver&#39;s license ending 4850. He must be escorted for the whole visit; escorted access only in the Lobby and the Administration Wing, and I&#39;ll take care of that from reception.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@rivermintstudios.com
From: tomoko.arai@rivermintstudios.com
Subject: Luis Andrade visiting Thursday

Hi front desk,
Luis Andrade | 25.08.2026 | 14:45-17:15
Passport ending 7021.
Please grant unescorted access to Reception and the Screening Room, no escort needed.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: security@clearbrookagri.com
From: bogdan.stancu@clearbrookagri.com
Subject: Please log visitor for 26.08

Morning,
Please expect Nadia Farouk on 26.08.2026 from 10:00 to 12:30.
- passport ending 3349
- she will need to be escorted throughout, not cleared on her own
- Reception (escorted)
- Agronomy Lab (escorted)
- Field Ops Office (escorted)

I&#39;ll meet her, so if she arrives a bit early that&#39;s fine.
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
Subject: Javier Morales access

Hello,
Please note Javier Morales is expected on 27/08/2026, 09:30-11:30, carrying an ID card (last four 9180). He requires escorted access beyond the Lobby and into the Port Logistics Room, and must be escorted for those areas by Kwame Mensah.

Thanks,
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
Subject: Re: visitor booking Friday

Reception, pls expect Ines Duarte on 28.08.2026 between 11:15 and 13:45, passport ending 6517. She can go unescorted to Reception and the Investor Meeting Room.

- Reception (unescorted)
- Investor Meeting Room (unescorted)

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
Subject: Visitor coming by 29.08

Hi reception,
Keiko Matsuda is expected on 29.08.2026, between 15:00 and 18:00. Her driver’s license ends 2794. She will need to be escorted the whole time, incl. the Lobby and Server Demo Room; I’ll handle the escort on arrival.

Thanks,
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
Subject: Abdulrahman Saleh access 30/08

Need a visitor pass for Abdulrahman Saleh.
passport ****5432 | 30.08.2026 | 10:30-12:00
He requires escorted access, from Reception through to Studio B.
Priya Raman will be the escort.

-Milena Vukovic</pre></div>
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
Subject: FW: Monday visitor

Hello,
Please expect Eliska Novakova on 31.08.2026.

- id card ending 8069
- here from 08:45 to 11:45
- must be escorted beyond Reception the entire visit
- access includes Reception (escorted), Chemistry Lab 3 (escorted), and Safety Control Room (escorted)
- escort will be Sandeep Malhotra

thx,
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
Subject: Tendai Moyo visiting 1 Sept

Please log Tendai Moyo for 01.09.2026, 13:00-14:30 (passport ending 1673). Access is for the Lobby and Consultation Room 2, both unescorted, so a standard visitor badge is fine.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: reception@opalwaveelectronics.com
From: yusuf.demir@opalwaveelectronics.com
Subject: quick heads-up: Helena Gruber

Helena Gruber is due in on 02.09.2026 from 09:15 to 12:15, driver’s license ending 4958. She requires escorted access and must be escorted in Reception and the Electronics Lab. I’ll accompany her.

- Reception (escorted)
- Electronics Lab (escorted)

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
Subject: Visitor coming by 03/09

Hi reception,

Please expect Farid Jalili on 03.09.2026, here from 14:00 to 16:00. He’ll check in with passport ending 7208 and can go unescorted through Reception and the Community Room.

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
Subject: FW: visitor access for 4 Sept

Ji Eun Park | 04.09.2026 | 10:00-13:30 | passport ****3845
Escorted access required for the Lobby, Renewables Briefing Room, and Control Systems Lab.
Visitor must be escorted throughout; Marek Wisniewski will be the escort.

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
Subject: Damir Kovac visit Friday

Hello,

Please add the below visitor for 05/09:
- Damir Kovac, bringing an ID card ending 9136
- Expected 11:30 to 12:30
- He will need to be escorted
- Access is for Reception and then the Merchandising Studio, both escorted
- Adele Thompson is the assigned escort

thanks,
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
Subject: Re: Olga Karpova access

Morning — Olga Karpova is due on 06.09.2026 from 08:30 to 10:30 (passport ending 2716). She requires escorted access and must be escorted in Reception and the Water Testing Lab; Andres Fuentes is the escort.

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
Subject: Marco Bellini this afternoon

Hi, please expect Marco Bellini on 07.09.2026 between 15:15 and 17:15, showing a driver&#39;s license ending 6451.
- Lobby: unescorted
- Partner Meeting Room: unescorted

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
Please expect Laila Rahimi on 08.09.2026, here 09:00-11:00. Passport ending 5320. She will need to be escorted, incl. at Reception and onward to Automation Cell 4, both on escorted access only. I’ll handle the escorting.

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
Subject: Re: visitor access for 09/09

Need one added for Wednesday.
Tommaso Ricci | 09.09.2026 | 13:45-16:15 | id card ****8801
Requires escorted access the whole time.
Lobby (escorted), Materials Lab (escorted)
Escort will be Mila Jovanovic.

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
Subject: Nikhil Joshi visit on 10.09

Hello,
Please register the following visitor for 10.09.2026:
- Nikhil Joshi (passport ending 4172)
- expected between 10:15 and 12:15
- access at Reception is unescorted
- Supplier Review Room also unescorted

No escort is needed for this one.

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: visitors@cinderpathgaming.com
From: mouna.trabelsi@cinderpathgaming.com
Subject: FW: Sebastian Muller access

Hi,
Sebastian Muller is due in on 11.09.2026 from 14:30 to 17:30 (driver&#39;s license ending 7639). He must be escorted beyond the Lobby and requires escorted access throughout, including the Game Testing Room and Creative Studio; I’ll accompany him for the visit.

thx,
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
Subject: Aarav Mehta - 12 Sept morning

Morning, please add Aarav Mehta for 12.09.2026, 08:45-10:15, passport ending 2048. He will need to be escorted.
- Reception (escorted)
- Packaging Line Viewing Area (escorted)

I’ll take care of the escort.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@silverbranchdesign.com
From: hye.jin.seo@silverbranchdesign.com
Subject: visitor coming in sun 13/09

Hi,
Moussa Diop is expected on 13.09.2026, roughly 11:00 to 13:00. He’ll be using an ID card ending 5914. Please allow him into the Lobby and the Design Workshop, both unescorted.

thanks,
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
Subject: Visitor coming in 10/07

Hi Reception,
Amina Yusuf is due on 10.07.2026, 11:00-13:30. Passport ending 5512. She will need to be escorted the whole time, incl. Reception and Engineering Bay 1, both escorted access only. I&#39;ll pick her up.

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
Subject: Wei Chen visit - Saturday

Need a pass set up for Wei Chen | 11.07.2026 | 15:00-17:00 | driver&#39;s license ****4076.
Escorted access is required, please. Mateo Alvarez will be the escort.
Allowed route is Lobby escorted, then Warehouse Office escorted.

Thanks,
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
Subject: re visitor for 12 July

Hey,
Please expect Elena Ionescu on 12/07/2026.
- passport (last 4: 2863)
- here from 09:30 to 12:30
- she must be escorted beyond Reception
- Reception (escorted)
- Boardroom 2 (escorted)
I&#39;ll handle the escorting.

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
Subject: Ravi Menon on site 13.07

Please log Ravi Menon for 13.07.2026, 10:15-11:45 (ID card ending 7740). Access is fine for Lobby (unescorted) and Meeting Room 2A (unescorted), so no escort needed.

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
Subject: Yuki Nakamura visitor access

Yuki Nakamura is expected on 14.07.2026 from 13:00 until 16:30, passport ending 1905. This visitor requires escorted access and must be escorted in Reception and also to the Data Center Viewing Room.
- Reception (escorted)
- Data Center Viewing Room (escorted)
I&#39;ll meet them there, no issue.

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
Subject: visitor coming in 15/07

Hi,
Omar Haddad is expected on 15.07.2026 from 08:30 to 10:30. He’ll check in with a driver’s license ending 6318. He will need to be escorted, please note that Fatima Zahra is the assigned escort.
Access is only for Reception (escorted) and Lab B (escorted). Thanks.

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
Subject: Carlos Mendez access - 16.07

Reception/security,
Carlos Mendez | 16.07.2026 | 11:45-14:15 | passport ending 8457.
He requires escorted access throughout the visit, and must be escorted beyond the Lobby. Escort will be Fatima Zahra.
Approved route: Lobby (escorted), Conference Room B (escorted), Executive Floor Reception (escorted).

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
Subject: Linh Nguyen on site Friday

Hi team, please expect the visitor below.
- Linh Nguyen, arriving 17/07/2026, 14:00-15:00
- ID card ending 2591
- Access for Reception (unescorted)
- Training Room 1 (unescorted)
No escort is needed for this one.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@aurorastacktech.com
From: noemi.farkas@aurorastacktech.com
Subject: FW: Saturday visitor

Please log Samuel Boateng for 18.07.2026, 09:15 to 11:15, passport (last four 5026). He requires escorted access for the full visit and must be escorted beyond the Lobby; Noemi Farkas will accompany him.
Areas cleared: Lobby (escorted) and Product Demo Suite (escorted). thx.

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
Subject: Aya Suzuki visitor access

Hi, expecting Aya Suzuki on 19.07.2026 between 16:00 and 18:00, checking in with a driver’s license ending 1148. She will need to be escorted the whole time; Elena Ruiz is the escort on file.
- Reception (escorted)
- Quality Lab (escorted)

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
Subject: Visitor coming in 20/07

Hi reception,
Ahmed El Sayed is expected on 20.07.2026, roughly 10:30-12:30. He’ll check in with passport ending 9384. Please allow him through the Lobby under escorted entry, then unescorted access to Meeting Room 5C. No escort is required after check-in.

Thanks,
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
Subject: Re: visitor for Tuesday afternoon

Need Sofia Rossi on the list please.
21.07.2026 | 13:30-17:00 | id card ****3612
Reception - escorted
Assembly Floor Viewing Deck - escorted
Conference Room D - escorted
She will need to be escorted for the full visit, not just check-in. Tariq Rahman will be the escort.

- Tariq Rahman</pre></div>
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
Subject: quick heads-up for 22/07

Please expect Bongani Dlamini on 22/07, 09:00-09:45.
- passport ending 7203
- Reception only
- unescorted access there

Short appointment, should be easy. Thanks.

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
Subject: visitor access Thurs afternoon

Petar Dimitrov is due on 23.07.2026 (15:15-17:15), bringing a drivers license ending 4471. Access should be Lobby (escorted) and Client Meeting Suite (escorted). He must be escorted beyond arrival, and escorted access is required for the entire visit; Hana Lee will handle that.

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
Subject: FW: Friday morning visitor

Please add Claire Dubois for 24.07.2026, 08:00-10:00, passport ending 8065. She will require an escort the whole time.
- Reception (escorted)
- Dock Operations Office (escorted)
Escort assigned: Joseph Carter.

thx,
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
Subject: visitor coming in sat

Hi reception,

Please expect Ivan Horvat on 25.07.2026, sometime from 12:00 to 14:00. He’ll show an ID card ending 2950. Access is unescorted for the Lobby and also the Showroom, so no escort is needed.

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
Subject: Mina Park access 26/07

Mina Park | 26/07/2026 | 10:00-13:00 | passport ending 5789
Escorted access required for the full visit.
Reception (escorted) | Conference Room E (escorted) | Executive Briefing Center (escorted)
Arjun Patel will escort her.

- Arjun Patel</pre></div>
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
Subject: Tomasz Nowak Monday visit

Hi,
Please log Tomasz Nowak for 27.07.2026.
- drivers license ending 1346
- expected between 09:45 and 11:45
- he will need to be escorted for this visit
- Reception (escorted)
- Clinical Lab (escorted)
- Lebo Nkosi is the designated escort

Regards,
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
Subject: Re: Natalia Silva for access

Please expect Natalia Silva on 28.07.2026, 14:15-16:45 (passport ending 6624). She requires escorted access and must be escorted in both the Lobby (escorted) and the Hangar Conference Room (escorted). I’ll escort her myself.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@granitewaveit.com
From: aoife.murphy@granitewaveit.com
Subject: Khalid at reception tmw

Hi,
Khalid Mansoor is due in on 29.07.2026 from 11:30 to 12:30, bringing an ID card ending 8892. No escort needed; he can go unescorted in Reception and then to Interview Room 4.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: frontdesk@everpineproperties.com
From: leila.haddad@everpineproperties.com
Subject: visitor coming in 30/07

Hi,
Please expect Jin Woo Kim on 30.07.2026, here from 13:00 to 15:30. Passport ending 2475. He will need to be escorted at all times; access is only for the Lobby and the Property Viewing Suite, both escorted. I’ll handle the escorting myself.

Thanks,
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
Subject: 31 July access - Lucia Fernandez

Morning,
Lucia Fernandez | 31.07.2026 | 08:30-11:00 | driver&#39;s license ****5119
She requires escorted access and must be escorted beyond Reception. Approved route is Reception, Production Floor Corridor, and Safety Briefing Room, all escorted. I&#39;ll be the escort for the visit.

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
Subject: Re: visitor for Saturday morning

Please log this one for 01/08.
- George Papadopoulos, passport ending 3760
- expected 09:00 to 10:30
- escorted access required throughout
- Reception (escorted)
- Site Planning Office (escorted)
- Victor Hughes will be the escort

thx,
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
Subject: Felix Schneider visit

Hi, Felix Schneider is due on 02.08.2026 (14:00-16:00), carrying an ID card ending 6034. Please allow access to the Lobby (unescorted) and Seminar Room 2 (unescorted). No escort is needed for this one.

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
Subject: expected guest 3 Aug

Reception, pls expect Noura Al Farsi on 03.08.2026 from 10:45 until 12:15, passport ending 9183. She will need to be escorted for the whole visit.
- Reception (escorted)
- Security Operations Center (escorted)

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
Subject: Visitor coming in 04/08

Hi,
Please expect Matej Kral on 04.08.2026, 15:30-17:30. He’ll show a driver’s license ending 4407. He must be escorted for the whole visit; Sara Bennett is the escort. Access is only for the Lobby and Editorial Suite, both escorted.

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
Subject: Re: Friday visitor access

Valeria Ortiz | 05.08.2026 | 09:15-12:45
passport ****1258
Escorted access required beyond Reception; I’ll escort her.
Reception / Robotics Lab 2 / Testing Corridor - all escorted.

-Nikos Georgiou</pre></div>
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
Subject: Guest for 6 Aug

Hello,
Please add this visitor for 6/08:
- Chen Hao (ID card ending 7341)
- expected 11:00 to 13:00
- access for Reception
- then Meeting Room 7
- both areas unescorted, no escort needed

Many thanks,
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
Subject: FW: visitor Monday morning

Morning - Amara Obi is due on 07.08.2026 (08:45-10:45), passport ending 8610. She requires escorted access and must be escorted beyond the Lobby; I’ll handle that. Areas for this visit are Lobby (escorted) and Design Studio (escorted). slight early arrival maybe, if traffic is weird.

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
Subject: Visitor access - 08 Aug

Please log Julien Martin for 08.08.2026, 13:15-14:45, with driver’s license ending 2087. He will need to be escorted throughout.
- Reception (escorted)
- Client Advisory Room (escorted)
Escort will be Clara Evans.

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
Subject: Visitor in on 09/08

Hi Reception,

Expecting Haruto Watanabe on 09.08.2026, here 10:00-12:00. He&#39;ll show passport ending 6922. He will need to be escorted the whole time. Access is Lobby (escorted) and then Control Room Briefing Area (escorted).

Thanks,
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
Subject: Salma Benali visit

Salma Benali | 10.08.2026 | 14:30-17:30 | id card ****3154
Please let her through Reception and on to Meeting Room 4D, both unescorted. No escort needed for this one.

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
Subject: Re: visitor for Tuesday morning

Morning,

Please note Bogdan Iliev is due in on 11.08.2026 from 09:30 to 11:00.
- passport ending 5496
- access through Lobby (escorted)
- Sales Gallery (escorted too)
- he must be escorted beyond reception, I&#39;ll handle that

Best,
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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: access.control@everstreamtelecom.com
From: peter.novak@everstreamtelecom.com
Subject: Priyanka Sen access

Hi,

Priyanka Sen is expected 12/08/2026, 16:00-18:30 (drivers license ending 8720). She requires escorted access, and Marta Zielinska will be the escort. Please allow Reception (escorted) and Network Operations Room (escorted). thx.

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
Subject: Diego Paredes coming in

Please log Diego Paredes for 13.08.2026, 11:15-13:15, passport ending 4613. He will need to be escorted at all times.
- Lobby (escorted)
- Banquet Planning Office (escorted)

Regards,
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
Subject: Visitor on 14/08

Hi reception,
Please expect Andrei Marin on 14.08.2026, here from 10:30 to 12:30. He’ll show an ID card ending 1004 at check-in. Access is unescorted for Reception and also unescorted to the Demo Theater.

Thanks,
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
Subject: Re: visitor access Friday morning

Noah Mensima | 15.08.2026 | 08:30-10:00 | passport ****9842
Please log him for Reception and Vendor Meeting Room.
He will need to be escorted at all times; escorted access is required beyond reception, and Elif Kaya will accompany him.

Regards,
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
Subject: guest arrival 16 Aug

Hi team, please expect the below visitor on 16/08.
- Takeshi Mori (driver&#39;s license ending 2368)
- 13:45 to 15:15
- Lobby with escorted access
- Development Pod 6 with escorted access
- He must be escorted beyond the lobby; Owen Walsh is the assigned escort.

thx,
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
Subject: FW: Zahra Rahimi visit

Please register Zahra Rahimi for 17.08.2026, 09:00-11:30 (passport ending 7544). She requires escorted access and must be escorted beyond Reception; access needed for Reception (escorted), Analytics War Room (escorted), and Client Demo Lab (escorted). I&#39;ll escort her myself.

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
<div style="border:1px solid rgba(127,127,127,0.35); border-radius:10px; padding:24px; background:rgba(127,127,127,0.08);"><pre style="margin:0; white-space:pre-wrap; font-family:ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, Liberation Mono, Courier New, monospace; font-size:0.95em; line-height:1.35;">To: securitydesk@cedarstoneimports.com
From: mpho.dube@cedarstoneimports.com
Subject: Ana Milosevic this afternoon

Quick one — Ana Milosevic is due in on 18.08.2026 from 15:00 until 17:00, checking in with an ID card ending 6271.
- Reception: unescorted
- Sample Review Room: unescorted

Cheers,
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
