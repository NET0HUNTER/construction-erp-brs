# CONSTRUCTION BUSINESS MANAGEMENT & ERP PLATFORM
## MASTER BUSINESS REQUIREMENTS SPECIFICATION
### Executive Business Requirements Document

*   **Domain:** Construction Enterprise Resource Planning, Project Controls & Business Management
*   **Primary Market:** Kenya
*   **Regional Expansion:** East Africa / EAC
*   **Document Level:** Executive / Business Requirements
*   **Document Purpose:** Foundation for Functional Requirements, Solution Architecture, Product Design and Implementation
*   **Status:** Master Executive Baseline
*   **Source Basis:** Consolidated Construction BRS Parts B & C and associated construction-business requirements material

## DOCUMENT CONTROL

| Item | Description |
| :--- | :--- |
| **Document** | Construction Business Management & ERP Platform — Master BRS |
| **Level** | Executive Business Requirements |
| **Primary Geography** | Kenya |
| **Expansion Geography** | East African Community |
| **Industry** | Construction |
| **Primary Operating Model** | Contractor / Construction Enterprise |
| **Supported Models** | General Building, Civil Engineering, Specialist/MEP, Design-and-Build, Developer/Contractor |
| **Primary Business Dimension** | Project |
| **Primary Financial Dimension** | Project + Cost Code/WBS |
| **Core Control Objective** | Real-Time Project Financial Control |
| **Core Accounting Principle** | Operational transactions automatically flow into financial and project ledgers |
| **Compliance Orientation** | Kenya-first, configurable for regional expansion |
| **Source Documents** | MASTER_BRS_PART_B, MASTER_BRS_PART_C and accompanying construction BRS material |

---

## 1. EXECUTIVE SUMMARY & BUSINESS CONTEXT

| Req ID | Business Context & Vision |
| :--- | :--- |
| **EXC-001** | **Construction is not trading:** A construction company does not simply purchase goods, sell goods and recognize profit. It operates long-duration projects where commercial value, progress, rights, costs, and cash occur at different points. |
| **EXC-002** | **Project Complexities:** Projects may have work physically completed but not certified; certified but not invoiced; invoiced but not collected; materials ordered but not delivered; retention trapped until DLP; or apparent accounting profit while facing severe cash pressure. |
| **EXC-003** | **Core Business Problem:** Management must know exactly what the business has committed, spent, earned, billed, collected, owes, remains to spend, remains to collect, and whether each project is still profitable at any point in time. |
| **EXC-004** | **Platform Definition:** The proposed platform is not simply an accounting system. It is a **project-centric construction business operating and financial control platform.** |
| **EXC-005** | **Real-Time Control:** The system must eliminate data silos and provide immediate financial health at both project and portfolio level. |

---

## 2. STRATEGIC BUSINESS OBJECTIVES

| Req ID | Strategic Objective | Description |
| :--- | :--- | :--- |
| **OBJ-001** | **Protect Project Profitability** | Continuously compare Budget → Actual → Committed → Accrued → Forecast → Final Cost against Contract Value → Approved Variations → Earned → Certified → Billed → Collected. |
| **OBJ-002** | **Control Construction Costs** | Every cost must be attributable to: project, cost code, WBS, cost type, activity, supplier/subcontractor, and source transaction. |
| **OBJ-003** | **Control Commitments** | POs and subcontract awards must be recognized as project commitments immediately before cash is spent, affecting budget visibility instantly. |
| **OBJ-004** | **Control Cash Flow** | Distinguish accounting profit, project profitability, cash position, receivables, retention, payables, committed payments, and future expenditure. |
| **OBJ-005** | **Improve Commercial Control**| Control BOQ quantities, valuations, variations, claims, EOTs, retention, advances, deductions, subcontractor certificates, and final accounts. |
| **OBJ-006** | **Operational Visibility** | Management must know what is happening on each site without relying on manual calls, spreadsheets or WhatsApp. |
| **OBJ-007** | **Fraud Prevention** | Prevent/expose phantom deliveries, duplicate invoices, ghost workers, price inflation, inventory shrinkage, split purchasing, and uncontrolled variations. |
| **OBJ-008** | **Regulatory Compliance** | Support configurable compliance with Kenyan requirements (NCA, KRA, NEMA, DOSHS, PPRA) allowing future changes without redesign. |

