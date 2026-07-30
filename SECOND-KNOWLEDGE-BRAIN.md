# SECOND-KNOWLEDGE-BRAIN.md - Skill 294: craft-village-heritage-tourism

> **Living Knowledge Base** - updated by `tools/knowledge_updater.py` on a weekly
> schedule and seeded by `scripts/seed_knowledge_base.py`. All entries date-stamped;
> new entries appended at the bottom.
> Evidence hierarchy: Systematic Review > Meta-Analysis > Guideline/Standard > Peer-Reviewed Paper > Cohort/Case > Expert Consensus > News.

---

## 1. Core Concepts and Frameworks

### 1.1 Craft-Village Heritage Tourism and Living Culture - Foundational Methods

- **Experiences**: authentic workshops, demos, hands-on crafting, master-apprentice narrative; avoid staged authenticity (MacCannell).
- **Interpretation**: storytelling, heritage context, guild history; guides and interpretive media (Tilden principles).
- **Community and IP**: artisan fair income, cooperatives, IP protection (designs, Geographical Indication, Traditional Knowledge labels), no exploitative middlemen.
- **Capacity and sustainability**: carrying capacity (physical, real, ecological composite), infrastructure (access, sanitation), visitor management; sustainability and marketing (slow tourism).

Knowledge categories covered:
- Authentic craft experience design
- Workshop, demo, and hands-on activity
- Heritage interpretation and storytelling
- Community benefit and artisan IP
- Carrying capacity and infrastructure
- Sustainability and marketing

### 1.2 Evidence Hierarchy (this domain)
- **Tier 1**: Systematic review, meta-analysis, or official standard (UNESCO, UNWTO, ICOMOS, WIPO, ISO).
- **Tier 2**: Peer-reviewed academic paper.
- **Tier 3**: Industry report or professional association guideline.
- **Tier 4**: News, blog, or vendor material.

---

## 2. Key Research Papers and Standards

| Title | Authors | Year | Venue | DOI/URL | Tier |
|------|---------|------|-------|---------|------|
| Developing creativity in tourist experiences | Richards and Wilson | 2006 | Tourism Management | 10.1016/j.tourman.2005.06.002 | 2 |
| Staged authenticity: Arrangements of social space in tourist settings | MacCannell | 1973 | American Journal of Sociology | 10.1086/225555 | 2 |
| Staged authenticity and heritage tourism | Chhabra, Healy, Sills | 2003 | Annals of Tourism Research | 10.1016/S0160-7383(03)00044-6 | 2 |
| Residents perceptions of the cultural benefits of tourism | Besculides, Lee, McCormick | 2002 | Annals of Tourism Research | 10.1016/S0160-7383(01)00066-X | 2 |
| Tourism Carrying Capacity: A Review of the Literature | Wall | 2020 | Tourism Management Perspectives | 10.1016/j.tmp.2019.100648 | 2 |
| Convention for the Safeguarding of the Intangible Cultural Heritage | UNESCO | 2003 | UNESCO | https://ich.unesco.org/en/convention | 1 |
| Tourism and Culture Synergies | UNWTO | 2017 | UNWTO | https://www.unwto.org/tourism-culture-synergies | 1 |
| Geographical Indications and Traditional Knowledge | WIPO | 2022 | WIPO | https://www.wipo.int/ip-development/en/agenda/folklore/ | 1 |

Authoritative sources registered:
- Journal of Heritage Management (SAGE)
- Tourism Management (Elsevier)
- International Journal of Heritage Studies (Taylor and Francis)
- Journal of Sustainable Tourism (Taylor and Francis)
- Annals of Tourism Research (Elsevier)
- Sustainability (MDPI)

---

## 3. State-of-the-Art Methods and Tools

State of the art: experience-persona design, AR interpretation, GI/IP digital registries, community-tourism platforms, physical-real-ecological carrying-capacity modeling. The harness implements these as registered tools in `config/tools.py`:
- `experience_design` - authentic experience module planning.
- `community_benefit` - community benefit and artisan IP scoring (0-10).
- `carrying_capacity` - physical, real, ecological carrying-capacity model.

Crawl targets: Journal of Heritage Management, Tourism Management, International Journal of Heritage Studies, Journal of Sustainable Tourism, Annals of Tourism Research, Sustainability (MDPI), plus UNESCO/UNWTO/ICOMOS/WIPO publications.

---

## 4. Authoritative Data Sources

### 4.1 Domain authoritative sources
- UNESCO ICH and creative tourism references
- UNWTO cultural tourism and carrying-capacity references
- ICOMOS craft heritage interpretation references
- Craft-village case studies (Bat Trang, Dong Ho, Van Phuc, and others)
- Community-based tourism references
- WIPO IP, GI, and artisan references

### 4.2 Academic and research sources
- Journal of Heritage Management (SAGE)
- Tourism Management (Elsevier)
- International Journal of Heritage Studies (Taylor and Francis)
- Journal of Sustainable Tourism (Taylor and Francis)
- Annals of Tourism Research (Elsevier)
- Sustainability (MDPI)

