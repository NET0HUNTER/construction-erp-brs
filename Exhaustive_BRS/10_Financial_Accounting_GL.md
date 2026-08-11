# Business Requirements Specification: Financial Accounting & General Ledger

## 1. Business Context & Objectives
### 1.1 Overview
For Kenyan construction companies, financial accounting and General Ledger (GL) management are the core of operational visibility. The system must support complex project-based accounting, multi-currency transactions (KES, USD, EUR), strict taxation compliance (KRA VAT at 16%, Withholding Tax (WHT) at 3% or 5% depending on service), and automated revenue recognition.

### 1.2 Objectives
- Automate accounting entries based on operational transactions (procurement, payroll, billing).
- Provide real-time visibility into project profitability via Work-In-Progress (WIP) and Earned Value Management (EVM).
- Ensure 100% compliance with IFRS 15 (Revenue from Contracts with Customers) and Kenyan Tax Laws.
- Standardize the Chart of Accounts (COA) for the construction sector.
- Streamline Bank Reconciliation, AR/AP Aging, and Accruals.

## 2. Process Models
### 2.1 Month-End Financial Close Process
```mermaid
graph TD
    A[Start Month-End] --> B[Run Depreciation & Amortization]
    B --> C[Calculate Project WIP & Accruals]
    C --> D[Process Bank Reconciliation]
    D --> E[Generate AR/AP Aging Reports]
    E --> F[Calculate Earned Value CPI/SPI]
    F --> G[Generate Draft Financial Statements]
    G --> H{Review & Adjustments}
    H -->|Adjustments Needed| I[Post Adjusting Journal Entries]
    I --> G
    H -->|Approved| J[Lock Period]
    J --> K[End Month-End]
```

### 2.2 Cost-to-Complete & WIP Flow
```mermaid
graph LR
    A[Actual Costs to Date] --> C[Total Estimated Costs]
    B[Estimated Costs to Complete] --> C
    C --> D[Percentage of Completion POC]
    D --> E[Recognized Revenue]
    E --> F[WIP Adjustment Entry]
```

## 3. Data Dictionary & Schema
### 3.1 Standard Construction Chart of Accounts (COA) Snippet
| Account Code | Account Name | Type | Sub-Type | Normal Balance | Description |
|---|---|---|---|---|---|
| 1000 | Cash and Bank | Asset | Current Asset | Debit | KES/USD Bank Accounts |
| 1200 | Accounts Receivable | Asset | Current Asset | Debit | Client Invoices |
| 1250 | Retention Receivable | Asset | Current Asset | Debit | 5-10% withheld by clients |
| 1300 | Work In Progress (WIP) | Asset | Current Asset | Debit | Unbilled project costs |
| 2000 | Accounts Payable | Liability | Current Liability | Credit | Supplier/Subcontractor Invoices |
| 2100 | Accrued Expenses | Liability | Current Liability | Credit | Costs incurred but not billed |
| 2200 | VAT Payable (16%) | Liability | Current Liability | Credit | Output VAT - Input VAT |
| 4000 | Construction Revenue | Revenue | Operating | Credit | Billed to clients |
| 5000 | Direct Material Costs | Expense | COGS | Debit | Materials used on site |
| 5100 | Subcontractor Costs | Expense | COGS | Debit | Subcontractor claims |

### 3.2 Key Entities
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `JournalEntryID` | UUID | Primary Key | Unique identifier for GL entry. |
| `PostingDate` | Date | Not Null | Date the transaction is recognized. |
| `AccountCode` | String(10) | Foreign Key | Reference to COA. |
| `ProjectCode` | String(20) | Nullable | Cost center/Project mapping. |
| `Currency` | String(3) | Default 'KES' | KES, USD, EUR, etc. |
| `ExchangeRate` | Decimal(10,4) | Default 1.0000 | Rate at `PostingDate` (CBK average). |
| `DebitAmount` | Decimal(15,2) | >= 0 | Base currency debit amount. |
| `CreditAmount` | Decimal(15,2) | >= 0 | Base currency credit amount. |
| `Status` | Enum | Draft, Posted, Void | Entry lifecycle state. |

