# Resource Plan
## Connected Vehicle Telemetry Platform

**Last Updated:** 2026-09-09  
**Status:** Active  
**Owner:** Program Management, Nova Mobility Solutions

---

## 1. Purpose

This document summarizes key delivery resources required for the
remaining production-readiness activities.

The plan focuses on resources whose availability may affect critical
September activities.

Detailed team staffing is maintained within the individual workstreams.

---

## 2. Resource Summary

| Workstream	                | Primary Team	              | Current Capacity | Status	      |
|-------------------------      |-----------------------------|------------------|-------------   |
| Platform Engineering	        | Platform Team	              | 4 engineers	     | AVAILABLE	  |
| Performance	                | Performance Engineering     | 2 engineers	     | CONSTRAINED	  |
| Certificate Integration	    | Manufacturing Integration	  | 2 engineers	     | AVAILABLE	  |
| Security Validation	        | Platform Security	          | 2 engineers	     | AVAILABLE	  |
| Monitoring	                | SRE	                      | 2 engineers	     | AVAILABLE	  |
| Application Monitoring	    | Application Engineering	  | 2 engineers	     | AVAILABLE	  |
| Architecture	                | Solution Architecture	      | 1 architect	     | AVAILABLE	  |
| Program Management	        | Program Team	              | 2 PgMs	         | AVAILABLE	  |

No broad staffing shortage currently affects the program.

The main resource constraint is within Performance Engineering.

---

## 3. Performance Engineering

**Team Capacity:** 2 engineers  
**Status:** CONSTRAINED

Performance Engineering currently supports:

- analysis of the September 5 performance test
- stream-processing performance investigation
- Kafka consumer tuning
- load-generation environment assessment
- external load-testing provider evaluation
- preparation of the final production-scale test
- execution and analysis of final performance validation

The same engineers are required for both performance tuning and final
validation.

---

## 4. Performance Resource Constraint

The current performance plan assumes:

    Analyze September 5 Results
                ↓
       Performance Tuning
                ↓
    Prepare Validation Environment
                ↓
       Execute Final 50k Test
                ↓
        Analyze Test Results

Some preparation activities can occur in parallel.

However, significant performance tuning and final validation cannot be
executed fully in parallel with the current team capacity.

The final production-scale test also requires at least one Performance
Engineering resource to coordinate the load-generation environment.

---

## 5. External Load-Testing Option

DEC-018 provides an approved contingency to use an external
load-testing provider if the internal environment cannot reliably
support the required production load.

Using an external provider would address the load-generation
infrastructure limitation.

It would **not** eliminate the need for Performance Engineering resources.

The team would still be required to:

- configure the production traffic profile
- coordinate the test
- monitor platform behavior
- analyze Kafka consumer lag
- investigate processing bottlenecks
- assess acceptance results

The external provider therefore removes an infrastructure constraint but
does not remove the internal engineering capacity constraint.

---

## 6. Certificate Integration and Security

Manufacturing Integration currently has two engineers assigned to the
certificate provisioning work.

The team expects to complete the remaining integration work by
September 12.

Platform Security has capacity reserved for the end-to-end
authentication test beginning September 14.

If certificate integration slips, the reserved security test window may
need to be rescheduled.

Availability after September 17 has not been confirmed.

---

## 7. Monitoring Resources

SRE and Application Engineering are working in parallel on the remaining
production monitoring capabilities.

Current staffing is considered sufficient for the planned implementation.

The teams are targeting:

- application monitoring implementation: September 17
- alert validation: September 18
- operations walkthrough: September 21

No additional monitoring resources are currently requested.

---

## 8. Solution Architecture

One Solution Architect is allocated to the program.

Current responsibilities include:

- production-readiness architecture support
- REQ-PERF-003 latency clarification
- assessment of potential critical-event latency impact
- support for performance and monitoring reviews

Current workload is considered manageable.

If the customer confirms a substantially tighter latency requirement,
additional architecture and engineering analysis may be required.

No additional capacity has currently been reserved for major
architecture changes.

---

## 9. Resource Risks

### RES-001 — Performance Engineering Capacity

**Severity:** MEDIUM  
**Status:** ACTIVE

The two-person Performance Engineering team is supporting both
performance remediation and final validation.

Additional performance findings may delay final validation because the
same specialists are required for investigation, tuning, test execution,
and result analysis.

### RES-002 — Security Validation Window

**Severity:** LOW  
**Status:** WATCH

Platform Security capacity is reserved for the planned September 14
end-to-end authentication test.

A material delay to certificate provisioning could require the test
window to be rescheduled.

---

## 10. Current Resource Assessment

Overall program staffing is considered adequate for the current internal
delivery plan.

Performance Engineering remains the primary constrained resource.

The September 30 internal forecast assumes that:

- no major new performance defect is discovered
- the final validation approach is confirmed promptly
- Performance Engineering can move from tuning into validation without
  significant additional remediation
- certificate integration completes in time to use the reserved security
  validation window

No additional permanent staffing request is currently open.