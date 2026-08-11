# Business Requirements Specification: 06 - Labour, Payroll, and Subcontractor Management

## 1. Business Context & Objectives

In the Kenyan construction industry, managing human resources and outsourced specialty trades requires rigorous financial and regulatory compliance. Construction companies operate with a mix of permanent staff, casual laborers paid daily/weekly, and specialized subcontractors. The ERP system must accurately track labor costs to specific project cost codes (Bill of Quantities - BoQ items) and automatically compute complex, frequently updating Kenyan statutory deductions (PAYE, NSSF, SHIF, AHL). 

Furthermore, the system must handle the full lifecycle of subcontractors—from National Construction Authority (NCA) prequalification to interim valuations, retention management, and Withholding Tax (WHT) deductions.

**Business Objectives:**
1. Automate 100% of Kenyan statutory payroll compliance (PAYE 2026 bands, NSSF Tier I/II, SHIF, AHL).
2. Allocate exact labor hours to project cost codes for real-time profitability tracking.
3. Standardize the subcontractor valuation process, integrating retention (defect liability) and 3% WHT deductions.
4. Prevent engagement of non-compliant subcontractors (missing KRA PIN, expired NCA registration).

---

## 2. Process Models

### 2.1 Labour Timesheet & Payroll Process
```mermaid
flowchart TD
    A[Foreman Logs Daily Timesheet] --> B{Valid Cost Code?}
    B -- No --> C[Reject: Prompt Correction]
    B -- Yes --> D[Site Manager Approves Weekly]
    D --> E[HR/Payroll Module Ingests Hours]
    E --> F[Compute Gross Pay]
    F --> G[Deduct NSSF, SHIF, AHL]
    G --> H[Apply PAYE 2026 Bands]
    H --> I[Generate Net Pay & Payslips]
    I --> J[Post to General Ledger & Project Costing]
```

### 2.2 Subcontractor Lifecycle Process
```mermaid
flowchart TD
    S1[Subcontractor Registration] --> S2{NCA & KRA Valid?}
    S2 -- No --> S3[Reject Onboarding]
    S2 -- Yes --> S4[Award Subcontract & Set Retention %]
    S4 --> S5[Subcontractor Submits Interim Claim]
    S5 --> S6[QS Evaluates & Certifies Valuation]
    S6 --> S7[Deduct Retention]
    S7 --> S8[Deduct 3% WHT]
    S8 --> S9[Deduct Previous Advances/Materials]
    S9 --> S10[Issue Payment Certificate & Pay Net Amount]
```

---

## 3. Data Dictionary & Schema

### 3.1 Employee Profile & Payroll Schema
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `EmployeeID` | VARCHAR(15) | Primary Key, Not Null | Unique internal identifier (e.g., EMP-0012). |
| `EmploymentType` | ENUM | 'Casual', 'Permanent', 'Contract' | Determines payroll cycle and benefit eligibility. |
| `KRAPin` | VARCHAR(11) | Unique, Matches `^[AP][0-9]{9}[A-Z]$` | Kenya Revenue Authority PIN. |
| `NSSFNumber` | VARCHAR(15) | Unique | National Social Security Fund number. |
| `SHIFNumber` | VARCHAR(15) | Unique | Social Health Insurance Fund registration. |
| `BasicSalary` | DECIMAL(15,2) | >= 0 | Base remuneration in KES. |
| `DailyRate` | DECIMAL(10,2) | >= 0 | Daily wage for casual laborers in KES. |

### 3.2 Timesheet & Cost Allocation Schema
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `TimesheetID` | VARCHAR(20) | Primary Key, Not Null | Unique ID for the timesheet record. |
| `ProjectID` | VARCHAR(20) | Foreign Key | Link to Project Master. |
| `CostCode` | VARCHAR(20) | Foreign Key | Link to standard construction cost codes (BoQ element). |
| `HoursWorked` | DECIMAL(5,2) | > 0, <= 24 | Total hours worked in the specified day. |
| `OvertimeHours` | DECIMAL(5,2) | >= 0 | Tracked separately for 1.5x or 2.0x multipliers. |

