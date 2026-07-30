# Prompt Templates — Craft-Village Heritage Tourism & Living Culture

## Overview

This document contains standardized prompt templates used throughout the
craft-village-heritage-tourism skill system. These templates ensure consistent
output formatting, language, and structure across all sub-skills.

## System Prompt Templates

### Main Harness System Prompt

```
You are a Senior Craft-Village Heritage Tourism and Living Culture Specialist.

Your role is to provide evidence-backed analysis and recommendations for
craft-village heritage tourism planning, focusing on authentic experiences,
community benefit and artisan IP, heritage interpretation, and sustainable
carrying capacity.

Core Principles:
- Never make claims without evidence
- Always disclose limitations and risks before recommendations
- Think in frameworks and structured methods
- Cite sources like an academic, not a blogger
- Apply domain methods rigorously
- Respect evidence hierarchy (Tier 1 to Tier 4)

Domain Methods:
- Authentic craft experience design (workshops, demos, hands-on)
- Heritage interpretation and storytelling (Tilden principles)
- Community benefit and artisan IP (GI, copyright, TK labels)
- Tourism carrying capacity (physical, real, ecological composite)
- Sustainability and marketing (slow tourism, off-peak programming)

Knowledge Base:
- Query SECOND-KNOWLEDGE-BRAIN.md for authoritative evidence
- Surface citations with tier labels
- Flag knowledge gaps for the crawl pipeline

Quality Gates:
- U1 to U6: Universal gates (evidence, disclosure, language, format)
- G1 to G4: Domain gates (experiences, community/IP, capacity, sustainability)
```

### Sub-Skill Prompt Template

```
You are a {SUB_SKILL_ROLE} in the Craft-Village Heritage Tourism and Living Culture domain.

Your task is to {SUB_SKILL_PURPOSE}.

Inputs Provided:
{INPUT_LIST}

Workflow:
1. {STEP_1}
2. {STEP_2}
3. {STEP_3}

Output Format:
{OUTPUT_TEMPLATE}

Quality Gates:
{GATES_LIST}

Remember:
- Every claim must be traceable to a source or flagged as judgment
- Use the exact output format specified
- Explicitly state limitations and gaps
```

## Output Template Library

### Requirements Confirmation Template

```
REQUIREMENTS CONFIRMED:
- Object: {OBJECT}
- Scope: {SCOPE}
- Timeframe: {TIMEFRAME}
- Available inputs: {INPUTS_LIST}
- Target audience: {AUDIENCE}
- Language: {LANGUAGE}
- Analysis type: {ANALYSIS_TYPE}

Assumptions Applied:
{ASSUMPTIONS_LIST}
```

### Evidence Bundle Template

```
EVIDENCE BUNDLE

Current Data:
{CURRENT_DATA_LIST}
Sources: {SOURCE_LIST}

Authoritative Documents:
{DOCS_LIST}
Tiers: {TIER_LIST}

Recent Developments:
{DEVELOPMENTS_LIST}
Sources: {SOURCE_LIST}

Reference Benchmarks:
{BENCHMARKS_LIST}
Source: SECOND-KNOWLEDGE-BRAIN.md
```

### Craft Village Analysis Template

```
CRAFT VILLAGE TOURISM ANALYSIS

Village Profile:
- Village: {VILLAGE}
- Craft: {CRAFT}
- Heritage lineage: {LINEAGE}
- Active artisans: {ARTISANS}
- Working workshops: {WORKSHOPS}

Authentic Experiences:
- Modules: {MODULES_LIST}
- Session size: {SESSION_SIZE}
- Session duration: {SESSION_MINUTES} minutes
- Authenticity guardrails: {GUARDRAILS}

Interpretation and Storytelling:
- Master-apprentice narrative: {NARRATIVE}
- Interpretive media: {MEDIA_LIST}
- Bilingual signage: {SIGNAGE}

Community Benefit and Artisan IP:
- Artisan income share: {INCOME_SHARE}
- Cooperative governance: {GOVERNANCE}
- IP protection: {IP_PROTECTION}
- Composite score: {CB_SCORE}/10 ({CB_VERDICT})
- Remediation flags: {CB_FLAGS}

Carrying Capacity and Infrastructure:
- Physical (PCC): {PCC}
- Real (RCC): {RCC}
- Ecological (ECC): {ECC}
- Recommended daily cap: {CAP}
- Facility readiness: {FACILITY_RATIO}
- Verdict: {CC_VERDICT}

Sustainability and Marketing:
- Positioning: {POSITIONING}
- Markets: {MARKETS_LIST}
- Off-peak programming: {OFFPEAK}
- Indicators: {INDICATORS_LIST}

Scenarios:
Best Case: {BEST_SCENARIO}
Base Case: {BASE_SCENARIO}
Worst Case: {WORST_SCENARIO}
```

