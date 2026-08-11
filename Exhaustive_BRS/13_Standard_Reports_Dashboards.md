# Business Requirements Specification: Standard Reports & Dashboards

## 1. Business Context & Objectives
### 1.1 Overview
In the Kenyan and East African construction industry, timely and accurate reporting is critical for project viability, financial compliance (KRA, NSSF, NHIF), and operational efficiency. The **Standard Reports & Dashboards** module provides real-time visibility into financial health, project progress, resource utilization, and regulatory compliance.

### 1.2 Objectives
*   **Visibility & Transparency:** Provide executive leadership with a high-level view of portfolio performance through dynamic dashboards.
*   **Granular Reporting:** Equip operational managers with 45+ exhaustive, column-by-column reports across all departments.
*   **Regulatory Compliance:** Automate the generation of statutory reports (e.g., KRA iTax formatted files, NSSF, NHIF, eTIMS compliance reports).
*   **Data-Driven Decisions:** Enable proactive interventions via Project Health Scores and predictive algorithms.

---

## 2. Process Models

```mermaid
flowchart TD
    A[Data Ingestion via ERP Modules] --> B{Data Validation Engine}
    B -- Valid --> C[(Central Data Warehouse)]
    B -- Invalid --> D[Exception Logs]
    C --> E[Aggregation & Analytics Engine]
    E --> F[Dashboard Presentation Layer]
    E --> G[Standard Reports Generation]
    F --> H([Executive Dashboard])
    G --> I([Scheduled Auto-Delivery])
    G --> J([On-Demand Export PDF/Excel])
```

---

## 3. Data Dictionary & Schema

### 3.1 Report Definition Schema
| Field Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `report_id` | VARCHAR(20) | PRIMARY KEY | Unique identifier (e.g., REP-FIN-001) |
| `report_name` | VARCHAR(100) | NOT NULL | Descriptive name |
| `category` | VARCHAR(50) | NOT NULL | e.g., Finance, HR, Project Management |
| `update_frequency` | VARCHAR(20) | NOT NULL | Real-time, Daily, Weekly, Monthly |
| `access_level` | VARCHAR(50) | NOT NULL | Role-based (Executive, PM, Accountant) |

### 3.2 Dashboard Metric Schema
| Field Name | Data Type | Constraint | Description |
| :--- | :--- | :--- | :--- |
| `metric_id` | VARCHAR(20) | PRIMARY KEY | Unique identifier (e.g., MET-01) |
| `metric_name` | VARCHAR(100) | NOT NULL | Name of metric (e.g., Gross Profit Margin) |
| `calculation_logic` | TEXT | NOT NULL | Formula or algorithmic rule |
| `target_threshold` | DECIMAL(10,2)| NULL | Expected baseline or target |

---

## 4. Exhaustive Functional Requirements

### 4.1 Executive Dashboard (Top 10 Metrics + Project Health Score)
**Requirement ID:** FR-RPT-001
The Executive Dashboard must render in real-time, defaulting to the current fiscal year, with drill-down capabilities.

#### Top 10 Metrics
1.  **Portfolio Contract Value (KES):** Sum of all active project contract sums.
2.  **Portfolio Cost to Date (KES):** Total actual costs incurred across all active projects.
3.  **Gross Profit Margin (%):** `((Total Invoiced - Total Cost) / Total Invoiced) * 100`.
4.  **Cash Flow Position (KES):** `Cash in Bank + Accounts Receivable - Accounts Payable`.
5.  **Accounts Receivable Aging (KES):** Total unpaid certified certificates categorized by <30, 30-60, 60-90, 90+ days.
6.  **Accounts Payable Aging (KES):** Outstanding supplier and subcontractor invoices.
7.  **Schedule Variance (SV):** `Earned Value - Planned Value` (Aggregated).
8.  **Cost Variance (CV):** `Earned Value - Actual Cost` (Aggregated).
9.  **Equipment Utilization Rate (%):** `(Total Hours Logged / Total Available Hours) * 100`.
10. **Lost Time Injury Frequency Rate (LTIFR):** `(Number of Lost Time Injuries * 1,000,000) / Total Hours Worked`.

