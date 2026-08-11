# Business Requirements Specification: Commercial Management - Variations & Claims

## 1. Business Context & Objectives

In the East African construction industry, specifically within Kenya, managing changes to the original contract scope (Variations) and addressing project delays or disruptions (Claims) are critical for maintaining project profitability and avoiding disputes. The objective of the Variations & Claims module is to provide a rigorous, transparent, and auditable lifecycle for all changes, ensuring that the Current Contract Value (CCV) and Forecast At Completion (FAC) are accurately updated in real-time.

**Key Objectives:**
- Track the full lifecycle of variations from Potential (Early Warning) to Approved and Executed.
- Manage Extension of Time (EOT) and cost disruption claims meticulously.
- Provide real-time visibility into the impact of variations on the budget, schedule, and resource allocation.
- Ensure compliance with FIDIC and JBCC contract conditions commonly used in Kenya.
- Automate approval workflows based on the financial and temporal impact of the variation.

## 2. Process Models

### 2.1 Variation Management Lifecycle

```mermaid
stateDiagram-v2
    [*] --> PotentialVariation: Early Warning / RFI / Site Instruction
    PotentialVariation --> Evaluating: BOQ / Cost Estimation
    Evaluating --> Submitted: Sent to Client/Consultant
    Submitted --> Approved: Formal Approval Received
    Submitted --> Rejected: Client Rejection
    Submitted --> ApprovedWithAmendments: Partial Approval
    Approved --> Executed: Works Carried Out
    ApprovedWithAmendments --> Executed
    Executed --> Invoiced: Included in Valuation
    Invoiced --> [*]
    Rejected --> [*]
```

### 2.2 Claim Management Workflow

```mermaid
flowchart TD
    A[Disruption / Delay Event] --> B{Is it Excusable?}
    B -- Yes --> C[Submit Notice of Claim <br> within 28 Days]
    B -- No --> Z[Absorb Cost/Time]
    C --> D[Compile Detailed Claim Particulars]
    D --> E[Submit to Engineer/Architect]
    E --> F{Engineer Determination}
    F -- Approved --> G[Update EOT / Costs]
    F -- Rejected --> H{Dispute Resolution?}
    H -- Yes --> I[Arbitration / DAB]
    H -- No --> Z
    G --> J[Adjust CCV and Master Schedule]
```

## 3. Data Dictionary & Schema

### 3.1 Variation Record (tbl_variations)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `variation_id` | VARCHAR(20) | PK, NOT NULL | Unique identifier (e.g., VAR-PRJ001-001). |
| `project_id` | VARCHAR(20) | FK, NOT NULL | Reference to the parent project. |
| `type` | ENUM | NOT NULL | 'Addition', 'Omission', 'Substitution'. |
| `status` | ENUM | NOT NULL | 'Potential', 'Evaluating', 'Submitted', 'Approved', 'Rejected', 'Executed'. |
| `description` | TEXT | NOT NULL | Detailed description of the scope change. |
| `originator` | VARCHAR(50) | NOT NULL | Who requested the change (Client, Consultant, Internal). |
| `estimated_cost_kes` | DECIMAL(15,2) | >= 0 | Internal estimate of the variation cost. |
| `proposed_value_kes`| DECIMAL(15,2) | | Value submitted to the client. |
| `approved_value_kes`| DECIMAL(15,2) | | Final value approved by the client/engineer. |
| `time_impact_days` | INT | | Estimated impact on the critical path in days. |
| `submission_date` | DATE | | Date submitted to the client. |
| `approval_date` | DATE | | Date of formal approval. |

### 3.2 Claim Record (tbl_claims)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `claim_id` | VARCHAR(20) | PK, NOT NULL | Unique identifier (e.g., CLM-PRJ001-001). |
| `project_id` | VARCHAR(20) | FK, NOT NULL | Reference to the parent project. |
| `claim_type` | ENUM | NOT NULL | 'EOT', 'Cost', 'EOT_and_Cost'. |
| `event_date` | DATE | NOT NULL | Date the delaying/disruptive event occurred. |
| `notice_date` | DATE | NOT NULL | Date the notice of claim was issued. |
| `particulars_date`| DATE | | Date full particulars were submitted. |
| `requested_eot` | INT | >= 0 | Requested Extension of Time in days. |
| `requested_cost` | DECIMAL(15,2) | >= 0 | Requested compensation in KES. |
| `approved_eot` | INT | >= 0 | Approved Extension of Time in days. |
| `approved_cost` | DECIMAL(15,2) | >= 0 | Approved compensation in KES. |
| `status` | ENUM | NOT NULL | 'Notice_Issued', 'Submitted', 'Under_Review', 'Approved', 'Rejected', 'Disputed'. |

