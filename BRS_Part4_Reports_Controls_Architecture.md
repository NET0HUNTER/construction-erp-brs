# PART 4: REPORTING REQUIREMENTS, SYSTEM CONTROLS & DATA ARCHITECTURE

## SECTION A: STANDARD REPORTS SPECIFICATION

The following specifications define the core reporting requirements for day-to-day operations of Kenyan construction companies. 

### A.1 Finance & Accounting Reports

| Report ID | Report Name | Purpose | Columns/Fields | Grouping / Totals | Frequency | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-FIN-001** | Trial Balance | Verify arithmetic accuracy of ledgers | Account Code, Account Name, Debit, Credit | **Group:** COA Category<br>**Total:** Debits = Credits | Monthly | Accountant, Finance Mgr |
| **RPT-FIN-002** | Balance Sheet | Snapshot of financial position | Current Period, Prior Period, Variance % | **Group:** Assets, Liabilities, Equity<br>**Total:** Assets = Liab + Equity | Monthly | Finance Mgr, CFO |
| **RPT-FIN-003** | Income Statement / P&L | Track profitability (Construction format) | MTD Actual, MTD Budget, YTD Actual, YTD Budget, Variance | **Group:** Revenue, Direct Costs, Overheads<br>**Total:** Gross Profit, EBITDA, Net Income | Monthly | Executive, CFO |
| **RPT-FIN-004** | Cash Flow Statement | Monitor liquidity and cash availability | Inflows, Outflows, Net Cash, Balances | **Group:** Operating, Investing, Financing<br>**Total:** Net Cash Flow | Weekly | CFO, Directors |
| **RPT-FIN-005** | General Ledger Report | Detailed transaction history per account | Date, Transaction ID, Ref, Desc, Debit, Credit, Running Balance | **Group:** GL Account Code | As needed | Accountant |
| **RPT-FIN-006** | Journal Entry Report | Audit trail of manual entries | Date, JE No, Account, Debit, Credit, Desc, Prepared By, Approved By | **Group:** JE Number | As needed | Audit, Finance Mgr |
| **RPT-FIN-007** | Aged Receivables | Track unpaid client certificates/invoices | Client, Project, Total, Current, 1-30, 31-60, 61-90, >90 Days | **Group:** Client/Project<br>**Categories:** Billed, Uncertified, Retention | Weekly | Commercial Mgr, Finance |
| **RPT-FIN-008** | Aged Payables | Manage supplier and subbie payments | Supplier, Total, Current, 1-30, 31-60, 61-90, >90 Days | **Group:** Category (Subcontractors, Materials) | Weekly | Procurement, Finance |
| **RPT-FIN-009** | Bank Reconciliation | Verify system cash vs bank statement | Date, Desc, System Bal, Unpresented Cheques, Uncredited Deposits, Bank Bal | **Group:** Bank Account | Monthly | Accountant |
| **RPT-FIN-010** | VAT Return Report | Facilitate KRA VAT filing | Date, eTIMS Invoice No, PIN, Net Amt, VAT (16%) | **Sections:** Output Tax, Input Tax, WHVAT (2%)<br>**Due:** 20th of month | Monthly | Accountant |
| **RPT-FIN-011** | WHT Report | Track Withholding Tax deductions | Date, Supplier, KRA PIN, Gross Amt, WHT Rate (e.g. 3%), WHT Amt, Net Paid | **Group:** Supplier<br>**Due:** 5 days post-deduction | Monthly | Accountant |
| **RPT-FIN-012** | Payroll Summary | Statutory payroll overview | Employee, ID, Basic Pay, Allowances, Gross, PAYE, NSSF, SHIF, AHL, Net Pay | **Group:** Dept, Site/HQ<br>**Due:** 9th of month | Monthly | HR, Payroll Officer |

### A.2 Project Accounting Reports

