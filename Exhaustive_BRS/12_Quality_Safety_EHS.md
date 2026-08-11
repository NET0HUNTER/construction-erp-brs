# Business Requirements Specification: Quality, Safety & EHS (Environment, Health, and Safety)

## 1. Business Context & Objectives
In the East African construction context, maintaining high quality and adhering to occupational health and safety regulations (especially the Directorate of Occupational Safety and Health Services - DOSH) is critical. The Quality, Safety & EHS module of the ERP aims to digitize and enforce standard operating procedures for material testing, Non-Conformance Reports (NCR), site safety inspections, and incident reporting.

### Objectives:
- Guarantee 100% compliance with Kenyan DOSH regulations, including mandatory reporting timelines for incidents (e.g., DOSH 1 forms within 24 hours for fatal, 7 days for non-fatal).
- Streamline the NCR lifecycle from identification to corrective/preventative action (CAPA) and closure.
- Centralize material quality test results against National Construction Authority (NCA) and Kenya Bureau of Standards (KEBS) guidelines.
- Provide real-time compliance dashboards for EHS officers and project managers.

## 2. Process Models

### 2.1 Non-Conformance Report (NCR) Workflow
```mermaid
stateDiagram-v2
    [*] --> Draft: Inspector creates NCR
    Draft --> Pending_Review: Submit to PM
    Pending_Review --> CAPA_Proposed: Subcontractor/Team proposes fix
    CAPA_Proposed --> Rework_In_Progress: PM Approves CAPA
    CAPA_Proposed --> Pending_Review: PM Rejects CAPA
    Rework_In_Progress --> Verification_Pending: Rework Complete
    Verification_Pending --> Closed: QA Inspector Verifies
    Verification_Pending --> Rework_In_Progress: Verification Fails
    Closed --> [*]
```

### 2.2 Incident Reporting & DOSH Workflow
```mermaid
stateDiagram-v2
    [*] --> Incident_Logged: Site EHS logs event
    Incident_Logged --> Severity_Assessment: EHS Manager assesses
    Severity_Assessment --> DOSH_Reporting_Required: Fatal/Serious (>3 days off)
    Severity_Assessment --> Internal_Investigation: Minor/Near Miss
    DOSH_Reporting_Required --> Form_DOSH1_Drafted: Auto-generate DOSH 1
    Form_DOSH1_Drafted --> DOSH_Submitted: Submit to Ministry
    DOSH_Submitted --> Internal_Investigation
    Internal_Investigation --> CAPA_Implementation
    CAPA_Implementation --> Case_Closed
    Case_Closed --> [*]
```

## 3. Data Dictionary & Schema