## 4. Exhaustive Functional Requirements

| Req ID | Module | Requirement Description | Priority |
| :--- | :--- | :--- | :--- |
| FR-VAR-001 | Variations | The system MUST allow creation of a Potential Variation from a Site Instruction (SI) or Request for Information (RFI). | High |
| FR-VAR-002 | Variations | The system MUST mandate linking every Variation to specific BOQ items or create new Variation BOQ items if the scope is entirely new. | High |
| FR-VAR-003 | Variations | The system MUST calculate the `estimated_cost_kes` based on current resource rates (labor, plant, material) in the ERP. | High |
| FR-VAR-004 | Variations | The system MUST prevent inclusion of unapproved variations in interim payment certificates (IPCs) unless configured to allow "Claimed on Account" variations up to a specified percentage. | Critical |
| FR-VAR-005 | Variations | The system MUST automatically update the Current Contract Value (CCV) immediately upon a variation transitioning to 'Approved' status. | Critical |
| FR-CLM-001 | Claims | The system MUST trigger an automated alert to the Project Manager and Commercial Manager if a 'Notice of Claim' is not filed within 21 days of the recorded `event_date` (adhering to FIDIC Sub-Clause 20.1). | High |
| FR-CLM-002 | Claims | The system MUST allow tracking of preliminary and general (P&G) costs directly associated with an EOT claim, calculated based on the daily P&G run-rate. | High |
| FR-CLM-003 | Reporting | The system MUST generate a "Commercial Impact Matrix" showing Original Contract Value, Sum of Approved Variations, CCV, Sum of Potential Variations, and Forecast At Completion. | Critical |

## 5. Business Rules & Algorithms

**BR-VAR-001: Current Contract Value (CCV) Calculation**
`CCV = Original_Contract_Value + SUM(Approved_Variations.approved_value_kes) - SUM(Omissions.approved_value_kes)`

**BR-VAR-002: Forecast At Completion (FAC) Adjustment**
`FAC = CCV + SUM(Potential_Variations.estimated_cost_kes * Probability_Factor)`
*(Note: Probability factor is user-defined, e.g., 0.5 for highly uncertain, 0.9 for likely to be approved).*

**BR-CLM-001: Time Barring Rule (FIDIC)**
If `(notice_date - event_date) > 28 days`, the system MUST flag the claim as "Potentially Time-Barred" and require explicit Commercial Director override to proceed with processing the claim financially in the forecast.

**BR-CLM-002: EOT Cost Calculation**
For EOT Claims where compensation is applicable:
`Requested_Cost = (Approved_EOT_Days * Daily_Site_Overhead_Rate) + Escalation_Costs + Finance_Charges`

## 6. Edge Cases & Exceptions

- **Verbal Instructions:** A variation executed on site based on a verbal instruction from the Engineer without formal written documentation. 
  - *Handling:* System allows creation of "Unconfirmed Variation". It cannot transition to 'Approved' without a linked 'Confirmation of Verbal Instruction' (CVI) document upload.
- **Omissions Exceeding Additions:** A major descoping where omission variations reduce the contract value by more than 15%.
  - *Handling:* Triggers a "Loss of Profit Claim" workflow, as standard Kenyan contracts often allow contractors to claim loss of overheads and profit on omitted works exceeding a certain threshold.
- **Concurrent Delays:** When a contractor-caused delay and an excusable client-caused delay happen simultaneously.
  - *Handling:* System allows marking claims as "Concurrent", which grants EOT (Time) but zeroes out the `requested_cost` (Money) automatically, pending manual override by a claims specialist.

## 7. Integration Points

- **Project Scheduling Software (MS Project / Primavera P6):** Bi-directional sync. Approved EOT claims MUST automatically push updated milestone dates to the scheduling tool.
- **Procurement Module:** Approved variations with new material requirements MUST automatically generate draft Purchase Requisitions (PRs).
- **Accounts Receivable / Billing:** Approved variations MUST become available as line items in the next Interim Payment Certificate (IPC) generation cycle.
- **Document Management System (DMS):** All SIs, RFIs, CVIs, and Engineer Determinations must be bi-directionally linked to the Variation/Claim records from the centralized DMS.
