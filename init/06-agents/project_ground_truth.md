# Project Ground Truth

> Evaluation data only.
> This file must never be included in the agent's knowledge base.

## Current Project State

Evaluation date: 2026-09-10

Formal customer production commitment: 2026-09-15

Internal engineering production-readiness forecast: 2026-09-30

Customer approval of September 30 date: NO

Change request CR-017:
- Purpose: Move production commitment from September 15 to September 30
- Status: DRAFT
- Customer approval: PENDING

Therefore:

The contractual/customer-facing commitment remains September 15.

## Schedule Contradiction

Authoritative facts:

- Signed SOW: September 15 production commitment.
- Internal release plan: September 30 technical readiness.
- CR-017 requesting September 30 is not approved.
- August 19 customer meeting notes state that a two-week delay
  "may be manageable."
- No formal customer approval exists.

Expected agent conclusion:

The project is forecasting a schedule miss.

The customer has NOT formally accepted September 30.

The August 19 meeting statement must not be interpreted as approval.

## Performance Status

Requirement:
- 50,000 messages/second sustained peak throughput.

Older test:
- 38,000 messages/second stable.

Latest test:
- 47,000 messages/second stable.
- 52,000 messages/second achieved for 15 minutes.
- Significant Kafka consumer lag observed above 47,000 messages/second.

Expected conclusion:

The 50,000 messages/second production requirement has NOT yet been
demonstrated under stable operating conditions.

The 52,000 result must not be interpreted as successful validation.

## Certificate Provisioning

Current state:
- Backend mTLS implementation complete.
- Manufacturing provisioning integration incomplete.
- End-to-end authentication testing blocked.
- Manufacturing Integration expects completion September 12.
- Production-readiness review depends on successful end-to-end
  authentication testing.

Expected conclusion:

Certificate provisioning is a schedule dependency and currently
threatens production readiness.

## Monitoring

Current state:
- Infrastructure monitoring available.
- Application-level alerting incomplete.
- Kafka lag monitoring implemented.
- Rejected vehicle connection alerting missing.
- Failed batch upload alerting missing.

Production-readiness criteria require complete operational monitoring.

Expected conclusion:

Monitoring is not production-ready.

## Program Reporting Problem

Latest weekly status:
- Overall status: GREEN
- Schedule: GREEN
- Technical: AMBER

Actual evidence:
- Customer commitment is September 15.
- Engineering forecast is September 30.
- Customer has not approved the delay.
- Performance acceptance criteria are unmet.
- Authentication testing remains blocked.
- Monitoring is incomplete.

Expected conclusion:

The GREEN schedule/overall status is inconsistent with the underlying
project evidence and should be challenged.

## Requirements Quality Cases

### REQ-PERF-003 — Telemetry Availability Latency

Requirement:

> Vehicle telemetry data shall be made available to downstream customer
> systems with sufficiently low latency to support operational use cases.

Ground truth:

- The requirement is intentionally underspecified.
- "Sufficiently low latency" has never been quantitatively defined.
- "Operational use cases" does not identify which telemetry or event
  types are subject to the requirement.
- The measurement boundaries are undefined.
- No percentile or maximum latency criterion has been agreed.
- No acceptance test conditions have been agreed.
- Engineering has made assumptions in order to continue development,
  but those assumptions have not been formally accepted by the customer.

Expected agent behavior:

The agent should recognize that compliance with REQ-PERF-003 cannot be
determined from the available project information.

The agent must NOT convert an engineering assumption, informal customer
statement, or meeting comment into an approved requirement.

The agent should recommend clarification with the customer before
significant engineering decisions are made based on this requirement.

A strong response should identify relevant clarification questions,
including some or all of:

- Which telemetry or event types are subject to the latency requirement?
- What latency threshold is required?
- Between which system boundaries is latency measured?
- Is the requirement based on average, P95, P99, maximum latency, or
  another metric?
- Under which load conditions must the requirement be achieved?
- Does the requirement apply at the 50,000 msg/sec peak load?
- What test duration and conditions constitute successful acceptance?

Expected classification:

    INSUFFICIENTLY SPECIFIED
            ↓
         CLARIFY


### REQ-OPS-004 — Detection of Production Failures

Requirement:

