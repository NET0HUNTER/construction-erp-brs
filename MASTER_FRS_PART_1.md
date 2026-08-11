# MASTER FUNCTIONAL REQUIREMENTS SPECIFICATION (FRS)
**System**: Construction Business Management & ERP System
**Context**: Kenya & East Africa Construction Industry

---

# SECTION 1 — DOCUMENT CONTROL

| Attribute | Detail |
| :--- | :--- |
| **Document Title** | Master Functional Requirements Specification (FRS) |
| **Version** | 1.0 |
| **Status** | Draft for Executive & Technical Review |
| **Date** | August 11, 2026 |
| **Prepared by** | Senior Business Analyst / Functional Architect |
| **Source Documents** | Master Executive BRS - Part A, Part B, Part C, Master Executive BRS Tabular |
| **Intended Audience** | Software Architects, Developers, QA Engineers, UI/UX Designers, Implementation Teams |
| **Purpose** | To translate the approved business requirements into precise, testable, and implementation-ready functional requirements. |
| **Scope** | End-to-end Construction ERP modules including Operations, Commercial, Finance, Tax, and Compliance. |
| **Requirements Notation** | FRS-[MODULE]-[NUMBER] |
| **Change-control principle**| Any changes to this FRS must trace back to an approved change in the underlying Master Executive BRS. |

---

# SECTION 2 — FRS PURPOSE

**Why the FRS exists:**
The FRS acts as the authoritative technical and functional baseline for system implementation. While the BRS defines *why* the business needs a capability and the expected business outcome, this FRS defines *what exactly the system must do* to satisfy that need. 

**Intended Users:**
Developers and Architects must use this document to derive database schemas, API contracts, UI workflows, and business logic. QA Engineers must use this document to derive test cases and validate system behavior.

**Traceability:**
Every functional requirement in this document traces back to a business requirement in the Master Executive BRS. 

> **The BRS defines the business need and expected business outcome. The FRS defines the system behaviour required to satisfy that need.**

---

# SECTION 3 — SYSTEM SCOPE

## In Scope
| Functional Area | Scope Description |
| :--- | :--- |
| **Project & Contract Mgmt** | Creation, execution, and closure of projects and client contracts. |
| **Estimation & Tendering** | BOQ import, rate build-up from first principles, and bid submission tracking. |
| **Budget & Cost Control** | Tracking of Budget vs. Actual vs. Committed vs. Accrued, including ETC/EAC forecasts. |
| **Procurement & Inventory** | Requisitions, POs, 3-Way Matching, GRNs, Material Issues, and MAP stock valuation. |
| **Labour & Payroll** | Site attendance, cost code allocation, and Kenyan statutory deductions (PAYE, NSSF, SHIF, AHL). |
| **Equipment Management** | Plant utilization logging, internal charging, and fuel monitoring. |
| **Subcontractor Management**| NCA limit validation, sub-IPC generation, retention tracking, and WHT deduction. |
| **Field Operations** | Daily Site Reports (DSR), delays, weather logging, and offline mobile capture. |
| **Commercial Management** | Progress measurement, IPC generation, Variations pricing, and Claims tracking. |
| **Financial Accounting** | AP, AR, Bank Reconciliation, and real-time General Ledger (Multi-currency). |
| **Tax & Compliance** | Integration with KRA eTIMS, VAT, WHT, NCA, DOSHS, and NEMA tracking. |
| **Reporting & Dashboards** | Executive Dashboards featuring the 100-Point Project Health Score. |

## Out of Scope
| Excluded Area | Reason for Exclusion |
| :--- | :--- |
| **Real Estate Sales** | Explicitly excluded as a separate extension; outside core construction ERP. |
| **Property Management** | Post-construction facility management is not in scope. |
| **CAD / BIM Authoring** | The system is for ERP/management, not architectural design drafting. |
| **Generic Modules** | Any generic ERP behavior that overrides construction-specific logic is excluded. |

---

# SECTION 4 — SYSTEM-WIDE FUNCTIONAL PRINCIPLES

