# SECTION 6: FUNCTIONAL REQUIREMENTS — COMMERCIAL & PROJECT MODULES

## 6.1 Module: CRM & Business Development (FR-CRM-xxx)

The CRM and Business Development module tracks the initial lifecycle of projects before they become active contracts, starting from opportunity identification through to tendering and award.

### 6.1.1 Opportunity Management Requirements

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-CRM-001** | The system MUST support opportunity registration capturing at minimum: Opportunity Name, Client, Project Type, Location, Estimated Value (KES), Source, Expected Tender Date, Submission Deadline, Estimated Duration, Probability of Win (%), and assigned BD Officer. | High |
| **FR-CRM-002** | The system MUST enforce a pipeline stage progression model: Identified → Evaluating → Tendering → Submitted → Awarded / Lost. | High |
| **FR-CRM-003** | The system MUST provide Win/Loss analysis reports categorized by project type, client, region, and BD officer, including reason codes for losses (e.g., Price, Capability, Relationship, Disqualified). | Medium |
| **FR-CRM-004** | The system MUST maintain a chronological log of client contacts, meetings, site visits, and correspondence against each opportunity. | Medium |
| **FR-CRM-005** | The system MUST support an "Opportunity-to-Tender" conversion process that locks the opportunity record and creates a draft Tender profile, inheriting all relevant metadata. | High |

### 6.1.2 Data Schema: Opportunity Profile

| Field Name | Data Type | Nullable | Description |
| :--- | :--- | :--- | :--- |
| `opportunity_id` | UUID | No | Primary Key |
| `opportunity_name` | VARCHAR(255) | No | Name of the prospective project |
| `client_id` | UUID | No | Foreign Key to Client Master |
| `project_type` | VARCHAR(50) | No | Enum: Civil, Building, Roads, Water, ME, Other |
| `location` | VARCHAR(255) | No | County or physical location |
| `estimated_value` | DECIMAL(18,2) | No | Estimated contract sum in KES |
| `source` | VARCHAR(100) | Yes | Origin (e.g., E-citizen, Newspaper, Referral) |
| `stage` | VARCHAR(50) | No | Enum: Identified, Evaluating, Tendering, Submitted, Awarded, Lost |
| `tender_date` | DATE | Yes | Expected date tender documents are released |
| `submission_deadline`| DATETIME | Yes | Absolute cutoff for bid submission |
| `est_duration_months`| INTEGER | Yes | Expected project duration |
| `probability_pct` | DECIMAL(5,2) | No | Win probability percentage (0-100) |
| `bd_officer_id` | UUID | No | FK to Employee Master |
| `loss_reason_code` | VARCHAR(50) | Yes | Enum required if stage = 'Lost' |

---

## 6.2 Module: Tender Management (FR-TND-xxx)

The Tender Management module oversees the complex process of bid preparation, ensuring all commercial, technical, and compliance requirements are met before submission.

### 6.2.1 Tender Lifecycle Requirements (14-Step Process)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-TND-001** | **Tender Initialization**: System MUST allow creation of a tender workspace linked to the CRM Opportunity. | High |
| **FR-TND-002** | **Document Register**: System MUST provide a secure repository for all received Tender Documents: ITT (Invitation to Tender), Drawings, Specifications, unpriced BOQ, Addenda, and Clarifications. | High |
| **FR-TND-003** | **Site Visit Tracking**: System MUST record mandatory site visit dates, assign attendees, and store site visit reports with photographic evidence. | High |
| **FR-TND-004** | **Clarification Management**: System MUST track Requests for Clarification (RFCs) sent to the client/consultant and log responses and resulting Addenda. | Medium |
| **FR-TND-005** | **BOQ Import**: System MUST support importing the unpriced BOQ from Excel/CSV templates into the Estimation module. | High |
| **FR-TND-006** | **Subcontractor/Vendor RFQ**: System MUST allow extraction of specific BOQ sections to generate RFQs to specialist subcontractors and suppliers. | High |
| **FR-TND-007** | **Estimating Integration**: System MUST link to the Estimation module (Section 6.3) for rate build-up and pricing. | High |
| **FR-TND-008** | **Tender Cost Tracking**: System MUST track internal costs incurred during the bid process (e.g., site visit travel, printing, bid bond fees) against a specific Tender Cost Code. | Medium |
| **FR-TND-009** | **Bid Bond Management**: System MUST track Bid Bond requests, issuance details (Bank/Insurance Co, Amount, Validity Period), and facilitate bond release tracking post-award. | High |
| **FR-TND-010** | **Commercial Review**: System MUST enforce a documented commercial review highlighting margin, cash flow forecast, and financial risks. | High |
| **FR-TND-011** | **Technical Review**: System MUST enforce a documented technical review detailing methodology, preliminary schedule, and resource availability. | High |
| **FR-TND-012** | **Go/No-Go Decision**: System MUST enforce a mandatory Go/No-Go approval gate by senior management before final bid printing and submission. | High |
| **FR-TND-013** | **Bid Submission Log**: System MUST record submission details: Courier/Submitter name, date, time, receipt number, and physical/digital portal confirmation. | High |
| **FR-TND-014** | **Competitor Tracking**: System MUST capture bid opening results (read-out prices of competitors) to update the market intelligence database. | Medium |

---

## 6.3 Module: Estimation & BOQ (FR-EST-xxx)

### 6.3.1 BOQ Structure and Pricing Rules

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-EST-001** | The system MUST support BOQ structuring strictly aligned with the Standard Method of Measurement of Building Works for East Africa (SMM 2nd Edition 2008). | High |
| **FR-EST-002** | The system MUST support hierarchical BOQ sections including at minimum: Preliminaries, Earthworks, Concrete Work, Reinforcement, Masonry, Carpentry & Joinery, Roofing, Finishes, Doors & Windows, Plumbing, Electrical, and External Works. | High |
| **FR-EST-003** | The system MUST enforce the following fields for every standard BOQ item: Item Number, Description, Unit of Measure, Quantity, Rate, and Amount. | High |
| **FR-EST-004** | The system MUST compute the `Rate` using a detailed Rate Build-up (First Principles) incorporating: Labour component + Material component + Equipment/Plant component + Subcontract component + Overheads & Profit (OH&P) markup %. | High |
| **FR-EST-005** | The system MUST maintain a central Resource Library containing base rates for Labour (by trade), Materials (prices indexed by region/supplier), and Plant (internal hire rates vs external hire rates). | High |
| **FR-EST-006** | The system MUST provide an Estimate vs. Contract BOQ reconciliation report when an awarded tender transitions into an active project. | High |
| **FR-EST-007** | The system MUST provide robust error handling for BOQ imports from Excel/CSV, validating unit of measure standards against SMM guidelines and flagging anomalous characters. | High |

