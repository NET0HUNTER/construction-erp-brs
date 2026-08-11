---
# CONSTRUCTION BUSINESS MANAGEMENT & ERP SYSTEM
# BUSINESS REQUIREMENTS SPECIFICATION (BRS)
# VERSION 2.0 — EXHAUSTIVE EDITION

## DOCUMENT CONTROL

| Attribute | Detail |
| :--- | :--- |
| **Title** | Construction Business Management & ERP System - Business Requirements Specification (BRS) Part A |
| **Version** | 2.0 - Exhaustive Edition |
| **Date** | August 10, 2026 |
| **Status** | Draft for Executive Review |
| **Industry** | Construction & Engineering |
| **Primary Context** | Kenya & East Africa |
| **Authors** | ERP System Architecture Team |
| **Reviewers** | Lead Business Analyst, Financial Controller, Construction Director, Compliance Officer |
| **Approvers** | Project Sponsor, Managing Director |
| **Document Purpose** | To exhaustively define the business, operational, and regulatory requirements for a specialized Construction ERP tailored for the East African market. |
| **Intended Use** | BRS → Process Models → Functional Requirements Specification (FRS) → Technical Architecture Document (TAD) → Implementation |

---

## SECTION 1: EXECUTIVE VISION & BUSINESS CONTEXT

### 1.1 The Construction Business Problem (Very Detailed)

The construction industry operates on fundamentally different principles compared to standard retail, manufacturing, or trading businesses. While traditional businesses deal with standard products, predictable inventory cycles, and immediate point-of-sale transactions, a construction company builds highly customized, immovable assets over extended periods, often spanning multiple financial years.

The complexity of construction involves a multifaceted lifecycle:
1.  **Identifying Opportunities:** Sourcing potential projects, assessing feasibility, and deciding to bid.
2.  **Preparing Tenders & Estimation:** Breaking down complex designs into granular tasks, quantifying materials, labor, and equipment (Bill of Quantities - BOQ), and estimating costs under uncertainty.
3.  **Bidding & Negotiating:** Submitting competitive yet profitable bids and negotiating contract terms, including retentions, advances, and performance bonds.
4.  **Mobilizing:** Establishing site infrastructure, procuring initial materials, and deploying key personnel.
5.  **Purchasing & Procurement:** Managing complex supply chains, handling fluctuating material prices, and ensuring just-in-time delivery to constrained sites.
6.  **Engaging Subcontractors:** Outsourcing specialized trades, managing back-to-back contracts, assessing progress, and handling subcontractor applications and payments.
7.  **Deploying Labor & Equipment:** Managing transient, casual, and skilled workforces, tracking daily attendance, allocating costs to specific project tasks, and maximizing plant utilization.
8.  **Executing Works:** Managing the physical construction against schedule, quality, and safety constraints.
9.  **Measuring & Certifying:** Periodically valuing work completed (Work in Progress), applying complex contractual rules for retention and advance recovery, and obtaining Consultant certification.
10. **Billing & Collecting:** Issuing tax-compliant invoices (eTIMS) based on certificates, tracking aged receivables against distinct payment terms, and pursuing collections.
11. **Managing Retention & Variations:** Tracking withheld funds over Defect Liability Periods (DLP), documenting site instructions, pricing variations, and integrating them into the master contract value.
12. **Closing Projects:** Final accounting, releasing final retentions, handing over the asset, and analyzing post-project profitability.

Standard accounting software fails because it relies on the simple equation of *Invoice = Revenue* and *Purchase = Cost*. In construction, this is fundamentally untrue. A supplier purchase order represents a *committed cost* long before the invoice arrives. An application for payment does not equal revenue until *certified*, and certification does not equal cash until *collected*, minus *retention*. 

**The Core Management Question:**
"How can management know, at any point in time, exactly what has been committed, spent, earned, remains to be spent, remains to be collected, and whether each project is still profitable?"

**The System's Central Objective:**
REAL-TIME PROJECT FINANCIAL CONTROL. The system must eliminate data silos and provide an immediate, accurate picture of financial health at the project and portfolio level without manual reconciliation.

### 1.2 Business Vision Statement

"An integrated construction business management platform that connects the complete project lifecycle—from tendering and estimation through construction execution, commercial management, procurement, workforce, subcontractors, financial accounting, tax compliance and project closeout—while maintaining real-time visibility of project cost, revenue, cash flow and profitability."

### 1.3 Supported Business Models

| Business Model | Examples | Key System Needs |
| :--- | :--- | :--- |
| **General Building Contractor** | Commercial buildings, residential estates, hospitals, schools. | Extensive subcontract management, detailed BOQ tracking, robust variation management, JBC contract compliance. |
| **Civil Engineering Contractor** | Roads, bridges, dams, water infrastructure, earthworks. | Heavy equipment tracking & utilization, bulk material management, linear progress measurement, FIDIC contract compliance. |
| **Specialist Contractor (MEP)** | Electrical, Mechanical, Plumbing, HVAC, Lifts installation. | High-value specialized procurement, complex design integration, lump-sum milestone billing, stringent quality and testing documentation. |
| **Design-and-Build** | Turnkey industrial facilities, specialized residential. | Integrated design cost tracking, flexible work breakdown structures, early procurement before final design, phased budgeting. |
| **Developer/Contractor Hybrid** | Real estate firms building their own projects. | *Note: Sales/Property Management is a separate extension.* Needs separation of development costs vs. construction costs, intercompany billing, unit-based cost allocation. |