---

## 3. FUNDAMENTAL BUSINESS DESIGN PRINCIPLES

| Req ID | Principle | Application in System |
| :--- | :--- | :--- |
| **DP-001** | **Project-Centric Model** | The project is the primary operational and financial dimension. Every material transaction traces to a project/cost code. |
| **DP-002** | **Single Point of Entry** | Information is entered where the operational event occurs (e.g., storekeeper receives cement). The system propagates it automatically. No manual re-entry by Finance. |
| **DP-003** | **Real-Time Commitment** | Approved POs and Subcontracts immediately create project commitments. |
| **DP-004** | **Revenue Lifecycle** | Distinguish: Work Done → Earned → Certified → Billed → Collected. These are not interchangeable states. |
| **DP-005** | **Full Cost Lifecycle** | Distinguish: Actual Cost, Accrued Cost, Committed Cost, Forecast Remaining Cost = Forecast Final Cost. |
| **DP-006** | **Configurable Compliance** | Tax rates, statutory bands, and compliance rules must be configurable, never hard-coded. |
| **DP-007** | **Three-Ledger Model** | Synchronized views of: 1. Operational Cost Ledger 2. Commitment Ledger 3. Financial General Ledger. |
| **DP-008** | **Immutable Auditability**| Posted records are not deleted; they are reversed. Audit retains user, timestamp, action, old state, new state. |
| **DP-009** | **Digital Twin Concept** | Physical events (Material Delivery) trigger Digital consequences (PO→GRN→Inventory→Commitment Reduction→Accrued Cost→AP Liability). |

---

## 4. EXECUTIVE BUSINESS REQUIREMENTS BY MODULE

### 4.1 Tender & Business Development

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **TND-001** | **CRM & Opportunity Lifecycle** | Capture opportunity, client, project type, estimated value, tender date, probability. Lifecycle: Identified → Evaluating → Tendering → Submitted → Awarded/Lost. |
| **TND-002** | **Tender Management** | Manage ITT, drawings, BOQ, addenda, site visits, RFQs, estimation, and bid bonds. |
| **TND-003** | **Executive Go/No-Go** | Management must know expected value, estimated cost, expected margin, cash-flow profile, risks, and compliance requirements before submission. |

### 4.2 Estimation & BOQ Management

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **EST-001** | **First-Principles Build-up** | Support rate build-up: Labour + Materials + Plant + Subcontract + Overheads & Profit. |
| **EST-002** | **Standard Methods** | BOQs must follow the Standard Method of Measurement of Building Works for East Africa (preliminaries, concrete, masonry, etc.). |
| **EST-003** | **Resource Library** | Maintain current labour rates, material supplier prices, plant rates, and escalation factors. |
| **EST-004** | **Estimate Comparison** | Allow comparison of Tender Estimate vs Awarded Contract, and Original Budget vs Actual Performance. |

### 4.3 Contract & Project Management

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **CTR-001** | **Contract Lifecycle** | Distinguish: Original Contract Value → Approved Variations → Current Contract Value → Pending Variations → Forecast Final Contract Value. |
| **CTR-002** | **Contract Attributes** | Track retention, advance, performance bond, insurance, Liquidated Damages (LAD), and Defects Liability Period (DLP). |
| **PRJ-001** | **Project Workspace** | Each contract becomes a workspace containing WBS, budgets, schedules, procurement, labour, equipment, and progress. |
| **PRJ-002** | **Cost-Code Budgets** | Every cost code exposes: Budget, Actual, Committed, Accrued, Forecast. Answering: *Where is the project budget going?* |