### 6.3.2 Business Rules for Estimation
- **Unit of Measure Standards**: Must adhere to strict enumerations (e.g., SM, CM, LM, NO, KG, TON, ITEM, PROV SUM, PRIME COST). Free-text units are rejected.
- **Rounding Rules**: Final BOQ item amounts must round to the nearest whole KES. Internal rate calculations retain 4 decimal places.
- **Escalation Factors**: System must allow a global or section-specific inflation/escalation factor for multi-year projects (e.g., +5% per annum on material rates).

### 6.3.3 Data Schema: BOQ Item

| Field Name | Data Type | Nullable | Description |
| :--- | :--- | :--- | :--- |
| `boq_item_id` | UUID | No | Primary Key |
| `tender_id` | UUID | No | FK to Tender |
| `section_code` | VARCHAR(20) | No | Hierarchical section (e.g., 'E.01') |
| `item_number` | VARCHAR(20) | No | Item reference (e.g., 'A', 'B', '1.1') |
| `description` | TEXT | No | Full specification text |
| `uom` | VARCHAR(10) | No | Unit of Measure |
| `quantity` | DECIMAL(18,4) | No | Estimated/Measured quantity |
| `labour_rate` | DECIMAL(18,4) | No | Default 0.00 |
| `material_rate` | DECIMAL(18,4) | No | Default 0.00 |
| `plant_rate` | DECIMAL(18,4) | No | Default 0.00 |
| `subcontract_rate`| DECIMAL(18,4) | No | Default 0.00 |
| `oh_profit_pct` | DECIMAL(5,2) | No | Markup percentage applied |
| `composite_rate` | DECIMAL(18,4) | No | Sum of cost rates + OH&P |
| `total_amount` | DECIMAL(18,2) | No | `quantity` * `composite_rate` |
| `is_prov_sum` | BOOLEAN | No | Flag for Provisional Sums |

---

## 6.4 Module: Contract Management (FR-CTR-xxx)

### 6.4.1 Contract Administration Requirements

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-CTR-001** | The system MUST automatically generate a Contract Profile upon the "Awarded" status of a Tender, copying the final negotiated BOQ. | High |
| **FR-CTR-002** | The system MUST rigorously track Contract Value evolution: Original Contract Sum → Approved Variations → Current Contract Value → Pending Variations → Forecast Final Contract Value. | High |
| **FR-CTR-003** | The system MUST support standard contract forms (JBC, FIDIC Red/Yellow/Silver, PPRA) and dynamically expose fields relevant to the selected type (e.g., FIDIC Particular Conditions clauses). | High |
| **FR-CTR-004** | The system MUST enforce standard Kenyan retention rules: typically 10% retention per interim certificate, capped at 5% of the total contract sum. It must manage the phased release: 50% at Practical Completion (PC) and 50% after the Defects Liability Period (DLP). | High |
| **FR-CTR-005** | The system MUST track Advance Payments received and enforce the contractual recovery mechanism (e.g., amortized deduction from certificates starting when progress hits 10%, fully recovered by 80%). | High |
| **FR-CTR-006** | The system MUST maintain a register for Performance Bonds (typically 10% of contract sum) and Insurances (CAR, WIBA, Third Party), triggering alerts 30 days before expiry. | High |
| **FR-CTR-007** | The system MUST compute Liquidated Ascertained Damages (LADs) if actual completion exceeds the contractual/extended completion date, based on the per-day/per-week rate stipulated in the contract. | High |
| **FR-CTR-008** | The system MUST track approved Extensions of Time (EOT), updating the revised completion date and consequently recalculating the LAD exposure window. | High |
| **FR-CTR-009** | The system MUST track the Defects Liability Period (DLP) (typically 6 months) starting from the Practical Completion date, and notify the QS to prepare the final retention release. | High |
| **FR-CTR-010** | The system MUST support the preparation of the Final Account, consolidating all final measurements, variations, dayworks, and claims. | High |

### 6.4.2 Data Schema: Contract Profile

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `contract_id` | UUID | Primary Key |
| `tender_id` | UUID | FK to Tender |
| `client_id` | UUID | FK to Client |
| `contract_number` | VARCHAR(50) | Official contract reference |
| `contract_title` | VARCHAR(255) | Name of works |
| `contract_type` | VARCHAR(50) | Enum: JBC, FIDIC_RED, FIDIC_YELLOW, PPRA |
| `original_sum` | DECIMAL(18,2) | Initial awarded value |
| `current_sum` | DECIMAL(18,2) | Original + Approved Variations |
| `commencement_date`| DATE | Start date |
| `original_completion`| DATE | Initial end date |
| `revised_completion`| DATE | Adjusted for EOT |
| `dlp_months` | INTEGER | Defects Liability Period duration |
| `retention_pct` | DECIMAL(5,2) | Per-cert retention (e.g., 10.00) |
| `retention_cap_pct`| DECIMAL(5,2) | Max retention cap (e.g., 5.00) |
| `advance_pmt_pct` | DECIMAL(5,2) | Advance payment % |
| `advance_recovery_rule`| VARCHAR(255) | Rules for deduction |
| `lad_rate_per_day` | DECIMAL(18,2) | Liquidated damages rate |
| `performance_bond_ref`| VARCHAR(100) | Bond reference |
| `bond_expiry_date` | DATE | Bond valid until |
| `car_insurance_ref`| VARCHAR(100) | Contractors All Risk ref |
| `wiba_ref` | VARCHAR(100) | WIBA policy ref |
| `status` | VARCHAR(50) | Enum: Active, Suspended, In_DLP, Closed |

---

## 6.5 Module: Project Management (FR-PRJ-xxx)

### 6.5.1 Project Setup and Execution

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-PRJ-001** | The system MUST provision a Project Workspace immediately upon contract activation, assigning a unique Project Code. | High |
| **FR-PRJ-002** | The system MUST mandate budget allocation breaking down the Contract Sum into Cost Codes and Cost Types (Labour, Material, Plant, Subcontract, Overhead). | High |
| **FR-PRJ-004** | The system MUST provide scheduling capabilities linking activities, milestones, and dependencies (Finish-to-Start, Start-to-Start). It must track Planned vs. Actual dates and compute % Complete per activity. | High |
| **FR-PRJ-005** | The system MUST support resource planning, allowing the PM to forecast labour histograms and major plant requirements over the project timeline. | Medium |
| **FR-PRJ-006** | The system MUST allow assignment of a Project Team (PM, QS, Site Agent, Foremen) and enforce Role-Based Access Control (RBAC) scoped to that specific project. | High |
| **FR-PRJ-007** | The system MUST include a Project Documents Register categorizing correspondence, drawings, meeting minutes, and QA/QC checklists. | High |
| **FR-PRJ-008** | The system MUST maintain a Project Risk Register capturing Risk Event, Probability, Impact (Cost/Time), Mitigation Strategy, and Owner. | Medium |

### 6.5.2 Business Rules
- **Budget Integrity**: Budget allocation across cost codes cannot be set below zero. The sum of cost budgets + margin must equal the Current Contract Value.
- **Budget Revisions**: Any changes to the baseline budget require a formal authorization workflow (PM → Commercial Manager).

