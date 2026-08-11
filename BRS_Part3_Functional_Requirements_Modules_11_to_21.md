# PART 3: FUNCTIONAL REQUIREMENTS — MODULES 11-21

## Module 11: Labour & Payroll Management (FR-LAB)

The Labour & Payroll Management module handles the tracking of both direct and indirect labour, time and attendance, and Kenya-specific payroll processing.

### FR-LAB-001: Labour Categorization
- The system MUST classify labour into two main categories:
  - **Direct Labour:** Allocated directly to project activities (e.g., masons, carpenters).
  - **Indirect Labour:** Overhead or administrative roles (e.g., security, admin, supervisors, drivers).
- The system MUST allow custom roles and designations within these categories.

### FR-LAB-002: Attendance & Timesheets
- The system MUST capture daily attendance and timesheets containing the following fields: Employee, Project, Site, Date, Clock-in/out time, Total Hours, Overtime Hours, Activity/Task, and Supervisor Approval.
- The workflow MUST follow this chain:
  ```mermaid
  flowchart LR
    E[Employee] --> H[Hours logged]
    H --> P[Project]
    P --> C[Cost Code]
    C --> L[Labour Cost]
  ```

### FR-LAB-003: Payroll Processing (Kenya-Specific)
- The system MUST process salary, wages, overtime, allowances, deductions, advances, and loans.
- The system MUST calculate PAYE using the 2026 tax bands:
  - First KES 24,000: 10%
  - Next KES 8,333: 25%
  - Next KES 467,667: 30%
  - Next KES 300,000: 32.5%
  - Above KES 800,000: 35%
- The system MUST apply a Personal Relief of KES 2,400/month.
- The system MUST calculate **SHIF** (Social Health Insurance Fund) at 2.75% of gross salary (employee deduction only, no cap, minimum KES 300).
- The system MUST calculate **NSSF** (Phase 4 - 2026 rates):
  - 6% employee + 6% employer contribution.
  - Tier I limit: Up to KES 9,000.
  - Tier II limit: Up to KES 108,000.
  - Maximum deduction: KES 6,480 for each party.
- The system MUST calculate **AHL** (Affordable Housing Levy) at 1.5% employee deduction + 1.5% employer contribution.
- The system MUST support payroll finalization and generate statutory reports by the 9th of the following month.

### FR-LAB-004: Project Labour Costing
- The system MUST automatically allocate labour costs to projects based on approved timesheets.
- The financial posting chain MUST follow: `Payroll → Timesheet Allocation → Project Cost → GL`.
- **Example:** If an employee's total gross is KES 50,000 and they worked 120 hours on Project A and 60 hours on Project B, the system MUST proportionally allocate the cost (KES 33,333.33 to Project A, KES 16,666.67 to Project B).

### FR-LAB-005: Payroll Reports
- The system MUST generate standard payroll reports including Payslips, Payroll Summary, P10, P9A, NSSF returns, SHIF returns, and AHL returns.

---

## Module 12: Subcontractor Management (FR-SUB)

### FR-SUB-001: Subcontractor Registration
- The system MUST maintain a subcontractor database with the following fields: Company Details, NCA Registration (Category 1-8), License Validity, KRA PIN, Tax Compliance Certificate (TCC), Insurance Policies, Technical Capability, Previous Projects, Safety Record, and Financial Capacity.

### FR-SUB-002: Prequalification Tracking
- The system MUST track prequalification documents and expiry dates, alerting users 30 days prior to expiry for NCA Registration, Trade Licenses, TCC, Insurance Certificates, and Safety Records.

### FR-SUB-003: Subcontract Management
- The system MUST manage Subcontract Agreements, including Scope of Work, BOQ, agreed Rates, Retention percentage (typically 5-10%), Advance payments, Variations, Claims, and Performance tracking.

### FR-SUB-004: Subcontractor Payment Workflow
- The system MUST support the following workflow for subcontractor payments:
  ```mermaid
  flowchart LR
    S[Subcontract] --> W[Work Executed]
    W --> M[Measurement]
    M --> A[Application]
    A --> V[Site Verification]
    V --> Q[QS Review]
    Q --> P[PM Approval]
    P --> C[Payment Certificate]
    C --> D[Retention/WHT Deduction]
    D --> AP[Accounts Payable]
    AP --> Pay[Payment]
  ```
- The system MUST automatically calculate and deduct Withholding Tax (WHT) on subcontractor payments (3% for residents, 20% for non-residents) and flag for remittance within 5 working days.

---

## Module 13: Equipment & Plant Management (FR-EQP)

### FR-EQP-001: Asset Tracking
- The system MUST maintain an Asset Register differentiating between owned and hired equipment.
- Tracked fields MUST include: Project Allocation, Operator, Utilization Hours, Fuel Consumption, Maintenance Schedule, Repairs, Downtime, Depreciation, and Rental Rates.

### FR-EQP-002: Equipment Costing
- The system MUST calculate equipment cost per hour and allocate it to specific projects via cost codes.
- Cost components MUST include: Purchase Cost/Depreciation, Fuel, Maintenance, Operator Cost, Insurance, and Transport.