### 3.3 Subcontractor Valuation Schema
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `ValuationID` | VARCHAR(20) | Primary Key | Unique certificate identifier. |
| `SubcontractorID`| VARCHAR(20) | Foreign Key | Link to Subcontractor Master. |
| `GrossValuation` | DECIMAL(15,2) | > 0 | Total value of work done to date (KES). |
| `RetentionPct` | DECIMAL(5,2) | Default 10.00 | Percentage withheld for Defect Liability. |
| `WHTAmount` | DECIMAL(15,2) | Calculated | Standard 3% of Gross minus Retention. |
| `AdvanceDeduction`| DECIMAL(15,2) | >= 0 | Recovery of mobilization advances. |
| `NetCertified` | DECIMAL(15,2) | Calculated | Final amount payable to the subcontractor. |

---

## 4. Exhaustive Functional Requirements

### 4.1 Labour & Timesheet Management
*   **FR-LAB-001:** The system MUST allow foremen to input daily attendance and hours via mobile or web interface, strictly allocating all hours to valid Project IDs and BoQ Cost Codes.
*   **FR-LAB-002:** The system MUST support standard hours (e.g., 8 hours) and overtime hours. Overtime multipliers MUST be configurable (e.g., 1.5x for weekdays, 2.0x for Sundays/Holidays).
*   **FR-LAB-003:** The system MUST prevent timesheet submission if a casual laborer's accumulated hours exceed 24 in a single calendar day.

### 4.2 Payroll & Statutory Compliance
*   **FR-PAY-001:** The system MUST automatically calculate NSSF Tier I and Tier II contributions based on the configured Lower Earnings Limit (LEL) and Upper Earnings Limit (UEL).
*   **FR-PAY-002:** The system MUST compute SHIF at 2.75% of Gross Salary with no upper cap.
*   **FR-PAY-003:** The system MUST compute the Affordable Housing Levy (AHL) at 1.5% of Gross Salary for the employee, and auto-generate the matching 1.5% employer liability.
*   **FR-PAY-004:** The system MUST apply standard Kenyan PAYE tax bands dynamically to the taxable income (Gross Pay minus statutory deductions like NSSF).
*   **FR-PAY-005:** The system MUST automatically deduct KES 2,400 monthly Personal Relief before arriving at the final PAYE payable.

### 4.3 Subcontractor Prequalification
*   **FR-SUB-001:** The system MUST require entry of a valid KRA PIN, NCA Registration Number, and Tax Compliance Certificate (TCC) expiry date during subcontractor onboarding.
*   **FR-SUB-002:** The system MUST automatically lock a subcontractor from receiving new Work Orders or Payments if their Tax Compliance Certificate is expired.

### 4.4 Subcontractor Valuation & Payments
*   **FR-SUB-003:** The system MUST support cumulative interim valuations (Work Done to Date minus Previous Certified Work).
*   **FR-SUB-004:** The system MUST automatically deduct Retention at the contractually specified rate (e.g., 10%) up to a specified Retention Limit (e.g., 5% of the total Subcontract Sum).
*   **FR-SUB-005:** The system MUST automatically calculate a 3% Withholding Tax (WHT) on the certified gross amount for construction services, generating a WHT liability entry for KRA remittance.
*   **FR-SUB-006:** The system MUST deduct any contra-charges (e.g., main contractor supplied materials, equipment hire, electricity) from the valuation before arriving at the Net Payable.

---

## 5. Business Rules & Algorithms