| Report ID | Report Name | Purpose | Columns/Fields | Grouping / Totals | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-PRJ-001** | Project Cost Report | Compare budget against actuals/commitments | Cost Code, Orig Budget, Rev Budget, Commitments (POs), Actuals, Variance | **Group:** WBS/Cost Code | PM, QS |
| **RPT-PRJ-002** | Project Profitability | Overview of project margins | Project, Contract Value, Revenue to Date, Cost to Date, Margin %, Forecast Margin | **Group:** Region/PM | Director, PM |
| **RPT-PRJ-003** | Cost-to-Complete (CTC) | Track forecasted final project costs | WBS, Total Budget, Cost to Date, ETC, EAC, Variance | **Group:** WBS | PM, Commercial Mgr |
| **RPT-PRJ-004** | WIP Schedule | Month-end % of Completion accounting | Project, Contract Sum, Costs to Date, % Complete, Revenue Earned, Billed, Over/Under | **Group:** Project | Finance Mgr, QS |
| **RPT-PRJ-005** | Earned Value Report | Advanced cost/schedule performance | PV, EV, AC, CPI, SPI | **Group:** WBS | PM, Planner |
| **RPT-PRJ-006** | Committed Cost Report | Track outstanding POs/Contracts | PO Ref, Vendor, Total Committed, Invoiced, Unbilled | **Group:** Project/Vendor | QS, Procurement |
| **RPT-PRJ-007** | Cost Variance Report | Detail budget overruns/savings | Cost Code, Budgeted Cost, Actual Cost, Variance (KES & %) | **Group:** Cost Code | PM |
| **RPT-PRJ-008** | Revenue Recognition | GAAP/IFRS compliant revenue tracking | Project, % Complete, Expected Revenue, Revenue to Recognize | **Group:** Project | Finance Mgr |

### A.3 Operations Reports

| Report ID | Report Name | Purpose | Columns/Fields | Grouping / Totals | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-OPS-001** | Daily Site Report | Legal project diary & daily tracking | Date, Weather, Labour, Equipment, Activities, Delays, Materials Rec'd | **Total:** Man-hours, Eqp hours | Site Eng, PM |
| **RPT-OPS-002** | Progress Report | Track physical schedule progress | Task, Planned %, Actual %, Status, Lookahead | **Total:** Overall % Complete | PM, Client |
| **RPT-OPS-003** | Material Consumption | Monitor theoretical vs actual usage | Material, Opening Bal, Received, Issued, Closing Bal, Theoretical Qty, Variance | **Group:** Material Class | PM, QS, Stores |
| **RPT-OPS-004** | Inventory/Stock | Current warehouse valuations | Item Code, Desc, UOM, Qty on Hand, Unit Cost, Total Value, Reorder Level | **Group:** Store/Category | Storekeeper |
| **RPT-OPS-005** | Equipment Utilization | Measure plant efficiency & downtime | Equipment ID, Operating Hrs, Idle Hrs, Breakdown Hrs, Fuel Consumed, Efficiency % | **Group:** Equipment | Plant Mgr |
| **RPT-OPS-006** | Labour Productivity | Evaluate site workforce efficiency | Trade, Man-hours, Work Output, Actual Rate, Budgeted Rate | **Group:** Trade | PM, Site Agent |
| **RPT-OPS-007** | Fuel Consumption | Control diesel theft and usage | Date, Equipment ID, Operator, Litres, Hrs/KM, L/Hr | **Group:** Equipment | Plant Mgr, PM |

### A.4 Commercial / QS Reports

| Report ID | Report Name | Purpose | Columns/Fields | Grouping / Totals | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-COM-001** | Interim Payment Cert. | Standard JBC/FIDIC payment processing | Contract Sum, Work Executed, Materials, Retention, VAT, WHT, Net Due | **Total:** Net Amount Due | QS, Client |
| **RPT-COM-002** | Valuation Report | Detailed BOQ physical measurement | BOQ Item, Desc, UOM, Qty, Rate, Amount, Prev %, Cur %, Value to Date | **Group:** BOQ Bill/Element | QS |
| **RPT-COM-003** | Variation Register | Track approved vs pending VOs | VO No, Desc, Date, Submitted Amt, Approved Amt, Status | **Group:** Project | QS, PM |
| **RPT-COM-004** | Claims Register | EOT and cost claim tracking | Ref, Desc, Event Date, EOT, Cost Claimed, Status | **Group:** Project | Commercial Mgr |
| **RPT-COM-005** | Retention Schedule | Monitor withheld cash release dates | Project, Client, Total Retained, Release 1 (PC), Release 2 (DLP), Due Dates | **Group:** Client/Project | QS, Finance |
| **RPT-COM-006** | BOQ Summary Report | Tender vs Remeasured variance | Bill No, Element, Tender Amt, Remeasured Amt, Variance | **Group:** Bill Element | QS, PM |
| **RPT-COM-007** | Final Account | Ultimate contract closure document | Final Contract Sum, Variations, Fluctuations, Omissions | **Total:** Final Value | QS, Commercial Mgr |

