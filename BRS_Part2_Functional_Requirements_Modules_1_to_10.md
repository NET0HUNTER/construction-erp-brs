# PART 2: FUNCTIONAL REQUIREMENTS — MODULES 1-10

## Module 1: Company & Master Data Management (FR-COM)

### FR-COM-001: Company Profile
The system must maintain the core company profile, including:
- **Legal Name**: String (100)
- **Registration Number**: String (50)
- **KRA PIN**: String (11), validated against Kenya Revenue Authority format (e.g., P000000000A)
- **Tax Obligations**: Multi-select (VAT, PAYE, Corporate Tax, Withholding Tax, NITA, Housing Levy)
- **Addresses**: Physical and Postal Address
- **Branches/Locations**: Multi-branch support for regional offices
- **Contacts**: Primary and secondary contact details
- **Bank Accounts**: Multiple accounts with KES and foreign currency support (USD, EUR, GBP)
- **Financial Calendar**: Definition of Financial Year (e.g., 1st Jan to 31st Dec) and Accounting Periods.

### FR-COM-002: System Configuration
The system must allow administrators to configure global settings:
- **Base Currency**: Set to Kenyan Shilling (KES).
- **Exchange Rates**: Daily/Monthly exchange rate management for foreign currencies.
- **Tax Rates**: Configurable standard rates (e.g., VAT at 16%, Withholding Tax at 3% for construction services).
- **Approval Thresholds**: Value-based approval routing matrices for procurement, payments, and estimates.

## Module 2: Client Management (FR-CLT)

### FR-CLT-001: Client Registration
The system must support capturing comprehensive client details:
- **Organization Details**: Name, type (Private, Government, Parastatal), KRA PIN.
- **Contacts**: Project Contacts and Billing/Accounts Contacts.

### FR-CLT-002: Client Data Hierarchy
The system must enforce a structured hierarchy for client data:
`Client → Contract → Project → Invoices/Claims → Receipts`

### FR-CLT-003: Client Financials & History
- **Project History**: Ability to view all past and current projects for a specific client.
- **Outstanding Balances**: Real-time aging reports of client receivables.
- **Credit Information**: Credit limits and payment terms (e.g., 30 Days after invoice certification).
- **Correspondence**: Centralized repository for all letters, emails, and document tracking related to the client.

## Module 3: CRM & Business Development (FR-CRM)

### FR-CRM-001: Opportunity Management
The system must track prospective work with the following fields:
- **Opportunity Name**: String
- **Client**: Lookup (Client Master)
- **Project Type**: Lookup (Building, Civil, Roads, Water)
- **Location**: County/Town
- **Estimated Value (KES)**: Decimal (18,2)
- **Source**: Direct Negotiation, Open Tender, Restricted Tender
- **Tender Date & Submission Deadline**: Date/Time
- **Expected Start/Duration**: Date / Integer (Months/Weeks)
- **Competitors**: Text list
- **Probability**: Percentage (0-100%)
- **BD Officer**: Lookup (User)

### FR-CRM-002: Pipeline & Conversion Tracking
- The system must generate pipeline tracking reports categorized by probability and project type.
- **Conversion Tracking Flow**:
  ```mermaid
  stateDiagram-v2
      [*] --> Opportunity
      Opportunity --> Tender
      Tender --> Awarded
      Tender --> Lost
      Awarded --> [*]
      Lost --> [*]
  ```

## Module 4: Tender Management (FR-TND)

### FR-TND-001: Tender Lifecycle Workflow
The system must track the full tender lifecycle:
```mermaid
flowchart TD
    A[Opportunity] --> B[Tender Invitation/Registration]
    B --> C[Tender Documents Collection]
    C --> D[Initial Review]
    D --> E[Site Visit]
    E --> F[Technical Evaluation]
    F --> G[Quantity Takeoff & Cost Estimation]
    G --> H[Pricing & Margin Strategy]
    H --> I[Management Review]
    I --> J[Bid Approval]
    J --> K[Submission]
    K --> L{Outcome}
    L -->|Won| M[Awarded]
    L -->|Lost| N[Lost/Archived]
```