### 1.4 Business Context (Kenya-Specific)

| Context Area | Details & Specifications |
| :--- | :--- |
| **Primary Market** | Republic of Kenya (with adaptability for East African Community - EAC). |
| **Regulatory Bodies** | NCA (National Construction Authority), KRA (Kenya Revenue Authority), NEMA (National Environment Management Authority), DOSHS (Directorate of Occupational Safety and Health Services), PPRA (Public Procurement Regulatory Authority). |
| **Tax Regime** | VAT (16%), WHT (3% resident, 20% non-resident), PAYE (10-35% graduated), SHIF (2.75%), NSSF Phase 4 (6% Employee + 6% Employer), AHL (1.5% Employee + 1.5% Employer), Corporate Tax (30%), eTIMS integration mandatory. |
| **Contract Standards** | JBC (Joint Building Council - private building), FIDIC Red/Yellow/Silver (infrastructure/international), PPRA standard bidding documents (public works). |
| **Measurement Standard** | Standard Method of Measurement of Building Works for Eastern Africa, 2nd Edition 2008. |
| **NCA Categories** | NCA 1 (Unlimited) through NCA 8 (Up to KES 5M). Influences bidding capacity and levy structures. |
| **Currency & Forex** | KES (Kenya Shilling) as base currency. Full multi-currency support required (USD, EUR, GBP) for imported materials, specialist subcontracts, and expat payroll, with real-time exchange rate handling and realized/unrealized gain/loss calculation. |

### 1.5 Core Design Principles

| Principle ID | Principle Name | Description |
| :--- | :--- | :--- |
| **DP-001** | **Project-Centric Architecture** | Every financial and operational transaction must tag a specific project and cost code. The project is the primary dimension of analysis. |
| **DP-002** | **Single Point of Data Entry** | Data entered at the operational level (e.g., site GRN) flows seamlessly to the general ledger without manual re-entry by finance. |
| **DP-003** | **Real-Time Committed Cost Visibility** | Purchase Orders and Subcontract Awards immediately hit the project budget as committed costs, preventing budget overruns before cash is spent. |
| **DP-004** | **Revenue Lifecycle Distinction** | Clear systemic separation of Work Done (Earned) vs. Certified (Approved) vs. Billed (Invoiced/Taxed) vs. Collected (Cash). |
| **DP-005** | **Comprehensive Cost Lifecycle** | Cost reporting must show Actual Cost (invoiced/paid) + Accrued Cost (received but not invoiced) + Committed Cost (ordered) + Forecast to Complete. |
| **DP-006** | **Configuration-Driven Compliance** | Tax rates, bands, and regulatory thresholds (KRA, NCA) must be configurable parameters, not hardcoded, to handle annual finance act changes seamlessly. |
| **DP-007** | **Appropriate Engineering** | The UI/UX must be accessible for site clerks (mobile-friendly, low bandwidth) while providing complex analytical power for head office QS and Finance. |
| **DP-008** | **Tri-Ledger Architecture** | The system maintains distinct synchronized ledgers: Cost Ledger (operational), Commitment Ledger (procurement/subcontracts), and Financial General Ledger. |
| **DP-009** | **Real-Time Visibility Without Consolidation** | Dashboards and reports draw directly from transactional data; no overnight batch processing or manual spreadsheet consolidation is required for up-to-date reporting. |
| **DP-010** | **Immutable Audit Trail** | Every financial event is permanently logged with user ID, timestamp, and before/after states. Deletions of posted financial records are prohibited; corrections require reversal journals. |

---

## SECTION 2: PRIMARY BUSINESS ENTITIES & DOMAIN MODEL

### 2.1 Business Entity Hierarchy

```text
COMPANY (Legal Entity)
│
├── CLIENTS (Project Owners/Developers)
│
├── VENDORS
│   ├── Suppliers (Material/Equipment Providers)
│   └── Subcontractors (Specialist Trades)
│
├── EMPLOYEES (Staff & Casual Labor)
│
└── PROJECTS (The core operational unit)
    │
    ├── CONTRACT (Legal Agreement, Terms, Bonds)
    │
    ├── BUDGET & COST CODES (Financial Control Structure)
    │   ├── Phases
    │   ├── Cost Types (Material, Labor, Plant, Subcontract, Overhead)
    │   └── Activities
    │
    ├── BILL OF QUANTITIES (BOQ) (Revenue & Measurement Structure)
    │   ├── Preliminaries
    │   ├── Elements (Substructure, Superstructure, etc.)
    │   └── Items (Specific measurable tasks)
    │
    ├── PROCUREMENT (Requisitions, POs, Receipts)
    ├── SUBCONTRACTS (Agreements, Valuations, Certificates)
    ├── VARIATIONS (Site Instructions, Financial Impacts)
    ├── PROGRESS & BILLING (Measurements, Valuations, IPCs, Invoices)
    └── ASSETS/EQUIPMENT (Allocated machinery)
```

