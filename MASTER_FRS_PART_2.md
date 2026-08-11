# MASTER FUNCTIONAL REQUIREMENTS SPECIFICATION (FRS) - PART 2
**System**: Construction Business Management & ERP System
**Context**: Kenya & East Africa Construction Industry

---

## 9.16 Document & RFI Management

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-DOC-001** | **Document Version Control** | The system shall enforce strict version control, ensuring only one drawing version is marked "CURRENT/FOR CONSTRUCTION" at a time. |
| **FRS-DOC-002** | **RFI Lifecycle** | The system shall manage Requests for Information (RFIs): Creation → Consultant Review → Response → Closure. |
| **FRS-DOC-003** | **Site Instructions (SI)** | The system shall digitize Architect/Engineer Site Instructions, assigning an internal action owner and a target closure date. |
| **FRS-DOC-004** | **Submittals Management** | The system shall track material samples and shop drawings, logging submission dates and approval status (Approved, Rejected, Approved w/ Comments). |

## 9.17 Commercial / QS & Progress Measurement

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-QS-001** | **Joint Measurement Sheets** | The system shall generate printable measurement sheets for physical sign-off by the Consultant QS. |
| **FRS-QS-002** | **BOQ Progress Entry** | The system shall allow progress entry at the BOQ item level: Prev Qty, Current Qty, Cumulative Qty, and % Complete. |
| **FRS-QS-003** | **Materials on Site (MOS)** | The system shall allow valuation of unfixed Materials on Site (e.g., 80% of invoice value) to be added to the Gross Valuation. |
| **FRS-QS-004** | **IPC Generation** | The system shall automatically compute the Interim Payment Certificate (IPC) and generate a cover sheet compliant with JBC/FIDIC templates. |

## 9.18 Variations & Claims

| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-VAR-001** | **Potential Variation (Early Warning)** | The system shall allow site teams to log Potential Variations immediately when scope changes are identified. |
| **FRS-VAR-002** | **Variation Valuation** | The system shall facilitate pricing of variations using rates from the Estimation Library or existing BOQ. |
| **FRS-VAR-003** | **Variation Approval Impact** | The system shall automatically inject approved variation items into the active Project BOQ and update the baseline budget. |
| **FRS-CLM-001** | **EOT Claims Tracking** | The system shall track Extension of Time (EOT) claims, capturing delay events and requested days against the schedule. |
| **FRS-CLM-002** | **Prolongation Cost Claims** | The system shall log disruption and prolongation cost claims (unrecovered overheads) due to client-caused delays. |

# SECTION 10 — FINANCIAL MANAGEMENT, FORECASTING & ACCOUNTING

## 10.1 General Accounting
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-101** | **General Ledger (GL)** | The system shall maintain a multi-currency GL with automated sub-ledger postings. |
| **FRS-FIN-102** | **Manual Journals** | The system shall allow authorized manual journal entries with dual-approval workflow. |
| **FRS-FIN-103** | **Financial Statements** | The system shall generate real-time Trial Balance, P&L, and Balance Sheet reports. |

## 10.2 Project Accounting
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-201** | **Project Cost & Revenue** | The system shall track Direct Costs and Earned Revenue strictly by Project ID. |
| **FRS-FIN-202** | **Budget vs. Actual** | The system shall provide real-time variance analysis between Baseline Budget, Actual Cost, and Committed Cost. |
| **FRS-FIN-203** | **Cost Accruals** | The system shall auto-calculate Accrued Costs for GRNs received but not yet invoiced. |
| **FRS-FIN-204** | **Project Forecasting (ETC/EAC)** | The system shall auto-calculate Estimate to Complete (ETC) and Estimate at Completion (EAC) based on progress and commitments. |
| **FRS-FIN-205** | **Project Margin** | The system shall track forecasted vs. actual project margin continuously. |

## 10.3 Construction Cash Management
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-301** | **Bank Accounts & Cashbook** | The system shall manage multiple bank accounts and maintain a daily cashbook. |
| **FRS-FIN-302** | **Bank Reconciliation** | The system shall allow automated reconciliation of bank statements against system cash ledgers. |
| **FRS-FIN-303** | **Liquidity & Cash Flow** | The system shall forecast company and project cash flows based on AR/AP due dates and payroll schedules. |
| **FRS-FIN-304** | **Receipts & Payments** | The system shall process cash receipts and issue Payment Vouchers (PV) linked to AP. |

## 10.4 Working Capital
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-401** | **Accounts Receivable (AR)** | The system shall track client invoices, aging, and collection milestones. |
| **FRS-FIN-402** | **Accounts Payable (AP)** | The system shall manage supplier obligations, 3-way matching, and AP aging. |
| **FRS-FIN-403** | **Retention & Advances** | The system shall maintain dedicated sub-ledgers for Trapped Cash (Retention Receivable/Payable) and Unamortized Advances. |
| **FRS-FIN-404** | **Withholding Taxes** | The system shall track WHT and WHVAT deducted from suppliers/subcontractors and by clients. |