### 4.4 Procurement & Inventory

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **PRC-001** | **Controlled Lifecycle** | PR → Budget Check → RFQ → Quote Comparison → Approval → PO → Commitment → GRN → Invoice → Payment. |
| **PRC-002** | **Budget Blocks** | Purchase Requisitions (PRs) must be checked against available project budgets before approval. |
| **PRC-003** | **Three-Way Matching** | Strict matching of PO = GRN = Invoice before AP payment approval. |
| **INV-001** | **Material Accounting** | Material issued to a project automatically creates: Dr Project WIP/Cost and Cr Inventory. |
| **INV-002** | **Executive Inventory View**| Identify what was purchased, received, remaining, issued, theoretically required, actually consumed, and wasted. |

### 4.5 Workforce, Labour & Payroll

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **PAY-001** | **Labour Allocation** | System must allocate labour costs directly to the project and cost code based on site timesheets/attendance. |
| **PAY-002** | **Gross Cost Posting** | Gross labour cost, including employer statutory contributions, must flow automatically into project cost. |
| **PAY-003** | **Statutory Payroll** | Accommodate PAYE, NSSF, SHIF, AHL, overtime, casual labour, and off-cycle payrolls with configurable effective dates. |

### 4.6 Plant & Equipment

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **EQP-001** | **Equipment Costing** | Equipment Hours Worked × Internal Charge Rate = Project Plant Cost. |
| **EQP-002** | **Utilization Metrics** | Calculate Utilization % = Working Hours / Available Hours. Track idle time and breakdown time. |
| **EQP-003** | **Fuel Monitoring** | Track fuel consumption against specific machinery and flag abnormal fuel variance (theft). |

### 4.7 Subcontractor Management

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **SUB-001** | **Prequalification** | Enforce NCA category, TCC, insurance, and compliance before award. |
| **SUB-002** | **Subcontract Commitments** | Subcontractor commitments must be recorded immediately upon award against the project budget. |
| **SUB-003** | **Subcontractor Payments**| Automatically calculate: gross work - retention - advance recovery - contra charges - WHT = net payable. |
| **SUB-004** | **Subcontract Retention** | Separately track subcontractor retention as a liability, distinct from client retention receivable. |

### 4.8 Field Operations, Quality & HSE

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **FLD-001** | **Daily Site Reports (DSR)** | Capture weather, labour, equipment, progress, delays, instructions, and photos. Crucial evidence for EOTs and variations. |
| **FLD-002** | **Offline Mobile Capability**| Field app requires offline capture, local queueing, and background sync due to poor site connectivity. |
| **QUA-001** | **Quality Control (NCR)** | Track Inspections, Test Plans, concrete cube tests, and Non-Conformance Reports (NCR) through root-cause/CAPA closure. |
| **HSE-001** | **Safety & Environment** | Manage PPE, toolbox talks, permits-to-work, LTIFR, DOSHS incident reporting, and NEMA environmental audits. |

### 4.9 Commercial Measurement & Billing

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **VAR-001** | **Variation Lifecycle** | Potential → Pending Submission → Submitted → Under Review → Approved → Executed. Only Approved variations change contract value. |
| **CLM-001** | **Claims Management** | EOT, disruption, prolongation, acceleration. Claims must be linked to digital evidence (DSRs, photos, RFIs). |
| **QS-001** | **Progress Measurement** | QS must measure actual physical work. Valuation = Work Executed + Materials on Site + Approved Executed Variations. |
| **IPC-001** | **Payment Certificates** | Calculate: Gross Valuation - Retention - Advance Recovery - Previous Certified = Current Net. Plus VAT - WHT = Net Payable. |
| **BIL-001** | **AR Distinct States** | AR must distinguish: Billed, Certified but not billed, Uncertified/WIP, Retention, and Disputed. |
| **RET-001** | **Retention Lifecycle** | Track Retention Created → Held → Practical Completion → First Release → DLP → Final Release. |

### 4.10 Financial Accounting & Treasury

