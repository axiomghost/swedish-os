# Qualitative Company Layer

Updated: 2026-05-18

Purpose: read what actual companies are doing and saying after the quantitative sector ranking. This layer uses job ads, company/public posts, event calendars, and people-mapping tasks to identify concrete pain points and potential customer conversations.

## Method

Sources used in this first pass:

- Platsbanken / Arbetsförmedlingen JobSearch API for live job ads.
- Company pages and public posts.
- Event calendars from Medicon Village, Minc, AI Lund, and nearby ecosystem sources.

Important: job ads are treated as live market signals. They show what companies are willing to pay recruiters/salaries to solve.

## Platsbanken Query Snapshot

Date checked: 2026-05-18.

| Query | Result count | Positions | Interpretation |
|---|---:|---:|---|
| `embedded Lund` | 18 | 19 | Strong local embedded/software signal around Lund |
| `AI Lund` | 33 | 35 | Broad AI/software signal, mixed relevance |
| `medtech Lund software` | 1 | 1 | Direct medtech software signal exists, but narrow query |
| `computer vision Lund` | 1 | 1 | Specific CV signal appears, tied to AI specialist role |
| `cybersecurity Lund` | 5 | 5 | Strong enough niche signal for security/compliance |
| `mjukvaruutvecklare Skåne` | 36 | 65 | Broad software hiring signal in Skåne |

Source: Arbetsförmedlingen JobSearch API / Platsbanken.

## Company Signals From Job Ads

### Axis Communications, Lund

Observed ads:

- `Embedded Radar Software Developer, Lund`
- `Experienced Embedded Software Developer - Intercoms, Lund`
- `Engineering Manager - AXIS OS Security & Compliance, Lund`
- `Senior Embedded Developer - Security`

What they are building / saying in ads:

- Radar technology team working on radar products.
- Algorithms at research frontier.
- Production-ready algorithms for Linux embedded systems.
- C/C++ and software architecture.
- Test automation and build systems.
- Firmware for intercom products.
- Secure development practices and threat modeling.
- AXIS OS security and compliance.
- Linux-based platform for cameras, speakers, access control, and recording solutions.
- Compliance frameworks such as ETSI EN 303 645 and FIPS 140.
- Embedded Linux, device security, hybrid edge/cloud architectures.

Market signal:

Axis is not just hiring generic developers. It is hiring for embedded algorithms, radar, firmware, cybersecurity, compliance, and edge/device software. This directly supports an embedded/edge AI/security consulting angle.

Public company context:

- Axis describes radar as a response to false alarms in surveillance and a move toward radar/video fusion.
- Axis says radar development required signal processing, in-house radar modules, integration with VMS systems, and development on its firmware platform.
- Axis public pages describe ARTPEC as an in-house system-on-chip enabling image quality, analytics, and coding performance.
- Axis also discusses embedded AI in cameras for business intelligence and operational efficiency.

Sources:

- Platsbanken ads: https://arbetsformedlingen.se/platsbanken/annonser/30998184, https://arbetsformedlingen.se/platsbanken/annonser/30986476, https://arbetsformedlingen.se/platsbanken/annonser/31046876, https://arbetsformedlingen.se/platsbanken/annonser/31045670
- Axis radar story: https://newsroom.axis.com/article/radar-technology-surveillance
- Axis innovations: https://www.axis.com/about-axis/innovations
- Axis AI cameras/business intelligence: https://newsroom.axis.com/en-us/article/redefining-business-intelligence

Potential service wedge:

- Embedded AI / edge analytics prototyping.
- Radar/video/data fusion experiments.
- Embedded Linux security tooling.
- Threat modeling and compliance support for device software.
- Test automation for embedded algorithms.

### Sveland Djurförsäkringar, Lund

Observed ad:

- `Fullstack Developer - AI-specialist`

What they are building / saying in ad:

- Digital and AI-driven solutions.
- End-to-end web and AI-driven applications.
- Collaboration with IT, business developers, product owners, designers, and external consultants.
- AI functions including NLP, computer vision, and recommendation engines.
- REST APIs, webhooks, external integrations.
- Data processing and feature engineering.

Market signal:

AI adoption is not limited to pure tech companies. A regulated insurance-like business in Lund is hiring for AI specialist capability around practical customer-facing and operational systems.

Source:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31018741
- Mirrored job summary with stack: https://echojobs.io/job/sveland-djurf-rs-kringar-full-stack-developer-ai-specialist-3owq5

Potential service wedge:

- AI workflow prototyping for regulated SMEs.
- NLP and recommendation prototypes.
- Data pipeline / feature engineering support.
- AI integration into existing web products.

### MedTech Software Company In Lund

Observed ad:

- `Senior Software Engineer till Bolag inom MedTech`, via Friday Väst AB.

What they are building / saying in ad:

- Advanced software solutions in a high-tech, quality-driven medtech environment.
- Windows-based applications with emphasis on C++.
- C++, C#, .NET, WPF.
- Architecture, design, implementation, testing, quality assurance.
- Performance optimization, bug fixing, maintainable unit tests, verification and testing.
- Cross-functional work across product, development, and specialist functions.