### FR-TND-002: Tender Document Management
The system must act as a document repository for tender-specific files:
- Invitation to Tender (ITT), Instructions to Bidders, Drawings, Specifications, Bill of Quantities (BOQ), Addenda, Clarification Requests, Site Visit Reports, Pricing Schedules, Technical/Financial Submissions, Bid Bonds (e.g., 1-2% of estimated value), Tax Compliance Certificates, NCA Certificates.

## Module 5: Estimation & BOQ Management (FR-EST)

### FR-EST-001: BOQ Structure
The system must support BOQ structuring based on the Standard Method of Measurement for Eastern Africa (2nd Edition, 2008):
- **Standard Trade Sections**: Preliminaries, Substructures, Concrete Work, Masonry, Roofing, Finishes, Plumbing, Electrical.
- **BOQ Types**: Building Works, Civil Works.

### FR-EST-002: BOQ Item Definition
Each BOQ item must contain:
| Item No | Description | Unit | Quantity | Rate (KES) | Amount (KES) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| A | Vibrated reinforced concrete (1:2:4) in columns | CM | 150.00 | 18,500.00 | 2,775,000.00 |

### FR-EST-003: Resource Composition (Rate Build-up)
The system must allow rate build-up for each item comprising:
- Labour Component
- Material Component
- Equipment/Plant Component
- Subcontract Component
- Overheads & Markup (%)

## Module 6: Cost Code Architecture (FR-CST)

### FR-CST-001: Multi-Level Cost Architecture
The system must enforce a structured multi-level architecture distinct from the Chart of Accounts to avoid GL bloat:
`PROJECT → PHASE → COST CODE → COST TYPE`

### FR-CST-002: Cost Types
Predefined, hardcoded or strictly managed Cost Types:
- Material
- Labour
- Equipment/Plant
- Subcontract
- Transport
- Professional Fees
- Overhead
- Other Direct Cost

### FR-CST-003: Standardized Cost Codes
Cost codes should align with industry standards (e.g., adapted CSI MasterFormat):
- `01-000`: Preliminaries and General
- `03-000`: Concrete
- `04-000`: Masonry
- `05-000`: Metals/Steel

## Module 7: Contract Management (FR-CTR)

### FR-CTR-001: Contract Object Definition
The system must manage contracts as controlled legal/financial objects linking clients and projects.
- **Contract Type**: JBC (Private Building), FIDIC Red/Yellow/Silver (Infrastructure), PPRA (Public Works).
- **Core Info**: Value, Start/Completion Dates, Defects Liability Period (DLP, typically 6-12 months).
- **Financial Terms**: Retention (e.g., 10% per certificate, capped at 5% of Contract Value), Advance Payment (e.g., 20% secured by Advance Payment Guarantee), Performance Bond (e.g., 10%), Insurance requirements (CAR, WIBA, TPL), Liquidated Damages provisions.

### FR-CTR-002: Contract Value Management
The system must track the evolution of the contract value:
- **Original Contract Value**
- Add: **Approved Variations**
- Equals: **Current Contract Value**
- Add: **Pending Variations** (tracked separately)
- Equals: **Forecast Contract Value**

## Module 8: Project Management (FR-PRJ)

### FR-PRJ-001: Project Creation
The system must allow project creation inherited from an awarded tender, containing:
- Project Number, Client, Contract Number, Location
- Contract Value, Start Date, Planned Completion, Duration
- Key Personnel: Project Manager, QS, Architect, Engineer
- Associated entities: Cost Codes, BOQ, Approved Budget

### FR-PRJ-002: Project Budget Allocation
The project budget must be derived from the estimated BOQ and contract, and managed at a granular level.
Allocation levels: Project → Phase → Cost Code → Cost Type → Activity.

**Example Budget Table:**
| Cost Code | Cost Type | Budget Qty | UOM | Unit Cost (KES) | Total Budget (KES) |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 03-000 | Material | 500 | Bags | 750.00 | 375,000.00 |
| 03-000 | Labour | 200 | Days | 1,000.00 | 200,000.00 |
| 03-000 | Equipment| 50 | Hrs | 3,000.00 | 150,000.00 |