| Req ID | Requirement | Description |
| :--- | :--- | :--- |
| **FIN-001** | **Automatic Double-Entry** | Operational transactions must automatically generate double-entry GL postings. No manual finance re-entry. |
| **FIN-002** | **WIP & Revenue Recognition**| Distinguish Work Earned vs Work Billed. Use Percentage of Completion: % Complete = Actual Cost / Estimated Total Cost. |
| **FIN-003** | **Over/Under Billing** | If Billed > Earned = Over-billing liability. If Earned > Billed = Unbilled revenue (WIP asset). |
| **AP-001** | **Accounts Payable Control**| Invoice capture, eTIMS validation, 3-way matching, WHT, and payment scheduling. Invoice existence does not equal payment-ready. |
| **TRZ-001** | **Cash Forecasting** | 12-week rolling cash flow: Opening Cash + Forecast Inflows (AR) - Forecast Outflows (AP/Payroll) = Forecast Closing Cash. |

---

## 5. CORE MANAGEMENT INFORMATION MODELS

| Model ID | Executive View / Logic |
| :--- | :--- |
| **MOD-001** | **Project Profitability Engine:** Current Cost Exposure = (Actual + Committed + Accrued). Forecast Final Cost = (Cost Exposure + ETC). Forecast Profit = (Current Contract Value - Forecast Final Cost). |
| **MOD-002** | **Cost-to-Complete Warnings:** Management must be instantly alerted if Forecast Final Cost > Contract Value (forecasting a loss). |
| **MOD-003** | **Project Health Score (100pt):** Cost (25%), Schedule (25%), Cash (20%), Quality (10%), Safety (10%), Commercial Exposure (10%). Green: 85-100, Amber: 70-84, Red: <70. |
| **MOD-004** | **Project Single Source of Truth:** One snapshot showing Contract Value, Physical Progress, Budget vs Actuals vs Forecast Cost, Earned vs Billed Revenue, Cash Exposure, and Risk metrics. |

---

## 6. EXECUTIVE DASHBOARD & OVERSIGHT

| Executive Area | Key Questions the System Must Answer |
| :--- | :--- |
| **Portfolio** | How much work are we executing? How profitable is the portfolio? Which projects are RED? Where is margin deteriorating? |
| **Cash** | How much cash do we have? What is expected in? What must go out? What is trapped in retention? Which clients are overdue? |
| **Projects** | Which project is overspending? Which is behind schedule? Which is forecast to lose money? What are our largest commitments? |
| **Commercial**| What variations are pending? How much is at risk? Which claims are unresolved? How much retention is trapped? |
| **Procurement** | What has been ordered? What has arrived? What has been invoiced? Which supplier prices are abnormally high? |
| **Operations** | What work was completed? How productive are workers? How efficiently are machines operating? Where is material wastage occurring? |

---

## 7. CRITICAL BUSINESS SUCCESS CRITERIA

The platform is **successful** when the company can demonstrate that:
1. A project manager can see project budget, actual, committed, accrued and forecast costs without requesting a spreadsheet from Finance.
2. Finance can trace a project cost from GL back to its originating operational transaction.
3. Management can see project profitability before project completion.
4. Procurement cannot create uncontrolled commitments.
5. Storekeepers cannot create financial obligations without appropriate procurement records.
6. QS can generate valuations from measurable project progress.
7. Approved IPCs automatically flow into billing and receivables.
8. Billing automatically flows into tax processing (eTIMS).
9. Payments automatically flow into bank reconciliation.
10. Variations only flow into contract value and budget after appropriate approval.
11. Executives can identify deteriorating projects without manually consolidating spreadsheets.

---

## 8. FINAL EXECUTIVE POSITION

This platform should not be positioned internally merely as *"An ERP for construction."* 

The fundamental business requirement is for:
> **An integrated construction enterprise operating system that creates a digital twin of every project and connects physical execution, commercial control, procurement, resources, compliance, accounting, cash and profitability into one real-time management system.**

Its purpose is to allow management to understand:
*   what is happening,
*   why it is happening,
*   what it is costing,
*   what has been committed, earned, certified, billed, and collected,
*   what remains to be spent and collected,
*   and ultimately: **whether the business is actually going to make money on the project.**

**The ultimate design truth:** Capture the business event once, at its source, and propagate its operational, commercial, financial, tax, compliance and management consequences automatically and traceably across the enterprise.
