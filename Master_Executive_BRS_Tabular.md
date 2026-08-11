# CONSTRUCTION BUSINESS MANAGEMENT & ERP SYSTEM
## EXECUTIVE BUSINESS REQUIREMENTS SPECIFICATION (BRS)

> **Document Purpose:** Executive business documentation / requirements baseline  
> **Industry:** Construction & Engineering  
> **Primary Context:** Kenyan construction businesses, with capability for broader East African operations  

---

## 1. EXECUTIVE SUMMARY & CORE ARCHITECTURE

### 1.1 The Core Business Problem & Objective
| Element | Description |
| :--- | :--- |
| **Retail vs Construction** | Retail buys, stores, sells, and collects. Construction involves estimating, bidding, mobilizing, executing, measuring, certifying, and managing variations over long periods. |
| **Information Fragmentation** | PMs track % complete; QS tracks certified KES; Procurement tracks POs; Accounts tracks payments. No single view exists. |
| **The Ultimate Question** | *"How much profit will we actually make when this project finishes?"* |
| **Primary System Objective** | **REAL-TIME PROJECT FINANCIAL CONTROL** (Not just accounting alone). |
| **Core Connected Model** | Opportunity → Tender → Estimate → Contract → Project → Budget → Procurement → Resources → Execution → Measurement → Billing → Collection → Accounting → Profitability → Closeout. |

### 1.2 Integrated Entity Hierarchy & "Digital Twin"
| Concept | Architecture & Implementation |
| :--- | :--- |
| **Project "Digital Twin"** | The project is the primary business object, not a sub-account in the GL. All operational ledgers, inventories, and resources orbit the project dimension. |
| **Parent/Child Hierarchy** | **Company** → Clients, Suppliers, Employees, Subcontractors, Assets, Banks, Tax, General Ledger.<br>**Project** (Child of Client) → Contracts, BOQ, Budget, Schedule, Cost Codes, Sites, Procurement, Inventory, Labour, Equipment, Subcontractors, Progress, Variations, Billing, Quality, Safety, Closeout. |
| **Auto-Accounting Rule** | Every financially relevant operational transaction (e.g., Goods Receipt Note, Material Issue, Timesheet) must trace end-to-end to the General Ledger without duplicate manual entry. |

---

## 2. PRE-CONSTRUCTION, ESTIMATION & CONTRACTS

### 2.1 CRM, Tendering & BOQ Standards
| Domain | Standard / Requirement |
| :--- | :--- |
| **CRM / Opportunity** | Track opportunity name, project type, value, tender/submission dates, competitors, win probability. |
| **Tender Lifecycle** | Opportunity → ITT → Registration → Doc Review → Site Visit → Tech Eval → Takeoff → Estimate → Pricing → Review → Bid → Submit → Award. |
| **BOQ Standard** | Must adhere to the **Standard Method of Measurement for Eastern Africa (SMM 2nd Edition, 2008)**. |
| **Rate Build-up** | True rate analysis combining Labour + Material + Equipment + Subcontract + Overhead + Markup. |

### 2.2 Contract & Value Management
| Element | East African Standard / Requirement |
| :--- | :--- |
| **Contract Forms** | Support for **JBC** (Private Building), **FIDIC Red/Yellow/Silver** (Infrastructure), and **PPRA** (Public Works). |
| **Value Management** | Original Contract Value + Approved Variations = **Current Contract Value**. (Pending Variations tracked separately to prevent false revenue inflation). |
| **Retention Rules** | Standard retention configured at **10% per certificate, capped at 5% of Contract Value**. Release mechanism: 50% at Practical Completion, 50% after Defects Liability Period (DLP, typically 6-12 months). |
| **Advance Payments** | Configurable advance payments (e.g., 10-20%) secured by Advance Payment Guarantees, with amortized recovery rules across interim certificates. |
| **Cost Architecture** | Adapted **CSI MasterFormat** (e.g., `03-000` for Concrete). `PROJECT` → `PHASE` → `COST CODE` → `COST TYPE` (Material/Labour/Equip/Sub/Overhead). |

---

## 3. SUPPLY CHAIN & PROCUREMENT