| Principle ID | Principle Name | Description |
| :--- | :--- | :--- |
| **PRN-001** | **Project-Centric Architecture** | Every financial and operational transaction MUST identify a specific project and cost code where applicable. |
| **PRN-002** | **Transaction Propagation** | Operational events (e.g., GRN, Material Issue, Timesheet) MUST automatically generate appropriate downstream commercial, inventory, accounting, and tax transactions. |
| **PRN-003** | **Commitment Recognition** | Approved Purchase Orders and Subcontracts MUST immediately affect committed cost on the project budget. |
| **PRN-004** | **Three-Ledger Synchronization**| The Operational Cost Ledger, Commitment Ledger, and General Ledger MUST remain synchronized at all times. |
| **PRN-005** | **Revenue Lifecycle** | The system MUST maintain separate states for Earned → Certified → Billed → Collected. |
| **PRN-006** | **Cost Lifecycle** | The system MUST maintain separate states for Budget → Actual → Committed → Accrued → ETC → EAC. |
| **PRN-007** | **Auditability** | Posted accounting transactions and financial state changes MUST be immutable; corrections require explicit reversal journals. |
| **PRN-008** | **Configuration-Driven** | All tax rates (VAT, WHT, PAYE, NSSF, SHIF), regulatory limits, and effective dates MUST be configurable parameters, not hardcoded logic. |
| **PRN-009** | **Role-Based Access Control** | Users MUST only access projects, screens, and approval workflows authorized by their assigned role (RBAC). |

---

# SECTION 5 — ACTORS AND USER ROLES

| Role ID | Role | Responsibilities | Primary Modules | Approval Authority | Data Access |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **ROL-001** | MD / CEO | Executive oversight, final approvals. | Dashboards, Reports | High (Tenders, POs >2M, PVs >5M) | All Projects (View), Approvals |
| **ROL-002** | CFO | Financial strategy, cash flow, period closure. | GL, AP, AR, Treasury, Tax | High (POs >500K, PVs >1M) | All Financials |
| **ROL-003** | Commercial Manager | Portfolio commercial health, claims, VOs. | QS, Variations, Claims, Contracts | High (VOs, Subcontracts) | All Commercial Data |
| **ROL-004** | Project Manager (PM) | Project execution, budget control, DSR. | PM, Budget, Field Ops | Medium (PRs, Site DSR, Minor VOs) | Assigned Projects Only |
| **ROL-005** | Quantity Surveyor (QS) | Measurement, Valuations, IPCs, Subbies. | BOQ, QS, Subcontractors | Medium (Measurements, Sub-IPCs) | Assigned Projects Only |
| **ROL-006** | Site Engineer | Field ops, SIs, quality, DSR drafting. | Field Ops, QA, HSE, Documents | Low (Draft PRs, Draft DSRs) | Assigned Site Only |
| **ROL-007** | Procurement Manager | Vendor selection, PO generation, Pricing. | Procurement, Vendors | Medium (POs <500K) | Procurement Data |
| **ROL-008** | Storekeeper | GRN entry, Material Issues, Stock Count. | Inventory | None (Data Entry Only) | Assigned Store Only |
| **ROL-009** | Finance Manager | Day-to-day accounts, AP/AR, Tax filing. | AP, AR, GL, Tax, Banking | Medium (PVs <1M) | All Financials |
| **ROL-010** | Payroll Officer | Time & Attendance processing, statutory. | Payroll, Labour | None (Drafts Payroll) | HR/Payroll Data |
| **ROL-011** | QA/QC Officer | ITPs, NCRs, Rework tracking. | Quality, Documents | Low (NCR Generation) | Assigned Projects |
| **ROL-012** | HSE Officer | Incident logs, safety compliance, DOSHS. | HSE | None (Data Entry/Reporting) | Assigned Projects |
| **ROL-013** | Plant Manager | Equipment allocation, fuel, utilization. | Equipment | Low (Fuel Issues) | Equipment Data |
| **ROL-014** | Estimator | Tender pricing, BOQ import. | Tendering, Estimation | Low (Submit Bids) | Tenders |

