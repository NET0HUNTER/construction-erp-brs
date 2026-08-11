# Business Requirements Specification: Field Operations & QS Measurement (08_FieldOps_QS_Measurement)

## 1. Business Context & Objectives

### 1.1 Purpose
The purpose of this module is to digitize and streamline the field operations reporting and Quantity Surveying (QS) joint measurement processes for construction projects in East Africa. It replaces manual, paper-based daily site reports and measurement books, ensuring real-time visibility, reducing disputes on valuations, and enabling accurate progress tracking.

### 1.2 Business Objectives
*   **Real-time Site Visibility:** Capture daily weather, labour, and equipment utilization data from the field.
*   **Offline Resilience:** Ensure uninterrupted data capture in remote sites (e.g., rural road projects in Kenya) with poor or no internet connectivity, using robust offline sync logic.
*   **Dispute Minimization:** Standardize QS joint measurement workflows with client representatives, enforcing photographic evidence and geofenced approvals.
*   **Accurate Valuations:** Automate valuation calculations based on verified joint measurements and BOQ rates.
*   **Compliance:** Adhere to local construction reporting standards (e.g., NCA - National Construction Authority guidelines on daily logging).

## 2. Process Models

### 2.1 Daily Site Reporting Workflow

```mermaid
graph TD
    A[Site Agent] -->|Opens Mobile App| B{Internet Connection?}
    B -->|Yes| C[Fetch Latest Project Data]
    B -->|No| D[Load Cached Data]
    C --> E[Log Weather Conditions]
    D --> E
    E --> F[Log Labour Attendance]
    F --> G[Log Equipment Usage]
    G --> H[Capture Photographic Evidence]
    H --> I[Save Daily Report]
    I --> J{Internet Connection?}
    J -->|Yes| K[Sync to ERP Cloud]
    J -->|No| L[Store in Local Queue]
    L --> M[Sync on Connection Restored]
    K --> N[Project Manager Review/Approval]
```

### 2.2 QS Joint Measurement Workflow

```mermaid
graph TD
    A[Contractor QS] -->|Initiates Measurement| B[Select BOQ Item]
    B --> C[Enter Dimensions/Quantities]
    C --> D[Attach Geotagged Photos]
    D --> E[Submit for Joint Approval]
    E --> F[Client QS / Resident Engineer]
    F --> G{Review Measurement}
    G -->|Approve| H[Calculate Valuation KES]
    G -->|Reject| I[Return with Comments]
    I --> A
    H --> J[Generate Valuation Certificate Draft]
```

## 3. Data Dictionary & Schema

### 3.1 Daily Site Report (DSR) Header
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `DsrId` | String (UUID) | PK, Not Null | Unique identifier for the daily report. |
| `ProjectId` | String | FK, Not Null | Reference to the Project. |
| `ReportDate` | Date | Not Null, <= CurrentDate | The date the report applies to. |
| `CreatedBy` | String | FK, Not Null | User ID of the Site Agent. |
| `SyncStatus` | Enum | `Draft`, `PendingSync`, `Synced` | Current state of offline/online sync. |
| `ApprovalStatus` | Enum | `Pending`, `Approved`, `Rejected` | Status of PM review. |

### 3.2 Weather Log
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `WeatherId` | String (UUID) | PK, Not Null | Unique identifier. |
| `DsrId` | String | FK, Not Null | Reference to DSR. |
| `TimePeriod` | Enum | `Morning`, `Afternoon`, `Evening` | Segment of the day. |
| `Condition` | Enum | `Sunny`, `Cloudy`, `LightRain`, `HeavyRain`| Standardized weather condition. |
| `ImpactOnWork`| Boolean | Not Null | Did it cause site stoppage? |
| `StoppageHours`| Decimal(4,2)| >= 0.00 | Hours lost due to weather. |

### 3.3 Labour Log
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `TradeCategory` | String | Not Null | e.g., Mason, Steel Fixer, Unskilled. |
| `Headcount` | Integer | > 0 | Number of workers present. |
| `TotalHours` | Decimal(6,2)| > 0.00 | Total hours worked by trade group. |
| `OvertimeHours` | Decimal(6,2)| >= 0.00 | Overtime hours logged. |

### 3.4 Equipment Log
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `EquipmentId` | String | FK, Not Null | Reference to Asset Register. |
| `Status` | Enum | `Working`, `Idle`, `BrokenDown` | Status of the equipment on site. |
| `MeterStart` | Decimal(10,2)| >= 0 | Odometer/Hour meter start. |
| `MeterEnd` | Decimal(10,2)| >= MeterStart | Odometer/Hour meter end. |
| `FuelConsumed` | Decimal(8,2) | >= 0 | Fuel utilized in Litres. |

### 3.5 QS Joint Measurement
| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `MeasurementId` | String (UUID) | PK, Not Null | Unique identifier. |
| `BoqItemId` | String | FK, Not Null | Reference to BOQ line item. |
| `Location` | String | Not Null | Specific chainage, grid reference, or block. |
| `Length` | Decimal(10,3)| >= 0 | Length dimension. |
| `Width` | Decimal(10,3)| >= 0 | Width dimension. |
| `Depth` | Decimal(10,3)| >= 0 | Depth/Height dimension. |
| `MeasuredQty` | Decimal(12,3)| > 0 | Computed total quantity. |
| `ValuationAmt` | Decimal(18,2)| KES currency format | `MeasuredQty` * BOQ Rate. |
| `ClientQsId` | String | FK, Nullable | ID of the approving Client QS. |
| `GpsCoordinates`| String | Lat/Long format | Automatically captured location of measurement. |