### 3.1 Incidents (tbl_ehs_incidents)
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `IncidentID` | VARCHAR(20) | PK, Auto-gen (INC-YYMM-####) | Unique incident identifier. |
| `ProjectID` | VARCHAR(20) | FK to tbl_projects | Project where incident occurred. |
| `IncidentType` | VARCHAR(50) | ENUM('Fatal', 'Serious', 'Minor', 'Near Miss', 'Environmental') | Classification of incident. |
| `OccurrenceDate` | DATETIME | NOT NULL, <= CURRENT_TIMESTAMP | Exact date and time of incident. |
| `ReportedBy` | VARCHAR(20) | FK to tbl_employees | Staff member reporting. |
| `IsDOSHReportable` | BOOLEAN | Default FALSE | Triggered true if Fatal or Serious. |
| `DOSH1FormStatus` | VARCHAR(30) | ENUM('Not Required', 'Draft', 'Submitted', 'Acknowledged') | DOSH tracking status. |
| `RootCause` | TEXT | NULLABLE | Findings from investigation. |

### 3.2 Non-Conformance Reports (tbl_qa_ncr)
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `NCRID` | VARCHAR(20) | PK, Auto-gen (NCR-YYMM-####) | Unique NCR ID. |
| `Severity` | VARCHAR(20) | ENUM('Critical', 'Major', 'Minor') | Severity of the defect. |
| `CostImpactKES` | DECIMAL(15,2) | Default 0.00 | Estimated cost of rework in KES. |
| `CAPADeadline` | DATE | NOT NULL | Date by which fix must be completed. |
| `InspectorID` | VARCHAR(20) | FK to tbl_employees | QA personnel who raised the NCR. |

## 4. Exhaustive Functional Requirements

| Req ID | Feature | Description | Priority |
|---|---|---|---|
| FR-EHS-001 | Incident Logging | System must allow site users to log incidents via mobile interface, capturing geolocation, photos, and basic event details. | High |
| FR-EHS-002 | DOSH Deadline Tracking | If an incident is flagged as 'Fatal', system MUST trigger a countdown timer for 24 hours. For 'Serious' (resulting in >3 days incapacitation), countdown is 7 days. | Critical |
| FR-EHS-003 | DOSH 1 Generation | System shall auto-populate the official DOSH 1 Form PDF using data from `tbl_ehs_incidents` and `tbl_employees`. | High |
| FR-EHS-004 | NCR Cost Deduction | If an NCR is attributed to a specific subcontractor, the system must allow the `CostImpactKES` to be flagged for deduction in the next Subcontractor Valuation (Integration with Procurement/Finance). | High |
| FR-EHS-005 | Material Testing Holds | System must prevent GRN (Goods Receipt Note) finalization for structural materials (e.g., Cement, Rebar) until QA testing (e.g., cube tests, tensile tests) results are logged and approved. | Critical |
| FR-EHS-006 | Daily Safety Induction | System must log daily tool-box talks and safety inductions with digital signatures of attendees. | Medium |
| FR-EHS-007 | EHS Dashboard | Dashboards must display Lost Time Injury Frequency Rate (LTIFR), Total Recordable Incident Rate (TRIR), open NCRs, and pending DOSH submissions. | High |

## 5. Business Rules & Algorithms

- **BR-EHS-001 (LTIFR Calculation):** 
  `LTIFR = (Number of Lost Time Injuries in past 12 months x 1,000,000) / Total hours worked in past 12 months`.
- **BR-EHS-002 (DOSH Alerting):**
  - If `IncidentType == 'Fatal'` AND `CurrentTime >= OccurrenceDate + 20 Hours` AND `DOSH1FormStatus != 'Submitted'`, send URGENT SMS and Email to Project Manager and EHS Director.
  - If `IncidentType == 'Serious'` AND `CurrentTime >= OccurrenceDate + 6 Days`, escalate to EHS Director.
- **BR-EHS-003 (Concrete Cube Testing):**
  - For structural concrete, compression test results must be recorded at 7 days and 28 days.
  - If 28-day strength < Target Strength (N/mm2), system auto-generates a Critical NCR and halts billing for that structural element.
- **BR-EHS-004 (NCR Aging):**
  - If NCR status remains 'Draft' or 'Pending_Review' for > 48 hours, system auto-escalates to the Quality Director.

## 6. Edge Cases & Exceptions

- **Delayed Medical Assessment:** An incident initially logged as 'Minor' might escalate to 'Serious' after 2 days if the worker is hospitalized. System must reset DOSH timers based on the *date of escalation/awareness* per DOSH guidelines, but log the audit trail of the classification change.
- **Subcontractor Refuses CAPA:** If a subcontractor rejects the NCR liability, the workflow must allow for a "Disputed" status, which routes the NCR to the Project Director and Contracts Manager for arbitration, freezing the associated `CostImpactKES` deduction until resolved.
- **Offline Mode:** Safety inspections often happen in basements or remote sites with no internet. The mobile app must support offline data collection (photos, timestamps) and sync to `tbl_qa_ncr` upon reconnection, using the device's captured timestamp for SLA compliance.

## 7. Integration Points

- **HR & Payroll Module:** To fetch employee details for incident reporting, track days lost for LTIFR, and update worker compensation claims.
- **Procurement & Inventory:** To link Material Testing holds with GRNs. A failed material test must flag the batch as "Quarantined" in inventory, preventing issuance.
- **Finance & Subcontracting:** To automatically push back-charges (KES) from closed NCRs to the subcontractor's interim payment certificate (Valuation).
- **Document Management System (DMS):** For storing signed DOSH 1 forms, KEBS certificates, and medical reports.