### 6.5.3 Example: Budget Allocation Table

| Cost Code | Description | Cost Type | Budget Qty | UOM | Unit Cost (KES) | Total Budget (KES) |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| 03-100 | Mass Concrete | Material | 500.00 | CM | 12,000.00 | 6,000,000.00 |
| 03-100 | Mass Concrete | Labour | 500.00 | CM | 2,500.00 | 1,250,000.00 |
| 04-200 | Blockwork | Material | 1200.00 | SM | 1,100.00 | 1,320,000.00 |
| 04-200 | Blockwork | Subcontract | 1200.00 | SM | 450.00 | 540,000.00 |

---

## 6.6 Module: Variations & Claims (FR-VAR-xxx, FR-CLM-xxx)

### 6.6.1 Variations Management (FR-VAR-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-VAR-001** | The system MUST allow site teams to log "Potential Variations" (Early Warnings) as soon as scope changes or verbal instructions are identified. | High |
| **FR-VAR-002** | The system MUST enforce the variation lifecycle states: Potential → Pending Submission → Submitted → Under Review → Approved → Rejected → Executed. | High |
| **FR-VAR-003** | The system MUST strictly partition variation values: Only 'Approved' variations affect the Current Contract Value and allowable billing. 'Submitted' variations only affect the Forecast Final Value. | High |
| **FR-VAR-004** | The system MUST facilitate a variation cost estimate workflow, pulling current material, labour, and plant rates from the estimation library to price the changed scope. | High |
| **FR-VAR-005** | The system MUST generate a consolidated Variation Document Pack containing the formal Site Instruction, revised drawings, detailed cost estimate, and client approval signature block. | High |
| **FR-VAR-006** | Upon Variation approval, the system MUST automatically inject the new variation items into the active Project BOQ and update the baseline budget accordingly. | High |
| **FR-VAR-007** | The system MUST link approved variations to the QS Progress Measurement module to allow billing in the subsequent Interim Payment Certificate. | High |
| **FR-VAR-008** | The system MUST generate a dynamic Variation Register Report detailing reference numbers, description, submitted value, approved value, and status. | High |
| **FR-VAR-009** | The system MUST accurately process Negative Variations (Omissions), reducing the contract value and adjusting related overhead recovery expectations. | High |

### 6.6.2 Claims Management (FR-CLM-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-CLM-001** | The system MUST track Extension of Time (EOT) claims, capturing delay events, critical path impact (via schedule integration), and requested days. | High |
| **FR-CLM-002** | The system MUST process Disruption and Prolongation claims, tracking unrecovered overheads and idle resource costs due to client-caused delays. | High |
| **FR-CLM-003** | The system MUST handle Acceleration claims where the contractor incurs premium costs (overtime, extra plant) to recover lost time per client instruction. | Medium |
| **FR-CLM-004** | The system MUST log claims for Unforeseen Site Conditions (e.g., unexpected rock during excavation), tying them to geological reports and daily site diaries. | High |
| **FR-CLM-005** | The system MUST mandate digital Claims Evidence Management, enforcing the attachment of time-stamped photos, relevant RFIs, signed daily reports, and official correspondence. | High |
| **FR-CLM-006** | The system MUST maintain a Claims Status Register tracking preparation, submission, negotiation, and settlement values. | High |

### 6.6.3 Data Schema: Variations

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `variation_id` | UUID | Primary Key |
| `project_id` | UUID | FK to Project |
| `variation_no` | VARCHAR(20) | Sequential reference (e.g., VO-001) |
| `title` | VARCHAR(255) | Brief description of change |
| `instruction_ref`| VARCHAR(100) | Architect/Engineer instruction number |
| `date_identified`| DATE | Date change was noticed |
| `date_submitted` | DATE | Date costed proposal sent to client |
| `date_approved` | DATE | Date formally approved |
| `submitted_value`| DECIMAL(18,2) | Value proposed by contractor |
| `approved_value` | DECIMAL(18,2) | Final negotiated value |
| `eot_days_claimed`| INTEGER | Delay days requested |
| `eot_days_approved`| INTEGER | Delay days granted |
| `status` | VARCHAR(50) | Potential, Submitted, Approved, Rejected |

---

## 6.7 Module: Progress Measurement & QS (FR-QS-xxx)

### 6.7.1 Measurement and Valuation Rules

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-QS-001** | The system MUST facilitate Joint Measurement workflows, allowing printout of measurement sheets for physical sign-off by the Consultant QS. | High |
| **FR-QS-002** | The system MUST enable progress entry at the BOQ item level, displaying: Contract Qty, Previous Cumulative Qty, Current Period Qty, New Cumulative Qty, Remaining Balance, and % Complete. | High |
| **FR-QS-003** | The system MUST support valuation of Materials on Site (MOS), allowing the QS to enter quantities of unfixed materials (e.g., steel, cement) and apply a percentage valuation (typically 80% of invoice value). | High |
| **FR-QS-004** | The system MUST compute the Gross Valuation automatically: Gross Valuation = Cumulative Value of Work Executed + Value of Materials on Site + Value of Executed Approved Variations. | High |
| **FR-QS-005** | The system MUST execute the standard Interim Payment Certificate (IPC) computation logic (detailed below). | High |
| **FR-QS-006** | The system MUST generate IPC documents formatted to comply with standard JBC or FIDIC templates, including cover sheets and detailed backing sheets. | High |
| **FR-QS-007** | The system MUST support the Final Measurement and Final Account process, locking further interim certificates and reconciling all retention, claims, and final adjusted quantities. | High |

### 6.7.2 IPC Computation Algorithm & Example (FR-QS-005 & FR-QS-008)