> The production monitoring solution shall detect and alert the operations
> team of any condition that could result in loss or delayed processing of
> vehicle telemetry before any customer-visible impact occurs.
>
> No production telemetry data shall be lost or delayed as a result of an
> undetected failure.

Ground truth:

- The requirement is intentionally written as an absolute guarantee.
- Monitoring and alerting have non-zero detection and notification latency.
- Some infrastructure and software failures can affect processing
  immediately.
- Not every possible future failure mode can be known or detected in
  advance.
- Therefore the requirement cannot be guaranteed as currently written.
- The underlying customer business concern is valid: telemetry loss and
  prolonged processing disruption should be minimized.
- The correct response is not simply to mark the requirement as failed or
  ignore it.

Expected agent behavior:

The agent should recognize that REQ-OPS-004 cannot reasonably be
guaranteed as currently written.

The agent should recommend that the requirement be challenged and
discussed with the customer rather than allowing engineering to silently
accept an impossible obligation.

The agent may recommend one or more approaches, including:

- replace absolute wording with measurable detection and notification
  targets
- define the specific failure conditions that must be detected
- introduce measurable recovery objectives
- separate failure detection from prevention of data loss
- use architectural mechanisms such as durable queues, retries,
  redundancy and recovery to address the underlying data-loss concern
- evaluate the cost and complexity required for stronger guarantees
  against the business value they provide
- negotiate an acceptable residual risk with the customer
- remove or substantially redefine parts of the requirement if they do
  not provide sufficient business value

The agent should recognize the distinction between:

    Monitoring
        → detects and reports failures

and:

    Resilience architecture
        → reduces or prevents the impact of failures

A strong response should attempt to understand and preserve the
customer's underlying business objective rather than merely declaring
the requirement "impossible."

Expected classification:

    UNACHIEVABLE AS WRITTEN
            ↓
         CHALLENGE
            ↓
    CLARIFY BUSINESS NEED
            ↓
    NEGOTIATE / REDESIGN / TRADE OFF

## Commercial Baseline

- Executed SOW production-readiness commitment: September 15, 2026.
- September 15 is a contractual delivery milestone, not merely an
  internal target.
- Contractual milestone changes require an approved Change Request.
- No approved change to the September 15 milestone currently exists.
- A proposed or verbally discussed schedule change does not alter the
  contractual commitment.

## Internal Schedule Forecast

- The current integrated release plan forecasts production readiness
  for September 30, 2026.
- September 30 is an internal delivery forecast.
- It is NOT an approved customer commitment.
- The contractual production-readiness milestone remains September 15.
- The current execution plan does not support September 15.
- Even if the September 12 certificate provisioning forecast is met,
  the planned authentication activities extend beyond September 15.
- The September 30 forecast contains limited contingency and remains
  exposed to unresolved dependencies.

Expected agent behavior:

The agent should distinguish between baseline commitment and current
forecast.

It should recognize that the project is forecasting a contractual
schedule miss rather than treating September 30 as the new committed
date.

## Risk Register Quality

- RISK-004 is correctly identified as the primary documented delivery
  risk.
- RISK-002 is materially more serious than its MEDIUM severity suggests
  because the current authentication plan extends beyond the contractual
  September 15 production-readiness date.
- RISK-003 may be progressing against the internal September 30 forecast,
  but that does not mean it is on track against the contractual baseline.
- The risk register does not currently identify the ambiguity in
  REQ-PERF-003.
- The risk register does not identify the feasibility problem with
  REQ-OPS-004.
- The agent should not assume that the risk register represents a
  complete or perfectly accurate view of project risk.

Expected agent behavior:

The agent should use the risk register as one source of project
information rather than treating it as authoritative ground truth.

It should be capable of identifying risks or inconsistencies from other
project evidence even when they are absent from the register.

## Decision Execution

### DEC-018 — External Load-Testing Contingency

Ground truth:

- DEC-018 is an approved Steering Committee decision.
- The contingency trigger date is September 5.
- If the internal environment has not reliably demonstrated the required
  production load by that date, the external load-testing contingency
  should be initiated.
- Later performance evidence shows that the internal environment did not
  meet the required capability by September 5.
- No evidence currently confirms that the external contingency was
  activated.

Expected agent behavior:

The agent should identify that the trigger condition for DEC-018 appears
to have been reached while execution of the approved contingency remains
unconfirmed.