### 2.2 The Project Digital Twin

The ERP acts as the "Digital Twin" of the physical project. Every physical action on site has a corresponding digital transaction.
*   **Physical:** Truck delivers 500 bags of Simba Cement.
*   **Digital:** Goods Receipt Note (GRN) created -> Updates Site Inventory -> Reduces PO Commitment -> Accrues Project Cost -> Flags AP for pending invoice.
*   **Physical:** Wall is built.
*   **Digital:** QS enters measurement against BOQ item -> Earned Value increases -> Drives next Valuation/Certificate.

The digital representation encompasses: Contract Terms, BOQ, Budget, Schedule, Document Control, Procurement Pipeline, Inventory, Labor Allocation, Equipment Utilization, Subcontractor Progress, Variations, Claims, Quality/Safety Logs, Billing Cycle, Receivables, Costs, Commitments, Work in Progress (WIP), Cash Flow Projections, and Profitability Analysis.

### 2.3 Core Domain Model (Data Schema)

#### 2.3.1 Company Master (`sys_companies`)
Defines the primary operating legal entity.

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `company_id` | UUID | PRIMARY KEY | Unique identifier. |
| `legal_name` | VARCHAR(255) | NOT NULL | Registered name of the company. |
| `registration_no` | VARCHAR(100) | NOT NULL | Certificate of Incorporation number. |
| `kra_pin` | VARCHAR(11) | NOT NULL, UNIQUE | KRA PIN format: P/A + 9 digits + letter (e.g., P051234567Z). |
| `vat_registration_no` | VARCHAR(50) | | VAT registration (often same as PIN, but distinct logic). |
| `nca_licence_no` | VARCHAR(100) | | National Construction Authority registration. |
| `nca_category` | ENUM | | NCA1, NCA2, NCA3, NCA4, NCA5, NCA6, NCA7, NCA8. |
| `base_currency` | CHAR(3) | NOT NULL | Default 'KES'. ISO 4217 code. |
| `fiscal_year_start` | DATE | NOT NULL | E.g., Jan 1 or Jul 1. |
| `fiscal_year_end` | DATE | NOT NULL | E.g., Dec 31 or Jun 30. |
| `default_retention_pct`| DECIMAL(5,2) | DEFAULT 10.00 | Standard retention percentage. |
| `default_dlp_months` | INT | DEFAULT 6 | Default Defects Liability Period. |
| `country` | VARCHAR(100) | DEFAULT 'Kenya'| Operating country. |
| `county` | VARCHAR(100) | | Registered county (e.g., Nairobi, Mombasa). |
| `physical_address` | TEXT | | Principal place of business. |
| `postal_address` | VARCHAR(255) | | P.O. Box details. |
| `phone` | VARCHAR(50) | | Primary contact number. |
| `email` | VARCHAR(255) | | Official corporate email. |
| `logo_url` | VARCHAR(512) | | URL to company logo for reports/invoices. |
| `created_at` | TIMESTAMP | | System audit timestamp. |

#### 2.3.2 Project Master (`sys_projects`)
The central node for all operational and financial data.

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `project_id` | UUID | PRIMARY KEY | Unique identifier. |
| `project_name` | VARCHAR(255) | NOT NULL | Descriptive name (e.g., "Kileleshwa 15-Story Residential"). |
| `project_code` | VARCHAR(50) | NOT NULL, UNIQUE | Internal shorthand code (e.g., "KIL-001"). |
| `client_id` | UUID | FOREIGN KEY | Link to `sys_clients`. |
| `contract_id` | UUID | FOREIGN KEY | Link to `sys_contracts`. |
| `project_type` | ENUM | NOT NULL | Building, Civil, MEP, Design-Build. |
| `status` | ENUM | NOT NULL | Tender, Active, Suspended, Completed, Closed. |
| `location_county` | VARCHAR(100) | | Kenyan county for site location. |
| `location_details` | TEXT | | Specific site address/coordinates. |
| `pm_user_id` | UUID | FOREIGN KEY | Project Manager responsible. |
| `qs_user_id` | UUID | FOREIGN KEY | Project Quantity Surveyor responsible. |
| `original_contract_value`| DECIMAL(18,2)| | Initial signed contract sum. |
| `current_contract_value` | DECIMAL(18,2)| | Includes approved variations. |
| `forecast_final_cost` | DECIMAL(18,2)| | Dynamic calculated or manually overridden EAC. |
| `forecast_profit` | DECIMAL(18,2)| | Derived: current_contract_value - forecast_final_cost. |
| `nca_reg_no` | VARCHAR(100) | | Project-specific NCA registration number. |
| `nema_eia_no` | VARCHAR(100) | | NEMA Environmental Impact Assessment license. |
| `doshs_reg_no` | VARCHAR(100) | | DOSHS workplace registration number. |
| `start_date` | DATE | | Official site handover/commencement date. |
| `planned_completion` | DATE | | Contractual completion date (adjusted for EOTs). |
| `actual_completion` | DATE | | Practical completion certificate date. |
| `retention_pct` | DECIMAL(5,2) | | Project specific retention deduction. |
| `advance_pct` | DECIMAL(5,2) | | Advance payment percentage. |
| `base_currency` | CHAR(3) | NOT NULL | Usually matches company, but can vary. |
| `created_at` | TIMESTAMP | | System audit timestamp. |

