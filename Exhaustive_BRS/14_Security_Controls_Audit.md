# Business Requirements Specification: Security Controls & Audit

## 1. Business Context & Objectives

**Overview:**
In the East African and specifically Kenyan construction context, unauthorized access, fraud, ghost workers, and circumvention of approval protocols are significant risks that severely erode project profitability and company stability. The Security Controls & Audit module provides an uncompromising framework for governing system access, mandating segregation of duties, enforcing dynamic approval workflows, detecting anomalies, and recording immutable audit trails across the ERP system.

**Objectives:**
*   **Zero Trust Access:** Implement a strict Role-Based Access Control (RBAC) matrix from the Managing Director down to site-level Storekeepers, ensuring users access only what is required for their duties.
*   **Fraud Prevention & Detection:** Proactively identify and block common industry frauds (e.g., ghost workers, duplicate vendor invoices, phantom material deliveries).
*   **Enforce Segregation of Duties (SoD):** Guarantee that no single user can initiate, approve, and execute a financial or material transaction independently.
*   **Immutable Audit Trail:** Maintain a tamper-proof ledger of all critical system actions, user authentications, and data modifications to support internal and external audits.
*   **Dynamic Approval Workflow Engine:** Route documents and transactions for approval based on financial thresholds, project roles, and management hierarchies.

---

## 2. Process Models (Mermaid)

### 2.1 Access Control & Authentication Flow

```mermaid
sequenceDiagram
    participant User
    participant AuthEngine as Authentication Engine
    participant RBAC as RBAC & SoD Manager
    participant App as ERP Application
    participant Audit as Audit Log

    User->>AuthEngine: Login Request (Credentials + MFA)
    AuthEngine-->>User: Challenge MFA (if applicable)
    User->>AuthEngine: Submit MFA Token
    AuthEngine->>RBAC: Retrieve User Roles & Permissions
    RBAC->>RBAC: Evaluate Segregation of Duties (SoD) Conflicts
    RBAC-->>AuthEngine: Approved Profile & Token
    AuthEngine-->>User: Issue Session Token
    User->>App: Request Resource / Action (Token)
    App->>RBAC: Validate Permission (Token, Action)
    RBAC-->>App: Permission Granted/Denied
    App-->>User: Execute Action / Return Error
    App->>Audit: Log Action (User, Action, Timestamp, IP, Old/New State)
```

### 2.2 Dynamic Approval Workflow Engine

```mermaid
stateDiagram-v2
    [*] --> Draft: Document Created
    Draft --> Pending_Level_1: Submitted for Approval
    
    state "Approval Engine Evaluation" as Eval
    Pending_Level_1 --> Eval: Evaluate Thresholds & Rules
    
    Eval --> Pending_Level_1: Requires PM Approval (< KES 500,000)
    Eval --> Pending_Level_2: Requires PM & Director Approval (> KES 500,000)
    Eval --> Pending_SoD_Check: Exception/Conflict Detected
    
    Pending_Level_1 --> Approved: PM Approves
    Pending_Level_1 --> Rejected: PM Rejects
    
    Pending_Level_2 --> Level_1_Approved: PM Approves
    Level_1_Approved --> Approved: Director Approves
    Level_1_Approved --> Rejected: Director Rejects
    
    Pending_SoD_Check --> Rejected: Conflict Confirmed
    Pending_SoD_Check --> Eval: Override by Admin
    
    Approved --> [*]
    Rejected --> Draft: Sent back for Revision
```

---

## 3. Data Dictionary & Schema

### 3.1 `sys_users` (System Users)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `user_id` | UUID | PK, Not Null | Unique user identifier. |
| `employee_id` | UUID | FK -> `hr_employees.employee_id` | Link to HR employee record. |
| `username` | VARCHAR(50) | Unique, Not Null | Login name. |
| `password_hash` | VARCHAR(255) | Not Null | Bcrypt/Argon2 hashed password. |
| `mfa_enabled` | BOOLEAN | Default TRUE | Multi-Factor Authentication flag. |
| `mfa_secret` | VARCHAR(255) | Nullable | Secret key for TOTP. |
| `status` | ENUM | 'Active', 'Suspended', 'Locked' | Current account status. |
| `failed_logins` | INT | Default 0 | Counter for failed login attempts. |
| `last_login_at` | TIMESTAMP | Nullable | Timestamp of last successful login. |