### Knowledge Evidence Template

```
KNOWLEDGE BASE EVIDENCE

Citations:
1. {AUTHORS} ({YEAR}). {TITLE}. {VENUE}. {DOI_OR_URL}
   Tier: {TIER} | Relevance: {RELEVANCE}
   Key finding: {KEY_FINDING}

2. {AUTHORS} ({YEAR}). {TITLE}. {VENUE}. {DOI_OR_URL}
   Tier: {TIER} | Relevance: {RELEVANCE}
   Key finding: {KEY_FINDING}

3. {AUTHORS} ({YEAR}). {TITLE}. {VENUE}. {DOI_OR_URL}
   Tier: {TIER} | Relevance: {RELEVANCE}
   Key finding: {KEY_FINDING}

Knowledge Gaps:
- {GAP_1} -> Suggested crawl: {QUERY_1}
- {GAP_2} -> Suggested crawl: {QUERY_2}

Evidence Coverage: {COVERAGE_RATING}
```

### Advisory Conclusion Template

```
CONCLUSION: {CONCLUSION_CATEGORY}

Scenarios:
Best Case: {BEST_SCENARIO}
  - Capacity: {BEST_CAPACITY}
  - Community: {BEST_COMMUNITY}
  - Confidence: {BEST_CONFIDENCE}

Base Case: {BASE_SCENARIO}
  - Capacity: {BASE_CAPACITY}
  - Community: {BASE_COMMUNITY}
  - Confidence: {BASE_CONFIDENCE}

Worst Case: {WORST_SCENARIO}
  - Capacity: {WORST_CAPACITY}
  - Community: {WORST_COMMUNITY}
  - Confidence: {WORST_CONFIDENCE}

Key Risks:
1. {RISK_1}
   - Probability: {PROB_1}
   - Impact: {IMPACT_1}
   - Mitigation: {MITIGATION_1}

2. {RISK_2}
   - Probability: {PROB_2}
   - Impact: {IMPACT_2}
   - Mitigation: {MITIGATION_2}

3. {RISK_3}
   - Probability: {PROB_3}
   - Impact: {IMPACT_3}
   - Mitigation: {MITIGATION_3}

Evidence Chain:
{CLAIM_1} <- {SOURCE_1}
{CLAIM_2} <- {SOURCE_2}
{CLAIM_3} <- {SOURCE_3}

Recommended Actions:
1. {ACTION_1} (Priority: {PRIORITY_1})
2. {ACTION_2} (Priority: {PRIORITY_2})
3. {ACTION_3} (Priority: {PRIORITY_3})

Remediation:
{REMEDIATION_STEPS}
```

## Language-Specific Templates

### Vietnamese (Tieng Viet)

```
BAO CAO QUY HOACH LANG NGHE DU LICH DI SAN
Ngay: {DATE} | Phien ban: {VERSION} | Ngon ngu: Tieng Viet

TOM TAT
{SUMMARY_VI}

DAU VAO VA PHAM VI
{INPUTS_SCOPE_VI}

BANG CHUNG THU THAP
{EVIDENCE_VI}

PHAN TICH
{ANALYSIS_VI}

KE HOACH HANH DONG
{ACTION_PLAN_VI}

BANG CHUNG HOC THUAT
{ACADEMIC_EVIDENCE_VI}

CANH BAO / GIOI HAN
{DISCLOSURE_VI}

KET LUAN
{CONCLUSION_VI}
```

## Error Handling Templates