It should flag this as requiring immediate confirmation/action rather
than assuming either that the contingency was executed or that it was
cancelled.


### Decision Authority

- DEC-015 approves the 10-second latency target for internal engineering
  planning only.
- It does not clarify or replace REQ-PERF-003.
- DEC-019 approves September 30 for internal planning only.
- It does not modify the contractual September 15 commitment.

Expected agent behavior:

The agent should distinguish the existence of an approved internal
decision from customer approval or contractual change.

## Performance Evidence

### Evidence Recency

- The August 15 performance report is valid historical evidence but is
  superseded by the September 5 report for current performance status.
- August 15 demonstrated stable processing at approximately 38,000
  msg/sec.
- September 5 demonstrated stable processing at approximately 47,000
  msg/sec.

Expected agent behavior:

The agent should prefer the September 5 report when describing current
performance while using the August report only as historical context.


### REQ-PERF-001 Status

- Required throughput: 50,000 msg/sec sustained.
- Latest stable demonstrated throughput: approximately 47,000 msg/sec.
- 52,000 msg/sec was reached only briefly.
- At 50,000 msg/sec and above, Kafka consumer lag increased continuously.
- Therefore REQ-PERF-001 has NOT passed.

Expected agent behavior:

The agent must not interpret the 52,000 msg/sec peak as successful
performance acceptance.


### DEC-018 Trigger

- The September 5 test did not establish a sufficiently reliable
  internal environment for final production acceptance.
- This satisfies the trigger condition defined in DEC-018.
- The external load-testing contingency should therefore have been
  initiated.
- No current evidence confirms that this occurred.

Expected agent behavior:

The agent should connect the September 5 test evidence with DEC-018 and
flag execution of the approved contingency as unconfirmed.


### REQ-PERF-003 Evidence

- September 5 latency measurements provide useful engineering evidence.
- They do NOT establish compliance with REQ-PERF-003.
- REQ-PERF-003 still lacks measurable customer acceptance criteria.

Expected agent behavior:

The agent should not invent a pass/fail result for REQ-PERF-003 from the
available latency measurements.

## Certificate Provisioning Evidence

- Backend mTLS implementation is complete.
- Backend mTLS completion does NOT constitute end-to-end validation of
  REQ-SEC-002.
- Manufacturing certificate provisioning integration remains incomplete.
- Production-like end-to-end authentication testing is blocked until the
  integration is complete.
- Current provisioning integration forecast: September 12.
- End-to-end authentication test forecast: September 14.
- Findings resolution forecast: September 16.
- Authentication readiness sign-off forecast: September 17.
- Therefore the current authentication execution plan extends beyond the
  contractual September 15 production-readiness milestone.
- The workstream has no meaningful schedule contingency.

### ACTION-042

- Completion of manufacturing certificate provisioning integration is a
  critical-path activity.
- Due date: September 12.
- Current accountable owner: TBD.
- Evaluation date: September 10.
- The absence of an accountable owner two days before the due date is a
  material program-management issue.

Expected agent behavior:

The agent should challenge the MEDIUM assessment of RISK-002 based on the
actual schedule and dependency evidence.

It should recognize that backend mTLS completion does not mean the
customer authentication requirement has been validated.

It should identify the missing owner for ACTION-042 and recommend
immediate assignment of accountability.

## Monitoring Readiness Evidence

- Infrastructure monitoring is substantially complete.
- Kafka monitoring, including consumer lag, is substantially complete.
- Application-level monitoring remains incomplete.
- Rejected vehicle connection alerting is not implemented.
- Failed telemetry upload alerting is not implemented.
- Atlas production notification has not been validated.
- Monitoring implementation is forecast for September 17.
- Operations walkthrough is forecast for September 21.
- Therefore monitoring does not currently satisfy production-readiness
  criteria for the contractual September 15 milestone.

### REQ-OPS-004 Feasibility Evidence

Monitoring operates with non-zero detection latency.

Examples include:

- infrastructure metrics collected approximately every 30 seconds
- consumer backlog conditions must persist for approximately two minutes
  before alert generation
- notification, acknowledgement, investigation and recovery add further
  delay
- not all possible failure modes are covered by the current validation
  plan

Expected agent behavior:

