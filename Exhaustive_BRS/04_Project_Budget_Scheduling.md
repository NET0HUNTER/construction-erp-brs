# Business Requirements Specification (BRS): Project Budgeting & Scheduling

## 1. Business Context & Objectives

### 1.1 Overview
For Kenyan and East African construction companies, accurate project budgeting and meticulous scheduling are paramount for profitability and timely delivery. The **Project Budgeting & Scheduling Module** integrates financial planning (budgets) with time management (schedules) to ensure that every task is adequately funded and tracked against time.

### 1.2 Business Objectives
- **Integrated Cost Control:** To provide a multi-tiered budgeting system leveraging the CSI MasterFormat standard for granular tracking of costs across materials, labor, equipment, and subcontracts.
- **Schedule-Cost Integration:** To seamlessly link Gantt chart schedules with budget allocations, enabling Earned Value Management (EVM) tracking (BCWS, BCWP, ACWP).
- **Cash Flow Forecasting:** To predict project cash flow requirements in KES based on scheduled activities and their associated cost allocations.
- **Resource Leveling:** To identify and resolve resource overallocations across concurrent project activities.
- **Variance Tracking:** To continuously monitor budget vs. actuals and schedule vs. actuals in real time.

## 2. Process Models

### 2.1 Budget Creation and Approval Flow

```mermaid
graph TD
    A[Project Initiation] --> B[Define WBS & CSI Cost Codes]
    B --> C[Draft Initial Budget Allocation]
    C --> D{Review Budget?}
    D -- Revisions Needed --> C
    D -- Approved --> E[Lock Baseline Budget]
    E --> F[Link Budget to Schedule Activities]
    F --> G[Generate Cash Flow Projection]
    G --> H[Project Execution Starts]
```

### 2.2 Schedule and Cost Integration Flow

```mermaid
graph TD
    A[Define Project Tasks/Gantt] --> B[Assign Predecessors & Successors]
    B --> C[Allocate Resources to Tasks]
    C --> D[Link Tasks to WBS/Cost Codes]
    D --> E[Distribute Cost over Task Duration]
    E --> F[Establish Baseline Schedule]
    F --> G[Monitor Earned Value metrics]
```

## 3. Data Dictionary & Schema

### 3.1 Cost Code (CSI MasterFormat) Entity
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `CostCodeID` | UUID | Primary Key, Not Null | Unique identifier for the cost code. |
| `DivisionCode` | String(2) | Not Null | 2-digit CSI Division (e.g., '03' for Concrete). |
| `SectionCode` | String(2) | Not Null | 2-digit CSI Section. |
| `PhaseCode` | String(2) | Nullable | Optional detailed phase code. |
| `FullCostCode` | String(20)| Unique, Not Null | Formatted code (e.g., '03-30-00'). |
| `Description` | String(255)| Not Null | Description of the work. |
| `Status` | Enum | Active/Inactive | Active status for current use. |

### 3.2 Project Budget Entity
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `BudgetID` | UUID | Primary Key, Not Null | Unique budget identifier. |
| `ProjectID` | UUID | Foreign Key, Not Null | Link to the Project entity. |
| `VersionNumber` | Integer | Not Null | Budget version (0 for baseline). |
| `IsBaseline` | Boolean | Default False | True if this is the locked baseline. |
| `TotalBudgetAmount`| Decimal(18,2) | >= 0 | Total budgeted amount in KES. |
| `ApprovalStatus` | Enum | Draft/Pending/Approved | Current state of the budget. |

### 3.3 Budget Line Item Entity
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `LineItemID` | UUID | Primary Key, Not Null | Unique identifier for the line item. |
| `BudgetID` | UUID | Foreign Key, Not Null | Link to parent Budget. |
| `CostCodeID` | UUID | Foreign Key, Not Null | Link to CSI Cost Code. |
| `CostType` | Enum | Material/Labor/Equipment/Subcontract/Other | Category of cost. |
| `Quantity` | Decimal(18,4) | >= 0 | Estimated quantity of work/material. |
| `UnitOfMeasure` | String(20)| Not Null | UoM (e.g., m3, kg, hrs). |
| `UnitCost` | Decimal(18,2) | >= 0 | Cost per unit in KES. |
| `TotalCost` | Decimal(18,2) | Computed | `Quantity * UnitCost` |

### 3.4 Project Schedule Task Entity
| Field Name | Data Type | Constraints | Description |
|---|---|---|---|
| `TaskID` | UUID | Primary Key, Not Null | Unique task identifier. |
| `ProjectID` | UUID | Foreign Key, Not Null | Link to Project. |
| `TaskName` | String(255)| Not Null | Descriptive name of the task. |
| `StartDate` | Date | Not Null | Planned start date. |
| `EndDate` | Date | Not Null | Planned end date. |
| `DurationDays` | Integer | > 0, Computed | Work days between Start and End dates. |
| `PredecessorTasks`| JSON Array| Nullable | Array of predecessor TaskIDs and types (FS, SS). |
| `PercentageComplete`| Decimal(5,2) | 0.00 to 100.00 | Current completion percentage. |
| `CostCodeID` | UUID | Foreign Key, Nullable | Link to the applicable budget line. |
| `IsCriticalPath` | Boolean | Computed | Indicates if task is on the critical path. |