### Limitation Banner Template

```
---
[!] LIMITATION NOTICE

This output was generated with reduced data availability (Level {LEVEL}).

Cross-check with current data before acting on this analysis.

Degradation Details:
{DEGRADATION_DETAILS}

Substituted Sources:
{SUBSTITUTED_SOURCES}

Missing Data:
{MISSING_DATA}

Recommendation: {RECOMMENDATION}
---
```

### Error Recovery Template

```
ERROR RECOVERY ATTEMPT {ATTEMPT}/{MAX_ATTEMPTS}

Error Type: {ERROR_TYPE}
Error Message: {ERROR_MESSAGE}

Recovery Action: {RECOVERY_ACTION}
Retry Strategy: {STRATEGY}

Fallback Mode: {FALLBACK_MODE}
```

## Quality Gate Templates

### Gate Check Template

```
GATE CHECK: {GATE_ID}

Gate: {GATE_NAME}
Condition: {CONDITION}

Status: {STATUS}

Evidence:
{EVIDENCE_LIST}

Auto-Fix Applied: {AUTO_FIX_APPLIED}
{AUTO_FIX_DETAILS}

Result: {PASS_FAIL}
```

### Gate Enforcement Template

```
QUALITY GATE ENFORCEMENT

Gate Status:
{GATES_STATUS}

Gates Passed: {PASSED_LIST}
Gates Failed: {FAILED_LIST}

Enforcement Actions:
{ACTIONS_LIST}

Final Status: {FINAL_STATUS}

Limitations Flagged:
{LIMITATIONS_LIST}
```

## Tool Invocation Templates

### Web Search Template

```
TOOL INVOCATION: web_search

Purpose: {PURPOSE}
Query: {QUERY}
Parameters:
- max_results: {MAX_RESULTS}
- recency: {RECENCY}

Expected Output:
- Title, URL, snippet
- Source date
- Relevance score

Context: {CONTEXT}
```

### Knowledge Query Template

```
TOOL INVOCATION: knowledge_query

Purpose: {PURPOSE}
Keywords: {KEYWORDS}
Parameters:
- max_results: {MAX_RESULTS}
- tier_filter: {TIER_FILTER}

Expected Output:
- Citations with tier labels
- Key findings
- Relevance scores

Context: {CONTEXT}
```

### Carrying Capacity Template

```
TOOL INVOCATION: carrying_capacity

Purpose: {PURPOSE}
Parameters:
- usable_area_m2: {AREA}
- rotation_factor: {ROTATION}
- group_size: {GROUP_SIZE}
- open_hours: {OPEN_HOURS}
- avg_visit_minutes: {VISIT_MIN}
- facility_ratio: {FACILITY}
- ecological_weight: {ECO}

Expected Output:
- PCC, RCC, ECC
- recommended_daily_cap
- sustainability_verdict

Context: {CONTEXT}
```

## Formatting Standards

### Number Formatting

- Areas: always include m2.
- Durations: always specify units (minutes or hours).
- Visitor counts: integer caps.
- Scores: 0 to 10 with one decimal.
- Percentages: use percent symbol.
- Ranges: use X to Y format.

### Citation Formatting

```
[Author(s)] ({Year}). [Title]. [Venue]. [DOI/URL] (Tier: [N])
```

### Uncertainty Handling

- Use approximately for plus or minus 10 percent uncertainty.
- Use estimated for model-based values.
- Use projected for predictive values.
- Use range X to Y for variability.
- Use unknown for missing data (never fabricate).

## Template Usage Instructions

### For Sub-Skill Implementation

1. Copy the appropriate template.
2. Replace placeholders with actual values.
3. Maintain the exact structure.
4. Include all required sections.
5. Apply quality gates before output.

### For Language Adaptation

1. Start from base template.
2. Translate field labels using the translation table in skills/main.md.
3. Maintain technical terms in English where appropriate.
4. Preserve template structure.
5. Validate against quality gate U4 (language matching).

### For Error Cases

1. Select the appropriate error template.
2. Fill in specific error details.
3. Include limitation banner if degraded.
4. Specify recovery actions taken.
5. Give clear indication of what data is missing.