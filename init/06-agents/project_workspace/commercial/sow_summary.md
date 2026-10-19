# Statement of Work Summary
## Connected Vehicle Telemetry Platform

**Customer:** Atlas Automotive AG  
**Delivery Partner:** Nova Mobility Solutions GmbH  
**SOW Reference:** NMS-ATL-CVTP-2026-01  
**Effective Date:** 2026-05-25  
**Status:** Executed  
**Commercial Owner:** Account Director, Nova Mobility Solutions  
**Customer Owner:** Director Connected Vehicle Platforms, Atlas Automotive  

---

## 1. Purpose

This document summarizes the key commercial scope, delivery commitments,
milestones, responsibilities, and acceptance conditions defined in the
executed Statement of Work for the Connected Vehicle Telemetry Platform.

This summary is intended for program execution and does not replace the
executed contractual document.

---

## 2. Scope

Nova Mobility Solutions shall design, configure, integrate, validate,
and support production readiness of the Connected Vehicle Telemetry
Platform for Atlas Automotive.

The agreed delivery scope includes:

- cloud telemetry ingestion services
- telemetry processing and routing
- vehicle authentication using mutual TLS
- integration with the Atlas manufacturing certificate process
- integration with agreed downstream customer systems
- production infrastructure configuration
- operational monitoring and alerting
- performance and production-readiness testing
- production-readiness documentation
- support for the production-readiness review

Vehicle-side software development and operation of Atlas downstream
business applications are outside Nova Mobility Solutions' scope.

---

## 3. Key Milestones

|       Milestone                   | Committed Date     |
|-----------------------------------|--------------------|
| Architecture baseline             | June 12, 2026      |
| Integration environment available | July 10, 2026      | 
| End-to-end integration complete   | August 21, 2026    |
| Performance validation complete   | September 4, 2026  |
| Production-readiness review       | September 11, 2026 |
| Production-ready platform         | September 15, 2026 |

The September 15 production-readiness milestone is a committed delivery
date under the SOW.

Changes to committed milestone dates require the change-control process
defined in Section 8.

---

## 4. Acceptance Criteria

Production readiness will be assessed against the baselined customer
requirements and the acceptance evidence agreed during the program.

The following items are explicitly required for production acceptance:

### AC-001 — Performance

The platform shall demonstrate sustained processing of **50,000 telemetry
messages per second** under representative production traffic conditions.

Testing shall demonstrate that the target can be sustained without
unacceptable message loss, processing backlog, or service degradation.

Reference: `REQ-PERF-001`

### AC-002 — Vehicle Authentication

Production-like vehicles shall successfully authenticate to the platform
using the agreed mutual TLS implementation and the Atlas manufacturing
certificate provisioning process.

Reference: `REQ-SEC-001`, `REQ-SEC-002`

### AC-003 — Operational Readiness

Production monitoring and alerting required for operational support shall
be configured and demonstrated before production readiness is approved.

Reference: `REQ-OPS-001`, `REQ-OPS-002`, `REQ-OPS-003`

### AC-004 — Production Documentation

Required operational documentation shall be delivered to the Atlas
operations team before the production-readiness review.

Reference: `REQ-OPS-005`

---

## 5. Customer Responsibilities

Atlas Automotive is responsible for:

- providing access to required customer integration environments
- providing manufacturing certificate-system interfaces and test data
- providing downstream-system integration specifications
- providing representative production traffic characteristics
- making appropriate customer SMEs available for requirement clarification
- reviewing submitted acceptance evidence
- providing decisions and approvals within agreed review periods

Delays in customer-owned dependencies may require schedule impact
assessment through the program change-control process.

---

## 6. Delivery Partner Responsibilities

Nova Mobility Solutions is responsible for:

- solution architecture
- implementation of agreed platform capabilities
- integration with customer-provided interfaces
- performance validation
- production monitoring configuration
- technical documentation
- risk and dependency management within the delivery scope
- timely escalation of issues that threaten committed milestones

Nova Mobility Solutions shall identify material delivery risks and notify
Atlas Automotive through the agreed program governance process.

---

## 7. Commercial Assumptions

The delivery plan assumes:

- required Atlas environments remain available according to the agreed
  integration schedule
- customer interfaces remain materially consistent with the baselined
  specifications
- required customer decisions are provided within five business days
- no material expansion of production scope occurs after architecture
  baseline without formal change control

Changes to these assumptions may affect cost or schedule.

---

## 8. Change Control

Changes affecting any of the following require documented agreement
between Atlas Automotive and Nova Mobility Solutions:

- committed production scope
- contractual milestones
- acceptance criteria
- material customer or delivery-partner responsibilities
- commercial terms

A proposed change shall be recorded as a Change Request (CR).

A Change Request does not modify the SOW until it has received the
required approvals from both organizations.

Draft, submitted, or verbally discussed changes shall not be treated as
approved contractual changes.

The Change Request register is maintained separately by the program.

---

## 9. Governance and Escalation

Program status will be reviewed weekly.

Material risks affecting scope, schedule, acceptance, or production
readiness shall be raised through program governance.

Issues requiring management decisions shall be escalated to the
Steering Committee when they cannot be resolved within the delivery team.

---

## 10. Commercial Status

At the time of SOW execution:

- committed production-readiness date: **September 15, 2026**
- approved changes to production-readiness date: **None**
- commercial status: **Active**