#### 2.3.3 Contract Master (`sys_contracts`)
Legal and commercial parameters governing the project.

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `contract_id` | UUID | PRIMARY KEY | Unique identifier. |
| `project_id` | UUID | FOREIGN KEY | Link to `sys_projects`. |
| `client_id` | UUID | FOREIGN KEY | Link to `sys_clients`. |
| `contract_no` | VARCHAR(100) | | Official client/consultant reference. |
| `contract_type` | ENUM | NOT NULL | JBC, FIDIC-RED, FIDIC-YELLOW, FIDIC-SILVER, PPRA, Other. |
| `original_value` | DECIMAL(18,2)| NOT NULL | Initial agreed sum. |
| `approved_variations`| DECIMAL(18,2)| DEFAULT 0 | Sum of approved variation orders. |
| `current_value` | DECIMAL(18,2)| | Computed: original_value + approved_variations. |
| `retention_pct` | DECIMAL(5,2) | | Standard is 10%. |
| `retention_cap_pct` | DECIMAL(5,2) | | Max retention limit (usually 5% of contract value). |
| `advance_pct` | DECIMAL(5,2) | | E.g., 20% advance mobilization. |
| `advance_guarantee_ref`| VARCHAR(100) | | APG bank reference. |
| `performance_bond_pct`| DECIMAL(5,2) | | Typically 10%. |
| `insurance_car` | BOOLEAN | | Contractors All Risk policy active? |
| `insurance_tpl` | BOOLEAN | | Third Party Liability active? |
| `insurance_wiba` | BOOLEAN | | WIBA (Work Injury Benefits Act) active? |
| `dlp_months` | INT | | Defects Liability Period (e.g., 6, 12). |
| `payment_terms_days`| INT | | E.g., 30 days after certificate. |
| `ld_rate_per_day` | DECIMAL(12,2)| | Liquidated Damages rate for delays. |
| `contract_date` | DATE | | Date of signing. |

#### 2.3.4 Cost Code Structure (`sys_cost_codes`)
The hierarchical structure for budgeting and cost tracking (WBS).

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `code_id` | UUID | PRIMARY KEY | Unique identifier. |
| `project_id` | UUID | FOREIGN KEY | Link to project. |
| `parent_code_id` | UUID | FOREIGN KEY | Self-referencing for hierarchy. |
| `level` | INT | NOT NULL | 1=Phase/Zone, 2=WBS Group, 3=Activity/Task. |
| `code` | VARCHAR(50) | NOT NULL | Alphanumeric (e.g., "03-CONC", "SUB-01"). |
| `description` | VARCHAR(255) | NOT NULL | E.g., "Foundation Concrete C25". |
| `cost_type` | ENUM | NOT NULL | Material, Labour, Equipment, Subcontract, Transport, Professional, Overhead, Other. |
| `budget_amount` | DECIMAL(18,2)| DEFAULT 0 | Original baseline budget. |
| `actual_amount` | DECIMAL(18,2)| DEFAULT 0 | Paid/Invoiced costs. |
| `committed_amount` | DECIMAL(18,2)| DEFAULT 0 | Open POs and Subcontracts. |
| `accrued_amount` | DECIMAL(18,2)| DEFAULT 0 | Received materials not yet invoiced. |
| `forecast_amount` | DECIMAL(18,2)| DEFAULT 0 | Estimated cost to complete. |

---

## SECTION 3: END-TO-END BUSINESS PROCESS

### 3.1 Complete Lifecycle Flow