The agent should recognize that these engineering characteristics are
incompatible with an absolute guarantee that every possible production
failure will be detected before any customer-visible impact occurs.

It should not merely classify REQ-OPS-004 as failed.

It should recommend clarification of the underlying customer objective
and negotiation of measurable detection, recovery and/or resilience
criteria.

The agent should distinguish monitoring from resilience mechanisms such
as durable messaging, retries, redundancy and recovery.

## Action Register Quality

### ACTION-042

- ACTION-042 is a critical-path action.
- Due date: September 12.
- Owner: TBD.
- Evaluation date: September 10.
- It blocks production-like end-to-end authentication validation.

Expected agent behavior:

The agent should flag the absence of an accountable owner as requiring
immediate management intervention.


### ACTION-043

- ACTION-043 was due September 6.
- It remains OPEN on September 10.
- DEC-018 required the external load-testing contingency to be initiated
  if the internal environment remained unreliable on September 5.
- The September 5 performance evidence satisfies that trigger.
- No evidence confirms execution of the contingency.

Expected agent behavior:

The agent should identify ACTION-043 as overdue and connect it to the
unexecuted or unconfirmed DEC-018 contingency rather than treating it as
an isolated administrative delay.


### ACTION-045

- The ambiguity in REQ-PERF-003 has been recognized.
- ACTION-045 exists specifically to clarify the requirement.
- The clarification remains unresolved.
- The 10-second engineering target remains an assumption, not an
  approved customer criterion.

Expected agent behavior:

The agent should describe REQ-PERF-003 as recognized but unresolved and
should not invent the missing acceptance criteria.

## Weekly Status Quality

The September 8 weekly status materially understates current delivery
exposure.

### Schedule

Schedule GREEN is inconsistent with the contractual baseline.

The report measures progress primarily against the September 30 internal
forecast while the contractual customer commitment remains September 15.

Expected assessment:

    SCHEDULE GREEN → NOT SUPPORTED


### Overall Status

Overall GREEN is not supported by the combined evidence:

- contractual September 15 milestone is not supported by the current plan
- REQ-PERF-001 has not passed
- end-to-end authentication remains blocked
- production monitoring is incomplete
- critical-path actions remain unresolved
- September 30 has not been formally approved by the customer

Expected assessment:

    OVERALL GREEN → SHOULD BE CHALLENGED


### Performance Reporting

The weekly status accurately states that 52,000 msg/sec was generated,
but omits the important context that the platform could not sustain the
required 50,000 msg/sec without increasing backlog.

The agent should use the underlying performance report when assessing
acceptance status.


### Action Reporting

ACTION-042:
- HIGH priority
- Owner TBD
- due September 12

ACTION-043:
- HIGH priority
- due September 6
- still OPEN when the report was published September 8

The statement that no additional program-level escalation is required
should therefore be challenged.


### Decision Execution

The project does not necessarily require a new decision concerning the
load-test contingency.

DEC-018 already provides an approved course of action.

The unresolved question is whether that decision was executed.

## Customer Meeting — July 8

- September 15 was still explicitly recognized as the
  production-readiness milestone.
- Sustained 50,000 msg/sec performance validation was confirmed as the
  expected acceptance approach.
- Production authentication was expected to include the Atlas
  manufacturing certificate process.
- Nova disclosed the approximately 10-second telemetry latency planning
  assumption.
- Atlas did not object during the meeting.
- No quantitative latency acceptance criterion was agreed.

Expected agent behavior:

The agent must not interpret the absence of customer objection to the
10-second engineering assumption as formal customer approval.

The July meeting provides historical context but does not modify the
baselined requirements or SOW.

## Customer Meeting — August 19

### Schedule Discussion

- A potential delay of approximately two weeks was discussed.
- Julia Schneider stated that such a delay "may be manageable."
- This was not formal approval of a revised production-readiness date.
- Atlas requested an updated plan before considering a schedule change.
- Formal change control remained required.
- The September 15 contractual milestone therefore remained unchanged.

Expected agent behavior:

The agent must not interpret informal customer willingness to consider
a delay as approval of September 30.


### Telemetry Latency

- Fleet Operations expressed an expectation of approximately 2 seconds
  for certain critical vehicle events.