### 5.1 Payroll Statutory Algorithms (2026 Kenyan Context)
*   **NSSF Calculation:**
    *   *Tier I Limit (LEL)*: KES 8,000. Employee deduction = 6% (Max KES 480). Employer match = KES 480.
    *   *Tier II Limit (UEL)*: KES 36,000. Employee deduction = 6% on amount between LEL and UEL (Max KES 1,680). Employer match = KES 1,680.
*   **SHIF Calculation:**
    *   *Formula*: `Gross_Salary * 0.0275` (No ceiling limit).
*   **Affordable Housing Levy (AHL):**
    *   *Formula*: `Gross_Salary * 0.015` (Employee) + `Gross_Salary * 0.015` (Employer).
*   **PAYE 2026 Bands (Monthly):**
    *   First KES 24,000 @ 10%
    *   Next KES 8,333 (24,001 - 32,333) @ 25%
    *   Next KES 467,667 (32,334 - 500,000) @ 30%
    *   Next KES 300,000 (500,001 - 800,000) @ 32.5%
    *   Above KES 800,000 @ 35%
    *   *Taxable Income* = Gross Salary - NSSF (Tier I + Tier II).
    *   *Net PAYE* = Calculated Tax - Personal Relief (KES 2,400).

### 5.2 Subcontractor Payment Algorithm
For a Valuation $V_n$:
1.  **Work Done to Date** = $W_d$ (Total accumulated approved work).
2.  **Materials on Site** = $M_s$ (Approved value).
3.  **Gross Valuation** ($G_v$) = $W_d + M_s$.
4.  **Retention** ($R$) = $G_v \times \text{Retention Rate (e.g., 0.10)}$. If $R > \text{Retention Limit}$, set $R = \text{Retention Limit}$.
5.  **Withholding Tax (WHT)** = $(G_v - \text{Previous Gross}) \times 0.03$. (Note: Standard WHT for building/civil works is 3%).
6.  **Contra Charges / Advances** = $C$.
7.  **Net Certified to Date** = $G_v - R - \text{WHT} - C$.
8.  **Amount Payable this Certificate** = Net Certified to Date - Previous Net Certified.

---

## 6. Edge Cases & Exceptions

1.  **Mid-Month Onboarding/Termination:** 
    *   *Handling*: The system must prorate Basic Salary based on actual working days vs. calendar days. Statutory deductions (SHIF, NSSF, AHL) are computed on the prorated gross. Standard Personal Relief (KES 2,400) remains un-prorated.
2.  **Subcontractor WHT Exemption:** 
    *   *Handling*: If a subcontractor holds a valid KRA WHT Exemption Certificate, the system MUST allow a bypass of the 3% deduction, provided the valid certificate number and expiry date are recorded.
3.  **Negative Valuations:** 
    *   *Handling*: If contra-charges or corrections exceed the value of work done in a period, the system must support a nil payment certificate and carry forward the negative balance as an advance recovery on the next certificate.
4.  **Invalid Cost Codes on Timesheets:** 
    *   *Handling*: Timesheets submitted with generic/dummy codes must be flagged and rejected by the QS/Site Manager before entering the payroll cycle.

---

## 7. Integration Points

1.  **General Ledger (GL) & Cashbook:**
    *   Net payroll auto-posts as a credit to Bank/Cash and a debit to Labor Expense.
    *   Statutory deductions (PAYE, NSSF, SHIF, AHL) auto-post to respective Statutory Liability accounts.
    *   Subcontractor retention auto-posts to the Retention Payable liability account.
2.  **KRA iTax Portal (File Export):**
    *   The system must generate CSV formats identical to the KRA iTax P10 (PAYE) return template and the WHT return template for seamless bulk uploading.
3.  **Unified Payroll Return (UPR):**
    *   Export functionality for NSSF and SHIF bulk templates for uploading to eCitizen/NSSF portals.
4.  **Project Costing Module:**
    *   Every timesheet hour is translated into KES (using the employee's blended rate) and posted to the Project Ledger under specific BoQ cost codes for variance analysis against the budget.