---

## 5. Analytical Frameworks

Knowledge categories covered:
- Authentic craft experience design
- Workshop, demo, and hands-on activity
- Heritage interpretation and storytelling
- Community benefit and artisan IP
- Carrying capacity and infrastructure
- Sustainability and marketing

Cross-reference the sub-skill workflows in `skills/*.md` for the domain methods applied at each step. The fixed bookends (requirements -> evidence -> knowledge -> synthesis -> quality gate) are mandatory; the core analysis sub-skill implements the domain-specific methods via the registered tools.

---

## 6. Self-Update Protocol

- **Crawl pipeline:** `tools/knowledge_updater.py`
- **Seed pipeline:** `scripts/seed_knowledge_base.py` (idempotent foundational references)
- **Schedule:** weekly academic (Mondays 08:00) + daily news (07:00); documented in `CLAUDE.md`
- **Dedup:** SHA256 of DOI/URL (case- and whitespace-insensitive)
- **Scoring:** composite 0-10 = recency(0.4) + keyword_relevance(0.4) + citation_count(0.2)
- **Crawl targets:** Semantic Scholar keyword clusters; RSS feeds (configurable in KNOWLEDGE_CONFIG); ArXiv where applicable
- **Gap-fill:** sub-knowledge-updater flags missing values as crawl queries
- **Append rule:** new entries appended under Section 7 with date stamp + relevance score

---

## 7. Knowledge Update Log

### 2026-07-15 - Developing creativity in tourist experiences: A solution to the serial reproduction of culture?
- **Authors:** Richards, G., Wilson, J.
- **Year:** 2006
- **Venue:** Tourism Management
- **DOI/URL:** 10.1016/j.tourman.2005.06.002
- **Relevance Score:** 9.0/10
- **Key Finding:** Frames creative tourism and craft experiences as an antidote to the serial reproduction of culture; foundational for authentic craft-village experience design.

### 2026-07-15 - Staged authenticity: Arrangements of social space in tourist settings
- **Authors:** MacCannell, D.
- **Year:** 1973
- **Venue:** American Journal of Sociology
- **DOI/URL:** 10.1086/225555
- **Relevance Score:** 9.0/10
- **Key Finding:** Defines staged authenticity and back-region/front-region dynamics; the core guardrail against substituting real workshops with performance sets.

### 2026-07-15 - Staged authenticity and heritage tourism
- **Authors:** Chhabra, D., Healy, R., Sills, E.
- **Year:** 2003
- **Venue:** Annals of Tourism Research
- **DOI/URL:** 10.1016/S0160-7383(03)00044-6
- **Relevance Score:** 9.0/10
- **Key Finding:** Empirically tests perceived authenticity in heritage tourism and its effect on visitor satisfaction; grounds interpretation and experience design.

### 2026-07-15 - Residents' perceptions of the cultural benefits of tourism
- **Authors:** Besculides, A., Lee, M.E., McCormick, P.J.
- **Year:** 2002
- **Venue:** Annals of Tourism Research
- **DOI/URL:** 10.1016/S0160-7383(01)00066-X
- **Relevance Score:** 9.0/10
- **Key Finding:** Links tourism to perceived cultural benefits and resident sentiment; supports community-benefit scoring and sustainability indicators.

### 2026-07-15 - Convention for the Safeguarding of the Intangible Cultural Heritage
- **Authors:** UNESCO
- **Year:** 2003
- **Venue:** UNESCO
- **DOI/URL:** https://ich.unesco.org/en/convention
- **Relevance Score:** 9.0/10
- **Key Finding:** Authoritative international standard defining intangible cultural heritage and safeguarding obligations; primary frame for living-craft heritage.

### 2026-07-15 - Tourism and Culture Synergies
- **Authors:** UNWTO
- **Year:** 2017
- **Venue:** UNWTO
- **DOI/URL:** https://www.unwto.org/tourism-culture-synergies
- **Relevance Score:** 9.0/10
- **Key Finding:** UNWTO framework linking cultural tourism, carrying capacity, and community well-being; grounds capacity and sustainability gates.

### 2026-07-15 - Tourism Carrying Capacity: A Review of the Literature
- **Authors:** Wall, G.
- **Year:** 2020
- **Venue:** Tourism Management Perspectives
- **DOI/URL:** 10.1016/j.tmp.2019.100648
- **Relevance Score:** 9.0/10
- **Key Finding:** Reviews physical, real, and ecological carrying-capacity models used by the carrying_capacity tool to set defensible daily visitor caps.

### 2026-07-15 - Geographical Indications and Traditional Knowledge: A Review
- **Authors:** WIPO
- **Year:** 2022
- **Venue:** WIPO
- **DOI/URL:** https://www.wipo.int/ip-development/en/agenda/folklore/
- **Relevance Score:** 9.0/10
- **Key Finding:** WIPO guidance on GI and traditional-knowledge protection; grounds artisan IP protection (G2) and remediation flags.
_(Appended automatically by the crawl pipeline and the seed script. Baseline seeded with the references in Section 2.)_