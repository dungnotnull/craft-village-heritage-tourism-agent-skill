# System Architecture Diagrams - Craft-Village Heritage Tourism & Living Culture

## Overview

This document contains architectural diagrams and system schemas for the
craft-village-heritage-tourism skill system. These diagrams provide visual
reference for understanding system components, data flows, and integration
points.

## High-Level Architecture

```
+--------------------------------------------------------------------------+
|                CRAFT VILLAGE HERITAGE TOURISM SYSTEM                      |
+--------------------------------------------------------------------------+
|                                                                          |
|  +---------------+        +---------------+        +---------------+     |
|  |  USER INPUT   |  --->  |  MAIN HARNESS |  <---  |  CONFIG MGR   |     |
|  +---------------+        +---------------+        +---------------+     |
|                                  |                                       |
|                                  v                                       |
|  +-------------------------------------------------------------------+   |
|  |                  SUB-SKILLS PIPELINE (Router)                     |   |
|  +---------+---------+---------+---------+---------+                 |   |
|  | STEP 1  | STEP 2  | STEP 3  | STEP 4  | STEP 5  |                 |   |
|  | gather  | evidenc | core    | knowled | advisor |                 |   |
|  | reqs    | collect | analys  | update  | synthe  |                 |   |
|  +---------+---------+---------+---------+---------+                 |   |
|                                  |                                       |
|                                  v                                       |
|  +-------------------------------------------------------------------+   |
|  |                  QUALITY GATES (U1-U6 + G1-G4)                    |   |
|  +-------------------------------------------------------------------+   |
|                                  |                                       |
|                                  v                                       |
|                          FINAL REPORT                                    |
+--------------------------------------------------------------------------+
```

## Chain-of-Thought Router Flow

```
                +-------------------+
                |   USER INPUT      |
                +-------------------+
                          |
                          v
                +-------------------+
                | Pre-Flight:       |
                | Language + Intent |
                +-------------------+
                          |
                          v
                +-------------------+
                | Step 1: gather    |--+
                | requirements      |  |
                +-------------------+  |
                          |            |
                       gate ok?        |
                          | no          | yes
                          +---> retry --+
                          |            |
                          v            v
                +-------------------+  (router re-dispatch on gate failure)
                | Step 2: evidence  |--+
                | collector         |  |
                +-------------------+  |
                          |            |
                          v            v
                +-------------------+
                | Step 3: core      |--+
                | analysis          |  |
                +-------------------+  |
                          |            |
                          v            v
                +-------------------+
                | Step 4: knowledge |--+
                | updater           |  |
                +-------------------+  |
                          |            |
                          v            v
                +-------------------+
                | Step 5: advisor   |--+
                | synthesis         |  |
                +-------------------+  |
                          |            |
                          v            v
                +-------------------+
                | Quality Gate      |
                | Review (U1-U6,    |
                | G1-G4)            |
                +-------------------+
                          |
                          v
                +-------------------+
                | FINAL REPORT      |
                +-------------------+
```

## Component Interactions

```
+----------------+      +----------------+      +----------------+
|   skills/      |      |   config/      |      |   tools/      |
|   main.md      |      |   __init__.py  |      |   knowledge_  |
|   sub-*.md     | ---> |   hooks.py     | <--- |   updater.py  |
|                |      |   logging.py   |      |   run_test_   |
|                |      |   tools.py     |      |   scenarios.py|
+----------------+      |   SKILL.md     |      +----------------+
                        +----------------+
                                |
                                v
                        +----------------+
                        |   references/  |
                        |   domain-      |
                        |   methods.md   |
                        |   prompt-      |
                        |   templates.md |
                        +----------------+
                                |
                                v
                        +----------------+
                        |   assets/      |
                        |   schemas.json |
                        |   system-      |
                        |   diagrams.md  |
                        +----------------+
```

## Data Flow

```
USER QUERY
    |
    v
[Pre-Flight] -- language detection --> LANG = en/vi
    |
    v
[sub-gather-requirements] --> Requirements {object, scope, timeframe, ...}
    |
    v
[sub-evidence-collector] -- WebSearch/WebFetch/Read --> Evidence Bundle
    |                                                   {current_data, docs, news, benchmarks}
    v
[sub-core-analysis] -- carrying_capacity / community_benefit / experience_design tools
    |                   --> Experiences + Interpretation + Community + Capacity + Sustainability
    v
[sub-knowledge-updater] -- Read SECOND-KNOWLEDGE-BRAIN.md --> Citations + Gaps + Coverage
    |
    v
[sub-advisor] -- synthesis --> Conclusion + Scenarios + Risks + Evidence Chain + Disclosure
    |
    v
[Quality Gates U1-U6 + G1-G4] -- auto-fix + retry --> FINAL REPORT
```

## Quality Gate Enforcement Flow