## 4. Exhaustive Functional Requirements

### 4.1 Mobile Field App & Offline Capability
*   **FR-FO-001 (Offline-First Architecture):** The mobile application MUST utilize an offline-first architecture (e.g., SQLite/Room for Android) allowing full creation, editing, and saving of Daily Site Reports and Measurements without network connectivity.
*   **FR-FO-002 (Data Caching):** Upon login with an active connection, the app MUST download and cache active projects, BOQ items, employee lists, and equipment registers assigned to the user.
*   **FR-FO-003 (Sync Mechanism):** The app MUST employ a background worker that continuously monitors network status and automatically syncs `PendingSync` records to the ERP using optimistic concurrency control.
*   **FR-FO-004 (Conflict Resolution):** In the event of a sync conflict (e.g., record updated in ERP and offline simultaneously), the ERP server timestamp MUST take precedence, and the mobile user MUST be notified of the conflict.

### 4.2 Daily Site Reporting (DSR)
*   **FR-DSR-001 (Weather Impact):** If `ImpactOnWork` is flagged as TRUE (e.g., Heavy Rain), the system MUST mandate a value > 0 in `StoppageHours` and require a brief textual justification.
*   **FR-DSR-002 (Labour Validation):** The system MUST NOT allow `TotalHours` for a trade category to exceed (`Headcount` * 12 hours) to prevent gross entry errors.
*   **FR-DSR-003 (Equipment Validation):** If an equipment status is `BrokenDown`, the system MUST trigger an automated alert/ticket to the Plant & Machinery department.
*   **FR-DSR-004 (Photographic Evidence):** The DSR MUST enforce the attachment of at least one geolocated, time-stamped photograph showing site progress for the day.
*   **FR-DSR-005 (Report Lock):** Once a DSR is submitted and synced, it MUST be locked from editing by the Site Agent. Modifications require PM rejection first.

### 4.3 QS Joint Measurement & Valuation
*   **FR-QSM-001 (Measurement Entry):** The app MUST allow the QS to enter standard dimensions (L, W, D) and automatically calculate the `MeasuredQty` based on the unit of measure (e.g., m3, m2, lm) defined in the BOQ.
*   **FR-QSM-002 (Exceedance Warning):** If the cumulative `MeasuredQty` for a BOQ item exceeds the contracted quantity by > 10%, the system MUST display a hard warning and require PM authorization to proceed.
*   **FR-QSM-003 (Joint Sign-off):** The system MUST support a "Joint Sign-off" mode where the Client QS can digitally sign the measurement on the Contractor QS's mobile device (glass signature) or via a secured link sent to their email.
*   **FR-QSM-004 (Geofencing Verification):** When capturing a measurement, the mobile app MUST record GPS coordinates. The system MUST flag any measurement captured more than 500 meters outside the defined project polygon.
*   **FR-QSM-005 (Valuation Calculation):** Upon measurement approval, the system MUST automatically calculate the `ValuationAmt` by multiplying `MeasuredQty` by the `BoqRate` (in KES).
*   **FR-QSM-006 (Materials on Site - MOS):** The module MUST allow QS to record materials delivered but not yet incorporated, applying a configurable percentage (e.g., 70% or 80%) of the material invoice value for interim valuation.

## 5. Business Rules & Algorithms

*   **BR-001 (Daily Report Deadline):** DSRs must be submitted by 10:00 AM the following day. Late submissions must be flagged in red on the PM's dashboard.
*   **BR-002 (Valuation Algorithm):**
    `Item Valuation (KES) = Measured Quantity * Contract Rate`
    `Total Gross Valuation = Sum(Item Valuations) + Sum(Materials on Site * Allowed %)`
*   **BR-003 (Retention Deduction):** When generating a valuation certificate draft from measurements, the system must automatically calculate retention money (typically 10% up to a limit of 5% of Contract Sum).
*   **BR-004 (Image Immutability):** Photographs captured via the app must have metadata (Timestamp, GPS, UserID) stamped directly onto the image pixels to prevent tampering. Uploads from the local gallery MUST be blocked; images must be taken via the in-app camera.

## 6. Edge Cases & Exceptions

*   **EC-001 (Prolonged Offline State):** If a device is offline for > 72 hours, a forced log-out MUST occur upon reconnection to ensure security tokens are refreshed and data isn't stale, but pending sync data MUST be preserved in encrypted local storage.
*   **EC-002 (GPS Signal Lost):** If the measurement location is indoors (e.g., basement excavation) and GPS cannot be acquired, the app MUST allow manual override of coordinates but flag the measurement with `GPS_MANUAL_OVERRIDE` for audit.
*   **EC-003 (BOQ Rate Zero):** If a BOQ item has a 0.00 rate (e.g., preliminary items priced elsewhere), the measurement is allowed for progress tracking, but valuation defaults to KES 0.00.
*   **EC-004 (Client QS Rejects Measurement):** If rejected, the system must retain the history of the rejected measurement and create a cloned draft for the Contractor QS to amend and resubmit.

## 7. Integration Points

*   **INT-01 (HR & Payroll Module):** Sync daily labour headcount and hours to cross-reference with payroll generation to prevent ghost workers.
*   **INT-02 (Plant & Machinery Module):** Push `BrokenDown` status and meter readings daily to update equipment maintenance schedules.
*   **INT-03 (Project Accounting / General Ledger):** Push approved Valuations to Accounts Receivable to generate Application for Payment (Invoices) to the client.
*   **INT-04 (Document Management System):** Store all photographic evidence and signed measurement sheets in the central DMS, linked by `ProjectId` and `MeasurementId`.