## 10.5 Revenue & WIP
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-501** | **Revenue Lifecycle** | The system shall distinguish between Earned (Work Done), Certified (Valuation), Billed (Invoiced), and Collected (Paid) states. |
| **FRS-FIN-502** | **WIP Accounting** | The system shall auto-reclassify incurred costs on uncertified work as Work-In-Progress (Asset) at month-end per IFRS 15. |
| **FRS-FIN-503** | **Over/Underbilling** | The system shall calculate and journalize Overbillings (Liability) and Underbillings (Asset) automatically. |

## 10.6 Tax Compliance
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-601** | **KRA eTIMS (VAT)** | The system shall push B2B invoices to eTIMS API and embed the QR code onto the generated PDF. |
| **FRS-FIN-602** | **Payroll Statutory (KRA/NSSF/SHIF)** | The system shall compute PAYE, NSSF, SHIF, and AHL strictly according to Kenyan bands. |
| **FRS-FIN-603** | **Corporate Tax Provisions** | The system shall allow period-end journal provisions for corporate tax liability. |
| **FRS-FIN-604** | **Statutory Exports** | The system shall generate exact CSV schedules required for KRA iTax uploads. |

## 10.7 Fixed Assets
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-701** | **Asset Register** | The system shall maintain a master register of all company-owned plant, machinery, and vehicles. |
| **FRS-FIN-702** | **Depreciation** | The system shall execute automated monthly depreciation (Straight-Line or Reducing Balance). |
| **FRS-FIN-703** | **Asset Lifecycle** | The system shall track inter-site asset transfers, disposals, and impairment write-downs. |

## 10.8 Financial Planning & Forecasting
| Req ID | Requirement | Explanation |
| :--- | :--- | :--- |
| **FRS-FIN-801** | **Budget & Forecast Versions** | The system shall allow saving multiple versions of the corporate budget and project forecasts. |
| **FRS-FIN-802** | **Cost-to-Complete** | The system shall auto-generate Cost-to-Complete reports based on unawarded BOQ balances. |
| **FRS-FIN-803** | **Portfolio & Profit Forecast** | The system shall aggregate project-level EACs into a portfolio-wide Revenue and Profit forecast. |
| **FRS-FIN-804** | **Scenario Analysis** | The system shall support basic variance forecasting (e.g., assessing cash flow impact if a major AR is delayed by 30 days). |

---\n\n# SECTION 11 — WORKFLOW REQUIREMENTS

| Workflow ID | Name | Trigger | Steps & Routing | Termination |
| :--- | :--- | :--- | :--- | :--- |
| **WFL-001** | **PO Approval** | PR conversion to PO | Route by Value: <500K → Proc Mgr; 500K-2M → Fin Mgr; >2M → MD. | PO marked 'Approved' and sent to vendor. |
| **WFL-002** | **IPC Approval** | QS submits valuation | QS → Commercial Manager → Project Manager → MD (if >10M). | IPC marked 'Certified', triggers Invoice. |
| **WFL-003** | **Payment Voucher** | Invoice due for pay | AP Clerk drafts PV → Fin Mgr (checks funds) → CFO → MD (if >5M). | PV marked 'Released for Payment'. |
| **WFL-004** | **Variation Approv** | VO pricing complete | QS → PM → Commercial Manager → Client Signature. | VO marked 'Approved', updates Contract. |
| **WFL-005** | **Bank Detail Change**| Vendor edits bank | Vendor Master edit triggers OTP to CFO for authorization. | Bank details updated and unlocked. |

---

# SECTION 12 — BUSINESS RULES

| Rule ID | Name | Description |
| :--- | :--- | :--- |
| **BR-001** | **Budget Constraint** | Total allocated BOQ budget cannot exceed (Current Contract Value - Target Margin). |
| **BR-002** | **Retention Capping** | Cumulative retention deducted cannot exceed the Contract's Maximum Retention Cap % (usually 5%). |
| **BR-003** | **Advance Recovery** | Advance payment amortizations must begin at the percentage stipulated in the contract (e.g., 10% progress) and fully recover by the stipulated ceiling (e.g., 80% progress). |
| **BR-004** | **Subcontractor Limits**| A subcontract sum cannot exceed the upper limit of the subcontractor's validated NCA Category. |
| **BR-005** | **Negative Valuations** | If a remeasurement results in a negative net valuation (overpayment in previous IPC), the system must generate a Credit Note, not a standard invoice. |
| **BR-006** | **Overtime Computation**| Overtime on Sundays and Public Holidays must calculate at strictly 2.0x the standard hourly rate. |

