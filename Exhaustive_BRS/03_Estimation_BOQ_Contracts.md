# Business Requirements Specification: Estimation, BOQ & Contracts (Module 03)

## 1. Business Context & Objectives

### 1.1 Business Context
In the Kenyan and East African construction industry, accurate estimation and stringent contract management form the bedrock of project profitability. The estimation process heavily relies on the Standard Method of Measurement of Building Works for East Africa (EA SMM 2nd Edition) for BOQ preparation. Post-award, managing the contractual parameters as dictated by the Joint Building Council (JBC) Kenya or FIDIC (Fédération Internationale Des Ingénieurs-Conseils) conditions of contract is critical for risk mitigation, cash flow management, and project execution.

### 1.2 Business Objectives
*   **Standardized Measurement:** Ensure all BOQ items adhere strictly to the EA SMM (2nd Edition) coding and unit structures.
*   **Granular Rate Build-Up:** Achieve transparent, drill-down capabilities for unit rates across Labour, Material, Equipment, Subcontractor, and Overhead components (LMEs).
*   **Dynamic Contract Parameterization:** Automate compliance with JBC/FIDIC terms, specifically regarding Retention Funds (e.g., 10% limit, 5% max, release at PC and Final Certificate), Defects Liability Period (DLP - usually 6 months), and Advance Payment Guarantees (APG).
*   **Integration with Execution:** Seamlessly transition awarded BOQs into project baselines and procurement schedules.

## 2. Process Models

### 2.1 Estimation & Rate Build-Up Workflow
```mermaid
flowchart TD
    A[Import/Create BOQ Outline] --> B{Adheres to EA SMM 2nd Ed?}
    B -- No --> C[Map to EA SMM Codes]
    B -- Yes --> D[Define Resource Build-Ups]
    C --> D
    D --> E[Assign Base Costs to LMEs]
    E --> F[Apply Markups & Overheads]
    F --> G[Generate Final Unit Rate]
    G --> H[Internal Review & Approval]
    H --> I[Generate Tender Document]
```

### 2.2 Contract Award & Parameter Setup
```mermaid
flowchart TD
    A[Contract Awarded] --> B[Initialize Contract Module]
    B --> C{Contract Type?}
    C -- JBC Kenya --> D[Set JBC Parameters]
    C -- FIDIC --> E[Set FIDIC Parameters]
    D --> F[Define Retention Limits %]
    E --> F
    F --> G[Define DLP Duration]
    G --> H[Register Advance Payment Guarantees]
    H --> I[Activate ContractBaseline]
```

## 3. Data Dictionary & Schema

### 3.1 BOQ Item Schema (EA SMM Compliant)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `boq_item_id` | UUID | PK, Not Null | Unique identifier for the BOQ line item. |
| `project_id` | UUID | FK, Not Null | Link to the Project module. |
| `ea_smm_code` | VARCHAR(15) | Required | e.g., 'F.2.1', 'G.4.a' mapping to EA SMM categories. |
| `element_group` | VARCHAR(50) | Required | E.g., 'Substructure', 'Superstructure'. |
| `description` | TEXT | Not Null | Full text description as per EA SMM rules. |
| `unit_of_measure` | VARCHAR(10) | Enum(m, m2, m3, nr, sum, t, kg, l) | Must conform to standard SI units in EA SMM. |
| `quantity` | DECIMAL(15,2) | >= 0 | Estimated or final remeasured quantity. |
| `base_rate` | DECIMAL(15,2) | >= 0 | Rate before overheads and profit (in KES). |
| `final_rate` | DECIMAL(15,2) | >= 0 | Rate including overheads and profit. |
| `total_amount` | DECIMAL(18,2) | Computed | `quantity` * `final_rate`. |

### 3.2 Rate Build-Up Schema

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `buildup_id` | UUID | PK, Not Null | Unique ID for the resource buildup. |
| `boq_item_id` | UUID | FK, Not Null | Link to specific BOQ item. |
| `resource_type` | VARCHAR(20) | Enum(Labour, Material, Equipment, Subcontract) | Category of resource. |
| `resource_code` | VARCHAR(30) | FK | Link to master resource catalog (e.g., 'MAT-CEM-001' for Bamburi Cement). |
| `usage_factor` | DECIMAL(10,4) | > 0 | Quantity of resource needed per unit of BOQ item. |
| `unit_cost` | DECIMAL(15,2) | >= 0 | Current market rate or contracted rate of resource (KES). |
| `wastage_pct` | DECIMAL(5,2) | 0.00 to 100.00 | Allowed wastage percentage (e.g., 5.00 for tiles). |

### 3.3 Contract Parameters Schema

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `contract_id` | UUID | PK, Not Null | Unique contract identifier. |
| `contract_type` | VARCHAR(20) | Enum(JBC, FIDIC_Red, FIDIC_Yellow, FIDIC_Silver, Subcontract) | Framework governing the project. |
| `contract_sum` | DECIMAL(20,2) | > 0 | Agreed total contract value (KES). |
| `retention_pct` | DECIMAL(5,2) | 0.00 to 20.00 | Percentage deducted per valuation (typically 10.00%). |
| `retention_limit_pct` | DECIMAL(5,2) | 0.00 to 10.00 | Max retention as % of Contract Sum (typically 5.00%). |
| `dlp_months` | INT | >= 0 | Defects Liability Period in months (usually 6). |
| `advance_payment_pct` | DECIMAL(5,2) | 0.00 to 100.00 | Advance payment percentage (e.g., 20.00%). |
| `advance_recovery_rule` | VARCHAR(50) | Required | e.g., 'Pro-rata against certified value'. |

