# Security in Amazon Redshift

> **Goal**
>
> Understand how Redshift secures data, who can access it, and the core security concepts every data engineer should know.

---

# Prerequisites

Before reading this, you should understand:

- Redshift Fundamentals
- Table Design
- Monitoring

---

# Why Does Redshift Need Security?

A data warehouse often stores sensitive business data, such as:

- Customer information
- Revenue
- Orders
- Financial reports
- Internal analytics

Not everyone should have access to all of this data.

Security ensures:

- Only authorized users can access data.
- Data remains protected while stored.
- Data remains protected while being transferred.
- Every action can be audited.

---

# Security Layers

Redshift security has several layers.

```
User

↓

Authentication

↓

Authorization

↓

Database Objects

↓

Encrypted Storage
```

Each layer protects a different part of the system.

---

# Authentication

Authentication answers one question:

> **Who are you?**

Examples:

- Database username/password
- IAM Identity
- Federated login (Single Sign-On)

Authentication verifies identity.

---

# Authorization

Authorization answers another question:

> **What are you allowed to do?**

Example:

Alice can:

- Read reports

Bob can:

- Read reports
- Create tables

Administrator can:

- Manage the entire cluster

Authorization controls permissions.

---

# IAM (Identity and Access Management)

In AWS, access is commonly managed using **IAM**.

IAM controls access to AWS resources.

For Redshift, IAM can control actions such as:

- Connecting to a cluster
- Loading data from Amazon S3
- Running administrative operations

Example:

```
Redshift

↓

IAM Role

↓

Amazon S3
```

When Redshift runs a `COPY` command, it often uses an IAM Role to read files from S3.

---

# IAM Role vs IAM User

### IAM User

Represents a person or application.

Example:

```
Alice
```

---

### IAM Role

Represents a set of permissions that can be assumed by AWS services.

Example:

```
Redshift Cluster

↓

IAM Role

↓

Read from S3
```

In Redshift, IAM Roles are preferred for accessing AWS services.

---

# Database Users

Inside Redshift, you can create database users.

Example:

```sql
CREATE USER analyst PASSWORD '...';
```

Users connect to the database and run SQL queries.

---

# Roles and Permissions

Permissions determine what users can do.

Examples:

```text
SELECT
```

Read data.

---

```text
INSERT
```

Add rows.

---

```text
UPDATE
```

Modify rows.

---

```text
DELETE
```

Remove rows.

---

```text
CREATE
```

Create objects.

---

```text
DROP
```

Delete objects.

---

Permissions should follow the **Principle of Least Privilege**.

Give users only the access they actually need.

---

# Example

Business Analyst

Needs:

- Read dashboards
- Read tables

Does **not** need:

- Drop tables
- Delete data
- Create users

Grant only the required permissions.

---

# Encryption

Redshift supports encryption.

There are two common types.

---

## Encryption at Rest

Protects stored data.

```
Disk

↓

Encrypted
```

If someone gains access to the storage, the data remains unreadable without the encryption keys.

---

## Encryption in Transit

Protects data while it travels across the network.

```
Client

⇄

Redshift
```

Connections typically use SSL/TLS so the data cannot be easily intercepted.

---

# Network Security

Redshift clusters run inside an Amazon VPC (Virtual Private Cloud).

Access can be restricted using:

- Security Groups
- Network rules
- Private subnets

Many production clusters are not exposed to the public internet.

---

# Auditing

Organizations often need to know:

- Who logged in?
- Which queries were run?
- Who changed a table?
- When did it happen?

Audit logs help answer these questions.

This is important for compliance and troubleshooting.

---

# Best Practices

- Use IAM Roles instead of storing AWS credentials.
- Grant the minimum required permissions.
- Enable encryption.
- Avoid sharing administrator accounts.
- Rotate credentials regularly.
- Review access permissions periodically.

---

# Common Questions

## Should every user be an administrator?

No.

Only administrators should have full control.

Most users need limited permissions.

---

## Why use IAM Roles instead of access keys?

IAM Roles avoid embedding long-term AWS credentials in applications and allow permissions to be managed centrally.

---

## Should production clusters be public?

Usually not.

Private network access is generally preferred unless there is a specific requirement.

---

# Common Confusions

## Is IAM the same as a Redshift database user?

No.

IAM controls access to AWS resources.

Database users control access within the Redshift database.

They can work together but serve different purposes.

---

## Does encryption prevent authorized users from reading data?

No.

Encryption protects data from unauthorized access.

Authorized users can still access data according to their permissions.

---

# My Understanding

Imagine an office building.

- **Authentication** is showing your ID at the entrance.
- **Authorization** determines which rooms you can enter.
- **Encryption** is locking confidential filing cabinets.
- **Audit logs** are the security cameras recording who entered and when.

All four work together to protect the organization.

---

# Key Takeaways

- Authentication verifies identity.
- Authorization determines permissions.
- IAM manages access to AWS resources.
- IAM Roles are commonly used by Redshift to access services like Amazon S3.
- Database users and permissions control SQL operations.
- Encrypt data both at rest and in transit.
- Follow the Principle of Least Privilege.
- Use audit logs to track activity.