# CONSTRUCTION BUSINESS MANAGEMENT & ERP SYSTEM
# BUSINESS REQUIREMENTS SPECIFICATION (BRS)

## Document Control
- **Document Title**: Construction Business Management & ERP System — Business Requirements Specification
- **Version**: 1.0
- **Date**: August 2026
- **Status**: Draft for Review
- **Industry**: Construction & Engineering
- **Primary Context**: Kenyan construction businesses, with capability for broader East African operations
- **Document Purpose**: Executive business documentation / requirements baseline
- **Intended Future Use**: Business requirements → process models → functional requirements → technical architecture → implementation

---

## PART 1: EXECUTIVE OVERVIEW

### 1. Executive Summary
A construction company is fundamentally different from a conventional trading or retail business. The system's central objective is **REAL-TIME PROJECT FINANCIAL CONTROL**. 

The core business problem in construction is fragmented information across multiple stakeholders: project managers, quantity surveyors (QS), procurement officers, accounts departments, and site managers. This fragmentation results in delayed cost recognition, blind spots in commitments, inaccurate revenue recognition, and ultimately, surprises in project profitability. Management needs to know the forecast profitability at any point in time, accurately reflecting all physical progress, commercial variations, and financial commitments.

The fundamental unit of control is the **PROJECT**. Every operational event—from a bag of cement arriving on site to a casual laborer working half a day—has a direct financial consequence that must be captured at the source and mapped to the project ledger.

**System Vision:**
> "An integrated construction business management platform that connects the complete project lifecycle—from tendering and estimation through construction execution, commercial management, procurement, workforce, subcontractors, financial accounting, tax compliance and project closeout—while maintaining real-time visibility of project cost, revenue, cash flow, and profitability."

### 2. Business Context

The ERP system must operate seamlessly within the specific commercial and regulatory realities of the East African construction industry, with a primary focus on Kenya.

- **Primary Market**: Kenya
- **Regulatory Environment**: 
  - NCA (National Construction Authority) compliance
  - KRA (Kenya Revenue Authority) / eTIMS integration for electronic tax invoicing
  - NEMA (National Environment Management Authority) compliance tracking
  - DOSHS (Directorate of Occupational Safety and Health Services) reporting
- **Currency**: KES (Kenyan Shilling) as base currency, with multi-currency support (USD, EUR, GBP) for imported materials, specialized subcontracts, or donor-funded projects.
- **Tax & Statutory Regime (Current as of 2026)**:
  - VAT (Value Added Tax): 16% standard rate (with zero-rated and exempt handling)
  - WHT (Withholding Tax): 3% on local services/subcontracts, up to 20% on foreign services
  - PAYE (Pay As You Earn): Graduated scale for permanent employees
  - SHIF (Social Health Insurance Fund): 2.75% of gross pay
  - NSSF (National Social Security Fund): 12% (6% employer, 6% employee) subject to upper limits
  - AHL (Affordable Housing Levy): 3% (1.5% employer, 1.5% employee)
  - Corporate Tax: 30% standard
- **Contract Standards**: 
  - JBC (Joint Building Council) for private building works
  - FIDIC (International Federation of Consulting Engineers) for infrastructure and civil works
  - PPRA (Public Procurement Regulatory Authority) for government/public works
- **Measurement Standard**: Standard Method of Measurement for Eastern Africa (2nd Edition, 2008)
- **NCA Categories**: Capability to handle contractors from NCA 1 (Unlimited capacity) through NCA 8 (up to KES 10M limits).

### 3. Business Models Supported

The ERP must adapt to various contracting models, configurable at the company and project levels.

#### 3.1 General Building Contractor (Req ID: FR-BM-001)
Focuses on commercial, residential, and institutional buildings.
- **Key Needs**: Complex Bill of Quantities (BOQ) management, extensive subcontractor coordination, material reconciliation, JBC contract administration, retention tracking, and defects liability management.

#### 3.2 Civil Engineering Contractor (Req ID: FR-BM-002)
Focuses on roads, dams, bridges, and heavy infrastructure.
- **Key Needs**: Heavy equipment management, plant utilization and depreciation, bulk material logistics (fuel, aggregates, bitumen), weather impact tracking, FIDIC contract administration, and complex unit rate analysis.

#### 3.3 Specialist Contractor (Req ID: FR-BM-003)
Focuses on trades like MEP (Mechanical, Electrical, Plumbing), HVAC, or structural steel.
- **Key Needs**: Detailed estimation, inventory management for high-value components, import logistics tracking, specialized labor productivity, and milestone-based billing against main contractor payment certificates.

#### 3.4 Design-and-Build Contractor (Req ID: FR-BM-004)
Manages both design and execution phases under a single contract.
- **Key Needs**: Phase gate approvals, design cost tracking, early procurement of long-lead items before final design, fast-track construction management, and lump-sum milestone billing.

#### 3.5 Developer/Contractor Hybrid (Req ID: FR-BM-005)
Acts as both the real estate developer and the main contractor (requires separate extension).
- **Key Needs**: Separation of development company accounts from construction company accounts, intercompany billing, sales and CRM for off-plan property sales, unit handovers, and facility management transition.

