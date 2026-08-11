# Business Requirements Specification: Procurement, Inventory & Logistics (P2P)

## 1. Business Context & Objectives
### 1.1 Purpose
The Procurement, Inventory & Logistics module is designed to manage the end-to-end Procure-to-Pay (P2P) cycle for East African construction operations. It aims to eliminate procurement fraud, optimize inventory levels across multiple sites, track real-time consumption against estimates, and automate financial postings upon material movement.

### 1.2 Objectives
- **End-to-End P2P Tracking:** Traceability from Purchase Requisition (PR) to Goods Receipt Note (GRN) and Supplier Invoice.
- **Fraud Prevention:** Multi-tier approval matrices, budget enforcement, and strict three-way matching.
- **Multi-Location Inventory:** Centralized visibility of inventory across central stores and multiple project sites.
- **Consumption Variance Tracking:** Real-time comparison of actual material issued against the Bill of Quantities (BOQ).
- **Automated Accounting:** Seamless ledger postings for inventory receipts, issues, transfers, and adjustments.
- **Regulatory Compliance:** Adherence to Kenyan tax laws (VAT, Withholding Tax, e-TIMS integration).

## 2. Process Models

### 2.1 Procure-to-Pay (P2P) Cycle
```mermaid
flowchart TD
    A[Project Manager] -->|Creates PR| B{PR Approval}
    B -->|Rejected| A
    B -->|Approved| C[Procurement Dept]
    C -->|Generate RFQ| D[Vendors]
    D -->|Submit Quotes| E[Procurement Dept]
    E -->|Evaluate & Select| F[Generate PO]
    F --> G{PO Approval}
    G -->|Rejected| E
    G -->|Approved| H[Vendor Delivery]
    H --> I[Store Keeper]
    I -->|Inspect & Count| J[Create GRN]
    J --> K[Finance Dept]
    K -->|Receive Invoice| L{Three-way Match: PO = GRN = Invoice}
    L -->|Mismatch| M[Resolve Discrepancy]
    M --> L
    L -->|Match| N[Post AP & Payment]
```

### 2.2 Material Issue & Consumption Process
```mermaid
flowchart TD
    A[Site Engineer] -->|Material Request| B{Request vs BOQ Budget}
    B -->|Exceeds Budget| C[Variance Approval Workflow]
    C -->|Rejected| A
    B -->|Within Budget| D[Store Keeper]
    C -->|Approved| D
    D -->|Issue Materials| E[Material Issue Note - MIN]
    E --> F[Auto Post to General Ledger]
    F --> G[Update Site Inventory]
    G --> H[Update BOQ Consumption Variance]
```

## 3. Data Dictionary & Schema

### 3.1 Requisitions & Orders
| Field Name | Type | Description | Rules/Constraints |
|------------|------|-------------|-------------------|
| `PR_ID` | String | Unique ID for Purchase Requisition | Auto-generated, Format: PR-YYYYMM-XXXX |
| `Project_ID` | String | Associated Project | Must exist in Projects table |
| `Item_ID` | String | Requested Item | Must exist in Item Master |
| `Requested_Qty` | Decimal | Quantity requested | Must be > 0 |
| `Estimated_Rate` | Decimal | Est. rate per unit (KES) | Used for budget check |
| `Status` | Enum | PR Status | Draft, Pending_Approval, Approved, PO_Created, Rejected |
| `PO_ID` | String | Unique ID for Purchase Order | Auto-generated, Format: PO-YYYYMM-XXXX |
| `Supplier_ID` | String | Selected Vendor | Must be active and approved |
| `Unit_Price` | Decimal | Negotiated Price (KES) | Extracted from Vendor Quote |
| `VAT_Amount` | Decimal | 16% standard VAT | Calculated automatically |

### 3.2 Inventory & Logistics
| Field Name | Type | Description | Rules/Constraints |
|------------|------|-------------|-------------------|
| `GRN_ID` | String | Goods Receipt Note | Auto-generated, Format: GRN-YYYYMM-XXXX |
| `Location_ID` | String | Warehouse/Site Code | Must exist in Locations table |
| `Received_Qty` | Decimal | Actual quantity received | Cannot exceed PO Qty by > allowed tolerance |
| `Batch_Number` | String | For perishable/tracked items | E.g., Cement batch for expiry tracking |
| `MIN_ID` | String | Material Issue Note | Auto-generated, Format: MIN-YYYYMM-XXXX |
| `Issued_Qty` | Decimal | Quantity issued to site | Cannot exceed Location Stock |

## 4. Exhaustive Functional Requirements

