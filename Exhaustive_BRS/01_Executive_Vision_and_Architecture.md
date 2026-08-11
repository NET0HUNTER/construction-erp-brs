# 01 Executive Vision and Architecture - Business Requirements Specification (BRS)

## 1. Business Context & Objectives

**Project Name:** ERP System for Kenyan Construction Industry
**Module:** Executive Vision and Architecture
**Version:** 1.0

### 1.1 Executive Summary
The core objective of this ERP system is to establish a centralized, real-time, and auditable platform tailored for the East African construction industry. It aims to bridge the gap between financial ledgers and physical project execution by leveraging a "Project Digital Twin" architecture. This enables management to have granular visibility into project costs, commitments, and revenues in real time.

### 1.2 Business Objectives
1. **Real-time Financial Traceability:** Eliminate the delay in cost tracking. Ensure every procurement and site transaction instantly reflects in the core ledgers.
2. **Commitment Tracking:** Avoid cost overruns by tracking commitments (LPOs, sub-contracts) before they crystallize into actual costs (Invoices, Valuations).
3. **Digital Twin Representation:** Model each physical project component (BOQ items) logically to capture exact material, labor, and equipment utilization.
4. **Regulatory Compliance:** Adhere strictly to KRA (Kenya Revenue Authority) regulations regarding eTIMS, VAT (16%), and Withholding Tax (WHT - 3% or 5%).
5. **Unified Data Truth:** Eradicate siloed data across Quantity Surveyors (QS), Procurement, and Finance departments.

## 2. Process Models

### 2.1 The 5 Critical Transaction Flows (High-Level Architecture)
```mermaid
graph TD
    A[Procurement Flow] -->|LPO Issued| B(Commitment Ledger)
    A -->|Invoice Received| C(Cost Ledger)
    
    D[Inventory/Site Flow] -->|Material Requisition| E(Inventory Sub-ledger)
    E -->|Material Issued to BOQ| C
    
    F[Subcontractor Flow] -->|Contract Award| B
    F -->|Valuation Certificate| C
    
    G[Client Billing Flow] -->|Measurement| H(Revenue Ledger)
    G -->|Application for Payment| H
    G -->|Payment Certificate| H
    
    I[Direct Cost Flow] -->|Petty Cash/Payroll| C
    
    B --> J((Project Digital Twin))
    C --> J
    H --> J
    E --> J
```

### 2.2 Digital Twin Architecture Core
```mermaid
erDiagram
    PROJECT ||--o{ BOQ_ELEMENT : contains
    BOQ_ELEMENT ||--o{ COST_TRANSACTION : accumulates
    BOQ_ELEMENT ||--o{ COMMITMENT_TRANSACTION : tracks
    BOQ_ELEMENT ||--o{ REVENUE_TRANSACTION : generates
    
    COST_TRANSACTION {
        string TransactionID
        string Type
        decimal AmountKES
    }
```

## 3. Data Dictionary & Schema

### 3.1 Project Master (`sys_projects`)
| Field Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `project_id` | VARCHAR(20) | PK, Not Null | Unique identifier (e.g., PRJ-2026-001) |
| `project_name` | VARCHAR(255) | Not Null | Official project name |
| `client_id` | VARCHAR(20) | FK | Link to client record |
| `total_contract_value` | DECIMAL(18,2) | >= 0 | Initial total value in KES |
| `start_date` | DATE | Not Null | Official commencement date |
| `status` | ENUM | Not Null | 'Tendering', 'Active', 'Suspended', 'Completed' |

### 3.2 Bill of Quantities - BOQ (`sys_boq_elements`)
| Field Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `boq_id` | VARCHAR(20) | PK, Not Null | Unique BOQ line ID (e.g., BOQ-001-A1) |
| `project_id` | VARCHAR(20) | FK, Not Null | Link to `sys_projects` |
| `element_code` | VARCHAR(50) | Not Null | Industry standard code (e.g., SMM7) |
| `description` | TEXT | Not Null | Work description |
| `uom` | VARCHAR(10) | Not Null | Unit of Measure (m3, m2, kg, item) |
| `quantity` | DECIMAL(14,4) | >= 0 | Estimated total quantity |
| `rate` | DECIMAL(14,2) | >= 0 | Rate per unit in KES |