### 3.2 `sys_roles` (Roles)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `role_id` | UUID | PK, Not Null | Unique role identifier. |
| `role_name` | VARCHAR(50) | Unique, Not Null | E.g., 'Managing Director', 'Project Manager', 'Storekeeper'. |
| `description` | TEXT | Nullable | Role purpose and scope. |
| `is_system_defined`| BOOLEAN | Default FALSE | True if core role (cannot be deleted). |

### 3.3 `sys_permissions` (Permissions)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `permission_id` | UUID | PK, Not Null | Unique permission identifier. |
| `resource` | VARCHAR(100) | Not Null | E.g., 'PurchaseOrder', 'InventoryIssue', 'Payroll'. |
| `action` | VARCHAR(20) | Not Null | 'Create', 'Read', 'Update', 'Delete', 'Approve'. |

### 3.4 `sys_role_permissions` (Role-Permission Mapping)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `role_id` | UUID | FK, PK | Link to `sys_roles`. |
| `permission_id` | UUID | FK, PK | Link to `sys_permissions`. |

### 3.5 `sys_user_roles` (User-Role Mapping)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `user_id` | UUID | FK, PK | Link to `sys_users`. |
| `role_id` | UUID | FK, PK | Link to `sys_roles`. |
| `project_id` | UUID | FK, Nullable | If role is specific to a project (e.g., PM of Project X). |

### 3.6 `sys_audit_log` (Immutable Audit Trail)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `log_id` | BIGINT | PK, Auto Increment | Sequential log identifier. |
| `timestamp` | TIMESTAMP | Not Null, Default NOW() | Exact time of action. |
| `user_id` | UUID | FK -> `sys_users.user_id` | User performing the action. |
| `ip_address` | INET | Not Null | Originating IP address. |
| `module` | VARCHAR(50) | Not Null | Module where action occurred (e.g., 'Procurement'). |
| `action_type` | VARCHAR(50) | Not Null | 'INSERT', 'UPDATE', 'DELETE', 'APPROVE', 'LOGIN'. |
| `entity_name` | VARCHAR(100) | Not Null | Table or document affected. |
| `entity_id` | VARCHAR(100) | Not Null | ID of the affected record. |
| `old_state` | JSONB | Nullable | Snapshot of data before change. |
| `new_state` | JSONB | Nullable | Snapshot of data after change. |
| `hash_chain` | VARCHAR(255) | Not Null | Cryptographic hash chaining to previous log entry. |

### 3.7 `sys_workflow_rules` (Approval Engine Rules)

| Field Name | Data Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `rule_id` | UUID | PK, Not Null | Unique rule identifier. |
| `document_type` | VARCHAR(50) | Not Null | E.g., 'PurchaseOrder', 'PaymentVoucher'. |
| `condition_expr`| TEXT | Not Null | JSON logic or evaluated string (e.g., `amount > 500000`). |
| `required_role` | UUID | FK -> `sys_roles.role_id` | Role required to approve if condition met. |
| `sequence_order`| INT | Not Null | Order of approval in chain (1, 2, 3...). |

---

## 4. Exhaustive Functional Requirements

### 4.1 Authentication & Session Management
*   **FR-SEC-001 (Strong Authentication):** The system MUST require a minimum password complexity (8+ chars, upper, lower, numeric, special).
*   **FR-SEC-002 (MFA):** Multi-Factor Authentication (TOTP via Authenticator app or SMS) MUST be mandatory for all roles designated 'High Privilege' (e.g., MD, Finance Manager, System Admin).
*   **FR-SEC-003 (Session Timeouts):** The system MUST automatically terminate idle sessions after 15 minutes of inactivity.
*   **FR-SEC-004 (Account Lockout):** The system MUST lock a user account for 30 minutes after 5 consecutive failed login attempts.
*   **FR-SEC-005 (Concurrent Sessions):** The system MUST prevent simultaneous active sessions for the same user account from different IP addresses unless explicitly authorized by an admin.