### 4.1 Procure-to-Pay (P2P) Lifecycle
- **FR-P2P-001: Purchase Requisition (PR):** The system MUST allow authorized personnel to raise a PR against a specific project, phase, and BOQ item.
- **FR-P2P-002: PR Budget Validation:** Upon saving a PR, the system MUST validate the requested quantity and estimated cost against the remaining BOQ budget. If it exceeds the budget, it MUST trigger a specific "Budget Override" workflow.
- **FR-P2P-003: Request for Quotation (RFQ):** The system MUST generate RFQs from approved PRs and allow sending them to multiple registered suppliers via email/portal.
- **FR-P2P-004: Quotation Comparison:** The system MUST provide a side-by-side comparison matrix of vendor quotes (price, lead time, payment terms) to facilitate selection.
- **FR-P2P-005: Purchase Order (PO) Creation:** The system MUST generate a PO linked to the original PR and selected Quote. It MUST calculate gross amount, standard VAT (16%), and any applicable transport costs.
- **FR-P2P-006: PO Approval Matrix:** The system MUST route POs for approval based on value thresholds (e.g., < KES 100k -> PM, > KES 100k -> Procurement Head, > KES 1M -> MD).
- **FR-P2P-007: Goods Receipt Note (GRN):** Storekeepers MUST log deliveries via GRN, strictly referencing an approved PO. Blind receipts are NOT allowed.
- **FR-P2P-008: Over-delivery Tolerance:** The system MUST block GRNs where `Received_Qty` exceeds `PO_Qty` by more than a configurable tolerance (default 5%).
- **FR-P2P-009: Three-Way Matching:** The system MUST enforce matching between PO, GRN, and Supplier Invoice before passing the invoice to Accounts Payable.

### 4.2 Multi-Location Inventory Management
- **FR-INV-001: Location Master:** Support multiple hierarchical locations (Main Yard, Project A Site, Project B Site).
- **FR-INV-002: Real-time Stock Visibility:** Dashboard showing stock levels, reserved quantities, and available quantities per location and globally.
- **FR-INV-003: Inter-Site Transfers:** The system MUST support material transfer notes (MTN) to move stock between sites, updating dispatch and receiving inventories in real-time.
- **FR-INV-004: Stock Valuation:** Inventory MUST be valued using Moving Average Price (MAP) or FIFO, configurable at the company level.

### 4.3 Material Issue & Consumption Tracking
- **FR-MAT-001: Material Issue Note (MIN):** Site engineers MUST request material from stores via MIN, specifying the project phase/activity.
- **FR-MAT-002: Consumption vs. BOQ Tracking:** The system MUST automatically update the "Actual Consumed" column in the project's BOQ upon MIN approval.
- **FR-MAT-003: Variance Alerts:** If an issue request pushes the total consumed quantity above the BOQ estimate by >10%, the system MUST alert the Project Manager before issue.

### 4.4 Automated Ledger Postings
- **FR-FIN-001: GRN Posting:** Upon GRN validation: Debit Inventory Account, Credit GRN Clearing Account (Uninvoiced Receipts).
- **FR-FIN-002: Invoice Posting:** Upon Three-Way Match: Debit GRN Clearing Account, Credit Accounts Payable.
- **FR-FIN-003: Material Issue Posting:** Upon MIN validation: Debit Project Work-in-Progress (WIP) / Cost of Sales Account, Credit Inventory Account.

## 5. Business Rules & Algorithms

- **BR-01: Procurement Fraud Control - Segregation of Duties:** The user who creates a PO CANNOT be the same user who creates the GRN or approves the Invoice.
- **BR-02: Approved Vendor List:** POs can only be issued to vendors whose status is `Active` and `KYC_Verified`.
- **BR-03: Withholding Tax (WHT):** For specific service procurements (e.g., transport), the system MUST automatically calculate 5% WHT on the invoice and deduct it from the AP payable amount.
- **BR-04: Moving Average Price (MAP) Calculation:**
  `New MAP = ((Current Stock Qty * Current MAP) + (New Receipt Qty * Receipt Unit Price)) / (Current Stock Qty + New Receipt Qty)`

## 6. Edge Cases & Exceptions

- **EC-01: Price Variances at Invoicing:** If the supplier invoice price is higher than the PO price, the system MUST block the match. It requires a "PO Amendment" or "Invoice Price Variance (IPV)" approval workflow.
- **EC-02: Partial Deliveries:** The system MUST support multiple GRNs against a single PO until the PO quantity is fulfilled.
- **EC-03: Damaged Goods:** GRNs MUST support a "Rejected Quantity" field. Rejected goods are logged into a "Quarantine Location" and do not update available stock, triggering a Debit Note to the supplier.
- **EC-04: Emergency Cash Purchases:** Support for direct expense claims without standard PR/PO flow, strictly limited by a petty cash ceiling (e.g., KES 20,000).

## 7. Integration Points

- **INT-01: Financial Ledger:** Deep integration for automated double-entry postings (AP, WIP, Inventory).
- **INT-02: Project Management (BOQ):** Pulls BOQ estimates for budget validation and pushes consumption data for variance tracking.
- **INT-03: KRA e-TIMS:** Incoming supplier invoices MUST contain a valid e-TIMS QR code/Control Number for validation.
- **INT-04: Vendor Portal:** Optional external facing portal for vendors to submit quotes and invoices directly into the ERP.