### 3.1 Procure-to-Pay (P2P) Cycle & Fraud Controls
| Process | Executive Requirements & Fraud Controls |
| :--- | :--- |
| **Procurement Cycle** | PR → RFQ → Quotes → Eval → PO → Delivery → GRN → Insp → Inventory → Invoice → Payment. |
| **Supplier Master** | Track KRA PIN, VAT status, payment terms, and compliance expiries (NCA, TCC, Insurance). |
| **Purchase Orders** | POs represent **Committed Cost**. Must tie to: `Project + Budget + Cost Code + Supplier`. |
| **Three-Way Match** | Mandatory validation of **PO + GRN + Supplier Invoice** prior to payment approval. |
| **Fraud Controls** | Duplicate invoice detection by amount/date/supplier, bank-account change approvals, PO budget limit escalations, kickback detection metrics. |

### 3.2 Inventory & Materials Management
| Process | Executive Requirements |
| :--- | :--- |
| **Multi-Location** | Central warehouse, project stores, site stores, in-transit, issued directly to work. |
| **Issue Triggers** | Issuing material to site automatically debits Project Cost & GL, and credits Inventory. |
| **Consumption Variance**| Real-time alert matrix: Theoretical BOQ Qty vs Purchased vs Received vs Issued vs Installed vs Wastage. |

---

## 4. FIELD OPERATIONS, PLANT & WORKFORCE

### 4.1 Equipment, Plant & Fuel Management
| Domain | Kenyan Standard / Requirement |
| :--- | :--- |
| **Equipment Costing** | Calculates `Cost per hour` (Depreciation + Fuel + Maint + Operator). Posts to Project Cost. |
| **Fuel Management** | Log fuel issues (litres, price, odometer/hr-meter). Report L/Hr variance to flag theft. |
| **Plant Register** | Track asset ownership, utilization %, downtime, and service schedules. |

### 4.2 Labour, Payroll & Subcontractors
| Domain | Kenyan Standard / Requirement |
| :--- | :--- |
| **Site Attendance** | Biometric/mobile clock in/out assigned to specific Cost Codes to drive Job Costing. |
| **Payroll Processing** | Full integration of Kenyan statutory deductions (See Section 6). Automatically allocates direct labour to the Project Ledger. |
| **Subcontractors** | NCA Registration categories (NCA 1 to 8) tracking. Valuation workflow: Joint Measurement → Application → QS Review → Certificate → WHT Deduction → Payment. |

---

## 5. COMMERCIAL & FINANCIAL ACCOUNTING

### 5.1 Revenue Lifecycle & Measurement
| Process | Executive Requirements |
| :--- | :--- |
| **QS Valuation** | Joint measurement, comparison against BOQ, preparation of Interim Payment Certificates (IPC). |
| **Revenue Lifecycle** | Must strictly distinguish: **Earned** (Physical WIP) vs **Certified** (QS Approved) vs **Billed** (eTIMS Invoice) vs **Collected** (Cash in Bank). |
| **Variations** | Site Issue → RFI → Estimate → Submit → Approve → Update Budget/Contract → Execute → Measure. |
| **Claims** | EOT (Extension of Time), disruption, unforeseen conditions. Track claimant, event, amount, evidence, status. |

### 5.2 The Three Critical Financial Ledgers
| Ledger | Formula / Purpose |
| :--- | :--- |
| **Project Cost Ledger** | Total Exposure = Actual Cost (Invoiced) + Accrued Cost (Received/Uninvoiced) + Committed Cost (Open POs/Subcontracts) + Forecast Remaining. |
| **Commitment Ledger** | Tracks all open Purchase Orders and Subcontracts before invoices arrive. Prevents management from falsely believing unspent budget is available cash. |
| **Revenue/AR Ledger** | AR categorized by: billed, certified, uncertified, retention, advance recovery, disputed. |
| **WIP & EVM** | Month-end % of Completion accounting. Earned Value Management (CPI/SPI), Over/Under-billing recognition. |

---

## 6. REGULATORY COMPLIANCE & HSE (KENYA SPECIFIC)