### 4. Core Design Principles

1. **Project-Centric Architecture**: The project is the primary business object. All ledgers, inventories, and resources orbit the project dimension.
2. **Single Point of Data Entry**: Every financially relevant operational transaction (e.g., Goods Receipt Note) must be traceable end-to-end to the General Ledger without duplicate manual entry.
3. **Real-Time Committed Cost Visibility**: Purchase Orders and Subcontract Awards must immediately register as committed costs against the project budget before any invoices are received.
4. **Distinct Revenue Lifecycle**: The system must decouple physical progress (Earned) from QS certification (Certified), client invoicing (Billed), and cash receipt (Collected).
5. **Comprehensive Cost Lifecycle**: Total Exposure = Actual Costs (Invoiced) + Accrued Costs (Received but unbilled) + Committed Costs (Ordered but unreceived) + Forecast to Complete.
6. **Configuration-Driven Compliance**: Tax rates, statutory deductions, and compliance rules must be parameter-driven, not hardcoded, to accommodate future legislative changes.
7. **Appropriate Engineering**: The system must be practical for Kenyan SMEs to large contractors—avoiding over-complexity while maintaining strict financial integrity.

### 5. Business Entity Hierarchy

The system data model follows a strict hierarchy centering on the Project Digital Twin.

```text
COMPANY
├── Clients
├── Employees
├── Subcontractors
├── Suppliers
├── Assets (Plant & Equipment)
├── Bank Accounts
├── Tax Records (KRA PINs, Compliance Certs)
├── General Ledger (Chart of Accounts)
└── PROJECTS
    ├── Budgets (Cost Codes / WBS)
    ├── BOQs (Bill of Quantities)
    ├── Contracts (Prime & Subcontracts)
    ├── Site Locations / Zones
    ├── Schedules (Gantt / Milestones)
    ├── Resources (Allocated Labour & Equipment)
    ├── Documents (Drawings, Specs)
    ├── Risks & Issues
    ├── RFIs (Requests for Information)
    ├── Variations (Change Orders)
    ├── Progress Reports
    └── Financials (Invoices, Payments, Retentions)
```

### 6. End-to-End Business Process Model

The ERP must facilitate the complete project lifecycle seamlessly:

```mermaid
flowchart TD
    BD[Business Development] --> Opp[Opportunity]
    Opp --> Tender[Tender/Estimation]
    Tender --> BOQ[BOQ & Pricing]
    BOQ --> Bid[Bid Approval & Submission]
    Bid --> Award[Award & Contract]
    Award --> Proj[Project Setup]
    Proj --> Budg[Budget & Cost Codes]
    Budg --> Sched[Schedule & Resource Plan]
    
    Sched --> Proc[Procurement]
    Proc --> Mat[Material Receipt & Inventory]
    
    Sched --> Lab[Labour & Timesheets]
    
    Sched --> Sub[Subcontractor Management]
    
    Sched --> Equip[Equipment Utilization]
    
    Mat --> Exec[Construction Execution]
    Lab --> Exec
    Sub --> Exec
    Equip --> Exec
    
    Exec --> Prog[Progress & Daily Reports]
    Prog --> Var[Variations / Claims]
    Prog --> Meas[Measurement & Valuation]
    Meas --> Cert[Certification]
    Cert --> Bill[Billing / eTIMS Invoice]
    Bill --> AR[AR & Collection]
    AR --> Cash[Cash Flow Management]
    
    Exec --> Cost[Actual & Committed Costs]
    Cost --> WIP[WIP & Job Costing]
    WIP --> CTC[Cost to Complete Forecast]
    CTC --> Prof[Profitability Analysis]
    
    Prof --> Close[Final Account & Handover]
    Close --> DLP[Defects Liability Period]
    DLP --> Ret[Final Retention Release]
```

### 7. Critical Transaction Flows

#### 7.1 Material Purchase & Consumption (FR-TF-001)
`Purchase Requisition (Site) → Purchase Order (Procurement) → Goods Receipt Note (Site Store) → Inventory Update → Material Issue (Site) → Project Cost Ledger (Job Costing) → Supplier Invoice (Accounts) → AP → Payment → General Ledger`

#### 7.2 Labour & Payroll (FR-TF-002)
`Employee Record → Site Attendance / Biometrics → Timesheet Allocation (by Cost Code) → Payroll Processing → Project Labour Cost Allocation → Statutory Deductions (KRA/NSSF/SHIF/AHL) → GL → Wage Payment (M-Pesa/Bank)`

#### 7.3 Subcontractor Management (FR-TF-003)
`Subcontract Agreement → Committed Cost Update → Work Execution → Joint Measurement → Payment Certificate (QS) → Retention Withholding → WHT Deduction → AP Recognition → Payment → GL`

#### 7.4 Client Revenue Cycle (FR-TF-004)
`Work Execution → QS Measurement (Application for Payment) → Consultant Valuation → Payment Certificate → Client Invoice (eTIMS integrated) → AR Recognition → VAT Output → GL → Cash Collection → Bank Reconciliation`