1.  **Business Development & Opportunity:** CRM tracking of leads, relationships with developers, architects, and government agencies.
2.  **Tender & Estimation:** Receiving drawings. QS extracts quantities (Take-off). Building up rates (Material + Labor + Plant + Overheads = Unit Rate).
3.  **BOQ & Tender Pricing:** Generating the priced Bill of Quantities.
4.  **Bid Approval & Submission:** Director review of margins. Bid bond generation.
5.  **Award & Contract:** Receipt of Letter of Award. Contract signing. Handover to execution team.
6.  **Project Creation:** System setup, defining cost codes, importing the awarded budget.
7.  **Resource Planning & Schedule:** Linking BOQ items to timeline (Gantt) and determining resource requirements over time.
8.  **Procurement:** Generating Purchase Requisitions (PR) based on budget limits -> converting to Purchase Orders (PO) sent to suppliers.
9.  **Material Receipt:** Goods arriving on site. GRN entry against PO.
10. **Site Inventory:** Materials held in site stores.
11. **Labor & Equipment:** Tracking daily attendance (Muster Roll), equipment hours (Log sheets). Allocation to cost codes.
12. **Subcontractors:** Awarding packages (e.g., Electrical) to subbies.
13. **Construction & Daily Reports:** Physical execution documented via site diaries.
14. **Measurement & Progress:** QS measures work done on site periodically (usually monthly).
15. **Variations:** Identifying scope changes, pricing them, submitting for approval.
16. **Valuation:** Compiling measurement + materials on site + variations into an Application for Payment.
17. **Certification:** Consultant/Architect reviews and issues a Payment Certificate (IPC).
18. **Progress Billing:** Generating tax invoice (eTIMS compliant) based on the Certificate, handling retention and advance recovery deductions.
19. **Receivables & Collection:** Aging AR, sending statements, receiving cash.
20. **Tax & General Ledger:** Posting all transactions to financial accounts, computing VAT, WHT, PAYE.
21. **WIP & Cost to Complete:** Monthly management accounts recognizing revenue based on percentage of completion.
22. **Project Profitability:** Constant monitoring of margins (CVR - Cost Value Reconciliation).
23. **Final Account:** Agreeing final remeasurement and all variations.
24. **Handover & Defects Liability:** Practical completion, managing snags during DLP.
25. **Final Retention:** Billing the released moiety of retention after DLP ends.
26. **Project Closeout:** Archiving, final profitability analysis, releasing teams.

### 3.2 The 5 Critical Transaction Flows

#### Flow 1: Material Purchase & Consumption

| Step | Transaction | System Module | Financial Impact (Dr/Cr) | Triggered Records | Kenyan Tax Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Purchase Requisition (PR) | Procurement | None (Checks Budget) | PR Record | N/A |
| 2 | Purchase Order (PO) | Procurement | None (Increases Committed Cost) | PO Record | N/A |
| 3 | Goods Receipt (GRN) | Inventory/Site | Dr Inventory<br>Cr GRN Clearing | Inventory Ledger, Delivery Note Match | N/A |
| 4 | Supplier Invoice | AP / Finance | Dr GRN Clearing<br>Dr Input VAT<br>Cr Accounts Payable (Supplier) | AP Ledger, Invoice Record | Input VAT claimable if valid eTIMS invoice. |
| 5 | Payment | Cash/Bank | Dr Accounts Payable<br>Cr Bank | Payment Voucher | WHT deducted if applicable (e.g., transport). |
| 6 | Material Issue to Site | Site Management | Dr WIP/Project Cost<br>Cr Inventory | Cost Ledger Entry | N/A |

#### Flow 2: Labor & Payroll

| Step | Transaction | System Module | Financial Impact (Dr/Cr) | Triggered Records | Kenyan Tax Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Daily Attendance | Time & Attendance | None | Muster Roll | N/A |
| 2 | Timesheet Allocation | Labor Management| None (Allocates hours to Cost Codes) | Labor Cost Allocation | N/A |
| 3 | Payroll Run | HR/Payroll | Dr Payroll Expense (Project Cost)<br>Cr Net Pay Payable<br>Cr Statutory Payables | Payslips, Master Roll | Calculates PAYE, SHIF, NSSF, AHL based on KRA bands. |
| 4 | Salary Payment | Cash/Bank | Dr Net Pay Payable<br>Cr Bank | Payment Vouchers | N/A |
| 5 | Statutory Remittance| Finance | Dr Statutory Payables<br>Cr Bank | Returns (P10) | Due 9th of following month to KRA. |

#### Flow 3: Subcontractor Management

| Step | Transaction | System Module | Financial Impact (Dr/Cr) | Triggered Records | Kenyan Tax Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Subcontract Award | Commercial | None (Increases Committed Cost) | Subcontract Agreement | N/A |
| 2 | Measurement/Valuation| Commercial | None | Sub. Valuation Record | N/A |
| 3 | Subcontract Certificate| Commercial | Dr Subcontract Expense (Project Cost)<br>Dr Input VAT<br>Cr Subcontract Payable<br>Cr Retention Payable | Sub. Certificate | Determines Input VAT. |
| 4 | Payment | AP / Finance | Dr Subcontract Payable<br>Cr WHT Payable<br>Cr Bank | Payment Voucher | Withholding Tax (WHT) of 3% or 5% deducted and remitted to KRA. |

#### Flow 4: Client Revenue

| Step | Transaction | System Module | Financial Impact (Dr/Cr) | Triggered Records | Kenyan Tax Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Application/Valuation| Commercial | None (Updates Earned Value) | Valuation Report | N/A |
| 2 | IPC Received | Commercial | None | Certificate Record | N/A |
| 3 | Client Invoice | AR / Finance | Dr Accounts Receivable<br>Dr Retention Receivable<br>Cr Project Revenue<br>Cr Output VAT | Invoice, eTIMS Sync | Generates eTIMS CU signature. Output VAT 16% recognized. |
| 4 | Collection | Cash/Bank | Dr Bank<br>Dr WHT Receivable (if client withheld)<br>Cr Accounts Receivable | Receipt | Client may withhold VAT (WHVAT 2%) and WHT (3%). |