## 4. Exhaustive Functional Requirements

### 4.1 BOQ & Estimation Management
*   **FR-EST-001 (EA SMM Validation):** The system MUST validate BOQ item codes and units of measure against the EA SMM (2nd Edition) master library.
*   **FR-EST-002 (Rate Build-Up Engine):** The system MUST allow defining a unit rate by aggregating components across Labour, Material, Equipment, and Subcontractor categories.
*   **FR-EST-003 (Dynamic Re-pricing):** The system MUST allow users to automatically update BOQ rates globally if the base unit cost of a resource (e.g., Grade 30 Concrete) changes in the Master Resource Catalog.
*   **FR-EST-004 (Preliminaries Calculation):** The system MUST support calculation of Preliminaries as either fixed sums, time-related charges (linked to project schedule duration), or value-related charges (percentage of total build cost).
*   **FR-EST-005 (Wastage Application):** The system MUST automatically calculate and append resource quantities based on user-defined wastage percentages before applying the unit cost.

### 4.2 Contract Parameterization
*   **FR-CNT-001 (JBC/FIDIC Template Selection):** The system MUST provide predefined templates for JBC 1999 Edition and FIDIC suites, populating standard default parameters (e.g., 10% retention, 5% limit).
*   **FR-CNT-002 (Retention Logic Definition):** The system MUST allow configuration of retention release criteria (e.g., 50% release upon Practical Completion Certificate, 50% upon Certificate of Making Good Defects).
*   **FR-CNT-003 (Advance Payment Guarantee Tracking):** The system MUST track APG expiry dates and block advance payment processing if the provided bank guarantee is expired or insufficient in value.
*   **FR-CNT-004 (Liquidated Damages Calculation):** The system MUST allow setting a daily/weekly rate for Liquidated and Ascertained Damages (LAD) and a maximum LAD limit (e.g., 10% of Contract Sum).

## 5. Business Rules & Algorithms

### 5.1 Final Unit Rate Calculation
For any BOQ item, the Final Unit Rate is calculated as:
1.  **Base Cost** = Σ ( (Resource Usage Factor * (1 + (Wastage % / 100))) * Resource Unit Cost ) for all linked resources.
2.  **Overhead Amount** = Base Cost * (Overhead % / 100)
3.  **Profit Amount** = Base Cost * (Profit % / 100)
4.  **Final Unit Rate** = Base Cost + Overhead Amount + Profit Amount

### 5.2 Retention Cap Calculation (JBC Standard)
*   **Deduction:** Valuation Amount * Retention Percentage (e.g., 10%).
*   **Limit Check:** If (Cumulative Retention + Current Deduction) > (Contract Sum * Retention Limit Percentage), then Current Deduction = (Contract Sum * Retention Limit Percentage) - Cumulative Retention.

### 5.3 Statutory Deductions (Kenya specific)
*   If the contract designates withholding tax (WHT), the system must apply a default rate of 3% for construction services rendered by resident companies, to be deducted from the net payment (exclusive of VAT) before certificate generation.
*   VAT must be computed at the prevailing rate (16%) on the Gross Valuation Amount minus Preliminaries where applicable per tax rules.

## 6. Edge Cases & Exceptions

*   **EC-EST-001 (Zero-Rate Items):** Certain BOQ items (e.g., Client-provided materials) may intentionally have a rate of 0.00 KES. The system must allow this and not flag it as an incomplete estimate, provided a specific 'Client Supply' flag is checked.
*   **EC-EST-002 (Prime Cost & Provisional Sums):** PC Sums and Provisional Sums cannot have rate build-ups. The system must enforce these as lump-sum entry fields only, with an optional field for builder's profit & attendance percentage.
*   **EC-CNT-001 (Negative Valuations):** If deductions (Retention + Advance Recovery + Materials on Site adjustments + LAD) exceed the certified work value for a period, the net payment becomes negative. The system must carry this negative balance forward to the next valuation certificate rather than generating a negative invoice.
*   **EC-CNT-002 (DLP Extension):** If major defects are discovered during the Defects Liability Period, the contract admin may extend the DLP. The system must allow overriding the `dlp_months` parameter post-Practical Completion with an audit log entry.

## 7. Integration Points

*   **Procurement Module:** Approved BOQ resource build-ups form the baseline Material Take-Off (MTO) limits for generating Purchase Requisitions.
*   **Finance & Accounting Module:** Contract Sum and Valuation data syncs to the General Ledger as Accounts Receivable (or Payable for subcontracts). Retention funds must map to specific Escrow/Retention holding accounts.
*   **Project Scheduling (Gantt):** Time-related preliminary costs map to the duration of summary tasks in the scheduling module.
*   **Master Data Management (MDM):** Relies on the central Resource/Item Catalog for up-to-date pricing of materials, equipment rates, and labor wages in KES.