### FR-PRJ-003: Project Scheduling
The system must include scheduling capabilities:
- Track Activities, Milestones, Dependencies, Planned vs. Actual Start/Finish, % Complete, and Responsible Personnel.
- Provide Gantt chart visualizations.

## Module 9: Procurement Management (FR-PRC)

### FR-PRC-001: Full Procurement Cycle
The system must enforce the following workflow:
`Material Requirement → Purchase Requisition → Approval → RFQ → Supplier Quotations → Evaluation → PO → Delivery → GRN → Inspection → Inventory → Supplier Invoice → Payment`

### FR-PRC-002: Purchase Requisition (PR)
- **Origination**: Can be raised by Project Manager, Site Engineer, Storekeeper, or Procurement Officer based on planned schedules or minimum stock levels.
- **Fields**: Project, Site, Cost Code, Material, Quantity, Required Date, Justification, Requester, Approval Status.

### FR-PRC-003: Supplier Management & Compliance
- Maintain comprehensive supplier details (KRA PIN, VAT Status, Bank Details, Payment Terms).
- Track compliance document expiry dates (Tax Compliance Certificate, Licenses, Insurance).
- Provide performance and quality ratings.

### FR-PRC-004: Purchase Order (PO) Management & Commitments
- Every PO must be inextricably linked to: **Project + Budget + Cost Code + Supplier**.
- **Financial Validation**: The system must enforce commitment controls:
  `Available Budget = Total Budget - Actual Cost - Committed Cost (Pending POs)`
- Must include a multi-tiered approval workflow before issuance.

### FR-PRC-005: Goods Receiving & Invoicing
- **Goods Receiving Note (GRN)**: Track PO, Supplier, Delivery Date, Vehicle, Delivery Note No., Material, Qty Ordered, Qty Received, Qty Rejected, Quality Status, Receiving Officer, Site.
- Enforce a **Three-way match**: PO + GRN + Supplier Invoice prior to payment approval.

### FR-PRC-006: Quotation Comparison Sheet
The system must generate comparison matrices for evaluation:
| Item | Qty | Supplier A (Rate/Amt) | Supplier B (Rate/Amt) | Supplier C (Rate/Amt) | Recommended |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Cement | 1000 | 720 / 720,000 (30 Days)| 750 / 750,000 (60 Days)| 710 / 710,000 (Cash) | Supplier A |

## Module 10: Inventory & Materials Management (FR-INV)

### FR-INV-001: Multi-Location Inventory
The system must handle distributed inventory models typical in construction:
- Central Warehouse, Project Stores, Site Stores, Temporary Storage, In-Transit, Issued Directly to Work, Damaged, Surplus.

### FR-INV-002: Material Movement Traceability
Track all movements:
`Purchase → Receipt → Transfer → Issue → Return → Adjustment → Consumption`

### FR-INV-003: Material Issue & Automated Accounting
When materials are issued to a project, the system must capture: Project, Work Package, Cost Code, Activity, Quantity, Issuing Store, Receiving Team, Date.
- **Automatic Financial Accounting**:
  Issuing materials must trigger real-time updates:
  1. Inventory quantity and value decreases.
  2. Project actual cost increases.
  3. Cost code actual increases.
  4. GL Transaction executed.
  
  *Example (Steel issued KES 500,000 to PRJ001/Structural Steel):*
  - Inventory: -KES 500,000
  - Project actual cost: +KES 500,000
  - GL: Debit Construction Cost (500,000), Credit Inventory (500,000)

### FR-INV-004: Material Consumption Control & Variance
- The system must provide real-time comparisons: Budgeted Qty vs. Purchased vs. Received vs. Issued vs. Installed vs. Wastage vs. Balance.
- Must alert users to: Excessive consumption, potential theft, wastage, incorrect estimation, abnormal usage patterns.

### FR-INV-005: Material Consumption Report
The system must generate standardized consumption reports:
| Material Item | Opening Bal | Received | Issued/Consumed | Closing Bal | Theoretical Cons (BOQ) | Variance |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| D12 Rebar | 0 KG | 5,000 KG | 4,200 KG | 800 KG | 4,000 KG | +200 KG (Over) |