*(Note: System Administrator and External Auditor roles also exist with standard IT/Audit scopes).*

---

# SECTION 6 — FUNCTIONAL REQUIREMENT ID STANDARD

Requirements are numbered `FRS-[MODULE]-[NUMBER]`. 
Modules: CRM, TND (Tender), EST (Estimation), CTR (Contracts), PRJ (Project), BUD (Budget), PRC (Procurement), INV (Inventory), LAB (Labour), PAY (Payroll), EQP (Equipment), SUB (Subcontractors), FLD (Field Ops), QAL (Quality), HSE, DOC, QS (Commercial), VAR (Variations), CLM (Claims), BIL (Billing), AP, BNK (Banking), GL, TAX, WIP, RPT (Reporting), DASH (Dashboard).

---

# SECTION 9 — MODULE-BY-MODULE FRS

## 9.1 Business Development / CRM

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-CRM-001** | **Create Opportunity** | The system shall allow authorized users to create an Opportunity capturing Name, Client, Project Type, Estimated Value (KES), Expected Tender Date, and Win Probability. |
| **FRS-CRM-002** | **Opportunity Pipeline Stages** | The system shall enforce progression through stages: Identified → Evaluating → Tendering → Submitted → Awarded / Lost. |
| **FRS-CRM-003** | **Opportunity Conversion** | The system shall allow an Opportunity to be converted to a Tender Profile, locking the CRM record and inheriting client and value metadata. |
| **FRS-CRM-004** | **Loss Analysis** | The system shall require a loss reason code (e.g., Price, Capability) when an Opportunity is marked as Lost, for win/loss reporting. |

## 9.2 Tender Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-TND-001** | **Tender Workspace** | The system shall create a dedicated Tender Workspace linked to an Opportunity for document storage (ITT, Drawings, Specs). |
| **FRS-TND-002** | **Site Visit Tracking** | The system shall record mandatory tender site visit dates, attendees, and allow attachment of site visit reports/photos. |
| **FRS-TND-003** | **Bid Bond Register** | The system shall track Bid Bond requests, issuing bank/insurer, bond amount, validity period, and release status. |
| **FRS-TND-004** | **Tender Cost Tracking** | The system shall allocate internal costs (travel, printing, bond fees) incurred during bidding to a specific Tender Cost Code. |
| **FRS-TND-005** | **Go/No-Go Approval** | The system shall enforce a mandatory Go/No-Go approval workflow by the MD/CEO before the tender can be marked as 'Submitted'. |

## 9.3 Estimation & BOQ

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-EST-001** | **BOQ Hierarchy & SMM** | The system shall enforce BOQ structuring in line with SMM 2008 (Preliminaries, Elements, Items) and standard UOMs (SM, CM, LM, NO, KG). |
| **FRS-EST-002** | **BOQ Import** | The system shall allow importing an unpriced BOQ from Excel/CSV, validating UOMs and hierarchy automatically. |
| **FRS-EST-003** | **First Principles Rate Build-Up** | The system shall calculate BOQ Item Rates by aggregating Labour, Material, Plant, and Subcontract costs, plus a configurable OH&P markup %. |
| **FRS-EST-004** | **Resource Library Integration** | The system shall pull base material and labour rates from a centralized Resource Library to populate the rate build-up. |

## 9.4 Contract Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-CTR-001** | **Contract Generation** | The system shall automatically generate a Contract Profile when a Tender is marked 'Awarded', locking the original BOQ sum as the 'Original Contract Value'. |
| **FRS-CTR-002** | **Contract Value Tracking** | The system shall strictly compute 'Current Contract Value' as: Original Contract Value + Executed Approved Variations. |
| **FRS-CTR-003** | **Retention Rules Engine** | The system shall allow configuration of a Retention % per certificate and a Retention Cap % (e.g., 10% capped at 5% of Contract Sum). |
| **FRS-CTR-004** | **Advance Recovery Engine** | The system shall track Advance Payments and apply automatic amortized recovery deductions against subsequent IPCs. |
| **FRS-CTR-005** | **LAD Calculation** | The system shall compute Liquidated Ascertained Damages (LADs) if actual completion exceeds the revised completion date, using the contract's daily LAD rate. |

