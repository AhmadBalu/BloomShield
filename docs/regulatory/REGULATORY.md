# BloomShield v4 — Regulatory & Compliance Note (KSA focus)
## What a software-only bloom-response layer must respect, and what it must not assume

**Date:** Oct 10, 2026 · **Status:** v4.5 (Oct 12, 2026) · **Caveat:** this is an engineering team's reading,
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
4. **Pre-emption:** can a plant justify acting on a *forecast probability* — dosing or throttling
   before the bloom arrives — rather than on a confirmed event? (new in v4.1, §4b)

Those four questions are the entire regulatory surface of v4.

---

## 2. Institutional landscape (KSA)

| Body | Role relevant to us | Our exposure |
|---|---|---|
| **SWA — Saudi Water Authority** (the sector regulator; also runs capital-project procurement) | Regulates the water sector including desalination; sets performance, quality, service obligations; procures major capital projects | Indirect: SWA is **not our buyer** — it regulates the sector and buys **capital projects**, not operational software. The plant we serve answers to SWA, so our recommendations must not conflict with SWA-required operating procedures ⚠ |
| **SWPC — Saudi Water Partnership Company** | The offtaker; tenders every PPP/IWP project and writes the specifications | A **gate, not a buyer** — the specifications we must fit define the envelope, but SWPC does not buy operational software ⚠ |
| **SWCC** | National desalination operator/owner, and now also a commercial entity under the sector's transformation | An incumbent **operator** (not the regulator); potential first customer, reachable via its **Institute for Innovation in Water Technologies and Advanced Research**, and the body whose procedures define the baseline response ⚠ |
| **MOMRA / MEWA** (Ministry of Environment, Water & Agriculture) | Environmental dimensions of marine works and discharges | Only if a plant changes intake/discharge behaviour on our advice ⚠ |
| **National Cybersecurity Authority (NCA)** | Critical-infrastructure cybersecurity controls (ECC, and OT-specific controls) apply to water infrastructure | **Real and immediate**: reading a plant historian or running software on plant premises means meeting NCA control expectations; design for on-premise/off-site separation ⚠ |
| **Saudi PDPL** | Personal data protection | Low exposure — we handle operating data, not personal data; still, avoid names in logs |
| **NCEC / environmental protection** | Marine environmental protection; algicide use in coastal waters | Relevant to our *narrative*: discharge-based algicide use during a bloom — the oxidant/copper route — is exactly the kind of measure that attracts scrutiny, and it operates by lysis, which our no-oxidant design rule avoids (E30); oxidants degrade some but not all toxins, so it is not a substitute for a toxin barrier (E40) ⚠ |

**Who buys (correcting the common mis-frame).** The chain is **regulator → offtaker → operator**. **SWA** regulates and runs capital-project procurement — it is **not** the buyer of a decision layer. **SWPC** tenders the PPP/IWP projects and writes their specs — a **gate, not a buyer**. The **buyers are the operators/developers** who run the plants under 25-year build-own-operate contracts (**ACWA Power, TAQA, Marafiq, Engie, Acciona, GS Inima, Marubeni, Aljomaih Energy & Water, Metito**), with operations and performance teams deciding when to start pretreatment. About **nine IWPs are in operation (≈4.16 M m³/d)**, with seven more planned — a small commercial universe. The realistic entry point for a student team is **SWIC's Desalination Technology Incubation and Acceleration Program**, whose published remit includes improving reliability during periods of deteriorating seawater quality.

---

## 3. Data governance (design it, do not negotiate it later)

| Principle | Implementation in v4 |
|---|---|
| Data minimisation | Ask for the 10 core fields in `../feasibility/RETROSPECTIVE_PROTOCOL.md` §2, plus the 3 decision-layer fields in §2b; no raw historian dumps |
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

## 4b. Acting on forecast probability — defending a pre-emptive decision

A forecast-aware controller asks a plant to act **before** the bloom arrives: to pre-dose, to prepare
storage, or to throttle. That is a decision taken on a probability, and it leaves a trail a regulator
or an auditor can question — *"why did you dose on a 15% chance?"*. The defence is not confidence;
it is **method**:

| Principle | Implementation |
|---|---|
| The action follows a **documented rule**, not a gut call | The expected-value threshold `p\* = 1/(1+R)`, `R = (C_hit − C_mit)/C_fa` (`../feasibility/FEASIBILITY.md` §4.3), stated before the event |
| The **assumptions are logged with the action** | Every decision record carries p, the lead time, the costs used, the rule, and the provenance/freshness of the forecast |
| The **cost bases are the plant's own**, editable by its staff | A threshold the plant can defend as *its* numbers is a threshold it owns |
| A **false alarm is itself documented** | If the bloom did not arrive, the record says so — the false-alarm cost is visible, not hidden (the `C_fa` side of `../feasibility/RETROSPECTIVE_PROTOCOL.md` §4b) |

