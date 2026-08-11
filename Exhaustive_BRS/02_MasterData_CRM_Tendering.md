# Business Requirements Specification (BRS): 02_MasterData_CRM_Tendering

## 1. Business Context & Objectives

In the highly competitive Kenyan and East African construction sector, the ability to maintain structured client records, systematically track business opportunities, and rigorously manage the end-to-end tendering process is paramount for business survival and growth. This module, **Master Data, CRM, and Tendering**, serves as the foundational pillar for the ERP system. 

### Objectives
1. **Client Master Data Governance:** Establish a unified, single source of truth for Client Master Data that enforces Kenyan regulatory compliance (e.g., KRA PIN validation, Tax Compliance Certificate expiry tracking, NCA registration).
2. **CRM Pipeline Visibility:** Provide a transparent, stage-based view of the sales pipeline from initial lead to contract award.
3. **Tender Lifecycle Control:** Standardize the rigorous 14-step tender lifecycle to eliminate procedural gaps, enforce rigorous document control (ITTs, BOQs, Bid Bonds), and increase the win rate for public (PPRA-regulated) and private sector bids.
4. **Risk Mitigation:** Automate Go/No-Go approvals and Bid Bond validity tracking to prevent financial exposure and disqualification due to administrative non-compliance.

---

## 2. Process Models

### 2.1 CRM Pipeline & 14-Step Tender Lifecycle
The following Mermaid diagram illustrates the end-to-end flow from Client creation to Tender Award.

```mermaid
stateDiagram-v2
    direction TB
    
    state "Master Data & CRM" as CRM {
        [*] --> Lead_Identification: Market Intel / E-procurement
        Lead_Identification --> Client_Onboarding: New Client?
        Client_Onboarding --> Opportunity_Created: Qualify Lead
        Opportunity_Created --> ITT_Received: Invitation to Tender
    }

    state "14-Step Tender Lifecycle" as TenderFlow {
        ITT_Received --> 1_Go_NoGo_Decision: Technical & Financial Check
        1_Go_NoGo_Decision --> 2_Tender_Registration: Log to ERP
        2_Tender_Registration --> 3_Site_Visit_PreBid: Mandatory Attendance
        3_Site_Visit_PreBid --> 4_Estimation_Kickoff: BOQ & Drawings Share
        4_Estimation_Kickoff --> 5_Supply_Chain_Inquiries: Request Quotes
        5_Supply_Chain_Inquiries --> 6_BOQ_Pricing: Direct & Indirect Costs
        6_BOQ_Pricing --> 7_Bid_Bond_Requisition: Bank/Insurance Guarantee
        7_Bid_Bond_Requisition --> 8_Technical_Proposal: Method Statements/CVs
        8_Technical_Proposal --> 9_Financial_Proposal: Margin Application
        9_Financial_Proposal --> 10_Management_Review: Commercial Sign-off
        10_Management_Review --> 11_Final_Assembly: Paginate, Bind & Seal
        11_Final_Assembly --> 12_Submission: Physical/Portal Drop
        12_Submission --> 13_PostTender_Clarifications: Q&A / Addendums
        13_PostTender_Clarifications --> 14_Negotiation_Award: BAFO / Letter of Award
    }
    
    CRM --> TenderFlow
    14_Negotiation_Award --> [*]: Project Handoff / Archive
```

---

## 3. Data Dictionary & Schema

### 3.1 Client Master Data Entity (`erp_client_master`)
| Field Name | Data Type | Constraint/Validation | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `client_id` | VARCHAR(15) | PK, Auto-generated | Unique identifier (e.g., CLI-24-001) | CLI-24-001 |
| `client_name` | VARCHAR(100) | NOT NULL, Unique | Registered company/entity name | Kenya National Highways Authority |
| `client_type` | ENUM | 'Government', 'Private', 'NGO' | Classification for reporting | Government |
| `kra_pin` | VARCHAR(11) | RegEx: `^[PA][0-9]{9}[A-Z]$` | Kenya Revenue Authority PIN | P051234567X |
| `tcc_expiry_date` | DATE | Must be >= CURRENT_DATE | Tax Compliance Certificate Expiry | 2025-06-30 |
| `parent_client_id` | VARCHAR(15) | FK (Self-referencing) | For complex Client Hierarchies | CLI-24-000 (GoK) |
| `credit_limit_kes` | DECIMAL(15,2)| Default 0.00 | Max allowed exposure | 50,000,000.00 |

