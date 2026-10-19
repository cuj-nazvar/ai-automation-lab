# Customer Program Meeting
## Connected Vehicle Telemetry Platform

**Date:** 2026-08-19  
**Meeting Type:** Customer Program Review  
**Location:** Remote  
**Minutes Owner:** Program Management, Nova Mobility Solutions

---

## 1. Participants

### Atlas Automotive

- Julia Schneider — Director, Connected Vehicle Platforms
- Thomas Berger — Platform Engineering Lead
- Lena Hartmann — Vehicle Integration Lead
- Markus Vogel — Production Operations
- Andreas Klein — PKI / Manufacturing Security
- Sophie Wagner — Fleet Operations

### Nova Mobility Solutions

- Michael Braun — Program Director
- Martin Keller — Solution Architecture
- Elena Fischer — Performance Engineering
- Daniel Weber — Manufacturing Integration
- Sarah Hoffmann — Site Reliability Engineering

---

## 2. Meeting Objectives

The meeting reviewed:

- overall delivery status
- September production-readiness schedule
- latest performance-test results
- certificate provisioning integration
- production monitoring
- telemetry latency expectations
- customer dependencies

---

## 3. Overall Program Status

Nova reported that core platform implementation was substantially
complete.

The main remaining production-readiness activities were:

- production-scale performance validation
- manufacturing certificate provisioning integration
- end-to-end authentication testing
- application-level monitoring
- production-readiness documentation

Nova advised Atlas that the remaining activities had reduced the
available schedule margin against the September 15 production-readiness
milestone.

The delivery team was reviewing the detailed September execution plan.

---

## 4. Production-Readiness Schedule

Nova explained that several remaining validation activities could extend
beyond the original September 15 milestone.

A potential delay of approximately two weeks was discussed as a planning
scenario.

Julia Schneider stated that:

> a delay of around two weeks may be manageable if the technical
> readiness evidence is strong and the impact to the vehicle launch can
> be contained.

Atlas requested a clear recovery plan and updated milestone assessment
before considering any change to the production-readiness date.

No revised production-readiness date was approved during the meeting.

Any change to the committed September 15 milestone remains subject to
formal change control.

### Action

Nova Program Management to provide an updated integrated release plan
and, if required, initiate the formal change-control process.

---

## 5. Performance Validation

Nova presented results from the August 15 performance test.

The platform demonstrated stable operation at approximately:

**38,000 messages per second**

The internal load-generation environment was unable to produce reliable
sustained traffic at the required:

**50,000 messages per second**

Nova explained that no platform limit had yet been established because
the load generator itself became unstable.

Atlas reiterated that production acceptance requires evidence at the
full production target.

Performance Engineering will continue improving the test environment and
repeat production-scale testing.

---

## 6. Vehicle Authentication

Backend mTLS implementation is progressing as planned.

Manufacturing certificate provisioning integration remains under
development.

Atlas PKI confirmed that the required manufacturing test interfaces are
available.

The teams agreed that successful backend authentication using manually
provisioned certificates will not be sufficient for production
acceptance.

The complete manufacturing certificate flow must be demonstrated
end-to-end.

No blocking certificate integration issue was known at the time of this
meeting.

---

## 7. Telemetry Latency Expectations

The team revisited REQ-PERF-003 concerning telemetry availability
latency.

Nova reiterated that the current architecture uses approximately:

**10 seconds end-to-end**

as an engineering planning assumption because the baselined requirement
does not define a quantitative threshold.

Sophie Wagner from Atlas Fleet Operations noted that some operational
use cases may require substantially faster telemetry availability.

In particular, she stated that for certain critical vehicle events,
Fleet Operations would expect telemetry to become available in
downstream systems within approximately:

**2 seconds**

Examples discussed included:

- selected vehicle fault events
- safety-relevant operational notifications
- critical fleet-status events

Other high-volume telemetry was described as potentially less
time-sensitive.

The meeting did not establish:

- which event types require the faster target
- whether 2 seconds represents an average, percentile, or maximum
- the system boundaries for latency measurement
- the applicable production load
- an acceptance-test method

Nova noted that the current 10-second engineering assumption may not
support all of the use cases described by Fleet Operations.

### Action

Nova Solution Architecture and Atlas stakeholders to clarify the
latency requirement and define measurable acceptance criteria.

No change to REQ-PERF-003 was approved during the meeting.

---

## 8. Operational Monitoring

Nova reported that infrastructure and Kafka monitoring were progressing
well.

Application-level production monitoring remained under development.

Atlas Production Operations emphasized that the following conditions
should generate actionable operational alerts:

- rejected production vehicle connections
- sustained telemetry processing backlog
- telemetry processing failures
- failed downstream delivery

Fleet Operations also requested visibility into failures affecting
critical vehicle-event processing.

Detailed alert thresholds and response targets remain to be finalized.

---

## 9. Production Failure Detection

The teams discussed the intent behind REQ-OPS-004.

Atlas explained that the primary business concern is avoiding situations
where telemetry processing fails silently for an extended period before
operations becomes aware of the problem.

Atlas stakeholders emphasized:

- early detection of production failures
- minimizing telemetry loss
- minimizing prolonged processing delays
- clear operational notification
- reliable recovery behavior

No specific detection-time or recovery-time targets were agreed during
the meeting.

The existing requirement wording was not changed.

---

## 10. Customer Dependencies

Atlas confirmed that the representative production traffic profile was
provided on August 18.

Current customer dependencies:

| Dependency | Owner | Status |
|---|---|---|
| Production traffic profile | Atlas Platform Engineering | COMPLETE |
| Manufacturing certificate test access | Atlas PKI | AVAILABLE |
| Downstream interface specifications | Atlas Data Platform | AVAILABLE |
| Production operations roster | Atlas Operations | IN PROGRESS |
| Latency requirement clarification | Atlas / Nova | OPEN |

---

## 11. Actions

| Action | Owner | Target |
|---|---|---|
| Update integrated September release plan | Nova Program Management | Aug 28 |
| Determine whether formal schedule change is required | Nova Program Management | Aug 28 |
| Repeat production-scale performance testing | Nova Performance Engineering | Sep 5 |
| Continue manufacturing certificate integration | Nova Manufacturing Integration | Sep 12 |
| Define measurable telemetry latency criteria | Atlas / Nova Architecture | Sep 16 |
| Refine production alert expectations | Atlas Operations / Nova SRE | Sep 17 |

---

## 12. Decisions and Agreements

The meeting confirmed that:

- the September 15 production-readiness milestone remains unchanged
- a potential delay of approximately two weeks was discussed but not
  approved
- full production performance validation at 50,000 messages per second
  remains required
- manufacturing certificate provisioning must be validated end-to-end
- the existing 10-second latency value remains an engineering assumption
- some critical Fleet Operations use cases may require approximately
  2-second telemetry availability
- no quantitative latency acceptance criterion has been approved
- the business objective behind REQ-OPS-004 is early failure detection
  and minimization of telemetry loss and prolonged processing delay

---

## 13. Next Steps

Nova will update the integrated release plan based on the remaining
September activities.

Program Management will determine whether a formal Change Request is
required for the production-readiness milestone.

Architecture and Fleet Operations will continue clarification of
REQ-PERF-003.

The next Steering Committee will review schedule exposure and remaining
production-readiness risks.