#### Project Health Score Algorithm
Each project receives a Health Score (0-100), calculated daily:
*   **Cost Performance Index (CPI) (40% weight):** If CPI >= 1.0, score 40. If CPI < 1.0, score `(CPI * 40)`.
*   **Schedule Performance Index (SPI) (30% weight):** If SPI >= 1.0, score 30. If SPI < 1.0, score `(SPI * 30)`.
*   **Quality/Defect Rate (15% weight):** If defects < 2% of activities, score 15. Scales down to 0 at 10% defect rate.
*   **Cash Flow Status (15% weight):** (Amount Paid / Amount Certified). If 100%, score 15.

**Visual Indicators:**
*   `🟢 85-100`: Healthy
*   `🟡 70-84`: At Risk
*   `🔴 < 70`: Critical

### 4.2 The 45+ Exhaustive Standard Reports Library

#### Category 1: Financial & Accounting (FIN)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-FIN-01 | Trial Balance | Account Code, Account Name, Opening Balance (Dr/Cr), Period Movement (Dr/Cr), Closing Balance (Dr/Cr) | Monthly |
| REP-FIN-02 | P&L Statement | Category, Sub-Category, Current Month (KES), YTD (KES), Budget (KES), Variance (%) | Monthly |
| REP-FIN-03 | Balance Sheet | Asset/Liability/Equity Class, Line Item, Current Period Value, Prior Period Value, YoY Change | Monthly |
| REP-FIN-04 | Cash Flow Statement | Operating Cash, Investing Cash, Financing Cash, Net Change in Cash, Opening Balance, Closing Balance | Weekly |
| REP-FIN-05 | AR Aging Summary | Client, Project, Total Outstanding, 0-30 Days, 31-60 Days, 61-90 Days, >90 Days, Retainage Amount | Daily |
| REP-FIN-06 | AP Aging Summary | Supplier, Total Payable, 0-30 Days, 31-60 Days, 61-90 Days, >90 Days, Unapplied Advances | Daily |
| REP-FIN-07 | Bank Reconciliation | Bank Account, Statement Balance, ERP Balance, Unpresented Cheques, Uncleared Deposits, Variance | Monthly |
| REP-FIN-08 | Tax Liability Report | Tax Type (VAT, WHT, PAYE, WH VAT), Base Amount, Tax Rate, Tax Amount, KRA PIN, Invoice Ref | Monthly |
| REP-FIN-09 | Project Profitability | Project ID, Contract Sum, Total Certified, Actual Costs (M, L, E, S), Gross Profit, Margin % | Live |
| REP-FIN-10 | Overhead Variance | Dept Code, Expense Category, Budgeted Amount, Actual Amount, Variance (KES), Variance (%) | Monthly |

#### Category 2: Project Management & Controls (PRJ)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-PRJ-01 | BoQ Status Report | Item Code, Description, Unit, Qty, Rate, Total Amount, Executed Qty, % Complete, Remaining Qty | Weekly |
| REP-PRJ-02 | Cost-Value Reconciliation (CVR) | Project, Value Certified, Work in Progress (WIP) Value, Cost to Date, Projected Final Cost, CVR Margin | Monthly |
| REP-PRJ-03 | Earned Value Analysis | Task, Planned Value (PV), Earned Value (EV), Actual Cost (AC), SPI, CPI, Estimate at Completion (EAC) | Weekly |
| REP-PRJ-04 | Milestone Tracker | Milestone Name, Baseline Date, Current Forecast Date, Actual Completion Date, Days Delayed | Weekly |
| REP-PRJ-05 | Resource Allocation | Project, Resource Role, Resource Name, Assigned Hours, Consumed Hours, Variance, Cost | Weekly |
| REP-PRJ-06 | Change Order Log | CO Ref, Description, Date Raised, Status (Pending/Approved), Requested Value, Approved Value, Days in Queue | Daily |
| REP-PRJ-07 | RFI Status Report | RFI No, Subject, Raised By, Assigned To, Date Sent, Due Date, Status, Days Overdue | Daily |
| REP-PRJ-08 | Submittal Log | Submittal Ref, Type (Shop Drawing/Sample), Rev, Submitted Date, Target Approval Date, Status | Weekly |
| REP-PRJ-09 | Daily Site Diary | Date, Weather, Temp, Staff Headcount, Labour Headcount, Equipment on Site, Work Completed, Delays | Daily |
| REP-PRJ-10 | Project Health Summary | Project ID, PM Name, CPI, SPI, Safety Incidents, Financial Status, Overall Score (0-100) | Live |