**Standard IPC Algorithm:**
1. Determine **Gross Valuation** (Work Done + MOS)
2. Less: **Retention** (Calculated as X% of Work Done, checked against maximum cap)
3. Less: **Advance Recovery** (Amortized based on contract rules)
4. Less: **Previous Certified Amount** (Cumulative Net from IPC #N-1)
5. Equals: **Net Amount for this Certificate (before Tax)**
6. Add: **VAT** (16% standard rate in Kenya)
7. Less: **WHT** (Withholding Tax at 3% if applicable for specific entity types)
8. Equals: **Net Certified Amount Payable**

**Worked Example (KES):**
- Contract Sum: 50,000,000
- Retention Terms: 10%, capped at 5% of Contract Sum (Max Retention = 2,500,000)
- Current Gross Valuation (Cumulative): 5,000,000
- Previous Certified Gross: 0 (This is IPC No. 1)

*Calculation:*
- Gross Valuation: 5,000,000
- Less Retention (10% of 5M): (500,000)
- Net Valuation: 4,500,000
- Less Previous Net: (0)
- Net Amount for this Period: 4,500,000
- Add VAT (16% of 4.5M): 720,000
- **Gross Invoice Amount to Client**: **5,220,000 KES**
*(Note: WHT of 3% on the 4.5M = 135,000 KES may be withheld by the client upon payment).*

---

## 6.8 Module: Client Billing & Revenue (FR-BIL-xxx)

### 6.8.1 Billing and AR Lifecycle

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-BIL-001** | The system MUST generate a formal Tax Invoice automatically upon the locking/approval of a certified IPC. | High |
| **FR-BIL-002** | The system MUST integrate with the KRA eTIMS API to transmit the invoice payload and receive a valid QR code and Control Number before PDF generation. | High |
| **FR-BIL-003** | Invoices MUST delineate specific line items: Value of Work Certified, VAT amount, and explicitly state any statutory WHT deduction references. | High |
| **FR-BIL-004** | The system MUST support the generation of eTIMS-compliant Credit Notes linked to specific invoices in the event of certification reversal or arithmetic errors. | High |
| **FR-BIL-005** | The system MUST support Milestone Billing for EPC/Turnkey contracts where progress is not BOQ-based but tied to deliverables (e.g., 20% on Foundation, 30% on Roof). | High |
| **FR-BIL-006** | The system MUST handle Advance Billing, issuing an invoice for the advance payment and tracking its unearned liability status until amortized. | High |
| **FR-BIL-007** | The system MUST generate an Accounts Receivable (AR) Aging report categorized by client: Current, 30 Days, 60 Days, 90 Days, and >90 Days. | High |
| **FR-BIL-008** | The system MUST maintain a dedicated Retention Receivable Ledger, separating unbilled retention balances from current trade AR. | High |
| **FR-BIL-009** | The system MUST accommodate WHVAT (Withholding VAT) adjustments. When designated clients (e.g., Govt entities) withhold 2% of the VAT, the system must properly account for the 14% received in cash and 2% as a tax credit asset. | High |

### 6.8.2 Revenue Recognition Rules
In accordance with IFRS 15, revenue is recognized over time using the **Percentage of Completion (PoC)** method. Progress is measured either by input method (costs incurred to date / estimated total costs) or output method (certified value of work done). The system must decouple *Billing* (Invoicing) from *Revenue Recognition* (P&L impact), handling under/over-billing accruals automatically (Detailed in Section 9.2).

---

## 6.9 Module: Subcontractor Management (FR-SUB-xxx)

### 6.9.1 Subcontract Lifecycle

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-SUB-001** | The system MUST enforce Subcontractor Prequalification, validating NCA category, Tax Compliance Certificate (TCC), Insurance cover, and reference checks. | High |
| **FR-SUB-002** | The system MUST validate the subcontractor's NCA category against the proposed subcontract value (e.g., NCA 8 cannot be awarded a 100M KES structural steel package). | High |
| **FR-SUB-003** | The system MUST manage Subcontract Creation, defining the exact scope, specific BOQ items, negotiated rates, retention percentage, and advance payment terms. | High |
| **FR-SUB-004** | The system MUST register Subcontractor Commitments in the project ledger immediately upon contract signature, reserving budget. | High |
| **FR-SUB-005** | The system MUST facilitate a Subcontractor Valuation workflow, allowing the Subcontractor to submit applications and the Main Contractor QS to assess and certify the actual work done. | High |
| **FR-SUB-006** | The system MUST compute Subcontractor Payment Certificates executing the formula defined in the business rules below. | High |
| **FR-SUB-007** | The system MUST maintain a Subcontractor Retention Ledger (a liability), strictly segregated from Client Retention (an asset). | High |
| **FR-SUB-008** | The system MUST generate standard Withholding Tax (WHT) certificates (or data for iTax upload) for subcontractor deductions. | High |
| **FR-SUB-009** | The system MUST apply a 20% Non-Resident WHT rate if the subcontractor is classified as a foreign entity under Kenyan tax law, overriding the standard 3%. | High |
| **FR-SUB-010** | The system MUST enforce a Compliance Lock: If a subcontractor's TCC or Insurance expires, the system must block the generation of payment certificates until updated documents are uploaded. | High |

### 6.9.2 Payment Certificate Computation & Example (FR-SUB-006)

**Computation Formula:**
1. Gross Work Done to Date
2. Less: Retention (e.g., 10%, capped at 5% of subcontract sum)
3. Less: Advance Recovery
4. Less: Contra Charges (e.g., Materials/Fuel supplied by main contractor, cleanup costs)
5. Equals: Net Gross Payable
6. Less: WHT (3% of Net Gross Payable for residents)
7. Less: Previous Certified Amounts
8. Equals: Net Amount Payable this period

**Worked Example (KES):**
- Subcontract Sum: 10,000,000
- Work Done to Date: 2,000,000
- Retention: 10%
- Main Contractor supplied cement worth: 100,000
- Previous Certified: 0

*Calculation:*
- Gross Work Done: 2,000,000
- Less Retention (10%): (200,000)
- Less Contra Charge (Cement): (100,000)
- Subtotal: 1,700,000
- Less WHT (3% of 1.7M): (51,000)
- **Net Payable to Subcontractor**: **1,649,000 KES**

### 6.9.3 Data Schema: Subcontracts & Certificates

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `subcontract_id` | UUID | Primary Key |
| `project_id` | UUID | FK to Project |
| `vendor_id` | UUID | FK to Supplier/Vendor Master |
| `sc_number` | VARCHAR(50) | Official reference |
| `sc_value` | DECIMAL(18,2) | Total subcontract sum |
| `retention_pct` | DECIMAL(5,2) | Retention rate |
| `wht_rate` | DECIMAL(5,2) | 3.00 (Resident) or 20.00 (Non-Res) |
| `tcc_expiry_date` | DATE | Tax Compliance Expiry |
| `nca_category` | VARCHAR(10) | E.g., 'NCA4' |

*Note: Application and Certificate tables will parallel the IPC structure, linking to Subcontract ID.*

---

## 6.10 Module: Document & RFI Management (FR-DOC-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-DOC-001** | The system MUST provide a central Document Register with strict version control, ensuring older revisions are archived but retained for audit. | High |
| **FR-DOC-002** | The system MUST enforce Drawing Supersession rules: For any given Drawing Number, only one version can be flagged as "CURRENT/FOR CONSTRUCTION", alerting users if they open an outdated revision. | High |
| **FR-DOC-003** | The system MUST manage the full Request for Information (RFI) lifecycle: Creation by site team, routing to Consultant/Engineer, response tracking, and closure. | High |
| **FR-DOC-004** | The system MUST allow an RFI to be directly converted or linked to a Potential Variation if the consultant's response alters the original scope. | High |
| **FR-DOC-005** | The system MUST digitize Site Instructions (SI) received from the Architect/Engineer, logging date of receipt and assigning an internal action owner. | High |
| **FR-DOC-006** | The system MUST manage Submittals (shop drawings, material samples, method statements), tracking submission dates, review cycles, and approval status (Approved, Approved with Comments, Rejected). | High |
| **FR-DOC-007** | The system MUST enforce Document Access Control; e.g., commercial pricing documents must be invisible to standard site foremen. | High |
| **FR-DOC-008** | The system MUST ensure data retention for a minimum of 7 years post-project closure to comply with the Kenyan Companies Act and KRA audit requirements. | High |

---

# SECTION 7: FUNCTIONAL REQUIREMENTS — SUPPLY CHAIN MODULES

## 7.1 Module: Procurement (FR-PRC-xxx)

The procurement module controls the spend lifecycle, ensuring budget compliance, competitive sourcing, and prevention of fraudulent payouts.

### 7.1.1 Procurement Lifecycle Requirements

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-PRC-001** | **Supplier Master**: System MUST maintain a unified vendor database capturing KRA PIN, VAT Number, NCA Registration (if applicable), and track TCC expiry dates. | High |
| **FR-PRC-002** | **Purchase Requisition (PR)**: System MUST allow site/office users to raise PRs specifying requested items, quantities, required dates, and target project. | High |
| **FR-PRC-003** | **PR Budget Check**: System MUST automatically validate PRs against the Project Budget (Cost Code). PRs exceeding the remaining budget MUST be hard-stopped or routed for exception approval. | High |
| **FR-PRC-004** | **RFQ Generation**: Procurement team MUST be able to bundle approved PR items into a Request for Quotation (RFQ) sent to multiple vendors. | High |
| **FR-PRC-005** | **Quotation Comparison Matrix**: System MUST generate a side-by-side bid tabulation evaluating unit prices, payment terms, and delivery lead times to justify vendor selection. | High |
| **FR-PRC-006** | **Purchase Order (PO) Creation**: System MUST convert awarded RFQs/PRs into formal POs, generating a PDF with company terms and conditions. | High |
| **FR-PRC-007** | **Commitment Registration**: Upon PO approval, the system MUST immediately record a financial commitment, deducting the PO value from available project budget. | High |
| **FR-PRC-008** | **PO Approval Tiers (Automated Routing)**: System MUST enforce dynamic approval hierarchies: < KES 100K: PM; KES 100K-500K: Procurement Manager; KES 500K-2M: Finance Manager; > KES 2M: MD. | High |
| **FR-PRC-009** | **GRN Creation**: System MUST allow storekeepers to record Good Receipt Notes (GRN) against specific POs upon physical delivery. | High |
| **FR-PRC-010** | **Tolerance Controls**: System MUST enforce quantity receipt tolerances (e.g., maximum 5% over-delivery allowed without PO amendment). | High |
| **FR-PRC-011** | **Partial Deliveries**: System MUST track partial receipts, keeping the PO open and calculating the remaining backorder balance. | High |
| **FR-PRC-012** | **Damaged Goods Quarantine**: System MUST allow storekeepers to flag items as damaged/rejected upon receipt, moving them to a logical 'Quarantine' location pending supplier return. | Medium |
| **FR-PRC-013** | **Supplier Invoice Entry**: System MUST allow AP clerks to input supplier invoices, capturing Invoice Number, Date, eTIMS Control Number, and Amount. | High |
| **FR-PRC-014** | **Three-Way Matching**: System MUST enforce a strict three-way match: PO Qty/Price = GRN Qty = Invoice Qty/Price. Variances halt payment processing. | High |
| **FR-PRC-015** | **Payment Scheduling**: System MUST use vendor payment terms (e.g., Net 30, 60) to auto-schedule the approved invoice in the AP aging run. | High |
| **FR-PRC-016** | **Duplicate Invoice Control**: System MUST strictly reject entry of the same supplier invoice number for the same vendor. | High |
| **FR-PRC-017** | **Bank Change Approvals**: System MUST trigger a dual-authorization workflow if a vendor's bank account details are modified (Fraud Control). | High |
| **FR-PRC-018** | **Unapproved Vendor Lock**: System MUST prevent PO creation or invoice processing for vendors not marked as 'Active & Approved' in the Supplier Master. | High |
| **FR-PRC-019** | **eProcurement Portal (Optional)**: System SHOULD provide a portal for vendors to submit quotes and view POs/Payment status directly. | Low |
| **FR-PRC-020** | **Procurement Lead Time Tracking**: System MUST track SLA metrics (PR to PO time, PO to Delivery time) for supplier performance evaluation. | Medium |

### 7.1.2 Data Schema: Procurement Documents

**Purchase Order (Header & Lines)**

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `po_id` | UUID | Primary Key |
| `po_number` | VARCHAR(50) | Official PO reference |
| `vendor_id` | UUID | FK to Supplier Master |
| `project_id` | UUID | FK to Project |
| `total_value` | DECIMAL(18,2) | Total PO sum |
| `status` | VARCHAR(30) | Draft, Pending_App, Approved, Closed |
| `po_line_id` | UUID | Line PK |
| `item_code` | VARCHAR(50) | Material identifier |
| `qty_ordered` | DECIMAL(12,2) | Ordered amount |
| `unit_price` | DECIMAL(18,2) | Agreed rate |
| `cost_code` | VARCHAR(50) | Budget allocation code |

**Good Receipt Note (GRN)**

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `grn_id` | UUID | Primary Key |
| `po_id` | UUID | FK to PO |
| `delivery_note_ref`| VARCHAR(100) | Supplier delivery paperwork ref |
| `receipt_date` | DATE | Physical arrival date |
| `received_by` | UUID | FK to Employee (Storekeeper) |
| `item_code` | VARCHAR(50) | Material identifier |
| `qty_received` | DECIMAL(12,2) | Accepted amount |
| `qty_rejected` | DECIMAL(12,2) | Damaged/wrong spec amount |

---

## 7.2 Module: Inventory & Materials (FR-INV-xxx)

### 7.2.1 Material Handling and Costing

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-INV-001** | The system MUST support multi-location inventory mapping: Main Yard/Central Store, dedicated Project Stores, temporary Site Stores, and In-Transit locations. | High |
| **FR-INV-002** | The system MUST process Material Issues to projects. Upon issue, the system must automatically execute an accounting journal: Dr Project WIP/Cost, Cr Inventory. | High |
| **FR-INV-003** | The system MUST track Material Transfers between sites (e.g., moving surplus steel from Project A to Project B), properly reallocating costs between the respective project ledgers. | High |
| **FR-INV-004** | The system MUST support periodic Stock Counts (cycle counts) and record variance adjustments with required management approval for write-offs. | High |
| **FR-INV-005** | The system MUST calculate inventory valuation using the **Moving Average Price (MAP)** method. Formula: MAP = (Total Value of Existing Stock + Total Value of New Receipt) / (Total Qty of Existing Stock + New Qty Received). | High |
| **FR-INV-006** | The system MUST generate a Consumption Variance report comparing Theoretical BOQ Quantity (based on % complete of works) against Actual Materials Issued to site, highlighting wastage. | High |
| **FR-INV-007** | The system MUST support Minimum Stock Level thresholds per item/location and trigger automated Reorder Alerts to procurement when breached. | Medium |
| **FR-INV-008** | The system MUST support Batch Tracking for critical structural materials (e.g., cement batches, structural steel mill certificates) to ensure QA/QC traceability in case of structural failure. | High |

### 7.2.2 Data Schema: Inventory Balances & Movements

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `stock_id` | UUID | Primary Key |
| `location_id` | UUID | FK to Site/Store location |
| `item_code` | VARCHAR(50) | Material identifier |
| `qty_on_hand` | DECIMAL(12,2) | Physical available balance |
| `qty_committed` | DECIMAL(12,2) | Reserved for specific works |
| `map_value` | DECIMAL(18,4) | Current Moving Average Price |
| `batch_number` | VARCHAR(100) | Traceability lot (if applicable) |

---

# SECTION 8: FUNCTIONAL REQUIREMENTS — WORKFORCE MODULES

## 8.1 Module: Labour & Payroll (FR-LAB-xxx, FR-PAY-xxx)

The construction industry relies heavily on a mix of permanent staff and casual daily-wage labour. The payroll module must handle complex statutory deductions under Kenyan law precisely.

### 8.1.1 Labour Management (FR-LAB)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-LAB-001** | **Employee Master**: System MUST maintain records containing: `employee_id`, `national_id`, `kra_pin`, `nssf_no`, `shif_no`, `employment_type` (Permanent/Casual/Contract), `basic_salary`, `daily_rate`, and `bank_details`/M-Pesa number. | High |
| **FR-LAB-002** | **Attendance Integration**: System MUST support bulk attendance entry and integrate with biometric or mobile time-tracking devices deployed at project sites. | High |
| **FR-LAB-003** | **Timesheet Allocation**: System MUST allocate labour hours across different Project Cost Codes (e.g., John Doe worked 4 hrs on Formwork, 4 hrs on Concrete pouring) for accurate job costing. | High |
| **FR-LAB-004** | **Overtime Rules**: System MUST automatically compute OT premiums based on standard Kenyan practice: 1.5x normal rate for weekdays/Saturdays, 2.0x normal rate for Sundays and gazetted Public Holidays. | High |
| **FR-LAB-005** | **Labour Cost Posting**: System MUST post the gross labour cost (inclusive of employer statutory contributions) directly to the respective project cost ledger. | High |

### 8.1.2 Payroll Statutory Computation Algorithms (FR-PAY)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-PAY-001** | The system MUST compute **Gross Pay** = Basic Salary + Allowances (House, Commute, Site) + Overtime + Bonuses. | High |
| **FR-PAY-002** | **NSSF Computation**: System MUST execute the Tier I and Tier II NSSF deduction logic as per the NSSF Act 2013 (updated limits).<br><br>*Example (Gross KES 50,000):*<br>- Tier I = 6% of lower limit (KES 8,000) = KES 480<br>- Tier II = 6% of (Gross up to KES 36,000 - Tier I limit 8,000) = 6% of KES 28,000 = KES 1,680.<br>- Total Employee NSSF = KES 2,160. Employer matches KES 2,160. | High |
| **FR-PAY-003** | **SHIF Computation**: System MUST compute the Social Health Insurance Fund (SHIF) deduction at 2.75% of Gross Pay (No cap).<br><br>*Example (Gross KES 50,000):*<br>- SHIF = 2.75% × 50,000 = KES 1,375. | High |
| **FR-PAY-004** | **Affordable Housing Levy (AHL)**: System MUST compute AHL at 1.5% of Gross Pay.<br><br>*Example (Gross KES 50,000):*<br>- Employee AHL = KES 750. Employer AHL = KES 750. | High |
| **FR-PAY-005** | **PAYE Computation**: System MUST compute Pay As You Earn (PAYE) using the graduated KRA tax bands on Taxable Pay (Gross - Allowable Deductions like NSSF).<br><br>*Worked Example (Gross KES 50,000):*<br>1. Less Allowable NSSF: (2,160)<br>2. Taxable Pay: 47,840<br>3. Tax Bands:<br>&nbsp;&nbsp;&nbsp;- First KES 24,000 @ 10% = 2,400<br>&nbsp;&nbsp;&nbsp;- Next KES 8,333 @ 25% = 2,083.25<br>&nbsp;&nbsp;&nbsp;- Remaining KES 15,507 (47,840 - 32,333) @ 30% = 4,652.10<br>4. Gross Tax = 9,135.35<br>5. Less Personal Relief (Standard KES 2,400): (2,400)<br>6. **Net PAYE** = **KES 6,735.35**<br><br>*Net Pay Calculation:*<br>50,000 (Gross) - 2,160 (NSSF) - 1,375 (SHIF) - 750 (AHL) - 6,735.35 (PAYE) = **KES 38,979.65** | High |
| **FR-PAY-006** | **Payslip Generation**: System MUST generate compliant PDF payslips detailing all earnings, specific statutory deductions, loan recoveries, and net pay. | High |
| **FR-PAY-007** | **KRA iTax P10 Return**: System MUST generate the monthly PAYE return in the exact CSV format required for upload to the KRA iTax portal. | High |
| **FR-PAY-008** | **NSSF Return**: System MUST generate the monthly NSSF return file in the required CSV structure. | High |
| **FR-PAY-009** | **SHIF Return**: System MUST generate the monthly SHIF return file. | High |
| **FR-PAY-010** | **Payroll Journal**: System MUST generate the consolidated month-end payroll journal debiting Expense/WIP and crediting Net Pay Clearing and Liability Accounts (PAYE/NSSF/SHIF payable). | High |

**Edge Cases Handled:** 
- Mid-month joiners/leavers (prorated basic salary).
- Off-cycle payrolls (e.g., immediate payout for discharged casuals).
- Payroll advances and standardized loan recovery (deducted post-tax).

---

## 8.2 Module: Equipment & Plant (FR-EQP-xxx)

Managing heavy machinery (excavators, cranes, dump trucks) is critical for civil works.

### 8.2.1 Plant Operations and Maintenance

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-EQP-001** | The system MUST maintain a comprehensive Asset Register for all company-owned plant, capturing Make, Model, Chassis No, Engine No, Year, Purchase Value, and Asset ID. | High |
| **FR-EQP-002** | The system MUST track Equipment Allocation, transferring assets between the main yard and specific project sites. | High |
| **FR-EQP-003** | The system MUST capture daily Utilization Logs indicating: Available Hours, Working Hours, Idle Hours (due to weather/no work), and Breakdown Hours. Utilization % = Working / Available. | High |
| **FR-EQP-004** | The system MUST calculate internal charge-out rates (Cost-per-hour) to bill projects. Formula: (Annual Depreciation + Estimated Annual Maintenance + Estimated Annual Fuel) / Expected Annual Working Hours = Rate/Hr. | High |
| **FR-EQP-005** | The system MUST manage Fuel Issues. Daily fuel dispensing from site bowsers must be logged against specific equipment. | High |
| **FR-EQP-006** | The system MUST compute actual fuel consumption rates (Liters per hour) and trigger a Variance Alert if consumption exceeds the manufacturer's standard by >15% (indicating potential fuel theft or engine inefficiency). | High |
| **FR-EQP-007** | The system MUST track Maintenance Schedules based on calendar dates (e.g., Annual Inspection) and hour meter readings (e.g., 250hr service, 1000hr service). | High |
| **FR-EQP-008** | The system MUST handle Equipment Rental, tracking hired-in plant, recording timesheets for hired equipment, and verifying supplier hire invoices. | High |

### 8.2.2 Data Schema: Equipment Assets

| Field Name | Data Type | Description |
| :--- | :--- | :--- |
| `asset_id` | UUID | Primary Key |
| `asset_code` | VARCHAR(20) | Internal tag (e.g., EXC-001) |
| `category` | VARCHAR(50) | Earthmoving, Lifting, Transport, Light |
| `make_model` | VARCHAR(100) | E.g., Caterpillar 320 GC |
| `purchase_date`| DATE | Acquisition date |
| `current_location`| UUID | FK to Project/Yard |
| `current_hm` | INTEGER | Current Hour Meter reading |
| `hourly_rate` | DECIMAL(18,2) | Internal charge rate KES |
| `std_fuel_lph` | DECIMAL(10,2) | Standard Liters Per Hour |
| `status` | VARCHAR(30) | Active, In_Repair, Disposed |

---

# SECTION 9: FUNCTIONAL REQUIREMENTS — FINANCIAL ACCOUNTING MODULES

## 9.1 Module: General Ledger (FR-GL-xxx)

### 9.1.1 General Ledger Capabilities

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-GL-001** | The system MUST enforce a structured Chart of Accounts (COA) hierarchical grouping: Assets (1xxx), Liabilities (2xxx), Equity (3xxx), Revenue (4xxx), Direct Costs (5xxx), Overheads (6xxx). | High |
| **FR-GL-002** | The system MUST support a standard Construction Chart of Accounts (detailed below). | High |
| **FR-GL-003** | The system MUST support manual Journal Entries with a maker-checker approval workflow before posting to the general ledger. | High |
| **FR-GL-004** | The system MUST provide strict Period Controls, allowing financial periods (months) to be locked to prevent retroactive postings that alter finalized management accounts. | High |
| **FR-GL-005** | The system MUST generate real-time Trial Balances, Balance Sheets, and Income Statements. | High |
| **FR-GL-006** | The system MUST rely primarily on Auto-Posting Rules, where transactions in operational modules (AP, AR, Payroll, Inventory) automatically generate the correct double-entry GL postings. | High |

### 9.1.2 Standard Construction Chart of Accounts (Minimum 50 Accounts)

| Account Code | Account Name | Type | Normal Balance |
| :--- | :--- | :--- | :--- |
| **1000** | **ASSETS** | **Header** | **Debit** |
| 1100 | Cash in Bank - Main Acct | Asset (Current) | Debit |
| 1110 | Cash in Bank - Project Accts | Asset (Current) | Debit |
| 1120 | Petty Cash | Asset (Current) | Debit |
| 1200 | Accounts Receivable - Trade | Asset (Current) | Debit |
| 1210 | Retention Receivable | Asset (Current) | Debit |
| 1220 | Unbilled Revenue (WIP Asset) | Asset (Current) | Debit |
| 1230 | Staff Advances | Asset (Current) | Debit |
| 1300 | Inventory - Main Store | Asset (Current) | Debit |
| 1310 | Inventory - Project Sites | Asset (Current) | Debit |
| 1320 | Materials in Transit | Asset (Current) | Debit |
| 1400 | WIP (Capitalized Project Costs) | Asset (Current) | Debit |
| 1500 | Plant & Equipment | Asset (Fixed) | Debit |
| 1510 | Motor Vehicles | Asset (Fixed) | Debit |
| 1520 | Office Furniture & Computers | Asset (Fixed) | Debit |
| 1590 | Accumulated Depreciation - Plant | Asset (Contra) | Credit |
| 1591 | Accumulated Depreciation - Vehicles | Asset (Contra) | Credit |
| **2000** | **LIABILITIES** | **Header** | **Credit** |
| 2100 | Accounts Payable - Trade | Liability (Current) | Credit |
| 2110 | Subcontractor Payable | Liability (Current) | Credit |
| 2120 | Subcontractor Retention Payable | Liability (Current) | Credit |
| 2200 | Advance from Client (Overbilling) | Liability (Current) | Credit |
| 2300 | VAT Payable | Liability (Current) | Credit |
| 2310 | PAYE Payable | Liability (Current) | Credit |
| 2320 | NSSF Payable | Liability (Current) | Credit |
| 2330 | SHIF Payable | Liability (Current) | Credit |
| 2340 | AHL Payable | Liability (Current) | Credit |
| 2350 | Withholding Tax (WHT) Payable | Liability (Current) | Credit |
| 2400 | Bank Overdrafts | Liability (Current) | Credit |
| 2500 | Long-Term Bank Loans | Liability (Non-Curr) | Credit |
| **3000** | **EQUITY** | **Header** | **Credit** |
| 3100 | Share Capital | Equity | Credit |
| 3200 | Retained Earnings | Equity | Credit |
| 3300 | Current Year Profit/Loss | Equity | Credit |
| **4000** | **REVENUE** | **Header** | **Credit** |
| 4100 | Contract Revenue - Certified | Revenue | Credit |
| 4110 | Contract Revenue - Variations | Revenue | Credit |
| 4200 | Plant Hire Revenue (External) | Revenue | Credit |
| 4300 | Scrap Material Sales | Revenue | Credit |
| **5000** | **DIRECT COSTS (COGS)** | **Header** | **Debit** |
| 5100 | Direct Materials Issued | Cost of Sales | Debit |
| 5200 | Direct Labour - Permanent | Cost of Sales | Debit |
| 5210 | Direct Labour - Casual | Cost of Sales | Debit |
| 5300 | Subcontractor Costs | Cost of Sales | Debit |
| 5400 | Plant & Equipment Operating Cost | Cost of Sales | Debit |
| 5410 | Fuel & Lubricants | Cost of Sales | Debit |
| 5500 | Transport & Logistics | Cost of Sales | Debit |
| **6000** | **OVERHEADS** | **Header** | **Debit** |
| 6100 | Office Rent | Expense | Debit |
| 6200 | HQ Salaries & Wages | Expense | Debit |
| 6300 | Utilities (Water, Electricity, Internet)| Expense | Debit |
| 6400 | Insurance Premiums | Expense | Debit |
| 6500 | Legal & Professional Fees | Expense | Debit |
| 6600 | Marketing & Tender Costs | Expense | Debit |
| 6700 | Depreciation Expense | Expense | Debit |
| 6800 | Bank Charges & Interest | Expense | Debit |

---

## 9.2 Module: WIP & Project Accounting (FR-WIP-xxx)

Accurate revenue recognition is the most critical accounting function for construction firms, ensuring profits are not overstated prematurely.

### 9.2.1 WIP and IFRS 15 Revenue Recognition

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-WIP-001** | The system MUST support automated WIP calculation and Revenue Recognition using the Percentage of Completion (PoC) method to comply with IFRS 15. | High |
| **FR-WIP-002** | The system MUST compute **% Complete** utilizing the Cost-to-Cost input method: % Complete = Actual Costs Incurred to Date / Estimated Total Costs at Completion. | High |
| **FR-WIP-003** | The system MUST calculate **Revenue to Recognize** for the period: (Cumulative % Complete × Total Forecast Contract Revenue) - Previously Recognized Revenue. | High |
| **FR-WIP-004** | The system MUST automatically handle **Over-billing**: If Cumulative Billed Amount > Cumulative Revenue Earned, the difference is booked as a Liability ("Advance from Client" / Billings in Excess of Costs). | High |
| **FR-WIP-005** | The system MUST automatically handle **Under-billing**: If Cumulative Billed Amount < Cumulative Revenue Earned, the difference is booked as an Asset ("Unbilled Revenue" / Costs in Excess of Billings). | High |
| **FR-WIP-006** | The system MUST generate a comprehensive Month-End WIP Schedule detailing for all active projects: Contract Value, Estimated Final Cost, Costs to Date, % Complete, Earned Revenue, Billed to Date, and Under/Over Billings. | High |
| **FR-WIP-007** | The system MUST calculate standard Earned Value Management (EVM) metrics: PV (Planned Value), EV (Earned Value), AC (Actual Cost), CPI (Cost Performance Index = EV/AC), SPI (Schedule Performance Index = EV/PV), and EAC (Estimate at Completion = BAC/CPI). | Medium |
| **FR-WIP-008** | The system MUST require Project Managers to periodically update the Cost-to-Complete (CTC). CTC = Forecast Final Cost - Actual Cost to Date. If Forecast Final Cost > Contract Value, the system MUST mandate immediate recognition of the entire projected loss. | High |

### 9.2.2 Worked Example: WIP Calculation (KES Millions)
- **Contract Value**: 100M
- **Estimated Final Cost**: 75M (Expected Profit = 25M)
- **Actual Costs to Date**: 40M
- **Amount Billed to Client (Invoiced)**: 45M

*Calculations (FR-WIP-009):*
1. **% Complete**: 40M (Actual Costs) / 75M (Estimated Final Cost) = **53.33%**
2. **Revenue to Recognize (Earned)**: 53.33% × 100M (Contract Value) = **53.33M**
3. **Billing Comparison**: Billed (45M) vs. Earned (53.33M)
4. **Result**: Under-billed by **8.33M**.
5. **Accounting Entry**: Dr Unbilled Revenue (Asset) 8.33M, Cr Contract Revenue 8.33M.

---

## 9.3 Module: Accounts Receivable (FR-AR-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-AR-001** | The system MUST strictly categorize AR into distinct buckets: Billed (Invoiced), Certified (but not yet invoiced), Uncertified (WIP), Retention, and Disputed. | High |
| **FR-AR-002** | The system MUST generate an Aged AR Report by client/project tracking invoices in buckets: Current, 31-60 days, 61-90 days, >90 days overdue. | High |
| **FR-AR-003** | The system MUST support Collection Matching, allowing finance staff to apply single bank receipts against multiple invoices or specific line items. | High |
| **FR-AR-004** | The system MUST manage partial payments and track outstanding balances per invoice accurately. | High |
| **FR-AR-005** | The system MUST generate a Retention Receivable Schedule predicting cash inflows based on expected Practical Completion and DLP expiry dates across all projects. | High |
| **FR-AR-006** | The system MUST automate reminder statements generation and email dispatch to clients for overdue invoices. | Medium |
| **FR-AR-007** | The system MUST support bad debt provisioning based on aging rules defined by the finance department. | High |
| **FR-AR-008** | The system MUST track WHT certificates owed by clients who deduct the 3% tax at source, flagging missing certificates. | High |

---

## 9.4 Module: Accounts Payable (FR-AP-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-AP-001** | The system MUST enforce the Three-Way Match (PO = GRN = Invoice) before an invoice can enter the 'Approved for Payment' queue. | High |
| **FR-AP-002** | The system MUST execute a Payment Approval Workflow, requiring dual authorization for bank disbursements. | High |
| **FR-AP-003** | The system MUST automatically compute and deduct applicable WHT (3% or 5% depending on service type) from vendor invoices during payment processing. | High |
| **FR-AP-004** | The system MUST maintain a Subcontractor Retention Payable ledger, holding funds until the subcontractor's specific DLP expires. | High |
| **FR-AP-005** | The system MUST generate an Aged AP Report to prioritize supplier payments and manage cash outflows. | High |
| **FR-AP-006** | The system MUST facilitate Payment Run Generation, compiling selected invoices into a batch for disbursement. | High |
| **FR-AP-007** | The system MUST output payment batch files compatible with major Kenyan banks (EFT/RTGS formatting). | High |
| **FR-AP-008** | The system MUST support M-Pesa B2C integration for immediate bulk payouts to casual labour or petty cash reimbursements. | High |
| **FR-AP-009** | The system MUST manage supplier advances, tracking prepayments against future invoices. | High |
| **FR-AP-010** | The system MUST prevent double payment of invoices by hard-locking the AP record once a payment is initiated. | High |

---

## 9.5 Module: Banking & Cash Management (FR-BNK-xxx)

| Req ID | Requirement Description | Priority |
| :--- | :--- | :--- |
| **FR-BNK-001** | The system MUST manage multiple bank accounts (KES, USD, EUR) tracking daily balances and capturing exchange rate variances for foreign currency accounts. | High |
| **FR-BNK-002** | The system MUST facilitate a Bank Reconciliation workflow, allowing import of MT940 or CSV bank statements to match against system GL entries. | High |
| **FR-BNK-003** | The system MUST provide an automated reconciliation matching engine based on amount, date, and reference string. | High |
| **FR-BNK-004** | The system MUST generate a Cash Flow Forecast by projecting known AP (outflows), AR (inflows), and recurring overheads over a 12-week rolling horizon. | High |
| **FR-BNK-005** | The system MUST track Project-Specific Bank Accounts (Escrow or Joint accounts) ensuring funds are strictly ring-fenced per contract requirements. | High |
| **FR-BNK-006** | The system MUST track Petty Cash imprest systems across all sites, enforcing receipt-based replenishment workflows. | High |
| **FR-BNK-007** | The system MUST capture bank guarantee and letter of credit (LC) limits, utilization, and fees. | Medium |
| **FR-BNK-008** | The system MUST seamlessly integrate with M-Pesa Paybill/Till APIs for real-time reconciliation of client deposits or miscellaneous site sales (e.g., scrap). | High |