### A.5 Procurement Reports

| Report ID | Report Name | Purpose | Columns/Fields | Grouping / Totals | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-PRC-001** | PO Register | Track open orders | Date, PO No, Supplier, Desc, Project, Value, Status | **Group:** Supplier/Project | Procurement |
| **RPT-PRC-002** | GRN Register | Track site deliveries | GRN No, Date, PO No, Supplier, Item, Qty Received, Status | **Group:** Site/Store | Storekeeper |
| **RPT-PRC-003** | Supplier Payments | Cash outflow planning | Supplier, Invoice No, Due Date, Amount, Rec. Payment | **Group:** Supplier | Finance, Proc |
| **RPT-PRC-004** | Quote Comparison | Audit vendor selection | Item, Qty, Supp A (Rate/Amt/Terms), Supp B, Supp C | **Group:** Requisition | Procurement |
| **RPT-PRC-005** | Procurement Status | Track requisition fulfillment | Req No, Item, Date Requested, Required By, Status | **Group:** Project | Site Eng, Proc |

### A.6 Compliance & HSE Reports

| Report ID | Report Name | Purpose | Columns/Fields | Frequency | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-CMP-001** | Compliance Register | Monitor NCA, NEMA, KRA TCC expiries | License, Authority, Expiry Date, Status, Owner | Monthly | HR, Admin |
| **RPT-CMP-002** | Safety Inspection | Prevent site accidents | Date, Area, Hazard, Risk Level, Action, Deadline, Status | Weekly | Safety Officer |
| **RPT-CMP-003** | Incident Report | DOSH compliance tracking | Date, Location, Type, Persons, Desc, Root Cause, Action | As Occurs | Safety, HR |
| **RPT-CMP-004** | Quality Inspection | QMS verification | Date, Activity, Checklist, Pass/Fail, Remarks, Sign-off | Daily/Weekly | QA/QC Officer |
| **RPT-CMP-005** | NCR Report | Non-conformance tracking | NCR No, Date, Desc, Corrective Action, Target Date, Verification | As Occurs | QA/QC, PM |

### A.7 Executive Reports

| Report ID | Report Name | Purpose | Key Metrics / Columns | Frequency | Primary Users |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **RPT-EXE-001** | Executive Dashboard | High-level business overview | Revenue YTD, Gross Margin %, Cash in Bank, Debtors, Safety LTI, Major Risks | Real-time | MD, CEO, Board |
| **RPT-EXE-002** | Portfolio Summary | View across all active projects | Project, Client, Contract Sum, % Complete, Budget, Actual Cost, Forecast Margin | Weekly | Project Director |
| **RPT-EXE-003** | Cash Flow Forecast | Project and corporate survival | Expected Inflows (Certificates), Outflows (Payroll, Tax, POs), Net Position | Weekly | MD, CFO |
| **RPT-EXE-004** | KPI Scorecard | Measure strategic goals | Metric, Target, Actual, RAG Status (Fin, Ops, Com, HSE) | Monthly | Executive |
| **RPT-EXE-005** | Single Source of Truth| Comprehensive project health | Contract Value, Physical %, Cost to Complete, Forecast Profit, Certified, Receivable | Real-time | MD, PM |

---

## SECTION B: SYSTEM CONTROLS & SECURITY

### B.1 Approval Workflow Engine (FR-WFL-xxx)
The system shall support configurable multi-level, threshold-based approvals.
**FR-WFL-001:** Purchase Requisition Flow: `Site Engineer → PM → Procurement → Finance`
**FR-WFL-002:** Purchase Order Flow (Value Based): `Procurement → PM → Finance → Management (if > KES 500,000)`
**FR-WFL-003:** Variation Approval: `QS → PM → Commercial Manager → Director → Client`
**FR-WFL-004:** Payment Approval: `Project → Finance → Approver → Bank Integration`

