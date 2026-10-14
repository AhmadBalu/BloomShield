# Mermaid diagrams

Rendered SVGs are the authoritative versions (dark palette, deck-consistent); the mermaid sources below render natively on GitHub. Same content, both views.

## System overview — ours vs consumed

![System overview — ours vs consumed](fig10_system_overview.svg)

```mermaid
flowchart LR
    A["Satellite record<br/>28.8 yr measured chlorophyll<br/>OUR reproducible asset"] --> L1
    B["Regional event forecast<br/>already exists in Saudi Arabia<br/>CONSUMED, not claimed"] --> L1
    C["Intake sensing<br/>buoys / plant instruments<br/>CONSUMED"] --> L1
    L1["L1 - PREDICT<br/>seasonal bloom risk at this intake<br/>measured climatology"] --> L2
    L2["L2 - DECIDE<br/>act when p > p* = 1/(1+R)<br/>valid while R >= 9 - MODELLED"] --> R
    R["Five responses - sequence only<br/>avoid / separate / polish / throttle<br/>nothing added to the treatment path"]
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

## Product ladder P0–P4

![Product ladder P0–P4](fig14_product_ladder.svg)

```mermaid
flowchart LR
    P0["P0 - Bloom-Cost Retrospective<br/>free entry - under NDA"] --> P1["P1 - Coping layer<br/>decision engine subscription"]
    P1 --> P2["P2 - Advisory integration<br/>read-only data in, panel out"]
    P2 --> P3["P3 - Monitoring hardware<br/>sensors for your buoy, or the buoy<br/>for markets with no coverage"]
    P3 --> P4["P4 - Share of savings<br/>paid from avoided loss"]
```