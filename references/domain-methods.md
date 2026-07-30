# Domain Methods Reference — Craft-Village Heritage Tourism & Living Culture

## Overview

This document provides authoritative reference information for Craft-Village
Heritage Tourism & Living Culture methods, standards, and best practices. It
serves as ground truth for RAG / agent grounding and is referenced by the
sub-skills (sub-evidence-collector, sub-core-analysis, sub-knowledge-updater,
sub-advisor) during analysis. All methods are traceable to UNESCO, UNWTO,
ICOMOS, WIPO and peer-reviewed heritage-tourism literature.

## Core Methods

### 1. Authentic Craft Experience Design

**Purpose**: Design hands-on, non-staged visitor experiences that protect
craft authenticity while generating income.

**Method**:
1. Profile the village: craft, heritage lineage, active artisans, working workshops.
2. Map the craft value chain: raw materials to forming to finishing to marketing.
3. Design experience modules that map onto the real value chain (not performance sets).
4. Cap session size to preserve artisan concentration and product quality.
5. Pair every experience with interpretation (storytelling, guild history).

**Key Parameters**:
- Session size: 8 to 15 visitors per hands-on session (craft-dependent).
- Session duration: 60 to 120 minutes typical.
- Authenticity guardrail: visitors observe and participate in real production; no scripted shows substituting for real work.
- Artisan control: artisans retain editorial control over their craft narrative.

**Validation**:
- Experience modules map to real production stages.
- Artisan income share from experiences is documented.
- No staged authenticity (MacCannell) markers present.

### 2. Heritage Interpretation and Storytelling

**Purpose**: Convey living heritage context so visitors understand meaning, not
just technique.

**Method** (Tilden principles):
1. Relate what is being shown to something within the visitor experience.
2. Interpretation is revelation, not just information.
3. Interpretation is an art; facts are the raw material.
4. Address the whole person, not just one sense.
5. Present a complete story, not a fragmented lecture.

**Interpretation media**:
- Master-apprentice narrative (lineage, transmission).
- Bilingual interpretive signage (Vietnamese and English) with QR deep-dives.
- AR overlays for vanished workshop contexts and historical guild sites.
- Guided heritage walks linking craft to village ecology and trade history.

### 3. Community Benefit and Artisan IP

**Purpose**: Ensure tourism revenue reaches artisans and protects their
intellectual property.

**Method**:
1. Revenue split: document the fraction of visitor spend reaching artisans (target at least 40 percent).
2. Cooperative or guild governance: transparent profit-distribution charter.
3. IP protection: register Geographical Indication (GI), design copyrights, traditional knowledge labels.
4. Middleman audit: minimize exploitative intermediaries; build direct-to-visitor channels.
5. Capacity building: fund master-apprentice training, digital literacy, marketing.

**Scoring** (community_benefit tool, 0 to 10):
- Composite = mean(artisan_income_share, cooperative_governance, ip_protection, no_exploitative_middlemen, capacity_building) times 10.
- Verdict: Strong at least 7.5, Moderate 5.0 to 7.4, Weak below 5.0.

**IP instruments**:
- Geographical Indication (GI), e.g. Bat Trang ceramics style protection.
- Copyright on original craft designs.
- Traditional Knowledge (TK) labels for attribution and consent.
- Collective and certification marks for cooperatives.

### 4. Tourism Carrying Capacity

**Purpose**: Set a defensible daily visitor ceiling that protects craft,
heritage, and community.

**Method** (IUCN / UNWTO physical, real, ecological composite):

- Physical Carrying Capacity (PCC) = usable_area times rotation_factor times group_size.
- Real Carrying Capacity (RCC) = PCC times facility_ratio times min(turnover, 1), where turnover = (open_hours times 60) / avg_visit_minutes.
- Ecological Carrying Capacity (ECC) = RCC times (1 minus 0.5 times ecological_weight).
- Recommended daily cap = floor(min(RCC, ECC)).

**Interpretation** (carrying_capacity tool):
- cap at least 0.7 times PCC leads to Sustainable Plan.
- cap between 0 and 0.7 times PCC leads to Conditional (capacity).
- cap at or below 0 leads to Over-Commercialization Risk.

**Key Parameters**:
- usable_area_m2: area genuinely open to visitors (excluding private workshops).
- rotation_factor: visitor groups per day per m2 (default 2.0; sensitive sites lower).
- group_size: average visitor group size (default 4).
- open_hours: daily open hours (default 8).
- avg_visit_minutes: average visit duration (default 90).
- facility_ratio: facility readiness 0 to 1 (sanitation, parking, accessibility) (default 0.8).
- ecological_weight: ecological sensitivity 0 to 1 (1 = very sensitive) (default 0.5).