### FR-EQP-003: Fuel Management
- The system MUST track fuel issuance against specific vehicles/plant, recording: Litres issued, Price per litre, Odometer/Hour meter reading, Project, Operator, Supplier, and Date.
- The system MUST flag abnormal consumption (e.g., fuel variance against standard litres/hour) to control leakage.

### FR-EQP-004: Equipment Utilization Reporting
- The system MUST generate reports detailing: Equipment ID, Operating Hours, Idle Hours, Breakdown Hours, Fuel Consumed, and Efficiency Percentage.

---

## Module 14: Field Operations (FR-FLD)

### FR-FLD-001: Daily Site Reports
- The system MUST provide mobile-capable daily site reporting.
- Fields MUST include: Date, Weather, Labour on site (by trade), Equipment (active/idle status), Activities completed, Delays/Issues, Materials received, Progress notes, Visitors, Incidents, Photographs, and Site Instructions.
- The report MUST serve as a legal project diary and a basis for claims or Extension of Time (EOT).

### FR-FLD-002: Site Progress Measurement
- The system MUST track physical progress per BOQ item using the following metrics: Contract Qty, Completed Qty, Previous Qty, Current Qty, Remaining Qty, and Percentage (%) Complete.

### FR-FLD-003: Photographic Evidence
- The system MUST allow photo capture directly from mobile devices.
- Photos MUST be automatically tagged with metadata: Project, Location, Activity, Date, User, Inspection type, and linked to relevant progress reports or defects.

### FR-FLD-004: Offline Operation
- The mobile application MUST support offline data capture and follow this synchronization pattern:
  `Offline Capture → Local Queue → Network Available → Synchronization → Server`
- The system MUST include a conflict resolution mechanism for synced data.

---

## Module 15: Progress & Measurement / Quantity Surveying (FR-QS)

### FR-QS-001: QS Functions
- The system MUST allow Quantity Surveyors to measure work, record quantities, verify progress against the BOQ, calculate valuations, prepare payment certificates, and manage variations.

### FR-QS-002: Progress Billing
- The system MUST support multiple billing types: Progress Billing, Milestone Billing, Advance Billing, Final Billing, and Variation Billing.

### FR-QS-003: Client Payment Certificates
- The system MUST generate Client Payment Certificates adhering to JBC/FIDIC standards.
- The certificate calculation MUST flow as follows:
  - **Gross Valuation:** Work done + Materials on site
  - **Less:** Retention (e.g., 5-10%, capped at 5% of contract value)
  - **Less:** Advance recovery
  - **Less:** Previous certificates
  - **Add:** VAT 16%
  - **Less:** WHT (3% for residents)
  - **Less:** WHVAT (2% if the client is a designated withholding agent)
  - **Equals:** Net Payable

### FR-QS-004: Retention Management
- The system MUST manage retention releases, tracking the release of 50% at Practical Completion and 50% at the end of the Defects Liability Period (DLP, typically 6-12 months).

---

## Module 16: Commercial Management (FR-CMR)

### FR-CMR-001: Variation Management
- The system MUST track the full lifecycle of a variation:
  `Potential Change → Documentation → Cost Estimate → Impact Assessment → Client Submission → Approval/Rejection → Budget Update → Contract Update → Execution → Billing`
- The system MUST enforce financial control: Only approved variations impact the operational budget.
- **Example Flow:** Original Budget (KES 50M) + Approved Variation (KES 5M) = Current Budget (KES 55M).

### FR-CMR-002: Claims Management
- The system MUST track Extension of Time (EOT), additional costs, disruptions, and unforeseen conditions.
- Tracked fields: Claimant, Event, Contract Clause, Date, Amount, Evidence, Status, Response, and Approval.

### FR-CMR-003: Subcontractor Retention Management
- The system MUST maintain a separate retention ledger for clients and subcontractors.
- **Example:** Certified KES 10M, Retention 5% = KES 500K held, Net claim KES 9.5M.
- The system MUST generate a Retention Schedule Report showing due dates for Release 1 and Release 2.

---

## Module 17: Financial Accounting (FR-FIN)

### FR-FIN-001: General Ledger & Chart of Accounts
- The system MUST provide a structured General Ledger with a lean Chart of Accounts (Assets, Liabilities, Equity, Revenue, COGS/Direct Costs, Overhead).
- The COA MUST be tracked separately from operational Cost Codes.

### FR-FIN-002: Automatic Accounting Principle
- Every operational transaction (e.g., GRN, Timesheet, Payment Certificate) MUST automatically generate the corresponding financial journal entry to prevent duplicate manual data entry.

### FR-FIN-003: Job Costing & Committed Costs
- Every direct cost MUST be attributable to a specific project.
- The system MUST track financial exposure using: `Actual + Committed (POs/Subcontracts) + Accrued = Known Exposure`.
- The system MUST manage cost accruals for goods/services received but not yet invoiced.