### 3.2 Tender Record Entity (`erp_tender_master`)
| Field Name | Data Type | Constraint/Validation | Description | Example |
| :--- | :--- | :--- | :--- | :--- |
| `tender_id` | VARCHAR(15) | PK, Auto-generated | Internal Reference ID | TND-24-089 |
| `client_ref_no` | VARCHAR(50) | NOT NULL | Client's official tender number | KeNHA/2301/2024 |
| `client_id` | VARCHAR(15) | FK -> `erp_client_master` | Issuing client | CLI-24-001 |
| `tender_value_est` | DECIMAL(18,2)| > 0 | Estimated Value in KES | 450,500,000.00 |
| `bid_bond_value`| DECIMAL(15,2)| Typically 1-2% of value | Required security amount | 4,505,000.00 |
| `bid_bond_expiry`| DATE | Submission Date + (90/120/150) | Bid Bond Validity | 2024-12-31 |
| `submission_date`| DATETIME | Future date/time | Hard deadline for submission | 2024-08-30 10:00:00 |
| `nca_category` | ENUM | NCA1 to NCA8 | Required National Construction Authority Class | NCA 1 |

---

## 4. Exhaustive Functional Requirements

### 4.1 Master Data & Client Hierarchy
*   **FR-MD-001 [Client Creation]:** The system SHALL allow authorized users to create a client record requiring mandatory fields: Client Name, Type, Physical Address, KRA PIN, and Contact Person.
*   **FR-MD-002 [Hierarchy Management]:** The system SHALL support parent-child client hierarchies (e.g., Parent: Government of Kenya, Child: Ministry of Water, Grandchild: Athi Water Works Development Agency) to aggregate exposure and CRM history.
*   **FR-MD-003 [KRA PIN Validation]:** The system SHALL enforce strict regex validation for KRA PINs (`^[PA][0-9]{9}[A-Z]$`).
*   **FR-MD-004 [Compliance Tracking]:** The system SHALL trigger a notification 30 days prior to the expiration of a client's Tax Compliance Certificate (TCC) or NCA Practicing License.

### 4.2 CRM & Pipeline Management
*   **FR-CRM-001 [Lead Capture]:** The system SHALL allow the creation of leads via manual entry or API integration with e-procurement portals (e.g., PPIP - Public Procurement Information Portal).
*   **FR-CRM-002 [Opportunity Conversion]:** The system SHALL provide a wizard to convert a Lead into a Tender Opportunity, generating a unique `tender_id`.
*   **FR-CRM-003 [Pipeline Dashboard]:** The system SHALL display a Kanban-style pipeline dashboard showing opportunities aggregated by value (KES) across stages: Lead, Qualified, Tendering, Submitted, Awarded, Lost.

### 4.3 The 14-Step Tender Lifecycle
*   **FR-TND-001 [Go/No-Go Decision]:** The system SHALL enforce a mandatory Go/No-Go digital approval workflow requiring sign-off from the Technical Director and Commercial Director based on NCA category limits, current workload, and client creditworthiness.
*   **FR-TND-002 [Document Control - ITT]:** The system SHALL act as the central repository for the Invitation to Tender (ITT) documents, ensuring version control and immutability of the original tender documents.
*   **FR-TND-003 [Site Visit Logging]:** The system SHALL record the Pre-Bid site visit date, location, attending staff, and a mandatory upload field for the signed Site Visit Certificate.
*   **FR-TND-004 [BOQ Import & Pricing]:** The system SHALL allow importation of unpriced Excel BOQs, map them to standard cost codes, and support parallel pricing by multiple estimators.
*   **FR-TND-005 [Bid Bond Requisition]:** The system SHALL generate an automated internal requisition to the Finance Department specifying the Bid Bond amount, beneficiary (Client), and required validity duration (e.g., 120 days).
*   **FR-TND-006 [Management Review]:** The system SHALL freeze the BOQ pricing and require a final digital signature from the Managing Director before the Final Assembly stage.
*   **FR-TND-007 [Submission Audit Trail]:** The system SHALL log the exact timestamp, submission method (Physical/IFMIS), and the name of the staff member who submitted the bid.
*   **FR-TND-008 [Addendum Tracking]:** The system SHALL allow the addition of Addendums, triggering an automatic email alert to all assigned estimators and extending the submission deadline if necessary.