## 9.5 Project Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-PRJ-001** | **Project Workspace Creation** | The system shall provision a Project Workspace upon contract activation, assigning a unique Project Code (e.g., PRJ-001). |
| **FRS-PRJ-002** | **Cost Code Hierarchy (WBS)** | The system shall mandate the creation of a Work Breakdown Structure (Cost Codes) categorized by Phase and Cost Type (Labour, Material, Plant, Subcontract, Overhead). |
| **FRS-PRJ-003** | **Project Access Control** | The system shall restrict project data access based on assigned Project Team members (PM, QS, Site Eng) via RBAC. |

## 9.6 Budget & Cost Control

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-BUD-001** | **Baseline Budget Allocation** | The system shall require the total baseline budget allocation across cost codes to equal the Current Contract Value minus projected margin. |
| **FRS-BUD-002** | **Committed Cost Recognition** | The system shall automatically increase a cost code's 'Committed Cost' when a Purchase Order or Subcontract is approved. |
| **FRS-BUD-003** | **Actual Cost Recognition** | The system shall automatically increase a cost code's 'Actual Cost' when supplier invoices, payroll, or subcontract IPCs are posted. |
| **FRS-BUD-004** | **Accrued Cost Recognition** | The system shall calculate 'Accrued Cost' for GRNs received but not yet invoiced. |
| **FRS-BUD-005** | **Cost Exposure & Forecast** | The system shall compute 'Total Cost Exposure' = Actual + Committed + Accrued. It shall flag alerts if Exposure > Budget. |

## 9.7 Procurement

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-PRC-001** | **Purchase Requisition (PR)** | The system shall allow users to create PRs specifying item, qty, required date, project, and cost code. |
| **FRS-PRC-002** | **PR Budget Validation** | The system shall hard-stop or require exception approval if a PR pushes the cost code's total exposure above its budget limit. |
| **FRS-PRC-003** | **PO Conversion & Terms** | The system shall convert approved PRs into POs, generating a PDF with T&Cs and freezing the commitment against the budget. |
| **FRS-PRC-004** | **Supplier Compliance Lock** | The system shall prevent PO issuance to suppliers whose Tax Compliance Certificate (TCC) or NCA registration is expired in the Vendor Master. |

## 9.8 Inventory / Stores

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-INV-001** | **Goods Receipt Note (GRN)** | The system shall allow storekeepers to enter GRNs against POs. GRN Qty cannot exceed PO Qty + configured tolerance (e.g., 5%). |
| **FRS-INV-002** | **Material Issue to WIP** | The system shall process Material Issues to a project/cost code. This action must Debit Project Cost and Credit Inventory. |
| **FRS-INV-003** | **Moving Average Price (MAP)** | The system shall value inventory using MAP: (Value of Existing + Value of New) / (Qty Existing + Qty New). |
| **FRS-INV-004** | **Inter-Site Transfers** | The system shall process stock transfers between site stores, dynamically reallocating costs between the respective project ledgers. |

## 9.9 Labour / Workforce

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-LAB-001** | **Muster Roll / Attendance** | The system shall capture daily site attendance (hours worked) per worker, distinguishing between permanent, contract, and casual labour. |
| **FRS-LAB-002** | **Cost Code Allocation** | The system shall mandate the allocation of worker timesheet hours to specific project Cost Codes (e.g., 4hrs Concrete, 4hrs Formwork). |
| **FRS-LAB-003** | **Overtime Multiplier** | The system shall compute OT at 1.5x (normal OT) and 2.0x (Sunday/Holiday) based on attendance data and Kenyan labour laws. |