### 5. Sustainability and Marketing

**Purpose**: Keep tourism economically viable without commercializing the craft
into a commodity stripped of meaning.

**Method**:
1. Slow-tourism positioning: low volume, high value, long dwell time.
2. Diversified markets: domestic, international, and educational or research tourism.
3. Off-peak programming: workshops, residencies, master classes to smooth demand.
4. Avoid over-commercialization markers: mass-produced souvenirs displacing authentic craft, staged shows, exploitative commissions.
5. Monitor indicators: artisan retention, craft quality, resident sentiment, visitor satisfaction.

**Sustainability indicators**:
- Artisan retention rate (target stable or rising).
- Share of authentic vs. souvenir products.
- Resident sentiment surveys (annual).
- Visitor satisfaction and repeat-visit rate.
- Per-capita visitor spend reaching artisans.
## Process Decision Trees

### Verdict Selection

```
START
  |
  +-- Authentic experiences designed? (G1)
  |     +-- No -> design experiences; verdict cannot be Sustainable Plan
  |
  +-- Community benefit and IP scored? (G2)
  |     +-- Strong (>=7.5) -> supports Sustainable Plan
  |     +-- Moderate (5.0-7.4) -> Conditional
  |     +-- Weak (<5.0) -> Over-Commercialization Risk
  |
  +-- Carrying capacity set? (G3)
  |     +-- cap >= 0.7xPCC -> supports Sustainable Plan
  |     +-- 0 < cap < 0.7xPCC -> Conditional (capacity)
  |     +-- cap <= 0 -> Over-Commercialization Risk
  |
  +-- Sustainability and marketing plan? (G4)
  |     +-- No -> add sustainability block; verdict conditional
  |
  +-- Evidence insufficient for any verdict -> Inconclusive
```

### Troubleshooting Guide

| Issue | Possible Cause | Remedy |
|-------|----------------|--------|
| Low artisan income share | Middleman capture | Build cooperative direct sales; set artisan floor price |
| Craft quality decline | Volume pressure or rushed production | Lower daily cap; raise price; protect production time |
| Staged authenticity creeping in | Tour operator demands | Replace shows with real-workshop access; artisan editorial control |
| Visitor overload | Cap not enforced | Turnstiles or timed-entry tickets; off-peak pricing |
| Heritage dilution | Generic souvenirs displacing craft | Authenticity certification; GI protection |
| IP leakage | Designs copied externally | Register GI or copyright; TK labels |

## Standards and References

### Authoritative Standards and Bodies

- UNESCO 2003 Convention for the Safeguarding of Intangible Cultural Heritage (ICH).
- UNESCO Creative Tourism Network guidance.
- UNWTO Cultural Tourism and Tourism Carrying Capacity frameworks.
- ICOMOS / ICAHM heritage interpretation principles.
- WIPO Geographical Indications and Traditional Knowledge protection.

### Key Research

See SECOND-KNOWLEDGE-BRAIN.md Section 2 for the complete reference list with DOIs and tiers.

### Industry Guidelines

- Community-based tourism (CBT) standards.
- Fair-trade craft sourcing principles.
- Slow-tourism and responsible-tourism charters.

## Calculation Formulas

### Carrying Capacity (composite)

```
PCC = usable_area_m2 * rotation_factor * group_size
turnover = (open_hours * 60) / avg_visit_minutes
RCC = PCC * facility_ratio * min(turnover, 1)
ECC = RCC * (1 - 0.5 * ecological_weight)
recommended_daily_cap = floor(min(RCC, ECC))
```

### Community Benefit Score

```
composite = mean(artisan_income_share,
                 cooperative_governance,
                 ip_protection,
                 no_exploitative_middlemen,
                 capacity_building) * 10
```

### Artisan Income Share

```
artisan_share = (revenue_reaching_artisans / total_visitor_spend) * 100
```

## Data Sources

### Primary Authoritative Sources

- UNESCO ICH lists and creative-tourism references.
- UNWTO cultural-tourism and carrying-capacity publications.
- ICOMOS craft-heritage interpretation principles.
- WIPO GI and traditional-knowledge databases.
- National cultural-heritage inventories (Vietnam: Ministry of Culture, Sports and Tourism).

### Academic Sources

- Journal of Heritage Management (SAGE).
- Tourism Management (Elsevier).
- International Journal of Heritage Studies (Taylor and Francis).
- Journal of Sustainable Tourism (Taylor and Francis).
- Annals of Tourism Research (Elsevier).
- Sustainability (MDPI).

### Industry and Community Sources

- Craft-village case studies (Bat Trang, Dong Ho, Van Phuc, and others).
- Community-based tourism networks.
- Cooperative and guild records.