### FR-FIN-004: Work in Progress (WIP) & Earned Value
- The system MUST calculate WIP, tracking Revenue Recognized, Billings, Overbilling, and Underbilling.
- The system MUST calculate Cost to Complete: `Contract Value - Actual Cost - Forecast Remaining = Forecast Profit`.
- The system MUST calculate Earned Value metrics (PV, EV, AC, CPI, SPI) and trigger warnings when physical progress, cost progress, and certified progress are misaligned.

### FR-FIN-005: Accounts Payable & Payment Approval
- The system MUST track supplier/subcontractor invoices, payment certificates, WHT, and due dates.
- Payment approvals MUST enforce a Three-Way Match (PO + GRN + Invoice) before routing through Project Verification, Budget Check, Tax Check, and final Payment.

### FR-FIN-006: Banking & Cash Management
- The system MUST handle bank accounts, cashbooks, and bank reconciliations (via statement import and auto-matching).
- The system MUST generate a Cash Flow Forecast: `Available + Collections - Supplier Commitments - Payroll - Taxes - Equipment = Projected Position`.

---

## Module 18: Tax & Compliance (FR-TAX)

### FR-TAX-001: VAT & eTIMS Integration
- The system MUST calculate VAT at 16% and manage Input/Output VAT for filing by the 20th of the following month.
- The system MUST integrate with KRA eTIMS (via OSCU for real-time or VSCU for bulk).
- Invoices MUST pass through Tax Validation before obtaining an eTIMS invoice number, CU info, and transmission status. Only eTIMS-supported expenses can be marked as deductible for Corporate Tax.

### FR-TAX-002: Withholding Tax (WHT)
- The system MUST automatically calculate WHT on construction payments (3% resident, 20% non-resident) and professional fees (5% resident, 20% non-resident).
- The system MUST track the 5-working-day remittance deadline.

### FR-TAX-003: Statutory Deductions & Corporate Tax
- The system MUST manage PAYE, SHIF, NSSF, and AHL via configuration-driven tax rates and effective dates.
- The system MUST provision for Corporation Tax (30% resident, 37.5% non-resident PE).

### FR-TAX-004: Regulatory Compliance Register
- The system MUST maintain a compliance register tracking:
  - **NCA:** Contractor registration, practising licences, project registration.
  - **NEMA:** EIA licences (0.1% of project cost, min KES 10,000), environmental audits.
  - **DOSHS:** Workplace registration, WIBA, incident reporting.
  - **County:** Building permits, occupation certificates.

---

## Module 19: Quality Management (FR-QAL)

### FR-QAL-001: Quality Inspections & Materials
- The system MUST manage Inspection Requests, test results, approvals, and defects.
- Material Quality tracking MUST include Supplier, Batch Number, Test Certificates, and Approval Status.

### FR-QAL-002: Non-Conformance Reports (NCR)
- The system MUST facilitate an NCR workflow:
  `Issue → NCR → Investigation → Corrective Action → Verification → Closure`
- NCRs MUST be linkable to specific projects, activities, subcontractors, materials, and drawings.

---

## Module 20: Safety / EHS Management (FR-EHS)

### FR-EHS-001: Safety Administration
- The system MUST track site safety inspections, toolbox talks, PPE issuance, risk assessments, and worker training.

### FR-EHS-002: Incident Management & DOSHS Reporting
- The system MUST log incident details: Date/time, Location, Project, Persons involved, Severity, Property Damage, Photos, and Witnesses.
- The system MUST enforce DOSHS compliance reminders: Fatal incidents reported within 24 hours; Non-fatal within 7 days.

---

## Module 21: Document Management & Project Closeout (FR-DOC)

### FR-DOC-001: Document & Drawing Management
- The system MUST serve as a central repository for Contracts, Drawings, BOQs, RFIs, Site Instructions, Invoices, and Permits.
- The system MUST enforce Drawing Version Control. Historical versions MUST remain immutable while the current "Approved for Construction" version is clearly flagged.

### FR-DOC-002: RFI Management
- The system MUST manage the Request for Information (RFI) workflow:
  `Site → RFI → Architect/Engineer → Response → Drawing Revision → Site Notification`
- RFIs MUST be convertible into Potential Change Orders/Variations.

### FR-DOC-003: Project Closeout & Handover
- The system MUST guide the closeout process:
  `Physical Completion → Testing → Punch List → Defect Resolution → Final Account → Handover → DLP → Final Retention Release`
- The system MUST compile Handover Documents: Completion Certificates, As-Built Drawings, Warranties, Manuals, and Asset Registers.

### FR-DOC-004: Defects Liability Period (DLP)
- The system MUST track defects logged during the DLP (6-12 months).
- Tracked fields: Defect description, Location, Date reported, Responsible Subcontractor, Target date, and Closure evidence.

### FR-DOC-005: Final Account Generation
- The system MUST generate a Final Account statement using the format:
  `Final Contract Sum + Final Variations + Fluctuations - Omissions = Total Final Value`