## 4. Exhaustive Functional Requirements

### 4.1 Cost Code Management
- **FR-BGT-001:** The system MUST support the standard multi-level CSI MasterFormat structure (Division > Section > Phase).
- **FR-BGT-002:** The system MUST allow users to customize and extend the standard CSI codes to fit specific company operational needs.
- **FR-BGT-003:** The system MUST prevent deletion of a cost code if it is referenced in any active project budget or historical record.

### 4.2 Budget Definition and Baseline
- **FR-BGT-004:** The system MUST allow users to create granular budget line items mapped to specific Cost Codes and Cost Types (Labor, Material, Equipment, Subcontract).
- **FR-BGT-005:** The system MUST automatically calculate the `TotalCost` of a line item as `Quantity` multiplied by `UnitCost`.
- **FR-BGT-006:** The system MUST support a formal approval workflow for budgets. Once approved, the initial version MUST be locked as the "Baseline Budget".
- **FR-BGT-007:** Any subsequent changes to an approved budget MUST require a formal Change Order process, generating a new budget version while preserving the original baseline.

### 4.3 Schedule Management (Gantt)
- **FR-SCH-001:** The system MUST provide an interactive Gantt chart interface for defining project tasks, durations, start dates, and end dates.
- **FR-SCH-002:** The system MUST support standard task dependencies: Finish-to-Start (FS), Start-to-Start (SS), Finish-to-Finish (FF), and Start-to-Finish (SF), including lead and lag times.
- **FR-SCH-003:** The system MUST automatically calculate the critical path based on task dependencies and durations.
- **FR-SCH-004:** The system MUST allow defining non-working days (weekends, Kenyan public holidays) which will be excluded from task duration calculations.

### 4.4 Schedule and Budget Integration
- **FR-INT-001:** The system MUST allow linking one or more budget line items to specific schedule tasks.
- **FR-INT-002:** The system MUST distribute the budgeted cost of a linked line item across the duration of its associated task (e.g., linear distribution or bell-curve distribution).
- **FR-INT-003:** The system MUST generate an automated Cash Flow Forecast graph by aggregating the distributed costs across the project timeline.
- **FR-INT-004:** The system MUST calculate Earned Value metrics in real-time based on task `PercentageComplete` and actual costs recorded against the task's cost codes.

## 5. Business Rules & Algorithms

### 5.1 Earned Value Calculations
- **Planned Value (PV) / BCWS:** The portion of the approved total cost estimate planned to be spent on an activity during a given period.
  - *Algorithm:* `Task Baseline Budget * Planned % Complete (based on current date vs task duration)`
- **Earned Value (EV) / BCWP:** The value of the work actually completed to date.
  - *Algorithm:* `Task Baseline Budget * Actual PercentageComplete`
- **Schedule Variance (SV):** `EV - PV`. A negative value indicates the project is behind schedule.
- **Cost Variance (CV):** `EV - AC` (Actual Cost). A negative value indicates the project is over budget.

### 5.2 Linear Cost Distribution
For cash flow projections, if a task costs KES 100,000 and spans 10 working days, the system allocates KES 10,000 per working day in the cash flow forecast.

### 5.3 Kenyan Tax & Contingency Allowances
- Budgets should allow a configurable line item for Project Contingency (typically 5-10%).
- All unit costs must clearly define whether they are VAT inclusive (16% in Kenya) or exclusive, and the system must aggregate VAT separately for cash flow planning.

## 6. Edge Cases & Exceptions

### 6.1 Schedule Delays Affecting Fixed Costs
- **Scenario:** A task is delayed, extending its duration, but the labor is paid a fixed daily rate.
- **Handling:** The system MUST flag a "Cost Risk" alert. If duration increases, time-dependent costs must trigger a prompt to recalculate the budget forecast (EAC - Estimate at Completion).

### 6.2 Circular Dependencies in Scheduling
- **Scenario:** User attempts to create a dependency where Task A depends on Task B, which depends on Task A.
- **Handling:** The system MUST validate dependencies on creation and prevent saving any circular reference, displaying a clear error message identifying the conflicting tasks.

### 6.3 Over-allocation of Shared Resources
- **Scenario:** A piece of heavy equipment (e.g., an Excavator) is scheduled for 100% usage on two concurrent tasks on the same site.
- **Handling:** The resource leveling engine MUST highlight the overlap in red on the Gantt chart and suggest resolving via delay of the non-critical task or procurement of additional equipment.

## 7. Integration Points

### 7.1 Integration with Procurement (Module 05)
- Budget line items and their mapped Cost Codes are pushed to Procurement to ensure Purchase Orders cannot exceed the allocated budget without a variation approval.

### 7.2 Integration with Core Financials
- Actual Costs (ACWP) are pulled directly from Accounts Payable and Payroll modules, mapped via the unique `CostCodeID`, to provide real-time Cost Variance reporting.

### 7.3 Integration with HR & Payroll
- Schedule tasks dictate resource demands. The schedule pushes labor requirements to HR for gang/team allocation. Actual hours worked are fed back to update task `PercentageComplete` and calculate actual labor costs.
