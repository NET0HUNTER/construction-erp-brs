# Business Requirements Specification: Tax & Regulatory Compliance (Kenya)

## 1. Business Context & Objectives
The purpose of this module is to ensure that the ERP system strictly adheres to the tax laws and construction-specific regulatory requirements of Kenya. The module automates tax calculations (VAT, Withholding Tax, Withholding VAT) and enforces compliance with the Kenya Revenue Authority (KRA), National Construction Authority (NCA), National Environment Management Authority (NEMA), and Directorate of Occupational Safety and Health Services (DOSHS). 

Key objectives:
- Provide deep technical integration with KRA's eTIMS (Electronic Tax Invoice Management System) via OSCU (Online Sales Control Unit) / VSCU (Virtual Sales Control Unit).
- Automate computation and remittance scheduling for statutory deductions (PAYE, NSSF, SHIF, Housing Levy).
- Track project compliance lifecycle for NCA (project registration), NEMA (environmental audits), and DOSHS (incident reporting).

## 2. Process Models

### 2.1 eTIMS Tax Invoice Generation Flow
```mermaid
sequenceDiagram
    participant ERP as ERP Invoicing Module
    participant eTIMS as eTIMS API (VSCU/OSCU)
    participant KRA as KRA Server
    
    ERP->>eTIMS: POST /api/invoice/insert (Payload: Items, Tax Rates, Buyer PIN)
    eTIMS->>eTIMS: Validate Payload & Generate Control Unit Signature
    eTIMS->>KRA: Sync Invoice Data (Asynchronous/Synchronous)
    KRA-->>eTIMS: Acknowledge Receipt
    eTIMS-->>ERP: Response (Invoice Number, QR Code URL, CU Signature)
    ERP->>ERP: Generate Final PDF Invoice with QR Code
```

### 2.2 Regulatory Compliance Lifecycle
```mermaid
stateDiagram-v2
    [*] --> Awarded
    Awarded --> NCARegistration: Initiate NCA Form
    NCARegistration --> NEMAClearance: Submit NEMA EIA
    NEMAClearance --> DOSHSRegistration: Register Site
    DOSHSRegistration --> ActiveExecution: All Permits Acquired
    ActiveExecution --> DOSHSIncidentReporting: On Incident
    DOSHSIncidentReporting --> ActiveExecution
    ActiveExecution --> NEMAAnnualAudit: Anniversary
    NEMAAnnualAudit --> ActiveExecution
    ActiveExecution --> [*]: Project Closure
```

## 3. Data Dictionary & Schema

### 3.1 `tax_etims_transactions`
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `transaction_id` | UUID | PK, Not Null | Unique internal ID |
| `invoice_no` | VARCHAR(50) | Not Null | Internal ERP invoice number |
| `cu_invoice_no` | VARCHAR(50) | Unique, Nullable | eTIMS Control Unit Invoice Number |
| `buyer_pin` | VARCHAR(11) | Nullable | KRA PIN of the buyer (Format: P000000000X) |
| `total_taxable_amount` | DECIMAL(18,2) | Not Null | Total amount subject to VAT (KES) |
| `total_tax_amount` | DECIMAL(18,2) | Not Null | Total computed tax (KES) |
| `qr_code_url` | TEXT | Nullable | eTIMS provided QR code URL for verification |
| `status` | ENUM | Not Null | `PENDING`, `SYNCED`, `FAILED`, `CANCELLED` |

### 3.2 `compliance_projects_registry`
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `project_id` | UUID | PK, Not Null, FK | Reference to Core Projects Table |
| `nca_reg_no` | VARCHAR(50) | Nullable | NCA Registration Number |
| `nca_levy_paid` | BOOLEAN | Default FALSE | Status of 0.5% NCA levy payment |
| `nema_license_no` | VARCHAR(50) | Nullable | NEMA EIA/Audit License Number |
| `nema_expiry_date` | DATE | Nullable | Date for next NEMA audit |
| `doshs_site_reg` | VARCHAR(50) | Nullable | Workplace registration with DOSHS |

## 4. Exhaustive Functional Requirements

### 4.1 KRA Tax Compliance & eTIMS
- **FR-TAX-001 (eTIMS Integration):** The system MUST integrate with the KRA eTIMS API via OSCU/VSCU. Every commercial invoice generated MUST be transmitted to eTIMS before being issued to the client.
- **FR-TAX-002 (VAT Computation):** The system MUST automatically calculate VAT at the prevailing standard rate (currently 16%) or 0% for zero-rated supplies.
- **FR-TAX-003 (Withholding Tax - WHT):** For payments to subcontractors, the system MUST compute 3% WHT for structural works and 5% for consultancy services (architects, engineers), deducting it from the payment voucher and scheduling a KRA payment.
- **FR-TAX-004 (Withholding VAT - WHVAT):** The system MUST flag when a client is an appointed WHVAT agent and account for 2% WHVAT retained by the client, adjusting the accounts receivable accordingly.

### 4.2 Regulatory Bodies (NCA, NEMA, DOSHS)
- **FR-REG-001 (NCA Levy Calculation):** For projects exceeding KES 5,000,000, the system MUST automatically compute the 0.5% NCA levy against the contract sum and trigger a payment request.
- **FR-REG-002 (NEMA Audit Alerts):** The system MUST generate a reminder 60 days before the `nema_expiry_date` for mandatory annual environmental audits.
- **FR-REG-003 (DOSHS Incident Reporting):** The system MUST provide a portal to log workplace incidents within 24 hours. If an incident is fatal or results in >3 days of incapacity, the system MUST automatically format a standard DOSHS DOSH 1 form for printing and filing.

## 5. Business Rules & Algorithms

### 5.1 Tax Rules
- **Rule-TAX-01:** KRA PIN validation algorithm. A valid KRA PIN must start with 'P' (for individuals/companies) or 'A' (for government), followed by 9 digits, and end with a letter (e.g., P123456789A).
- **Rule-TAX-02:** eTIMS Item Classification. Every item on an invoice MUST be mapped to the relevant KRA specific item classification code (e.g., civil works vs materials).

### 5.2 Regulatory Rules
- **Rule-REG-01:** A project status cannot transition to `ActiveExecution` unless `nca_reg_no` and `nema_license_no` are populated.

## 6. Edge Cases & Exceptions

- **EXC-001: eTIMS API Downtime.** If the VSCU/OSCU API is unreachable, the ERP must queue the invoice with a `PENDING` status. The system must allow printing an offline invoice bearing a notice "Subject to eTIMS sync" which is later updated, adhering to KRA's 24-hour offline allowance rules.
- **EXC-002: Change in Tax Rates.** If the government announces a change in VAT (e.g., mid-month), the system must apply the new rate strictly based on the `tax_point_date` (date of invoice or date of payment, whichever is earlier).
- **EXC-003: Expatriate Subcontractors.** WHT for non-resident subcontractors MUST be computed at 20% instead of the local 3-5% rates.

## 7. Integration Points
- **API: KRA eTIMS (OSCU/VSCU).** REST/SOAP API for payload signing and invoice synchronization.
- **ERP Financials:** GL Account mapping for `VAT Payable`, `WHT Receivable`, and `WHVAT Receivable`.
- **ERP Payroll:** Statutory deductions (PAYE, NSSF, SHIF, Housing Levy) must strictly adhere to the latest KRA tax bands.