### 3.3 Core Ledgers
#### 3.3.1 Commitment Ledger (`ldg_commitments`)
Tracks all legal obligations before they become actual costs.
- Fields: `commitment_id` (PK), `project_id`, `boq_id`, `vendor_id`, `type` (LPO, Subcontract), `amount_kes`, `status` (Open, Partially Fulfilled, Closed).

#### 3.3.2 Cost Ledger (`ldg_costs`)
Tracks all actual incurred costs.
- Fields: `cost_id` (PK), `commitment_id` (FK, Nullable), `project_id`, `boq_id`, `cost_type` (Material, Labor, Plant, Overheads), `amount_kes`, `kra_etims_ref`.

#### 3.3.3 Revenue Ledger (`ldg_revenues`)
Tracks all client billings and valuations.
- Fields: `revenue_id` (PK), `project_id`, `valuation_no`, `gross_valuation_kes`, `retention_deduction_kes`, `wht_deduction_kes`, `net_certified_kes`.

## 4. Exhaustive Functional Requirements

### 4.1 Project Digital Twin Creation (FR-ARC-001)
- **Requirement:** The system MUST allow the importation of an approved BOQ to automatically generate the Project Digital Twin framework.
- **Details:** Each BOQ item becomes a node capable of receiving cost, commitment, and schedule updates.

### 4.2 Tri-Ledger Synchronization (FR-ARC-002)
- **Requirement:** The Cost, Commitment, and Revenue ledgers MUST remain perfectly synchronized.
- **Details:** When an LPO (Commitment) of KES 100,000 is fulfilled by an Invoice, the Commitment Ledger must be reduced by KES 100,000, and the Cost Ledger increased by KES 100,000.

### 4.3 The 5 Critical Transaction Flows Validation (FR-ARC-003)
1. **Procurement Flow:** System MUST enforce budget limits on LPO creation based on BOQ limits.
2. **Subcontractor Flow:** System MUST deduct Retention (default 10%, capped at 5% of total contract) before certifying Subcontractor Valuations.
3. **Site/Inventory Flow:** Material issues to site MUST require a destination `boq_id` to attribute the cost correctly.
4. **Direct Cost Flow:** Payroll costs MUST be distributed across respective `boq_id`s via daily timesheets.
5. **Revenue Flow:** Client valuations MUST automatically generate KRA-compliant Tax Invoices.

## 5. Business Rules & Algorithms

### 5.1 Financial Model Rules
- **Rule 1 (Budget Override):** Commitments cannot exceed (BOQ Quantity * BOQ Rate) by more than a configurable threshold (default 5%) without Executive Override.
- **Rule 2 (Tax Compliance):** All Supplier Invoices exceeding KES 10,000 must have a valid eTIMS control unit number.
- **Rule 3 (WHT Application):** Withholding Tax (3% for local subcontracts, 5% for professional services) MUST be calculated on the net amount (exclusive of VAT) before payment authorization.

### 5.2 True Financial Model Calculation (Algorithm)
`Estimated Cost At Completion (EAC)` = `Actual Costs to Date (Cost Ledger)` + `Open Commitments (Commitment Ledger)` + `Estimate to Complete (Manual QS adjustment or system projection)`
`Project Margin` = `Recognized Revenue` - `EAC`

## 6. Edge Cases & Exceptions

- **EC-001: Unbudgeted Emergency Works:** Sometimes site emergencies require immediate material purchase.
  - *Handling:* System allows creation of a generic 'Contingency' BOQ node. Costs hit this node but flag red on the Executive Dashboard until a formal Variation Order is approved.
- **EC-002: Exchange Rate Fluctuations:** For imported materials (e.g., steel from China).
  - *Handling:* Commitments are booked at the spot rate. Costs are booked at the actual realization rate. The variance is posted to a specific `Forex Variance` general ledger account, not directly to the BOQ line, to keep project efficiency metrics pure.

## 7. Integration Points

1. **KRA eTIMS (External):** API integration for real-time validation of supplier invoices and generation of client tax invoices.
2. **Banking/Payment Gateways (External):** Generation of EFT/RTGS files for approved payment batches (e.g., M-Pesa B2B API, Standard Chartered S2B).
3. **HR/Payroll System (Internal):** Ingestion of labor costs for distribution into the Cost Ledger.
4. **General Ledger / ERP Core (Internal):** While this architecture tracks *project* finances, aggregated totals must sync daily to the corporate Trial Balance.