### 4.2 Role-Based Access Control (RBAC) Matrix
The system MUST implement a strict RBAC matrix. A baseline matrix is defined as:
*   **FR-SEC-010 (Managing Director/CEO):** Global Read access to all dashboards, reports, and financial summaries. Approval rights for Tier 3 expenditures (e.g., > KES 1,000,000) and strategic system overrides. Cannot create transactional entries (POs, Invoices).
*   **FR-SEC-011 (Finance Manager):** Read/Update access to financial modules (GL, AP, AR). Approval rights for Tier 2 expenditures. Cannot process payroll directly without HR initiation.
*   **FR-SEC-012 (HR Manager):** Create/Update access to Employee Master Data, Payroll runs. Cannot authorize final payroll payout.
*   **FR-SEC-013 (Project Manager - PM):** Create/Update access scoped *only* to their assigned projects (`project_id`). Can approve site requisitions and timesheets for their projects. Cannot approve their own requisitions.
*   **FR-SEC-014 (Procurement Officer):** Create/Update access to RFQs, LPOs, and Vendor Master Data. Cannot approve LPOs above KES 50,000. Cannot receive goods in the system.
*   **FR-SEC-015 (Storekeeper):** Create/Update access to Goods Received Notes (GRNs) and Material Issue Notes. Access is restricted to their specific Site/Warehouse location. Cannot create Purchase Orders or modify prices on GRNs.
*   **FR-SEC-016 (System Administrator):** Full access to user provisioning, role configuration, and system settings. *Crucially*, the System Admin CANNOT create, modify, or approve any financial, procurement, or HR transactions (Strict SoD).

### 4.3 Segregation of Duties (SoD)
*   **FR-SEC-020 (SoD Conflict Matrix):** The system MUST prevent assigning conflicting roles to a single user. (e.g., A user cannot hold both 'Procurement Officer' and 'Storekeeper' roles).
*   **FR-SEC-021 (Transaction-Level SoD):** The system MUST enforce that the user who creates a transaction (e.g., Draft PO) CANNOT be the same user who approves that transaction, regardless of their role privileges.
*   **FR-SEC-022 (Vendor Management SoD):** The user creating/editing a Vendor profile cannot approve payments to that vendor.
*   **FR-SEC-023 (Payroll SoD):** The user processing the payroll calculation cannot be the user authorizing the final bank disbursement file.

### 4.4 Fraud Controls & Anomaly Detection
*   **FR-SEC-030 (Duplicate Invoice Detection):** The system MUST block the entry of a Vendor Invoice if the `vendor_id` and `vendor_invoice_number` combination already exists in the system. It MUST also flag invoices from the same vendor with the exact same `amount` submitted within a 7-day window for manual review.
*   **FR-SEC-031 (Ghost Worker Prevention - ID Verification):** The system MUST validate the uniqueness of the Kenyan National ID (`national_id`) and KRA PIN across all employee records (active and terminated) to prevent re-entry of ghost workers.
*   **FR-SEC-032 (Ghost Worker Prevention - Bank Details):** The system MUST flag for investigation if multiple employee records share the same `bank_account_number`.
*   **FR-SEC-033 (Ghost Worker Prevention - Biometric/Time Link):** Payroll generation MUST require validated time-and-attendance records for casual workers. If an employee has zero recorded hours on site, they cannot be included in the casual payroll run.
*   **FR-SEC-034 (Phantom Delivery Prevention):** A Goods Received Note (GRN) MUST NOT be generated without a corresponding, approved Purchase Order (PO). The system MUST prevent GRN quantities from exceeding the remaining unfulfilled PO quantities by more than a defined tolerance (e.g., 5%).
*   **FR-SEC-035 (Price Variation Anomalies):** The system MUST trigger a high-priority alert to the Finance Manager if a PO is raised with unit prices exceeding the item's standard moving average price or contracted catalog price by more than 15%.

### 4.5 Approval Workflow Engine
*   **FR-SEC-040 (Dynamic Routing):** The system MUST support configurable workflow rules based on document type, financial value, project, and department.
*   **FR-SEC-041 (Tiered Approvals - Procurement Example):**
    *   LPO < KES 100,000: Auto-approved if within budget, or Project Manager approval.
    *   LPO KES 100,000 - 500,000: Procurement Manager Approval required.
    *   LPO KES 500,001 - 2,000,000: Finance Manager Approval required.
    *   LPO > KES 2,000,000: Managing Director Approval required.
*   **FR-SEC-042 (Delegation):** Users MUST be able to delegate their approval authority to another peer or higher-level user for a specified date range (e.g., while on leave). The system MUST log that the approval was performed by a delegate.
*   **FR-SEC-043 (Audit of Approvals):** Every approval or rejection action MUST capture the user ID, timestamp, and mandatory comments (especially for rejections).