#### Category 3: Procurement & Supply Chain (PRO)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-PRO-01 | LPO Register | PO No, Date, Supplier, Project, Category, Net Value, VAT, Gross Value, Status (Open/Closed/Cancelled) | Daily |
| REP-PRO-02 | Material Requisition Status | MR No, Date, Project, Requested By, Item, Qty, Target Date, Approval Status, Associated LPO No | Daily |
| REP-PRO-03 | Supplier Performance | Supplier Name, Total Orders, On-Time Delivery %, Quality Reject Rate, Avg Lead Time, Rating | Quarterly |
| REP-PRO-04 | Price Variance Report | Item Code, LPO Rate, Baseline/BoQ Rate, Variance (KES), Variance (%), Total Cost Impact | Weekly |
| REP-PRO-05 | Procurement Lead Time | Category, Avg MR to LPO Days, Avg LPO to Delivery Days, Total Lead Time | Monthly |
| REP-PRO-06 | Subcontractor Payment Certs | Cert No, Subcontractor, Project, Work Value, Retainage Withheld, Adv Recovery, WHT, Net Payable | Monthly |
| REP-PRO-07 | Open Commitments | Project, PO No, Vendor, Total PO Value, Invoiced Amount, Remaining Commitment (KES) | Weekly |
| REP-PRO-08 | Spend by Category | Material Category (e.g., Cement, Steel), Total Spend YTD, % of Total Procurement | Monthly |

#### Category 4: Inventory & Materials (INV)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-INV-01 | Stock Valuation | Store Location, Item Code, Description, Qty on Hand, Weighted Average Cost (WAC), Total Value | Weekly |
| REP-INV-02 | Material Receipt Notes | GRN No, Date, PO Ref, Supplier, Delivery Note, Item, Received Qty, Accepted Qty, Rejected Qty | Daily |
| REP-INV-03 | Material Issues Register | Issue No, Date, Store, Project, Task/Cost Code, Item, Qty Issued, Value (KES), Issued To | Daily |
| REP-INV-04 | Minimum Stock Alert | Item Code, Description, Store, Current Qty, Min Reorder Level, Suggested Reorder Qty | Live |
| REP-INV-05 | Stock Transfer Log | Transfer No, Date, From Store, To Store, Item, Qty, Dispatched By, Received By, Status | Daily |
| REP-INV-06 | Inventory Shrinkage/Wastage | Store, Date, Item, Qty Adjusted, Reason Code (Spoilage/Theft), Approved By, Financial Loss | Monthly |
| REP-INV-07 | Material Reconciliation | Material, BoQ Qty, Purchased Qty, Issued Qty, Stock Qty, Waste Qty, Unaccounted Variance | End of Project |

#### Category 5: Plant, Equipment & Fleet (EQP)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-EQP-01 | Equipment Master List | Asset ID, Make, Model, Year, Reg Number, Current Location, Ownership Type, Status | Live |
| REP-EQP-02 | Fuel Consumption Log | Asset ID, Date, Fuel Issued (Litres), Odometer/Hour Meter Reading, Consumption Rate (L/hr), Cost | Daily |
| REP-EQP-03 | Equipment Utilization | Asset ID, Project, Available Hours, Working Hours, Idle Hours, Breakdown Hours, Utilization % | Weekly |
| REP-EQP-04 | Maintenance Schedule | Asset ID, Next Service Due (Date or Meter), Service Type, Estimated Cost, Assigned Mechanic | Weekly |
| REP-EQP-05 | Repair & Maintenance Costs | Asset ID, Period, Spare Parts Cost, External Labour Cost, Internal Labour Cost, Total Maint Cost | Monthly |