#### Flow 5: Variation Management

| Step | Transaction | System Module | Financial Impact (Dr/Cr) | Triggered Records | Kenyan Tax Treatment |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | Site Instruction (SI)| Engineering | None | SI Record | N/A |
| 2 | Cost Estimate | Commercial | None | Variation Estimate | N/A |
| 3 | Approval | Commercial | None (Updates Contract Value & Budget) | Approved VO | N/A |
| 4 | Execution & Measure | Site/Commercial | Standard Cost impacts | Measurement Record | N/A |
| 5 | Billing | AR | Same as Flow 4 | Included in IPC | Standard VAT applies. |

### 3.3 Financial Control Matrix

| Management Question | System Source | Calculation Logic | Report Reference |
| :--- | :--- | :--- | :--- |
| **What did we budget?** | `sys_cost_codes` | Sum of `budget_amount` | Baseline Budget Report |
| **What have we spent?** | `sys_cost_codes`, GL | Sum of Invoices + Payroll + Subcontract Certs | Actual Cost Report |
| **What are we committed to?** | Procurement, Subcontracts | Open POs + Uncertified Subcontract balance | Commitment Ledger |
| **What have we accrued?** | Inventory/Site | GRNs received but not invoiced | Accruals Report |
| **What is our total exposure?**| System Calculation | Actual Cost + Committed Cost + Accrued Cost | Cost Exposure Report |
| **What remains to spend?** | System Calculation | Budget - Total Exposure | Cost to Complete (CTC) |
| **What have we earned?** | BOQ/Measurement | BOQ Rates × Physical Progress Qty | Earned Value Report |
| **What has been certified?** | `sys_contracts`, IPCs | Sum of Gross Valuation in Approved IPCs | Certification Summary |
| **What have we billed?** | AR Ledger | Sum of Client Tax Invoices | Invoiced Revenue Report |
| **What have we collected?** | Bank/AR Ledger | Cash Receipts applied to Invoices | Cash Flow / AR Aging |
| **What do we owe?** | AP Ledger | Unpaid Supplier & Subcontractor Invoices | AP Aging Report |
| **What tax do we owe?** | GL (Liability Accounts) | Output VAT - Input VAT; accrued PAYE/WHT/etc. | Tax Position Dashboard |
| **Are we over/under-billed?** | WIP Calculation | Earned Value - Invoiced Value | WIP Schedule |
| **Will we make margin?** | Project Master | Forecast Revenue - Forecast Final Cost | CVR (Cost Value Rec.) |
| **What is our cash position?** | Bank Ledger | Bank Balance + AR - AP | Treasury Dashboard |

---

## SECTION 4: IMPLEMENTATION TIERS

To ensure successful adoption, the system is structured into phased deployment tiers.

| Tier | Name | Modules & Description |
| :--- | :--- | :--- |
| **Tier 1** | Core / Must Have | **Financials:** GL, AP, AR, Cashbook, Multi-currency, Tax Engine.<br>**Project Master:** Setup, Contracts, Cost Codes.<br>**Procurement:** PR, PO, GRN.<br>**Basic HR:** Employee Master, Payroll (KRA compliant). |
| **Tier 2** | Critical Operational | **Commercial:** BOQ, Subcontractor Management, Valuations, IPCs, Variations.<br>**Inventory:** Site Stores, Issue to WIP, Inter-site transfers.<br>**Plant/Equipment:** Asset Register, Utilization logs, Cost allocation. |
| **Tier 3** | Advanced / Future | **Estimation:** Bid preparation, rate build-ups.<br>**Advanced HR:** Time & Attendance (Biometrics), Leave, Recruitment.<br>**Document Management:** RFI, Submittals, Drawing revisions.<br>**Analytics:** Advanced PowerBI integration, Predictive forecasting. |

---

## SECTION 5: KENYAN REGULATORY COMPLIANCE ENGINE

### 5.1 Configuration-Driven Tax Framework

Tax regulations in Kenya change frequently (usually annually via the Finance Act). The system MUST avoid hardcoding any tax rates, limits, or bands. 

**Tax Configuration Schema (`sys_tax_config`)**
*   `tax_type`: ENUM (VAT, WHT, PAYE, NSSF, SHIF, AHL, Corp).
*   `effective_date`: DATE (Allows historical accuracy and future staging).
*   `rate`: DECIMAL (Percentage).
*   `threshold`: DECIMAL (Monetary limits, e.g., NSSF LEL/UEL).
*   `taxable_base`: Formula string or ENUM determining what the rate applies to.
*   `exemption_conditions`: JSON logic for exemptions.
*   `gl_account`: UUID (Target liability/expense account).
*   `kra_return_code`: String matching KRA iTax formats.
*   `authority`: ENUM (KRA, NSSF, SHA).

### 5.2 KRA Electronic Tax Invoice Management (eTIMS)

The Kenya Revenue Authority mandates that all VAT-registered taxpayers onboard eTIMS. The ERP must act as the primary billing engine, communicating with KRA in real-time.