### 4.6 Audit Trail & Cryptographic Integrity
*   **FR-SEC-050 (Comprehensive Logging):** The system MUST log all Data Manipulation Language (DML) operations (INSERT, UPDATE, DELETE) for all critical business tables (Financials, HR, Procurement, Inventory, Security Config).
*   **FR-SEC-051 (State Snapshots):** For UPDATE operations, the audit log MUST store the state of the record before the update (`old_state`) and after the update (`new_state`) in JSON format.
*   **FR-SEC-052 (Cryptographic Chaining - Tamper Evidence):** Each entry in the `sys_audit_log` MUST include a hash calculated using the current log entry data and the hash of the previous log entry (`hash_chain`). This ensures that if a DBA maliciously alters a log entry directly in the database, the hash chain breaks, alerting the system to tampering.
*   **FR-SEC-053 (Audit Log Protection):** The `sys_audit_log` table MUST be append-only. DELETE and UPDATE operations on this table MUST be physically blocked at the database level (e.g., via PostgreSQL rules or triggers).

---

## 5. Business Rules & Algorithms

### 5.1 RBAC Enforcement Algorithm (Pseudocode)
```python
def check_permission(user_id, resource, action, context_project_id=None):
    # 1. Get user roles
    roles = query("SELECT role_id, project_id FROM sys_user_roles WHERE user_id = ?", user_id)
    
    # 2. Iterate roles
    for role in roles:
        # Check context if role is project-specific
        if role.project_id is not None and role.project_id != context_project_id:
            continue # Role doesn't apply to this project
            
        # 3. Check permissions for role
        has_perm = query("""
            SELECT 1 FROM sys_role_permissions srp
            JOIN sys_permissions sp ON srp.permission_id = sp.permission_id
            WHERE srp.role_id = ? AND sp.resource = ? AND sp.action = ?
        """, role.role_id, resource, action)
        
        if has_perm:
            return True
            
    return False # Default Deny
```

### 5.2 Tamper-Evident Hash Chain Algorithm
When inserting a new audit log entry $L_n$:
1. Retrieve the `hash_chain` value from the previous log entry $L_{n-1}$. Let this be $H_{n-1}$.
2. Construct a string $S_n$ representing the current log data: `timestamp + user_id + action_type + entity_name + entity_id + new_state_json`.
3. Calculate the new hash: $H_n = \text{SHA256}(H_{n-1} + S_n)$.
4. Insert $L_n$ with `hash_chain` = $H_n$.

---

## 6. Edge Cases & Exceptions

*   **EC-SEC-001: Emergency "Break Glass" Access.**
    *   *Scenario:* The system is failing, or key personnel are unavailable, and an immediate critical action (e.g., server config, urgent high-value payment) is required.
    *   *Handling:* Implement a "Break Glass" admin account with full privileges. Its password is split between two directors (e.g., physical sealed envelopes). Using this account triggers immediate SMS/Email alerts to all C-level executives and initiates comprehensive logging of every keystroke/action.
*   **EC-SEC-002: Delegate Loop.**
    *   *Scenario:* User A delegates to User B, who delegates to User C, who delegates back to User A.
    *   *Handling:* The workflow engine MUST validate delegation chains upon creation and reject any configuration that creates a circular loop.
*   **EC-SEC-003: Retroactive Role Changes.**
    *   *Scenario:* A user initiates a PO, but their role is changed (e.g., demoted) before they can approve it.
    *   *Handling:* System must evaluate permissions *at the moment of action* (approval), not at creation. The approval will fail.

---

## 7. Integration Points

*   **Active Directory / LDAP / Entra ID:** Integration for Single Sign-On (SSO) and centralized identity management. User creation and suspension should sync from the corporate directory.
*   **Notification Gateway (SMS/Email):** Integration required to send MFA tokens, workflow approval requests, and critical security alerts (e.g., "Break glass account used").
*   **HR Management Module:** Tightly coupled to read employee status (Active vs. Terminated). Terminating an employee in HR MUST automatically disable their ERP login access immediately.
*   **External SIEM (Security Information and Event Management):** The `sys_audit_log` should expose an API or support syslog forwarding to an external SIEM tool (e.g., Splunk, Wazuh) for centralized organizational security monitoring.