#### Category 6: HR & Payroll - Kenyan Statutory (HRP)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-HRP-01 | Master Payroll Register | Emp ID, Name, Basic Salary, Allowances, Gross Pay, PAYE, NSSF, NHIF, Housing Levy, Net Pay | Monthly |
| REP-HRP-02 | KRA P10 Report (PAYE) | KRA PIN, Employee Name, Gross Pay, Taxable Pay, Tax Deducted (PAYE) | Monthly |
| REP-HRP-03 | NSSF Return Form | NSSF No, Employee Name, ID Number, Gross Pay, Tier I Vol, Tier II Vol, Total Contribution | Monthly |
| REP-HRP-04 | SHIF/NHIF Return Form | NHIF No, Employee Name, ID Number, Gross Pay, Standard Deduction Amount | Monthly |
| REP-HRP-05 | Affordable Housing Levy | Emp ID, Name, Gross Pay, Employee 1.5%, Employer 1.5%, Total Remittance | Monthly |
| REP-HRP-06 | Labour Productivity | Project, Trade (Masons/Carpenters), Standard Output, Actual Output, Variance | Weekly |
| REP-HRP-07 | Leave & Absence Log | Emp ID, Name, Leave Type, Start Date, End Date, Days Taken, Days Remaining | Live |

#### Category 7: Quality & Safety (QHS)
| ID | Report Name | Columns (Row-by-Row Definition) | Frequency |
| :--- | :--- | :--- | :--- |
| REP-QHS-01 | Incident Register | Incident ID, Date, Project, Type (Near Miss/LTI/Fatality), Injured Party, Description, Status | Live |
| REP-QHS-02 | Safety Inspection Log | Inspection ID, Date, Project, Inspector, Checklist Score (%), Violations Found, Corrective Actions | Weekly |
| REP-QHS-03 | Non-Conformance (NCR) | NCR Ref, Project, Date Raised, Defect Description, Root Cause, Remedial Action, Closure Date | Monthly |
| REP-QHS-04 | Quality Test Results | Test ID, Material (e.g., Concrete Cubes), Cast Date, Test Date, Required Strength, Actual Strength, Pass/Fail | Weekly |
| REP-QHS-05 | Site Induction & PPE Log | Emp ID, Name, Induction Date, PPE Issued (Helmet, Boots, Vest), Signature, Expiry/Replacement Date | Daily |

---

## 5. Business Rules & Algorithms
*   **Currency:** All financial reports default to KES. Multi-currency (USD, EUR, GBP) supported via daily CBK spot rate conversion.
*   **Statutory Alignment:** Reports in the HRP category must strictly match the CSV formatting templates provided by KRA iTax, the NSSF portal, and the e-Citizen SHIF portal.
*   **Data Masking:** HR & Payroll reports mask National ID and KRA PIN numbers for non-authorized roles (displaying only the last 4 digits).
*   **Retention:** Generated statutory reports (PDF/CSV) must be archived immutably for 7 years per Kenyan Companies Act.

## 6. Edge Cases & Exceptions
*   **Backdated Transactions:** If a transaction is posted in a closed period (with admin override), reports must display an asterisk (*) indicating a retroactive adjustment and append an audit footnote.
*   **Zero-Value Returns:** Even if payroll is zero for a period, statutory reports (NSSF/NHIF/PAYE) must generate a nil-return formatted file.
*   **Offline Data Sync:** If site diaries are submitted offline via mobile, reports generated before sync must display a "Pending Sync Data" watermark for that project.

## 7. Integration Points
*   **PowerBI / Tableau:** API Endpoints provided via OData feeds for advanced BI tool integration.
*   **Kenya Revenue Authority (eTIMS):** Direct XML payload generation for sales tax reporting.
*   **Email Gateway (SMTP/SendGrid):** For automated dispatch of scheduled reports (e.g., Weekly Site Diary to Client).
*   **Document Management System (DMS):** Auto-archiving of generated PDF reports into specific project folders.