#### 7.5 Variation Management (FR-TF-005)
`Site Issue / RFI → Potential Variation Identification → Cost Estimate → Client Submission → Approval (Architect/Engineer) → Prime Contract Update → Project Budget Update → Execution → Measurement → Billing → Revenue Recognition`

### 8. Financial Control Matrix

The system must definitively answer the following key management questions at any given moment:

| Management Question | System Data Source | Calculation / Logic |
| :--- | :--- | :--- |
| **What did we agree to build?** | Prime Contract & BOQ | Original Contract Value |
| **What changes have occurred?** | Approved Variations | Sum of Approved Change Orders |
| **What is our current target?** | Revised Contract Value | Original Contract + Approved Variations |
| **What did we budget to spend?** | Project Cost Budget | Original Baseline Budget |
| **What have we spent to date?** | Actual Costs | Posted Material Issues, Labour, Plant, Subcontractor Certs, Overheads |
| **What are we legally obliged to pay?**| Committed Costs | Open POs + Open Subcontracts - Invoiced Amounts |
| **What is our total current exposure?**| Total Cost to Date | Actual Costs + Committed Costs |
| **How much will it cost to finish?** | Cost to Complete (CTC) | (Revised Budget - Total Cost to Date) * Performance Factor |
| **What will the total cost be?** | Forecast Final Cost (FFC)| Total Cost to Date + CTC |
| **What have we earned?** | Work in Progress (WIP) | (Physical % Complete * Revised Contract Value) |
| **What have we billed?** | Certified & Invoiced | Total of Approved Client Payment Certificates |
| **What are we owed?** | Accounts Receivable | Billed - Cash Collected - Retentions |
| **Are we making money?** | Forecast Margin | Revised Contract Value - Forecast Final Cost |
| **Are we cash positive?** | Project Cash Flow | Cash Collected - Cash Paid Out |

### 9. The True Financial Model

The ERP must maintain rigid separation and accurate calculation of these core financial dimensions:

- **Contract Value Model**: 
  - `Original Contract Value` + `Approved Variations` = `Current Contract Value`
  - `Current Contract Value` + `Pending/Probable Variations` = `Forecast Final Revenue`
- **Cost Model**: 
  - `Actual Cost` (Invoiced) + `Accrued Cost` (Received not invoiced) + `Committed Cost` (Ordered not received) + `Forecast Remaining Cost` = `Forecast Final Cost`
- **Revenue Model distinction**: 
  - *Earned*: Value of physical work actually placed on site (WIP).
  - *Certified*: Value approved by the consulting QS/Architect.
  - *Billed*: Value invoiced to the client with eTIMS receipt (triggering VAT liability).
  - *Collected*: Actual cash received in the bank (triggering cash flow).
- **Profitability Model**: 
  - `Forecast Profit` = `Forecast Final Revenue` - `Forecast Final Cost`
  - *Under/Over Billing*: `Billed Revenue` vs `Earned Revenue (WIP)`

### 10. Implementation Tiers

To ensure successful adoption, system capabilities are organized into deployment tiers:

| Tier | Focus | Key Modules / Requirements |
| :--- | :--- | :--- |
| **Tier 1 - Core** | Mandatory Financial Control | Project Master, Prime Contract, BOQ, Budgeting, Cost Codes, Procurement (PR/PO), Inventory/Stores, Subcontractors, Basic Labour, Progress Measurement, Variations, Billing, AR, AP, General Ledger, Job Costing, WIP, Cash Management, Basic Financial Reporting. |
| **Tier 2 - Operational** | Site & Process Optimization | Equipment & Plant Management, Daily Site Reports, Document Management, RFIs, Quality Control (QA/QC), HSE (Safety) Tracking, Claims Management, Retention Ledgers, Statutory Compliance Tracking, Multi-level Approval Workflows. |
| **Tier 3 - Advanced** | Predictive & Strategic | Mobile/Offline Site Apps, BIM Integration, GPS Fleet Tracking, Advanced Forecasting (EVM), AI Analytics, Predictive Cost Overrun Alerts, Advanced Scheduling (Primavera/Project integration). |

### 11. Executive Dashboard Requirements

The C-Suite and Project Directors require a real-time, consolidated dashboard (FR-DASH-001) displaying the top 10 critical metrics across the portfolio or per project:

1. **Total Contract Value** (Original + Approved)
2. **Current Contract Value**
3. **Total Actual Project Cost**
4. **Committed Cost**
5. **Forecast Final Cost (FFC)**
6. **Forecast Profit / Margin %**
7. **Certified Revenue**
8. **Outstanding Receivables** (Aged Debtors)
9. **Available Cash** (Project Bank Balances)
10. **Project Completion %** (Financial and Physical)

**Project Health Score (FR-DASH-002)**
A composite, algorithmic traffic-light indicator (Green/Amber/Red) for each project based on variance thresholds in:
- **Cost**: Actual vs Budget
- **Schedule**: Physical Progress vs Planned
- **Cash**: Cash In vs Cash Out
- **Quality/Safety**: Open non-conformance reports (NCRs) and incidents
- **Commercial**: Value of unapproved variations / disputed claims