### B.2 Role-Based Access Control (FR-SEC-xxx)
**FR-SEC-001:** Roles must include, but are not limited to: MD, CEO, CFO, Finance Manager, Accountant, Project Director, PM, QS, Site Engineer, Site Supervisor, Procurement Officer, Storekeeper, HR, Payroll Officer, Safety Officer, Quality Officer, Fleet Manager.
**FR-SEC-002:** External portals required for Subcontractors (application submissions) and Clients (progress viewing).
**FR-SEC-003:** Access must be granualar at the module, screen, and field levels (Read/Write/Delete/Approve).

### B.3 Segregation of Duties (FR-SOD-xxx)
**FR-SOD-001:** System shall enforce hard segregation rules to prevent conflict of interest.
- Requestor ≠ Approver
- Receiver of Goods (Store) ≠ Approver of Invoices (Finance)
- Invoice Approver ≠ Payment Maker
**FR-SOD-002:** Segregation matrices must be customizable per company branch/subsidiary.

### B.4 Audit Trail (FR-AUD-xxx)
**FR-AUD-001:** All sensitive transactions must log: `User ID`, `Action (Create/Update/Delete)`, `Timestamp`, `Previous Value`, `New Value`, `IP Address/Device`.
**FR-AUD-002:** Mandatory auditing on: Budget Revisions, PO approvals, Payment processing, Manual Journal Entries, Supplier Invoice adjustments, Inventory write-offs, and Payroll adjustments.

### B.5 Fraud Controls (FR-FRC-xxx)
**FR-FRC-001 Procurement Fraud Controls:**
- Duplicate invoice detection matching supplier, invoice number, amount, and date.
- Alterations to Supplier Bank Accounts mandate dual-approval (Maker/Checker).
- Hard stops on POs exceeding budgeted cost codes unless escalated.
- Flagging of split purchases (multiple POs to same vendor just below approval thresholds).

**FR-FRC-002 Inventory Fraud Controls:**
- Zero tolerance for negative stock.
- System-enforced cyclical stock count workflows.
- Stock adjustments/write-offs require Commercial/Finance approval.

**FR-FRC-003 Payroll Fraud Controls:**
- Employee Masterfile changes require HR Manager approval.
- System flags identical bank accounts or KRA PINs across multiple employees.
- Integration with biometric time-and-attendance to verify presence before wage calculation.
- Automated variance reporting against previous month's payroll.

---

## SECTION C: DATA ARCHITECTURE

### C.1 Domain Model
The system shall normalize data across the following core domains:

| Domain | Entities / Objects |
| :--- | :--- |
| **Core** | Companies, Branches, Users, Roles, Permissions, AuditLogs |
| **CRM/Sales** | Clients, Contacts, Opportunities, TenderInvitations, Tenders, TenderDocuments |
| **Estimation** | Estimates, BOQs, BOQItems, ResourceRates, CostCodes, CostTypes, MarkupRules |
| **Projects** | Projects, Contracts, ContractItems, ProjectBudgets, BudgetLines, Schedules, Activities, Milestones |
| **Procurement** | Suppliers, PurchaseRequisitions, RFQs, SupplierQuotations, PurchaseOrders, PurchaseOrderLines, GoodsReceipts, SupplierInvoices |
| **Inventory** | Warehouses, Stores, Materials, StockBalances, StockTransactions, MaterialIssues, MaterialReturns, StockTransfers, StockAdjustments |
| **Labour** | Employees, EmployeeAssignments, Attendance, Timesheets, Payroll, PayrollLines, Allowances, Deductions |
| **Subcontractors**| Subcontractors, Subcontracts, SubcontractBOQs, SubcontractApplications, SubcontractCertificates, SubcontractPayments |
| **Equipment** | Assets, Equipment, EquipmentAssignments, EquipmentUsage, FuelTransactions, Maintenance, Repairs |
| **Construction** | DailyReports, ProgressRecords, Measurements, RFIs, SiteInstructions, Drawings, DrawingVersions, Inspections, NCRs, Defects, PunchLists |
| **Commercial** | Variations, VariationItems, Claims, PaymentCertificates, ClientInvoices, RetentionRecords |
| **Finance** | Accounts, JournalEntries, JournalLines, Receivables, Payables, BankAccounts, BankTransactions, BankReconciliations, FixedAssets, Depreciation |
| **Tax & Stat** | TaxRates, VATRecords, WHTRecords, PAYERecords, SHIFRecords, NSSFRecords, AHLRecords, TaxReturns, TaxPayments, eTIMSTransactions |