### 6.1 Tax & Statutory Engine (Rules configured, not hardcoded)
| Authority / Law | System Implementation Requirement |
| :--- | :--- |
| **KRA (eTIMS)** | Mandatory system-to-system API integration (OSCU/VSCU). ERP Invoice → eTIMS Validation → Customer. Error retry queues. |
| **KRA (VAT)** | 16% standard rate. Auto-calculation of Input/Output VAT, due by 20th of the month. |
| **KRA (WHT)** | Auto-deduction on payments. Configured at **3% for resident** and **20% for non-resident** construction/professional services. Remit within 5 days. |
| **KRA (PAYE)** | Graduated 2026 bands (10% to 35%). |
| **SHIF** | **2.75%** of gross pay (no cap). |
| **NSSF (Year 4)** | Tier I and Tier II limits (12% total, split 6% employer/6% employee). |
| **AHL** | Affordable Housing Levy at **1.5% employer + 1.5% employee**. |

### 6.2 Industry Compliance & Safety
| Authority / Standard | System Implementation Requirement |
| :--- | :--- |
| **NCA** | Project registration holds (projects cannot commence without valid licences, approved drawings, and registered subcontractors). |
| **NEMA** | Tracking of EIA (Environmental Impact Assessment) licences and environmental audit obligations. |
| **DOSHS (Safety)** | Incident management workflows. Automated compliance alerts: **Fatal incidents reported within 24 hours**, **Non-fatal within 7 days** via Form DOSH 1. |
| **Quality (QA/QC)** | Test results, Non-Conformance Reports (NCRs), corrective actions, punch lists. |

---

## 7. EXECUTIVE REPORTING & CRITICAL FLOWS

### 7.1 Top 10 Executive Dashboard Metrics
If the executive dashboard could display only ten numbers, they must be:
1. **Total Contract Value**
2. **Current Contract Value** (Includes Approved Variations)
3. **Total Project Cost** (Actual)
4. **Committed Cost** (POs & Subcontracts)
5. **Forecast Final Cost (FFC)**
6. **Forecast Profit** (Current Contract Value - FFC)
7. **Certified Revenue**
8. **Outstanding Receivables**
9. **Available Cash**
10. **Project Completion %** (Physical vs Financial)

*(System must also calculate a composite **Project Health Score** Traffic Light (Green/Amber/Red) assessing Cost, Schedule, Cash, Quality (NCRs), Safety (DOSH Incidents), and Contracts).*

### 7.2 Core Standard Reports Inventory
| Category | Standard Reports |
| :--- | :--- |
| **Financial & Accounting** | Trial Balance, Balance Sheet, P&L (Construction Format), Cash Flow Statement, Aged AR/AP, VAT Return, WHT Certificates, Payroll Summaries. |
| **Project Accounting** | Project Cost Report, Cost-to-Complete (CTC), WIP Schedule, Earned Value (EVM), Committed Cost Report, Revenue Recognition. |
| **Commercial / QS** | Interim Payment Certificate (JBC/FIDIC format), Valuation Report, Variation Register, Retention Schedule, BOQ Summary, Final Account. |
| **Operations** | Daily Site Report, Material Consumption Variance, Equipment Utilization, Labour Productivity. |

### 7.3 The 5 End-to-End Critical Transaction Flows
The system must support the following unbroken audit trails:
1. **Materials:** PR → PO → GRN → Inventory → Supplier Invoice → AP → Payment → GL. *(Plus consumption: Inventory → Material Issue → Project Cost → GL)*.
2. **Labour:** Clock-in → Timesheet → Project Allocation → Payroll → Labour Cost → Statutory Deductions (KRA/SHIF/NSSF) → Payment → GL.
3. **Subcontractor:** Contract → Committed Cost → Measurement → App → Certificate → Retention/WHT → AP → Payment → Project Cost → GL.
4. **Client/Revenue:** Work Executed → Measurement → Valuation → Certificate → Invoice → **eTIMS Validation** → AR → Collection → Bank → GL.
5. **Variation:** Site Issue → RFI → Estimate → Submit → Approve → Update Contract/Budget → Execute → Measure → Bill.

> **Executive Conclusion:** The system must not be a generic ERP. It must be an **integrated construction business management platform** where every operational event has a direct, traceable financial consequence ending in Project Profitability.