**State this alongside the threshold.** `R = (C_hit − C_mit)/C_fa` is a *ratio*, so an equal error in
both costs cancels — the default (`R = 10`, `p\* ≈ 9%`) holds **only while R ≥ 9**; at R = 2.5 the
same rule says **WAIT** on a 10% signal (p\* = 28.6%). The threshold the plant defends with is
therefore **MODELLED** (ESTIMATED) until its own records set `R` — an uncalibrated default, logged
as such. The recommendation remains **advisory** (human-in-the-loop) and does not control the
fouling load.

**The argument in one line:** a pre-emptive action justified by a written, repeatable expected-value
rule with logged inputs is far easier to defend than an operator's judgement call, because it turns
*"why did you dose?"* into *"here is the rule, the inputs, and the calculated threshold."*
**We are not aware of any regulation that requires this** — it is our reading that documented
justification is the exposure-reducing posture. ⚠ Confirm with the plant's compliance officer.

**Boundary (unchanged):** this is advisory output (§4). The plant's SOP remains authoritative; our
rule and its log are evidence, not authorisation.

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

## 5b. The toxin barrier — the limit on our own design rule (added v4.2)

Our central rule is **do not lyse**. A hostile risk-desk review pointed out the hole in how we had
argued it: at a **toxin-forming** bloom, the oxidant we advise against is *also a barrier-control
lever*, and that side of the trade-off was absent from our documents. If we tell a plant to withhold
oxidant to protect its membranes without addressing toxin control, we have traded a visible hazard
for an invisible one. That is a legitimate objection and it needed an answer, not a caveat.

**The answer was already in our own source.** Lysis-avoidance is not only a fouling argument — the
guide gives it a **public-health** justification in three independent places:

| Source | Statement |
|---|---|
| Guide Ch. 6 §6.2, p. 200 | Chlorine "may result in the lysis of algal cells and release of AOM … that can promote biofouling **or release of intracellular toxins. Retaining toxins inside the algal cells will improve their removal in SWRO pretreatment processes.**" |
| Guide Ch. 6 §6.6, p. 199 | Suspending intake chlorination during a bloom limits AOC, lysis and AOM release "**and retain[s] toxins intracellularly**" |
| Guide Ch. 8 §8.3, p. 228 | Pretreatment "allows **intracellular toxin removal upstream of the RO step** and thus less dependence on this process as a sole toxin removal mechanism" |

Keeping cells intact keeps toxins **inside** them, so pretreatment removes them as particles rather
than releasing them dissolved into the feed. That converts the no-lysis rule from a fouling
convenience into an **integrated fouling-and-toxin** position — which is what a regulator or a risk
function actually needs to see.

**The limit, enforced as a rule (not a footnote).** Oxidants *do* degrade some toxins: ozonation
significantly reduced — but did not eliminate — brevetoxin, and distribution-system chlorination
adds a barrier for some toxins such as saxitoxin (Guide Ch. 7 §7.3.3 p. 210; Ch. 8 §8.3 p. 228).

Therefore, per forbidden claim **#11** and guardrail **G-n**:

1. **No-lysis never removes the plant's toxin-control obligation.** Our output may not imply that
   avoiding lysis substitutes for toxin monitoring, toxin analysis, or a toxin treatment barrier.
2. **Any recommendation to withhold or suspend oxidant must carry the toxin-barrier requirement and
   the monitoring obligation alongside it**, in the same output — never in a footnote.
3. **Where a toxin-forming taxon is present or cell counts cross the plant's toxin-trigger**, the
   controller must state that requirement explicitly; it may not suppress a plant's oxidant barrier
   silently.
4. **The plant's regulatory toxin obligations outrank our fouling objective.** Where the two
   conflict, the controller defers and says so.

This is the honest shape of the rule: **no-lysis is the better default, not a toxin-control
strategy.** A team that says this out loud is more credible in front of a regulator than one that
quietly recommends a chemistry change and leaves the public-health question to the operator.

---

## 6. Competition-side regulatory hooks (why a local bloom event helps us)

- **Shuqaiq 2021 (Saudi Red Sea):** a bloom suspended the plant's entire RO production and cost
  water delivered to two regions (E28) — the failure mode has already happened here, so the
  pressure to document a response is real, not theoretical.
- Regulators in the Gulf increasingly ask for **documented operational justification** during
  abnormal events. An auditable bloom-cost and response log is exactly that artefact.
- Discharge-based algicide use during a bloom — the oxidant/copper route — is the kind of measure
  that attracts scrutiny, and it operates by lysis, which our no-oxidant design rule avoids (E30).
- This is a narrative and product-fit argument, **not** a claim of regulatory endorsement. ⚠

---

## 7. Open compliance questions
1. Does a specific target plant require NCA-compliant hosting for third-party analytics? ⚠
2. Does advising a dosing change require any form of notification under SWA/MEWA rules? ⚠
3. What does a plant's own insurance require as evidence after a bloom event? (If the answer is
   "a documented timeline", our evidence log is the product.)
4. Who owns the model's output contractually during a pilot — us or the plant? (Pilot agreement
   must say, in one sentence, and it should be the plant.) ⚠
5. Does a pre-emptive dose or throttle taken on a **forecast** (rather than a confirmed bloom) need
   any notification, or add any liability, that an in-event action would not? ⚠