```
              +-------------------+
              |  Gate Trigger     |
              +-------------------+
                        |
                        v
              +-------------------+
              | GATE_BEFORE_CHECK |  (hook)
              +-------------------+
                        |
                        v
              +-------------------+
              | Evaluate Check    |
              +-------------------+
                   /          \
                pass          fail
                 /              \
                v                v
        +-----------+    +-------------------+
        | record    |    | Auto-Fix enabled? |
        | pass      |    +-------------------+
        +-----------+          /        \
                           yes          no
                            /            \
                           v              v
                   +-------------------+  +-------------------+
                   | Apply Auto-Fix    |  | Retry < 2?        |
                   +-------------------+  +-------------------+
                            |              /        \
                            v           yes          no
                   +-------------------+   /          \
                   | Re-check          |  v            v
                   +-------------------+ retry      +-------------------+
                                                | Emit limitation    |
                                                | notice + continue  |
                                                +-------------------+
                        |
                        v
              +-------------------+
              | GATE_AFTER_CHECK  |  (hook)
              +-------------------+
```

## Knowledge Update Pipeline

```
+-------------------------------------------------------------------+
|                  KNOWLEDGE UPDATE PIPELINE                         |
+-------------------------------------------------------------------+

                 +----------------+
                 |  CRON SCHEDULE |
                 |  (weekly/daily)|
                 +-------+--------+
                         |
                         v
                 +----------------+
                 |  knowledge_    |
                 |  updater.py    |
                 +-------+--------+
                         |
        +----------------+----------------+
        |                |                |
        v                v                v
+----------------+ +----------------+ +----------------+
|   ArXiv API    | |  Semantic      | |   RSS Feeds    |
|                | |  Scholar       | |                |
+--------+-------+ +--------+-------+ +--------+-------+
         |                  |                  |
         +------------------+------------------+
                            |
                            v
                 +----------------+
                 |  SHA256 Dedup  |
                 +-------+--------+
                         |
                         v
                 +----------------+
                 |  Composite     |
                 |  Scoring       |
                 +-------+--------+
                         |
                         v
                 +----------------+
                 |  Sort by Score |
                 +-------+--------+
                         |
                         v
                 +----------------+
                 |  Top N Entries |
                 +-------+--------+
                         |
                         v
                 +----------------+
                 |  Append to     |
                 |  SECOND-       |
                 |  KNOWLEDGE-    |
                 |  BRAIN.md      |
                 +----------------+
```

## Degradation Levels

```
+-------------------------------------------------------------------+
|                       DEGRADATION LEVELS                           |
+-------------------------------------------------------------------+

Level 0: FULL CAPACITY
|-- All primary sources reachable
|-- Complete data available
|-- No limitations
+-- Quality: High

Level 1: PARTIAL DEGRADATION
|-- Some primary sources fail
|-- Secondary/aggregate sources used
|-- Each substitution flagged
+-- Quality: Good

Level 2: SIGNIFICANT DEGRADATION
|-- Most live sources fail
|-- SECOND-KNOWLEDGE-BRAIN.md only
|-- Historical context as of [date] flag
+-- Quality: Fair

Level 3: CRITICAL DEGRADATION
|-- Required input variable missing/stale
|-- Proceed with available variables
|-- Mark missing DATA UNAVAILABLE
+-- Quality: Poor

Level 4: COMPLETE DEGRADATION
|-- All sources AND knowledge base fail
|-- Emit DATA UNAVAILABLE notice
|-- Do NOT fabricate output
+-- Quality: Unusable
```

## Tool Invocation Architecture

```
+-------------------------------------------------------------------+
|                 TOOL INVOCATION ARCHITECTURE                       |
+-------------------------------------------------------------------+

        +----------------+
        |  Sub-Skill     |
        |  Execution     |
        +-------+--------+
                |
                v
        +----------------+
        |  Tool Request  |
        |  (name+params) |
        +-------+--------+
                |
                v
        +----------------+
        |  Tool Registry |
        |  Lookup        |
        +-------+--------+
                |
        +-------+--------+
        |                |
        v                v
+----------------+ +----------------+
|  Tool Found    | |  Error:        |
|                | |  Not Found     |
+--------+-------+ +----------------+
         |
         v
+----------------+
|  Validate      |
|  Parameters    |
+--------+-------+
         |
    +----+----+
    |         |
    v         v
+-------+ +---------+
| Valid | | Invalid |
+---+---+ +----+----+
    |          |
    v          v
+----------------+ +----------------+
|  Execute with  | |  Return Error  |
|  hooks         | |                |
+--------+-------+ +----------------+
         |
         v
+----------------+
|  Return Result |
+----------------+
```

## Logging Architecture

```
+-------------------------------------------------------------------+
|                      LOGGING ARCHITECTURE                         |
+-------------------------------------------------------------------+

        +----------------+
        |  System Event  |
        +-------+--------+
                |
                v
        +----------------+
        |  LoggerManager |
        |  (get_logger)  |
        +-------+--------+
                |
        +-------+--------+
        |                |
        v                v
+----------------+ +----------------+
|  Create New    | |  Get Existing  |
|  Logger        | |  Logger        |
+--------+-------+ +--------+-------+
         |                  |
         +--------+---------+
                  |
                  v
        +----------------+
        |  Log Entry     |
        |  Creation      |
        +-------+--------+
                |
        +-------+--------+
        |                |
        v                v
+----------------+ +----------------+
|  Console       | |  File          |
|  Output        | |  Output        |
+--------+-------+ +--------+-------+
         |                  |
         +--------+---------+
                  |
                  v
        +----------------+
        |  Hook Emission |
        |  (LOG_EMIT)    |
        +-------+--------+
                  |
                  v
        +----------------+
        |  Performance   |
        |  Tracking      |
        +----------------+
```