---

## 5. Business Rules & Algorithms

*   **BR-001 [Bid Bond Calculation Check]:** If `bid_bond_value` is less than 1% of `tender_value_est`, the system MUST flag a warning to the estimator to verify PPRA requirements.
*   **BR-002 [NCA Class Validation]:** The system SHALL block the Go/No-Go approval if the tender's required `nca_category` is higher than the company's currently valid NCA Practicing License (e.g., Company has NCA 4, Tender requires NCA 1).
*   **BR-003 [Margin Application Algorithm]:** 
    $$Selling Price = (Direct Costs + Indirect Costs) * (1 + Overheads\_Percentage) * (1 + Profit\_Margin\_Percentage)$$
    *Note: Standard VAT (16%) is calculated on the sub-total for Kenyan tenders, unless explicitly zero-rated or exempt.*
*   **BR-004 [Tender Security Validity]:** The `bid_bond_expiry` MUST be mathematically validated to be $\ge$ `submission_date` + the tender document's specified validity period (usually 120 or 150 days).

---

## 6. Edge Cases & Exceptions

1. **Tender Cancellation/Retendering:**
   * *Scenario:* Client cancels the procurement process via the PPRA portal.
   * *System Action:* The system must allow changing the Tender Status to "Cancelled," unlock any reserved resources, but strictly retain all incurred bid costs (e.g., Site Visit T&A, Bid Bond fees) for management reporting.
2. **Late Addendums (48 Hours to Deadline):**
   * *Scenario:* An addendum arrives that changes BOQ quantities just before submission.
   * *System Action:* If an Addendum is logged within 48 hours of the `submission_date`, the system must revert the status from "Management Review" back to "BOQ Pricing" and require rapid re-approval.
3. **Foreign Currency Bids:**
   * *Scenario:* Tenders funded by World Bank or AfDB may require bidding in USD or EUR.
   * *System Action:* The system must support a `tender_currency` field and lock in a Base Exchange Rate (CBK mean rate) at the time of the Management Review to manage FX exposure.
4. **Joint Ventures (JV):**
   * *Scenario:* The company bids alongside a partner.
   * *System Action:* System must support tagging a Tender as a "Joint Venture," identifying the Lead Partner, and splitting the Bid Bond requisition responsibilities proportionately.

---

## 7. Integration Points

| Integration Node | Direction | Protocol/Method | Purpose |
| :--- | :--- | :--- | :--- |
| **Document Management System (DMS)** | Bi-directional | REST API | Secure storage of large ITT documents, technical drawings, and scanned bid bonds. |
| **Finance Module (ERP Core)** | Outbound | Internal API | Triggering AP requests for Bid Bond fees to Banks/Insurers. Project kickoff budgets upon Award. |
| **HR Module (ERP Core)** | Inbound | Internal API | Pulling updated CVs, practicing certificates (ERB, BORAQS) for technical proposal inclusion. |
| **E-Procurement Portals (Future)** | Inbound | Webhook / Scraper | Auto-fetching published tenders from the Kenyan Public Procurement Information Portal (PPIP) based on NCA category. |
| **KRA iTax / eTIMS (Future)** | Bi-directional | REST API (KRA) | Validating KRA PINs and verifying Tax Compliance Certificates in real-time. |