---

# SECTION 13 — VALIDATION REQUIREMENTS

| Val ID | Name | Validation Rule |
| :--- | :--- | :--- |
| **VAL-001** | **KRA PIN Format** | Must strictly match Regex `^P\d{9}[A-Z]$`. |
| **VAL-002** | **Three-Way Match** | Invoice Qty `≤` GRN Qty. Invoice Unit Price `≤` PO Unit Price. |
| **VAL-003** | **TCC Expiry** | System must block PO generation if `Vendor.TCC_Expiry_Date < Current_Date`. |
| **VAL-004** | **Unique Invoice** | Composite unique key on `(Vendor_ID, Supplier_Invoice_Number)`. |
| **VAL-005** | **Attendance Hours**| Daily worker timesheet hours cannot exceed 24 hours total across all cost codes for a single worker. |

---

# SECTION 14 — ACCOUNTING IMPACT REQUIREMENTS

| Event | Debit Account | Credit Account | Timing |
| :--- | :--- | :--- | :--- |
| **Material Issue** | Direct Cost - Materials (Project) | Inventory - Site Materials | Real-time on Issue |
| **GRN (Uninvoiced)**| Inventory / Direct Cost | Accrued Liabilities (GRNI) | Real-time on Receipt |
| **Supplier Invoice**| Accrued Liabilities (GRNI) | Accounts Payable - Trade | On AP Invoice Post |
| **Payroll Release** | Direct Cost - Labour (Project) | Net Wages Payable, Statutory Payables | Monthly |
| **IPC Certification**| Accounts Receivable, Retention Rec. | Project Revenue (Certified), VAT Payable | On IPC Lock |
| **Subcontract IPC** | Direct Cost - Subcontractors | Accounts Payable - Subbies, Sub Retention | On Sub-IPC Lock |

---

# SECTION 15 — DATA REQUIREMENTS

*Detailed schemas are provided in the Master Executive BRS Parts A-C. Critical entities include:*
1. **Client Master:** Tracks Client Name, PIN, Contacts.
2. **Project Master:** Tracks Project Code, Status, Contract Type, Dates, Values.
3. **Vendor Master:** Tracks Suppliers/Subcontractors, Tax Compliance, Bank Details, NCA.
4. **Employee Master:** Tracks National ID, NSSF, SHIF, KRA PIN, Bank Details, Base Salary.
5. **Equipment Asset Register:** Tracks Make, Model, Value, Depreciation Rate, Status.

---

# SECTION 16 — PERMISSION REQUIREMENTS

See Section 12.1 in Master Executive BRS Part C for the full Role-Based Access Control (RBAC) Matrix and Segregation of Duties (SoD) Rules.
*Key principle:* A user cannot approve a financial transaction they created (e.g., A site engineer cannot approve their own timesheet).

---

# SECTION 17 — NOTIFICATION REQUIREMENTS

| Notif ID | Trigger Event | Recipients | Notification Channel |
| :--- | :--- | :--- | :--- |
| **NOT-001** | Material cost code exceeds 90% of budget | PM, Procurement Manager | In-app, Email |
| **NOT-002** | Fatal or LTI incident is logged | HSE Manager | SMS, Email, Push Notification |
| **NOT-003** | Vendor TCC or Company Insurance expires in 30 days | Admin, Finance Manager | Email, Dashboard Alert |
| **NOT-004** | Document (PO, PV, IPC) enters approval queue | Assigned Approver | Email, Push Notification |

---

# SECTION 18 — REPORT REQUIREMENTS

See Section 11.2 in Master Executive BRS Part C for the Library of 45+ standard reports across Finance, Projects, QS, Procurement, Equipment, Labour, and Compliance.

---

# SECTION 19 — INTEGRATION REQUIREMENTS

| Int ID | System | Direction | Protocol | Payload / Purpose |
| :--- | :--- | :--- | :--- | :--- |
| **INT-001** | **KRA eTIMS** | Outbound | REST API | Real-time B2B invoice transmission and QR code retrieval. |
| **INT-002** | **Government (iTax/NSSF/SHIF)** | Outbound | CSV | Formatted data exports adhering to portal specifications. |
| **INT-003** | **Banking EFT** | Outbound | SWIFT/CSV | MT103 or local bank batch CSV generation for payment runs. |
| **INT-004** | **M-Pesa B2B** | Outbound | REST API | Casual wage payouts directly to mobile numbers. |

---

# SECTION 20 — OFFLINE FIELD REQUIREMENTS