## 4. Exhaustive Functional Requirements
| Req ID | Module | Description | Priority |
|---|---|---|---|
| FR-GL-001 | Auto-Accounting | The system MUST automatically generate double-entry GL records for all approved sub-ledger transactions (e.g., GRN, AP Invoices, Payroll). | Critical |
| FR-GL-002 | Multi-Currency | The system MUST support transactions in foreign currencies and automatically calculate realized/unrealized forex gains/losses at month-end based on CBK rates. | Critical |
| FR-GL-003 | Project Dimensions | Every revenue and direct cost entry MUST be tagged with a `ProjectCode` and `TaskCode` for profitability tracking. | Critical |
| FR-GL-004 | AR Aging | The system MUST generate AR Aging reports grouped by 0-30, 31-60, 61-90, 90+ days, highlighting retention amounts separately. | High |
| FR-GL-005 | AP Aging | The system MUST generate AP Aging reports, calculating due dates based on supplier terms (e.g., 30 Days EOM). | High |
| FR-GL-006 | Bank Recon | The system MUST support automated bank reconciliation via MT940 or CSV upload, matching by amount, date, and reference. | High |
| FR-GL-007 | Accruals | The system MUST automatically suggest accrual entries for Purchase Orders that have a Goods Receipt Note (GRN) but no AP Invoice at month-end. | Critical |

## 5. Business Rules & Algorithms
### 5.1 Percentage of Completion (POC) & Revenue Recognition (IFRS 15)
- **Formula:** `POC = Actual Costs to Date / Estimated Total Costs at Completion (EAC)`
- **Recognized Revenue:** `Total Contract Value * POC`
- **WIP Adjustment:** If `Recognized Revenue > Billed Revenue`, Debit Unbilled Revenue (Asset), Credit Construction Revenue. If `Billed Revenue > Recognized Revenue`, Debit Construction Revenue, Credit Deferred Revenue (Liability).

### 5.2 Cost-to-Complete (CTC) and Estimate at Completion (EAC)
- **Formula:** `EAC = Actual Costs to Date (ACWP) + Estimated Cost to Complete (ETC)`
- System must allow Project Managers to update ETC monthly. Accounting uses the locked EAC for POC calculation.

### 5.3 Earned Value Management (EVM)
- **Cost Performance Index (CPI):** `CPI = Earned Value (EV) / Actual Cost (AC)`
  - *Rule:* If CPI < 1.0, the project is over budget.
- **Schedule Performance Index (SPI):** `SPI = Earned Value (EV) / Planned Value (PV)`
  - *Rule:* If SPI < 1.0, the project is behind schedule.

### 5.4 Kenyan Taxation Rules
- **VAT:** Standard rate 16%. The system must map Output VAT to client invoices and Input VAT to supplier invoices.
- **WHT (Withholding Tax):** 3% on building and civil works (subcontractors), 5% on professional fees (consultants). The system must auto-calculate WHT on AP Invoices and credit the WHT Payable account.

## 6. Edge Cases & Exceptions
- **Exchange Rate Volatility:** Extreme fluctuations in KES/USD rates may cause disproportionate forex losses on imported materials. The system must flag variances > 5% between PO date and Invoice date.
- **Loss-Making Projects:** If `EAC > Total Contract Value`, IFRS requires the entire projected loss to be recognized immediately. The system must trigger an alert and auto-post a Provision for Expected Loss.
- **Unapproved Change Orders:** Costs incurred on disputed variations. System should hold these in a separate 'Disputed WIP' account until client approval is received.
- **Stale Cheques:** Uncashed outward payments over 6 months must automatically trigger a reversal journal entry.

## 7. Integration Points
- **Procurement Module:** Triggers Accruals (GRN) and AP (Invoices).
- **Project Management:** Provides ETC, Progress % for EVM, and Change Order status.
- **HR & Payroll:** Feeds monthly labor costs, dynamically allocated to projects based on timesheets.
- **KRA iTax Portal:** Export format generation for VAT (CSV/Excel) and WHT certificates matching.
- **Banking APIs:** Direct integration with Equity Bank, KCB, or standard MT940 statement parsing for reconciliation.