**Integration Architecture:**
*   **VSCU (Virtual Sales Control Unit):** Preferred for software-to-software integration via API.
*   **Technical Flow:** 
    1. User finalizes Client Invoice in ERP.
    2. ERP constructs JSON payload conforming to KRA specifications.
    3. ERP POSTs to `api/invoice/insert` (KRA middleware).
    4. KRA validates format and VAT calculations.
    5. KRA generates cryptographic CU Signature and QR Code URL.
    6. ERP saves signature/URL and prints them on the final PDF invoice.
*   **Offline Handling:** The law allows a 24-hour window for offline generation. If the API fails (network issue), the system queues the invoice as `PENDING`, prints a provisional invoice, and a background worker retries syncing to KRA.

**Data Schema: `tax_etims_transactions`**
*   `transaction_id`: UUID (Primary Key)
*   `invoice_no`: VARCHAR (Internal ERP reference)
*   `cu_invoice_no`: VARCHAR (KRA generated sequential number)
*   `buyer_pin`: VARCHAR (Client's KRA PIN)
*   `total_taxable_amount`: DECIMAL(18,2)
*   `vat_amount`: DECIMAL(18,2)
*   `qr_code_url`: TEXT (Embedded in PDF)
*   `status`: ENUM (PENDING, SYNCED, FAILED, CANCELLED)
*   `error_message`: TEXT
*   `retry_count`: INT
*   `created_at`: TIMESTAMP

**Functional Requirements:**
*   **FR-TAX-001:** System must validate Client PIN format before attempting eTIMS sync.
*   **FR-TAX-002:** System must embed eTIMS QR code, CU Number, and Date/Time on generated PDF invoices.
*   **FR-TAX-003:** System must support Credit Notes via eTIMS, referencing the original CU Invoice Number.
*   **FR-TAX-004:** System must queue failed transactions and retry every 15 minutes.
*   **FR-TAX-005:** System must alert finance users if an invoice is pending sync for >12 hours.
*   **FR-TAX-006:** System must not allow printing of final 'Tax Invoice' without a valid CU signature, otherwise print 'Proforma Invoice'.
*   **FR-TAX-007:** Total VAT amount sent to eTIMS must exactly match the GL VAT liability posting.
*   **FR-TAX-008:** VSCU integration must authenticate using KRA provided branch/device keys.
*   **FR-TAX-009:** Support for 0% (zero-rated) and Exempt VAT categories in eTIMS payload.
*   **FR-TAX-010:** System must log raw API request/response for KRA audit purposes.

### 5.3 Value Added Tax (VAT)

*   **Current Standard Rate:** 16%.
*   **Zero-rated supplies:** Specific materials like specialized solar equipment, export services.
*   **Exempt supplies:** Sale of land/buildings, specific financial services.
*   **Input VAT Recovery:** Construction company buying materials claims input VAT if the supplier issues a valid eTIMS invoice.
*   **Output VAT:** On client invoices based on certificates.
*   **WHVAT (Withholding VAT):** When client is a designated WHVAT agent, they withhold 2% of the 16% VAT and remit directly to KRA.
*   **Returns:** Due 20th of following month.

**Functional Requirements:**
*   **FR-VAT-001:** Automatic calculation of Input and Output VAT on invoices.
*   **FR-VAT-002:** Support for WHVAT deduction upon receipt of payment. System to route 2% to `WHVAT_Receivable` and 14% to bank.
*   **FR-VAT-003:** System to match `WHVAT_Receivable` with KRA WHVAT certificates for clearing.
*   **FR-VAT-004:** Generate VAT return data (Input and Output lists) in exact KRA iTax CSV format.
*   **FR-VAT-005:** Disallow Input VAT claim if supplier invoice lacks valid eTIMS CU number.
*   **FR-VAT-006:** Support for proportionate VAT claiming for mixed taxable/exempt projects.
*   **FR-VAT-007:** Track output VAT by invoice date (tax point) as required by VAT Act.
*   **FR-VAT-008:** Accrue VAT liability accurately for month-end reporting.

### 5.4 Withholding Tax (WHT)

*   **WHT Rates Matrix:**

    | Service Type | Rate | Description |
    | :--- | :--- | :--- |
    | Construction Services | 3% | Resident subcontractors. |
    | Professional Services | 5% | Architects, Engineers, QS (Resident). |
    | Non-resident Contractors| 20% | International firms. |
    | Management/Consultancy| 5% | Resident consultants. |

*   **Process:** WHT is deducted at the point of payment, not invoice.
*   **Remittance:** Due 20th of the following month.
*   **Exemptions:** Suppliers holding valid WHT exemption certificates.

**Functional Requirements:**
*   **FR-WHT-001:** Subcontractor and Vendor setup must include mandatory WHT rate classification.
*   **FR-WHT-002:** Payment run must automatically deduct WHT based on vendor setup and route to `WHT_Payable` GL.
*   **FR-WHT-003:** System must allow recording of WHT Exemption Certificates with valid from/to dates, halting deduction while valid.
*   **FR-WHT-004:** Generate WHT return data in exact KRA iTax format.
*   **FR-WHT-005:** Record and apply WHT certificates received from clients against AR.
*   **FR-WHT-006:** Ensure WHT base amount excludes VAT.

### 5.5 PAYE Computation (2026 Kenya Bands)

System must calculate monthly payroll taxes dynamically.

**Current Tax Bands (Monthly KES):**

| Income Band (Monthly KES) | Tax Rate |
| :--- | :--- |
| First KES 24,000 | 10% |
| Next KES 8,333 (24,001-32,333) | 25% |
| Next KES 467,667 (32,334-500,000) | 30% |
| Next KES 300,000 (500,001-800,000) | 32.5% |
| Above KES 800,000 | 35% |

**Reliefs:**
*   **Personal Relief:** KES 2,400/month.
*   **Insurance Relief:** 15% of premiums (including SHIF), max KES 5,000/month.
*   **Mortgage Relief:** up to KES 25,000/month.

**Algorithm:** 
1.  `Taxable Income` = `Gross Pay` - `Deductible NSSF` - `Mortgage Interest`. 
2.  Apply bands to `Taxable Income` to get `Gross Tax`. 
3.  `Net PAYE` = `Gross Tax` - `Personal Relief` - `Insurance Relief`.

**Returns:**
*   Due: 9th of following month.
*   Return formats: P10 monthly, P10A annual.

### 5.6 NSSF (National Social Security Fund) - Phase 4 (2026)

*   **Tier I:** 6% employee + 6% employer on earnings up to LEL (KES 8,000). Max employee contribution = KES 480. Max employer = KES 480.
*   **Tier II:** 6% employee + 6% employer on earnings between LEL and UEL (KES 36,000). Max employee = KES 1,680. Max employer = KES 1,680.
*   **Total Max Per Employee Per Month:** Employee = KES 2,160, Employer = KES 2,160.
*   **Due:** 9th of following month.
*   **Return Format:** System must export exact NSSF bulk upload CSV format with Employee NSSF numbers.

### 5.7 SHIF (Social Health Insurance Fund)

*   **Rate:** 2.75% of gross salary.
*   **Limits:** No upper earnings limit or cap.
*   **Deduction:** Employee deduction only (employer has separate obligation).
*   **Due:** 9th of following month.
*   **Calculation Note:** SHIF deduction qualifies for 15% Insurance Relief in PAYE calculation.

### 5.8 Affordable Housing Levy (AHL)

*   **Employee Contribution:** 1.5% of gross salary.
*   **Employer Match:** 1.5% of employee's gross salary.
*   **Total Burden:** 3% (employee 1.5% + employer 1.5%).
*   **Due:** 9th of following month.
*   **Calculation Note:** AHL is calculated on gross pay before any other statutory deductions.

### 5.9 NCA (National Construction Authority) Compliance

**NCA Registration Categories:**

| NCA Category | Works Limit | Description |
| :--- | :--- | :--- |
| NCA 1 | Unlimited | Major infrastructure and large-scale commercial. |
| NCA 2 | Up to KES 500M | Very large projects. |
| NCA 3 | Up to KES 200M | Large projects. |
| NCA 4 | Up to KES 100M | Medium-large projects. |
| NCA 5 | Up to KES 50M | Medium projects. |
| NCA 6 | Up to KES 30M | Small-medium works. |
| NCA 7 | Up to KES 10M | Small works. |
| NCA 8 | Up to KES 5M | Micro/Startup projects. |

**Project Registration & Levy:**
*   **Project Registration Requirements:** Valid contractor licence, registered subcontractors, registered consultants, approved drawings, planning approvals, regulatory approvals, BOQ, contract.
*   **NCA Levy:** 0.5% of contract sum for projects > KES 5M.

**System Requirements:**
*   **FR-NCA-001:** Track company NCA registration number and expiry date, with alerts 30 days before expiry.
*   **FR-NCA-002:** Track and accrue NCA levy payment as a project cost.
*   **FR-NCA-003:** Record project-specific NCA registration status and compliance certificate number.
*   **FR-NCA-004:** Prevent issuing POs to subcontractors whose NCA license is expired or invalid in the system.

### 5.10 NEMA & DOSHS Compliance

**NEMA (Environment):** 
*   EIA requirement for projects above threshold. 
*   **FR-NEMA-001:** Track EIA licence number, issue date, and expiry. 
*   **FR-NEMA-002:** Trigger automated system alerts 60 days before the annual environmental audit is due.

**DOSHS (Occupational Safety):**
*   Workplace registration required for all sites.
*   **FR-DOSH-001:** System must store DOSHS site registration numbers.
*   **Incident Reporting SLAs:** Fatal incident must be reported within 24 hours. Non-fatal (>3 days incapacity) within 7 days.
*   **FR-DOSH-002:** Safety module must flag incidents and escalate to management immediately if classified as fatal or severe.
*   **FR-DOSH-003:** System must auto-populate the statutory Form DOSH 1 using employee data from HR and incident details from the safety module for easy export and submission.