| Capability | Requirement Description |
| :--- | :--- |
| **Architecture** | The Field Operations mobile application MUST support an offline-first architecture. |
| **Offline Actions** | Allow Site Engineers to draft Daily Site Reports (DSR), take photos, and log worker attendance without internet. |
| **Sync Mechanism** | Data must sync to the central server in the background once 4G/Wi-Fi is detected. |
| **Conflict Resolution**| Use a 'last-write-wins' strategy for headers and additive resolution for arrays/lists. |

---

# SECTION 21 — ACCEPTANCE CRITERIA

| AC ID | Acceptance Criteria |
| :--- | :--- |
| **AC-001** | The FRS covers all 14 modules defined in the Master Executive BRS. |
| **AC-002** | The system logic adheres strictly to Kenyan tax, labour, and construction laws. |
| **AC-003** | Clear rules for the 3-ledger integration (Cost, Commitment, GL) are established. |
| **AC-004** | Formal sign-off and approval by the CEO/Executive Sponsor is obtained. |

---

# SECTION 22 — REQUIREMENT TRACEABILITY MATRIX

| Functional ID | Business Requirement (BRS Source) | Priority |
| :--- | :--- | :--- |
| FRS-GL-001 | Tri-Ledger Model Implementation (Part A, 4.1) | High |
| FRS-PRJ-002 | Project-Centric Data Model (Part A, 4.2) | High |
| FRS-QS-004 | JBC/FIDIC IPC Generation (Part B, 6.7) | High |
| FRS-BIL-002 | eTIMS Statutory Integration (Part B, 6.8) | High |
| FRS-PAY-002 | NSSF Tier I/II Deductions (Part B, 8.1) | High |
| FRS-HSE-003 | DOSHS Incident Reporting (Part C, 10.3) | High |
| FRS-AP-002 | Three-Way Matching Fraud Control (Part C, 12.4)| High |

---

# SECTION 23 — REQUIREMENT QUALITY STANDARD

| Quality Principle | Definition |
| :--- | :--- |
| **Atomic** | Each requirement addresses a single, indivisible system function. |
| **Testable** | QA engineers can write pass/fail test cases for every FRS item. |
| **Implementation-Agnostic** | The FRS dictates *what* the system must do, not the specific programming language or database engine to use. |

---

# SECTION 24 — DO NOT INVENT BUSINESS LOGIC & OPEN DECISIONS REGISTER

| Register Item | Status / Details |
| :--- | :--- |
| **Invented Business Logic** | None. All logic is derived directly from the Master Executive BRS Parts A-C. |
| **Open Decisions** | None at this time. All parameters (tax rates, limits) are defined as configurable. |
| **Conflict Register** | None. The Tri-Ledger model successfully decouples billing (Revenue) from cash (AR) from operations (Progress), avoiding traditional accounting vs. QS conflicts. |

---

# SECTION 26 — NON-FUNCTIONAL REQUIREMENTS

| NFR ID | Category | Requirement |
| :--- | :--- | :--- |
| **NFR-SEC-01** | Security | System must enforce TLS 1.2+ for all API traffic and SHA-256 for audit log hashing. |
| **NFR-PER-01** | Performance | Dashboard APIs must return the 100-point health score across a 50-project portfolio in under 3.0 seconds. |
| **NFR-AVA-01** | Availability| Core ERP cloud hosting must guarantee 99.9% uptime. Mobile apps must function 100% offline. |
| **NFR-RET-01** | Retention | Financial and project audit trails must be retained for 7 years minimum. |

---

# SECTION 27 — CRITICAL END-TO-END SCENARIOS

**Scenario 1: Procure-to-Pay (P2P)**

| Step | Action | System Impact |
| :--- | :--- | :--- |
| 1 | Site requests 100 bags of cement (PR) | Budget checked, PR Approved. |
| 2 | Procurement gets 3 quotes, selects vendor, issues PO | Commitment logged against budget. |
| 3 | Cement arrives at site, GRN entered | Accrual logged (GRNI). |
| 4 | Supplier sends Invoice | AP matches Invoice to PO & GRN → Approved. |
| 5 | PV generated, Payment made via EFT | Cash GL updated, AP cleared, Commitment cleared. |

**Scenario 2: Measure-to-Cash (O2C)**

| Step | Action | System Impact |
| :--- | :--- | :--- |
| 1 | QS remeasures blockwork on site | Enters progress % into BOQ. |
| 2 | System calculates Gross Valuation | Deducts 10% Retention, Deducts Advance recovery. |
| 3 | IPC Certified | Revenue recognized. |
| 4 | System generates Tax Invoice | Pushes to KRA eTIMS, retrieves QR Code, updates AR. |
| 5 | Client pays 30 days later | Cash GL updated, AR cleared. |

---
**END OF MASTER FUNCTIONAL REQUIREMENTS SPECIFICATION**

