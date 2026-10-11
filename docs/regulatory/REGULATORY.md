# BloomShield v4 — Regulatory & Compliance Note (KSA focus)
## What a software-only bloom-response layer must respect, and what it must not assume

**Date:** Oct 10, 2026 · **Status:** v4 · **Caveat:** this is an engineering team's reading,
**not legal advice**. Every item marked ⚠ needs confirmation from the plant's own compliance
officer or a university/industry mentor before it is stated to a judge or a customer.

---

## 1. Why regulation matters to us at all

v4 sells **advice and a control layer**, not a chemical or a device. That removes most permit
exposure — and it also means the compliance question is not "may we discharge this?" but:

1. **Data:** may we receive a critical-infrastructure plant's operating records?
2. **Advice:** what liability attaches to a recommendation about dosing/intake?
3. **Chemistry:** if a plant acts on our sequencing, does that change its own discharge or
   chemical-handling obligations?

Those three questions are the entire regulatory surface of v4.

---

## 2. Institutional landscape (KSA)

| Body | Role relevant to us | Our exposure |
|---|---|---|
| **SWA — Saudi Water Authority** (the sector regulator, successor to the desalination regulator role) | Regulates the water sector including desalination; sets performance, quality, service obligations | Indirect: our customer answers to SWA; our recommendations must not conflict with SWA-required operating procedures ⚠ |
| **SWCC** | National desalination operator/owner, and now also a commercial entity under the sector's transformation | Potential first customer **and** the body whose procedures define the baseline response ⚠ |
| **MOMRA / MEWA** (Ministry of Environment, Water & Agriculture) | Environmental dimensions of marine works and discharges | Only if a plant changes intake/discharge behaviour on our advice ⚠ |
| **National Cybersecurity Authority (NCA)** | Critical-infrastructure cybersecurity controls (ECC, and OT-specific controls) apply to water infrastructure | **Real and immediate**: reading a plant historian or running software on plant premises means meeting NCA control expectations; design for on-premise/off-site separation ⚠ |
| **Saudi PDPL** | Personal data protection | Low exposure — we handle operating data, not personal data; still, avoid names in logs |
| **NCEC / environmental protection** | Marine environmental protection; algicide use in coastal waters | Relevant to our *narrative*: Israel's Sept 2026 emergency response was an aerial copper algicide spray with unpublished results — discharge-based algicide use is exactly the kind of measure that attracts scrutiny our no-oxidant design rule avoids ⚠ |

---

## 3. Data governance (design it, do not negotiate it later)

| Principle | Implementation in v4 |
|---|---|
| Data minimisation | Ask for the 10 fields in `../feasibility/RETROSPECTIVE_PROTOCOL.md` §2 only; no raw historian dumps |
| On-site preference | Offer an in-plant/on-premise deployment so records never leave the site |
| Aggregation | Only derived series (indices, costs) leave the plant for model improvement |
| Attribution & consent | No plant named in published work without written consent |
| Deletion & retention | Defined retention, deletion on request, stated in the NDA |
| Security posture | Encrypted at rest/in transit, least-privilege access, audit log of every query; align with NCA expectations rather than arguing about their applicability ⚠ |

**The NDA is part of the product.** A team that arrives with a data-minimising architecture gets
access that a team asking for everything does not.

---

## 4. Liability of advice (state the boundary in writing)

- v4 ships **advisory** output: recommendations, rationale, and a log. It does **not** write to
  plant control (guardrail G-f).
- The plant's own SOP and interlocks remain authoritative. Conflicts are logged and surfaced —
  they are data, not a failure.
- No claim of fitness for a specific plant until a pilot is signed; no indemnity language invented
  by us ⚠.
- Insurance/liability terms for a pilot belong to the pilot agreement, drafted with the university
  or partner's legal support ⚠.

---

## 5. Chemistry & discharge touchpoints (we do not dose; but our advice can move their numbers)

| Touchpoint | Rule we follow |
|---|---|
| Coagulant dose recommendation | Stay inside the plant's own design envelope; never extrapolate (G-g) |
| Oxidant | We never recommend an increase for cell control (G-a); deviations are human-approved and logged |
| DAF/flotation additives | Plant-specific; not our chemistry to change |
| UF in-line coagulation | Recommend switching modes; dose ranges come from the plant/manufacturer |
| Algicide use | **Not part of our design.** We do not recommend marine algicide application; our argument is that it adds the foulant and that its efficacy is unpublished |

---

## 6. Competition-side regulatory hooks (why Sept 2026 helps us)

- An emergency algicide spraying operation whose results were never published, in a country with
  strong environmental enforcement, shows the pressure operators face when a bloom arrives —
  and how thin the decision-support layer is behind those emergency measures.
- Regulators in the Gulf increasingly ask for **documented operational justification** during
  abnormal events. An auditable bloom-cost and response log is exactly that artefact.
- This is a narrative and product-fit argument, **not** a claim of regulatory endorsement. ⚠

---

## 7. Open compliance questions
1. Does a specific target plant require NCA-compliant hosting for third-party analytics? ⚠
2. Does advising a dosing change require any form of notification under SWA/MEWA rules? ⚠
3. What does a plant's own insurance require as evidence after a bloom event? (If the answer is
   "a documented timeline", our evidence log is the product.)
4. Who owns the model's output contractually during a pilot — us or the plant? (Pilot agreement
   must say, in one sentence, and it should be the plant.) ⚠
