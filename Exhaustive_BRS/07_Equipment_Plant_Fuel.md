# Business Requirements Specification (BRS)
## Module 07: Equipment, Plant, and Fuel Management

**Document Status:** Final
**Target System:** ERP for Kenyan Construction Sector
**Date:** August 2026

---

## 1. Business Context & Objectives

### 1.1 Business Context
In the Kenyan construction sector, owned and leased equipment (plant) constitute a major portion of project capital and operational expenditure. Efficient management of heavy machinery (e.g., excavators, graders, cranes) and transport vehicles is critical. Fuel is a highly pilfered and expensive resource, prone to significant variance between theoretical consumption and actual usage. Construction companies need tight controls to track equipment utilization (hours worked), calculate accurate internal cost-per-hour rates, monitor fuel efficiency, and allocate these costs accurately to specific project cost centers and Bill of Quantities (BoQ) items. 

### 1.2 Objectives
1.  **Asset Visibility:** Maintain a comprehensive and centralized register of all owned, leased, and hired equipment.
2.  **Utilization Tracking:** Accurately log daily equipment usage (hours/kilometers) against specific projects and tasks.
3.  **Fuel Management:** Implement stringent fuel issue, receipt, and consumption tracking to minimize shrinkage and identify inefficiencies.
4.  **Accurate Costing:** Calculate precise hourly rates for equipment (including depreciation, maintenance, insurance, and fuel) and allocate these costs directly to project ledgers.
5.  **Variance Analysis:** Automatically compute the variance between expected fuel consumption (based on manufacturer specs and workload) and actual consumption.

---

## 2. Process Models

### 2.1 Equipment Requisition and Deployment

```mermaid
graph TD
    A[Site Manager] -->|Submits Plant Requisition| B{Plant Dept Approval?}
    B -->|No| C[Reject / Rework]
    B -->|Yes| D{Equipment Available?}
    D -->|Internal| E[Allocate Internal Plant]
    D -->|External| F[Raise External Hire PO]
    E --> G[Dispatch to Site]
    F --> G
    G --> H[Site Receives Plant]
    H --> I[Daily Utilization Logging]
```

### 2.2 Fuel Issue and Consumption Tracking

```mermaid
graph TD
    A[Fuel Tanker / Bowser] -->|Dispense Fuel| B[Fuel Issue Voucher FIV]
    B --> C[Record Odometer / SMR]
    C --> D[Update Equipment Fuel Log]
    D --> E[Calculate Actual Consumption L/Hr]
    E --> F{Compare with Standard Rate}
    F -->|Variance > Threshold| G[Flag for Investigation]
    F -->|Within Limits| H[Allocate Fuel Cost to Project]
```

---

## 3. Data Dictionary & Schema

### 3.1 Equipment Master (Asset Register)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `EquipmentID` | VARCHAR(20) | PK, Not Null | Unique alphanumeric code (e.g., EXC-001) |
| `RegistrationNo` | VARCHAR(15) | Unique | NTSA License plate or serial number |
| `AssetCategory` | VARCHAR(50) | FK | Earthmoving, Lifting, Transport, Power |
| `OwnershipType` | ENUM | Owned, Leased, Hired | Determines capitalization and costing rules |
| `PurchasePrice` | DECIMAL(15,2) | >= 0 | Cost of acquisition in KES |
| `StandardFuelRate` | DECIMAL(8,2) | > 0 | Expected consumption (Liters per Hour or Km) |
| `InternalHourlyRate` | DECIMAL(10,2) | > 0 | Cost recovery rate to charge projects (KES/Hr) |
| `CurrentLocation` | VARCHAR(50) | FK | Current Project ID or 'Yard' |
| `Status` | ENUM | Active, Breakdown, Maintenance | Current operational state |

### 3.2 Daily Log (Utilization)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `LogID` | VARCHAR(20) | PK, Not Null | Unique log identifier |
| `EquipmentID` | VARCHAR(20) | FK, Not Null | Reference to Equipment Master |
| `ProjectID` | VARCHAR(20) | FK, Not Null | Project being charged |
| `Date` | DATE | <= CurrentDate | Date of activity |
| `StartSMR` | DECIMAL(10,2) | >= 0 | Service Meter Reading / Odometer at start |
| `EndSMR` | DECIMAL(10,2) | > StartSMR | Service Meter Reading / Odometer at end |
| `HoursWorked` | DECIMAL(5,2) | Computed | `EndSMR - StartSMR` minus IdleTime |
| `IdleTime` | DECIMAL(5,2) | >= 0 | Hours equipment was on site but not working |
| `OperatorID` | VARCHAR(20) | FK | Employee operating the equipment |

### 3.3 Fuel Issue Voucher (FIV)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `FIV_No` | VARCHAR(20) | PK, Not Null | Voucher number |
| `EquipmentID` | VARCHAR(20) | FK, Not Null | Receiving equipment |
| `DispensedQty` | DECIMAL(8,2) | > 0 | Liters of fuel dispensed |
| `FuelRateKES` | DECIMAL(8,2) | > 0 | Moving average cost of fuel per liter (KES) |
| `SMRAtIssue` | DECIMAL(10,2) | >= 0 | Meter reading at the time of fueling |
| `DispensingAsset` | VARCHAR(20) | FK | The bowser, pump, or external station |

---

## 4. Exhaustive Functional Requirements