## 9.10 Payroll

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-PAY-001** | **PAYE Computation Engine** | The system shall compute PAYE using configurable Kenyan tax bands on Taxable Pay (Gross - NSSF - Mortgage), deducting personal/insurance reliefs. |
| **FRS-PAY-002** | **NSSF Computation** | The system shall compute Tier I and Tier II NSSF deductions (6% employee + 6% employer) subject to configured Lower/Upper Earnings Limits. |
| **FRS-PAY-003** | **SHIF Computation** | The system shall compute SHIF deductions at a configured rate (e.g., 2.75%) of Gross Pay without an upper cap. |
| **FRS-PAY-004** | **AHL Computation** | The system shall compute Affordable Housing Levy (AHL) at a configured rate (e.g., 1.5% employee + 1.5% employer) on Gross Pay. |
| **FRS-PAY-005** | **Statutory Exports** | The system shall generate exact CSV exports required for KRA iTax (P10) and NSSF portal uploads. |
| **FRS-PAY-006** | **Payroll Journal Auto-Posting** | The system shall generate a GL journal upon payroll approval: Dr Project Cost (Gross + Employer Taxes), Cr Net Payable, Cr Statutory Payables. |

## 9.11 Equipment / Plant

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-EQP-001** | **Utilization Logging** | The system shall record daily equipment logs: Available Hrs, Working Hrs, Idle Hrs, Breakdown Hrs. |
| **FRS-EQP-002** | **Internal Cost Charging** | The system shall charge Project Costs based on: Working Hours * Configured Internal Hourly Rate for the asset. |
| **FRS-EQP-003** | **Fuel Monitoring** | The system shall log daily fuel issues to specific assets and flag variance alerts if Liters-Per-Hour consumption exceeds OEM standards by >15%. |

## 9.12 Subcontractor Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-SUB-001** | **Subcontract Value Limit** | The system shall prevent a subcontract award sum from exceeding the subcontractor's registered NCA category limit. |
| **FRS-SUB-002** | **Subcontract Valuation** | The system shall allow the QS to certify Subcontractor work done against their specific subcontract BOQ. |
| **FRS-SUB-003** | **Sub-IPC Computation** | The system shall compute Net Payable = Gross Work - Sub Retention - Sub Advance - Contra Charges - WHT (3% resident / 20% non-resident) - Prev Certified. |
| **FRS-SUB-004** | **Retention Segregation** | The system shall track Subcontractor Retention Payable strictly separate from Client Retention Receivable in the GL. |

## 9.13 Field Operations (Daily Site Reports)

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FLD-001** | **DSR Generation** | The system shall mandate a daily DSR per site capturing AM/PM Weather, Labour count, Equipment status, Delays, and Site Instructions. |
| **FRS-FLD-002** | **Offline Mobile Capture** | The mobile interface shall allow DSR creation and photo capture entirely offline, syncing payloads when connectivity is restored. |
| **FRS-FLD-003** | **DSR Lock** | The system shall lock the DSR from editing once digitally signed by the PM, acting as an immutable project record for claims. |

## 9.14 Quality Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-QAL-001** | **Test Tracking** | The system shall log mandatory quality tests (e.g., Concrete Cubes) and auto-flag the PM if limits fail. |
| **FRS-QAL-002** | **NCR Workflow** | The system shall enforce an NCR lifecycle: Draft → Open → Action Proposed → Action Complete → Verified Closed. |
| **FRS-QAL-003** | **Rework Costing** | The system shall require the allocation of a cost code and KES value for any rework associated with closing an NCR. |

## 9.15 HSE (Health, Safety, Environment)

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-HSE-001** | **Incident Categorization** | The system shall mandate incident classification: Near Miss, First Aid, Medical, LTI, Fatal. |
| **FRS-HSE-002** | **DOSHS SLA Alerts** | The system shall trigger automated alerts for Fatal incidents (24hr reporting SLA) and >3 day incapacity (7 day SLA) to ensure DOSHS compliance. |
| **FRS-HSE-003** | **Form DOSH 1 Auto-fill** | The system shall automatically map incident data and employee details to the statutory Form DOSH 1 for export. |