### C.2 Project Cost Ledger
A centralized analytical table acting as the backbone for Project Accounting.
- **Fields:** Project ID, Cost Code, Cost Type (Mat/Lab/Plant/Sub), Transaction Type, Reference, Date, Quantity, Rate, Amount, Source Module.
- **Sources:** Feeds dynamically from Procurement (POs), Inventory (Issues), Payroll (Timesheets), Equipment (Usage logs), and Finance (Accruals).

### C.3 Commitment Ledger
- **Function:** Tracks un-invoiced obligations.
- **Sources:** Approved Purchase Orders, Subcontracts, Approved Variations.
- **Enables:** The standard QS tracking metric: `Budget → Actual (Invoiced) → Committed (Ordered) → Forecast (Remaining) = Variance`.

### C.4 Revenue Ledger
- **Function:** Tracks earned value independently of cash received.
- **Sources:** Original Contract Value, Approved Variations, Certified IPCs, Accrued WIP, Collections.

### C.5 Standard Chart of Accounts (COA) Structure
A compliant and construction-optimized COA format:

| Account Range | Category | Key Accounts |
| :--- | :--- | :--- |
| **1000 - 1999** | Assets | 1000: Cash & Bank, 1100: AR, 1200: Retention Rec, 1300: Inventory, 1400: WIP, 1600: Fixed Assets |
| **2000 - 2999** | Liabilities | 2000: AP, 2100: Retention Pay, 2200: Accruals, 2300: Tax Liab (VAT, WHT, PAYE, SHIF, AHL), 2500: Loans |
| **3000 - 3999** | Equity | 3000: Share Capital, 3100: Retained Earnings |
| **4000 - 4999** | Revenue | 4000: Contract Revenue, 4100: Variation Revenue, 4200: Other Income |
| **5000 - 5999** | Direct Costs | 5000: Materials, 5100: Direct Labour, 5200: Subcontractors, 5300: Equipment/Plant, 5400: Transport |
| **6000 - 6999** | Overheads | 6000: Salaries (Admin), 6100: Office Rent, 6200: Utilities, 6300: Insurance, 6500: Depreciation |

### C.6 Project Risk Management
System must include a Risk Register entity tracking:
- **Fields:** Risk ID, Category, Probability (1-5), Impact (1-5), Owner, Mitigation Plan, Contingency Value, Status.
- **Categories:** Financial, Contractual, Technical, Procurement, Safety, Environmental, Schedule, Labour, Client, Regulatory.

### C.7 KPI Definitions
Standard operational metrics calculated natively by the system:

| KPI Domain | KPI Name | Formula / Definition |
| :--- | :--- | :--- |
| **Financial** | Gross Margin % | `(Revenue - Direct Costs) / Revenue * 100` |
| **Financial** | Receivables Days | `(AR / Annualized Revenue) * 365` |
| **Project** | Schedule Variance (SV)| `Earned Value (EV) - Planned Value (PV)` |
| **Project** | Cost Variance (CV) | `Earned Value (EV) - Actual Cost (AC)` |
| **Project** | Cost to Complete | `Total Budget - Actual Costs` |
| **Procurement**| Price Variance | `(Standard BOQ Price - Actual PO Price) * Quantity` |
| **Inventory** | Consumption Variance | `Actual Material Issued - Theoretical BOQ Quantity` |
| **Labour** | Productivity Ratio | `Earned Value of Labour / Actual Labour Cost` |
| **Equipment** | Utilization % | `(Operating Hours / Available Working Hours) * 100` |
| **Safety** | LTI Frequency Rate | `(Lost Time Injuries / Total Man-hours Worked) * 1,000,000` |
| **Quality** | Defect Rate | `(Number of NCRs / Total Inspections) * 100` |