Market signal:

Medtech software needs are concrete and quality-heavy: C++/Windows/.NET, verification, testing, performance, architecture, and QA. This is less "AI hype" and more regulated software engineering.

Source:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31048772

Potential service wedge:

- C++/.NET prototype and application development.
- Test automation and verification tooling.
- Performance optimization.
- AI-assisted QA and documentation workflows, if positioned carefully.

### Alfa Laval Technologies, Lund

Observed ad:

- `Cybersecurity Solution Architect`

What they are building / saying in ad:

- Group Information Security works across the Alfa Laval Group and interfaces with executive management.
- Mission is to design systems and solutions that meet enterprise demands and business/security requirements.
- Lead development teams, recommend best practices, evaluate technology stacks.
- Security and risk management across divisions and business functions.
- Context includes energy, food, water, and shipping.

Market signal:

Industrial companies need cybersecurity architecture that translates business requirements into technical systems. This supports the industrial digitalization / cybersecurity consulting angle.

Sources:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31003996
- Built In mirrored listing: https://builtin.com/job/cybersecurity-solution-architect/9206425

Potential service wedge:

- Security architecture assessments.
- Secure integration patterns.
- Compliance and risk translation for technical teams.
- AI/digitalization security review for industrial workflows.

### Combitech, Lund

Observed ad:

- `Fullstack-utvecklare inom .NET`

What they are building / saying in ad:

- Expanding teams in software development.
- Work with project managers, development teams, suppliers, and customers.
- Develop products and services with latest technology.
- .NET, C#, possibly C/C++.
- Azure/AWS, IoT, microservices, Kubernetes, Data Analytics, Machine Learning, AI.
- React, TypeScript, JavaScript, HTML, CSS.

Market signal:

Consulting and defense/industry-adjacent software firms need broad full-stack/cloud/IoT/data/ML capability. This overlaps strongly with a technical consulting business.

Source:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31042233

Potential service wedge:

- Full-stack prototypes.
- Cloud/IoT integration.
- Data analytics / ML prototypes.
- Technical discovery projects for customers.

### Pågen, Malmö

Observed ad:

- `Cloud & DevOps Engineer - Platform & Operations`

What they are building / saying in ad:

- Hybrid IT environment with Azure and on-prem.
- Stability, security, and automation.
- Close work with integration specialists, developers, and architects.
- Platform and DevOps role.
- Automating operations workflows.

Market signal:

Even non-tech traditional companies need cloud, DevOps, automation, hybrid systems, and integration support. This supports a "digitalization for non-tech SMEs/industrials" angle.

Source:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31036510

Potential service wedge:

- Cloud migration support.
- DevOps automation.
- Integration tooling.
- Internal workflow automation.

### Saab, Helsingborg

Observed ads:

- `Saab söker erfarna Mjukvaruingenjörer`
- Related software/product roles in Helsingborg.

What they are building / saying in ad:

- Next-generation defense systems.
- Software teams involved through the product lifecycle.
- C, C++, C#, Matlab, React, TypeScript, JavaScript.
- Need for Scrum Master/Agile Coach, UX, frontend/backend, Cloud, DevOps.

Market signal:

Defense/dual-use software has broad software engineering needs. It may be less accessible as an early customer segment, but useful as a signal for regional technical demand.

Source:

- Platsbanken ad: https://arbetsformedlingen.se/platsbanken/annonser/31007217

Potential service wedge:

- Not an immediate first customer unless access exists.
- Useful benchmark for software/embedded/cloud skill demand in Skåne.

## Repeating Skill Patterns

From sampled Platsbanken ads:

| Pattern | Companies / ads | Why it matters |
|---|---|---|
| C/C++ embedded | Axis, medtech ad, Saab | Strong embedded/product software signal |
| Linux embedded systems | Axis | Edge/device software opportunity |
| Algorithms / optimization | Axis radar | Edge AI / signal processing adjacent |
| Cybersecurity / compliance | Axis, Alfa Laval | High-value consulting wedge |
| AI integration | Sveland, Combitech | AI adoption outside pure AI startups |
| NLP / computer vision / recommendations | Sveland | Concrete AI feature demand |
| Cloud / DevOps / Kubernetes | Combitech, Pågen, Saab | Digitalization and platform demand |
| Test automation / verification / QA | Axis, medtech ad | Good serviceable pain point |
| Regulated/quality-driven environments | Sveland, medtech, Alfa Laval | Need for careful implementation, documentation, security |

## What Companies Are Publicly Saying

### Axis: False alarms, radar/video fusion, embedded analytics

Axis describes radar development as a response to false alarms in surveillance. Their public story discusses radar tracking, radar/video fusion, in-house production, signal processing, and integration with video management systems. This aligns with job ads seeking embedded radar software, algorithms, Linux embedded systems, and C/C++.

Implication:

Axis-like companies need deep product engineering, not generic AI chatbots. Useful keywords: `edge analytics`, `signal processing`, `embedded Linux`, `radar/video fusion`, `device security`.

### Medicon Village / regional life science: health data and diagnostics

Medicon Village events include:

- `The Future of Swedish & Danish Life Science 2026`, 23 April 2026.
- Events around clinical trials, diagnostics, single-cell and spatial analysis.
- A news item about regional data lake / health data accessibility at Skåne University Hospital.

Implication:

The local life science ecosystem is actively discussing data access, diagnostics, clinical trials, and translational biomarker work. This supports a data/AI/software service angle, but customer conversations must be domain-aware and careful about regulation.

Sources:

- Medicon Village events: https://www.mediconvillage.se/events/
- Future of Swedish & Danish Life Science: https://www.mediconvillage.se/event/the-future-of-swedish-danish-life-science-2026/
- Health data accessibility: https://www.mediconvillage.se/news/what-will-future-solutions-for-making-health-data-accessible-look-like

### Minc / Malmö startup ecosystem

Minc positions itself as Malmö's startup house with support, networking, and events for startups. Public ecosystem sources mention areas such as AI, digital technology, quantum technology, sustainable transport, cleantech, energy tech, fintech, gaming, mobility, SaaS.

Implication:

Minc is useful as a contact/event layer for early-stage customer discovery, especially if the offer is framed as prototype/automation/AI implementation help for startups.

Sources:

- Minc: https://www.minc.se/
- Minc / SISP profile: https://www.sisp.se/en/medlem/minc/

## Early Customer Conversation Hypotheses

These are not proven yet; they are hypotheses to test in interviews.

1. **Embedded/security product teams**
   - Pain: Linux embedded, C/C++, threat modeling, compliance, test automation.
   - Likely buyer/contact: engineering manager, platform lead, security lead.
   - Entry offer: short technical audit or prototype support.

2. **Medtech/life science software teams**
   - Pain: C++/.NET applications, verification, QA, performance, documentation, data workflows.
   - Likely buyer/contact: CTO, software lead, product/QA lead.
   - Entry offer: test automation, internal tooling, AI-assisted documentation, data pipeline prototype.

3. **SMEs adopting AI**
   - Pain: they know AI matters but lack implementation skill.
   - Likely buyer/contact: CEO, product owner, operations lead, IT manager.
   - Entry offer: 2-week AI workflow prototype using their existing data/process.

4. **Industrial digitalization teams**
   - Pain: hybrid cloud/on-prem, integrations, security, automation.
   - Likely buyer/contact: IT manager, operations manager, digitalization lead.
   - Entry offer: workflow automation or integration prototype.

## LinkedIn / People Mapping Tasks

Do this manually or through allowed tools later. Do not pretend this has been completed yet.

For each target company:

| Company | People to map | Search terms |
|---|---|---|
| Axis | Engineering Manager, Radar Technology, AXIS OS Security, embedded software lead | `Axis Lund radar software manager`, `AXIS OS security engineering manager` |
| Sveland | Head of IT, digital product owner, AI specialist hiring manager | `Sveland Djurförsäkringar IT`, `Sveland AI specialist` |
| Medtech target company via Friday | Identify actual company if possible | `Senior Software Engineer MedTech Lund C++ WPF` |
| Alfa Laval | Group Information Security, solution architecture, digitalization lead | `Alfa Laval cybersecurity Lund`, `Alfa Laval digital transformation` |
| Combitech | Local software consulting managers, business area leads | `Combitech Lund software development manager` |
| Minc startups | founders building B2B AI, medtech, climate/energy, deeptech | `site:minc.se AI startup Malmö`, Minc event pages |

## Event Calendar Tasks

Track events where potential customers or connectors appear.

| Event/source | Why it matters | Action |
|---|---|---|
| Medicon Village events | Life science, diagnostics, clinical trials, health data | Attend or map speakers |
| The Future of Swedish & Danish Life Science 2026 | Large regional life science event | Identify speakers/companies |
| Minc events | Malmö startup/customer discovery | Attend networking event |
| AI Lund calendar | Academic/industry AI context | Track practical AI/industry events |
| Copenhagen / Greater Copenhagen medtech and AI events | Cross-border market | Identify medtech/healthtech talks |

## Layer 2 Interim Conclusion

The strongest qualitative signals so far are:

1. **Embedded/edge/security in Lund**, led by Axis job ads and public product stories.
2. **Practical AI integration in non-AI companies**, shown by Sveland and Combitech.
3. **Medtech software quality and verification**, shown by the Lund medtech software ad and regional Medicon Valley context.
4. **Industrial cybersecurity and digitalization**, shown by Alfa Laval and Pågen.

This supports a sharper business positioning:

`Practical AI, embedded/edge software, and automation consulting for product-oriented companies in Skåne, especially companies that need help with prototypes, regulated software quality, security, data workflows, or AI features but do not have enough internal specialist capacity.`

