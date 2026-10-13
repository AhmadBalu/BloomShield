# Mermaid diagrams

Rendered SVGs are the authoritative versions (dark palette, deck-consistent); the mermaid sources below render natively on GitHub. Same content, both views.

## System overview — ours vs consumed

![System overview — ours vs consumed](fig10_system_overview.svg)

```mermaid
flowchart LR
    A["Satellite record<br/>28.8 yr measured chlorophyll<br/>OUR reproducible asset"] --> L1
    B["Regional event forecast<br/>already exists in Saudi Arabia<br/>CONSUMED, not claimed"] --> L1
    C["Intake sensing<br/>buoys / plant instruments<br/>CONSUMED"] --> L1
    D["Fisher photo reports<br/>design proposal - not built<br/>grade D"] -.-> L1
    L1["L1 - PREDICT<br/>seasonal bloom risk at this intake<br/>measured climatology"] --> L2
    L2["L2 - DECIDE<br/>act when p > p* = 1/(1+R)<br/>valid while R >= 9 - MODELLED"] --> R
    R["Five responses - sequence only<br/>avoid / separate / polish / throttle<br/>nothing added to the treatment path"]
```

## Fisher intake channel — from photo to decision

![Fisher intake channel — from photo to decision](fig11_fisher_channel.svg)

```mermaid
flowchart TD
    F["Fishing crew sees discoloured water<br/>takes a photo at sea"] --> APP["BloomShield fisher app - PRIMARY<br/>prototype in app/ - no backend yet"]
    APP --> CH{"Fallbacks for crews who will not install anything"}
    CH --> T["Telegram bot"]
    CH --> W["WhatsApp Business"]
    CH --> S["SMS / MMS"]
    CH --> O["Offline queue - uploads on return"]
    CH --> V["VHF via shore station<br/>voice only - no photo"]
    APP & T & W & S & O & V --> DB1["REGIONAL BLOOM DATABASE<br/>one entry per coarse cell + day"]
    DB1 --> CL["Deep-learning validity screen<br/>provisional call - no accuracy figure of ours"]
    CL --> G{"Corroboration gate"}
    G -->|"lone report"| C1["Cheap reversible action only<br/>NEVER throttle or shutdown"]
    G -->|"second vessel or satellite match"| BR["BROADCAST to every desalination<br/>plant in the area - advisory only,<br/>never a control signal"]
    BR --> P["Plant sample confirms - T3<br/>each plant's own decision + a human"]
```

## Verification ladder T0–T3

![Verification ladder T0–T3](fig12_verification_ladder.svg)

```mermaid
flowchart TD
    T0["T0 - raw field photo<br/>one crew, unverified"] -->|"may trigger: logging only"| T1["T1 - second independent vessel<br/>plausible drift + time"]
    T1 -->|"may trigger: cheap reversible bias"| T2["T2 - matches satellite overpass<br/>or buoy anomaly"]
    T2 -->|"may trigger: decision-layer input"| T3["T3 - plant sample<br/>the only confirmation"]
    T3 -->|"full weight - closes the record"| DONE["Feeds the next event's prior"]
    style T0 stroke:#8fb0c6
    style T1 stroke:#fbbf24
    style T2 stroke:#7ab8d6
    style T3 stroke:#7ad6a8
```

## The decision rule

![The decision rule](fig13_decision_rule.svg)

```mermaid
flowchart TD
    P["Modelled probability p<br/>that a bloom reaches the intake"] --> D{"p > p* ?"}
    D -->|"yes"| ACT["ACT - sequence pretreatment<br/>from the five responses"]
    D -->|"no"| WAIT["WAIT - keep monitoring<br/>raise surrogate sampling"]
    R["R = C_hit minus C_mit over C_fa<br/>default R = 10 - MODELLED"] --> PS["p* = 1/(1+R)<br/>R=10 gives p* approx 9.1%"]
    PS --> D
    NOTE["Validity: holds only while R >= 9<br/>R=2.5 makes the same rule WAIT<br/>all figures MODELLED, not measured"] -.-> PS
```

## Product ladder P0–P5

![Product ladder P0–P5](fig14_product_ladder.svg)

```mermaid
flowchart LR
    P0["P0 - Bloom-Cost Retrospective<br/>free entry - under NDA"] --> P1["P1 - Coping layer<br/>decision engine subscription"]
    P1 --> P2["P2 - Response Control<br/>sequencing the plant's own kit"]
    P2 --> P3["P3 - Monitoring hardware<br/>sensors for your buoy, or the buoy<br/>for markets with no coverage"]
    P3 --> P4["P4 - Share of savings<br/>paid from avoided loss"]
    P1 -.-> P5["P5 - Photo-based bloom identification<br/>community / fisher reporting<br/>design proposal - prototype in app/"]
    F["Fisher reporting app<br/>web prototype - no backend"] -.-> P5
```