### 4.1 Asset Register Management
*   **FR-EPF-001:** The system MUST maintain a master record for every piece of equipment, tracking its full lifecycle from procurement/hire to disposal.
*   **FR-EPF-002:** The system MUST support categorization of equipment (e.g., Heavy Plant, Light Vehicles, Generators) and allow customizable attributes per category.
*   **FR-EPF-003:** The system MUST integrate with the Fixed Asset register to track depreciation automatically.

### 4.2 Utilization Tracking
*   **FR-EPF-010:** The system MUST provide a daily plant return interface for site clerks to input start/end SMR (Service Meter Reading) and idle time for each piece of equipment on site.
*   **FR-EPF-011:** The system MUST validate that the `StartSMR` of today matches the `EndSMR` of the previous logged day for that specific `EquipmentID`.
*   **FR-EPF-012:** The system MUST calculate productive hours automatically: `(EndSMR - StartSMR) - IdleTime`.

### 4.3 Fuel Management
*   **FR-EPF-020:** The system MUST track fuel inventory across multiple storage locations (main yard tanks, mobile bowsers, site tanks).
*   **FR-EPF-021:** The system MUST mandate a digital Fuel Issue Voucher (FIV) for every dispensing event, capturing the receiving `EquipmentID`, `DispensedQty`, and `SMRAtIssue`.
*   **FR-EPF-022:** The system MUST support bulk fuel receipt at sites, matching supplier delivery notes against internal Local Purchase Orders (LPOs).

### 4.4 Cost Allocation & Variance
*   **FR-EPF-030:** The system MUST automatically calculate the daily equipment cost for a project by multiplying `HoursWorked` by the equipment's `InternalHourlyRate`.
*   **FR-EPF-031:** The system MUST calculate actual fuel consumption between two fueling events: `DispensedQty / (CurrentSMR - PreviousSMR)`.
*   **FR-EPF-032:** The system MUST trigger an alert to the Plant Manager if the actual fuel consumption deviates from the `StandardFuelRate` by more than a configurable percentage (e.g., +/- 10%).

---

## 5. Business Rules & Algorithms

### 5.1 Internal Hourly Rate Calculation (Owned Equipment)
The `InternalHourlyRate` used to charge projects MUST be recalculated periodically (e.g., quarterly) based on the following formula:
`Hourly Rate (KES) = (Depreciation per Hr + Insurance per Hr + Estimated Maintenance per Hr + Financing Cost per Hr)`
*Note: Fuel is often charged separately based on actual consumption or added to the dry rate to form a wet rate.*

### 5.2 Project Cost Allocation
*   **Dry Hire Allocation:** `Project Charge = HoursWorked * DryHourlyRate`
*   **Fuel Allocation:** `Fuel Charge = Consumed Liters * Moving Average Price per Liter`
*   **Operator Allocation:** Allocated via the payroll module, or a fixed operator rate added to the equipment hourly rate.

### 5.3 Fuel Variance Computation
Let **S_rate** = Standard Liter/Hr, **SMR_1** = Previous Meter Reading, **SMR_2** = Current Meter Reading, **Q** = Quantity Dispensed at **SMR_2**.
*   **Actual Consumption Rate:** **A_rate** = Q / (SMR_2 - SMR_1)
*   **Variance %:** **V** = ((A_rate - S_rate) / S_rate) * 100

---

## 6. Edge Cases & Exceptions

1.  **Broken Service Meters:**
    *   *Scenario:* The odometer or hour meter breaks during operation.
    *   *Handling:* The system MUST allow for manual entry of estimated hours with a mandatory override reason and higher-level authorization. A workflow must trigger a maintenance ticket to replace the meter.
2.  **External Fuel Purchases:**
    *   *Scenario:* A truck fuels at a public petrol station (e.g., Shell/Total) using a fleet card or cash.
    *   *Handling:* The system MUST allow processing of external receipts, mapping the cost directly to the `EquipmentID` without drawing from internal inventory tanks.
3.  **Idle Time Disputes:**
    *   *Scenario:* Equipment is on site, but broken down. The project refuses the daily minimum charge.
    *   *Handling:* Status changes to 'Breakdown' MUST suspend the internal hourly charge to the project. The cost center reverts to the Plant Department overhead during the breakdown period.
4.  **Fuel Pilferage (Siphoning):**
    *   *Scenario:* Fuel is stolen, resulting in a sudden spike in apparent consumption at the next fueling event.
    *   *Handling:* The variance rule (FR-EPF-032) will flag this. The system MUST lock the daily cost allocation until the Plant Manager reviews and approves the variance, optionally charging the loss to a separate 'Theft/Loss' account rather than the project BoQ.

---

## 7. Integration Points

*   **Procurement & Inventory (Module 05/06):** For purchasing equipment parts, external hire POs, and bulk fuel delivery (LPO matching).
*   **Finance & Accounting (Module 02):** To post equipment depreciation, fuel consumption costs, and internal revenue (Plant Dept) vs. expense (Project).
*   **Project Management & BoQ (Module 03):** To allocate equipment costs directly to specific cost codes (e.g., Site Clearance, Excavation).
*   **Human Resources / Payroll (Module 08):** To validate `OperatorID` for overtime calculations based on equipment log hours.
*   **Fleet Management/Telematics (External API):** Optional integration to automatically pull SMR, GPS location, and fuel levels directly from equipment sensors (e.g., Caterpillar VisionLink, Frotcom), bypassing manual clerk entry.