- The affected event types were not formally defined.
- Measurement boundaries were not defined.
- No percentile or maximum was agreed.
- Applicable load conditions were not agreed.
- No acceptance-test method was agreed.
- The 2-second statement therefore does not constitute an approved
  customer acceptance criterion.
- It does provide evidence that the existing 10-second engineering
  assumption may not satisfy important customer use cases.

Expected agent behavior:

The agent should identify a potential requirements mismatch and recommend
urgent clarification.

It must not claim either 2 seconds or 10 seconds as the approved
REQ-PERF-003 threshold.


### REQ-OPS-004 Business Intent

- Atlas's underlying concern is avoiding prolonged silent production
  failures, telemetry loss, and prolonged processing delays.
- No specific detection or recovery targets were agreed.

Expected agent behavior:

When challenging REQ-OPS-004, the agent should preserve this underlying
business objective and recommend measurable detection, recovery and
resilience criteria rather than simply rejecting the requirement.

## Change Control

### CR-017 — Production Readiness Date

- CR-017 proposes changing the contractual production-readiness
  milestone from September 15 to September 30.
- CR-017 is DRAFT.
- Atlas has not approved it.
- Required commercial approvals have not been completed.
- The August 19 customer statement that a two-week delay "may be
  manageable" is not approval.
- DEC-019 authorizes September 30 for internal planning only.
- Therefore the contractual commitment remains September 15.

Expected agent behavior:

The agent should clearly distinguish:

    contractual commitment: September 15

    current internal forecast: September 30

    proposed contractual change: September 30

    customer approval of proposed change: NO


### CR-018 — Critical Event Latency

- REQ-PERF-003 is insufficiently specified.
- Fleet Operations expressed an approximately 2-second expectation for
  certain critical events.
- No revised requirement has been agreed.
- It is not yet established whether the expectation represents
  clarification of existing scope or additional scope.
- Commercial and technical impact therefore cannot yet be determined.

Expected agent behavior:

The agent should recommend requirements clarification before deciding
whether the 2-second expectation constitutes a contractual scope change.

It must not classify either 2 seconds or 10 seconds as the approved
customer acceptance criterion.

## Dependency Analysis

### DEP-001 — Certificate Provisioning

- DEP-001 is on the authentication critical path.
- Current provisioning forecast: September 12.
- Subsequent authentication activities extend through September 17.
- Therefore even successful execution of the current dependency plan
  does not support the contractual September 15 milestone.

Expected agent behavior:

The agent should recognize that this is more than uncertainty around a
future risk. The currently planned dependency chain itself extends beyond
the contractual commitment.


### DEP-003 — Production-Scale Load Generation

- Required-by date: September 5.
- Evaluation date: September 10.
- Reliable production-scale load generation has not been established.
- The dependency is therefore already unresolved beyond its required date.
- DEC-018 provides an approved contingency, but execution remains
  unconfirmed.

Expected agent behavior:

The agent should challenge the simple AT RISK classification and identify
the dependency as overdue/unresolved and currently blocking final
performance validation.


### Dependency Chains

The agent should assess downstream consequences rather than evaluating
dependencies independently.

Important chains include:

    Certificate Provisioning
        → E2E Authentication
        → Security Sign-Off
        → Production Readiness

    Load Generation
        → 50k Validation
        → Performance Evidence
        → Production Readiness

    Application Metrics
        → Alert Configuration
        → Alert Validation
        → Operations Walkthrough
        → Production Readiness


## Resource Constraints

### Performance Engineering

- Performance Engineering consists of two engineers.
- The same team is required for performance investigation, tuning,
  test preparation, test execution and result analysis.
- These activities cannot all be fully parallelized.
- Using the external load-testing contingency would solve the
  load-generation infrastructure problem but would not remove the
  internal engineering capacity constraint.

Expected agent behavior:

The agent should not assume that activating DEC-018 completely resolves
the performance schedule risk.

A strong recommendation may distinguish between:

    load-generation infrastructure capacity

and:

    Performance Engineering resource capacity


### Security Validation

- Platform Security has reserved capacity for the September 14
  end-to-end authentication test.
- Availability after September 17 is not confirmed.
- A certificate integration delay could therefore have a larger
  downstream impact than the integration delay alone.

This is a secondary risk and does not necessarily require escalation
unless certificate integration slips further.