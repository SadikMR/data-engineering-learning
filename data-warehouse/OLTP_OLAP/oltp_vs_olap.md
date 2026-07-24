# OLTP vs OLAP

> Foundation of Data Warehousing and Amazon Redshift

---

# Why learn OLTP and OLAP?

Before learning Redshift, BigQuery, Snowflake, or any data warehouse, you must understand **why they exist**.

A company has two very different needs:

1. **Run the business** (daily operations)
2. **Analyze the business** (reports and insights)

These two workloads are called:

- **OLTP (Online Transaction Processing)**
- **OLAP (Online Analytical Processing)**

They are **concepts**, not databases.

---

# What is OLTP?

**OLTP (Online Transaction Processing)** is a workload designed to handle **day-to-day business operations**.

Its goal is:

> Process many small transactions quickly and safely.

Typical operations:

- INSERT
- UPDATE
- DELETE
- Small SELECT

---

## Example

A customer books a hotel.

```
Customer

↓

Book Hotel

↓

INSERT booking

↓

UPDATE room availability

↓

UPDATE payment

↓

Send confirmation
```

Only a few rows are affected.

---

# Purpose of OLTP

- Run applications
- Store current data
- Handle user requests
- Keep data accurate
- Support thousands of users

---

# Characteristics

- Many INSERTs
- Many UPDATEs
- Many DELETEs
- Small SELECT queries
- Fast response (milliseconds)
- Current/live data
- ACID transactions
- Highly normalized

---

# Common OLTP Systems

- Hotel Booking System
- Banking System
- E-commerce Website
- Hospital Management
- Airline Reservation System

---

# Why PostgreSQL and MySQL are good for OLTP?

They are optimized for:

- Fast transactions
- Row-level operations
- Concurrency
- ACID compliance
- Indexes
- Frequent writes

Example:

```sql
SELECT * FROM bookings
WHERE id = 1001;
```

Returns only one row very quickly.

---

# Why are Transactions important?

Imagine this process:

```
INSERT booking

↓

UPDATE room

↓

UPDATE payment
```

If the database crashes after the booking is inserted but before the room is updated:

✅ Booking exists

❌ Room still appears available

This creates inconsistent data.

Transactions solve this.

```
BEGIN

↓

All operations

↓

COMMIT
```

If anything fails:

```
ROLLBACK
```

Everything is undone.

---

# Why are Indexes important?

Without an index:

```
10 million rows

↓

Search booking id

↓

Read almost every row
```

With an index:

```
Index

↓

Jump directly to the correct row
```

Indexes make searching much faster.

Trade-off:

More indexes = slower INSERT/UPDATE because indexes also need updating.

---

# What is OLAP?

**OLAP (Online Analytical Processing)** is a workload designed to analyze large amounts of historical data.

Its goal is:

> Help businesses make decisions.

---

# Example Questions

- Revenue by month
- Revenue by partner
- Top countries
- Average booking value
- Cancellation rate
- Monthly sales trend

These queries usually scan millions of rows.

---

# Purpose of OLAP

- Reporting
- Analytics
- Business Intelligence (BI)
- Dashboards
- Trend analysis
- Decision making

---

# Characteristics

- Mostly SELECT
- Large table scans
- Aggregations
- Historical data
- Complex queries
- Few users (analysts)

---

# Common OLAP Systems

- Amazon Redshift
- Google BigQuery
- Snowflake
- ClickHouse
- Apache Druid

---

# Example Query

```sql
SELECT
    country,
    SUM(revenue)
FROM fact_booking
GROUP BY country;
```

This may scan millions of rows.

---

# What are Aggregations?

Aggregation means **summarizing data**.

Example

Bookings

```
100
250
400
150
```

Results

```
SUM = 900

AVG = 225

COUNT = 4

MAX = 400

MIN = 100
```

Common functions

- SUM()
- COUNT()
- AVG()
- MIN()
- MAX()

---

# Historical Data

OLTP usually stores the **current operational data**.

OLAP stores **months or years of historical data**.

Example

```
2021

2022

2023

2024

2025

2026
```

This makes trend analysis possible.

---

# OLTP vs OLAP

| OLTP | OLAP |
|------|------|
| Operational workload | Analytical workload |
| Runs the business | Analyzes the business |
| Current data | Historical data |
| INSERT / UPDATE / DELETE | Mostly SELECT |
| Small queries | Large queries |
| Millisecond response | Seconds are acceptable |
| Highly normalized | Often denormalized |
| Thousands of users | Analysts & BI tools |
| Transaction-focused | Aggregation-focused |
| PostgreSQL, MySQL | Redshift, BigQuery, Snowflake |

---

# Why is normalization used in OLTP?

Normalization reduces duplicate data and keeps updates consistent.

Bad design

| Booking | Customer | Phone |
|---------|----------|-------|
| 1 | Alice | 123 |
| 2 | Alice | 123 |
| 3 | Alice | 123 |

If Alice changes her phone number, every row must be updated.

Normalized design

**customers**

| id | name | phone |
|----|------|-------|
| 1 | Alice | 456 |

**bookings**

| id | customer_id |
|----|-------------|
| 1 | 1 |
| 2 | 1 |
| 3 | 1 |

Only one row needs updating.

---

# Why don't companies run dashboards directly on PostgreSQL?

Imagine a travel company.

Users are:

- Booking hotels
- Paying online
- Cancelling bookings

At the same time, a dashboard runs:

```sql
SELECT
    partner,
    country,
    SUM(revenue)
FROM bookings
GROUP BY partner, country;
```

If the table has **500 million rows**, PostgreSQL must scan a huge amount of data.

Result:

- Application becomes slower
- Transactions wait longer
- More CPU usage
- More disk I/O
- Poor user experience

Instead, companies separate workloads.

```
Application

↓

PostgreSQL (OLTP)

↓

ETL / ELT

↓

Redshift (OLAP)

↓

Superset / Power BI / Tableau
```

Applications stay fast, and analytics also stay fast.

---

# Common Confusions

## Is OLTP a database?

No.

OLTP is a **type of workload**.

---

## Is OLAP a database?

No.

OLAP is also a **type of workload**.

---

## Then why do people say PostgreSQL is an OLTP database?

Because PostgreSQL is optimized for OLTP workloads.

Similarly,

People call Redshift an OLAP database because it is optimized for OLAP workloads.

---

## Can PostgreSQL perform OLAP queries?

Yes.

But it is **not optimized** for large analytical workloads.

Small reports are fine.

Huge dashboards with billions of rows are not.

---

## Can Redshift perform OLTP workloads?

Technically yes.

Practically no.

It is designed for analytics, not frequent INSERTs, UPDATEs, and transactions.

---

## Why are there two terms?

Because businesses have **two different kinds of work**.

### Operational work

```
Customer books hotel

↓

Save booking

↓

Take payment

↓

Update room
```

This is **OLTP**.

---

### Analytical work

```
How much revenue did we earn this year?

↓

Which country performs best?

↓

Average booking value?

↓

Monthly trends?
```

This is **OLAP**.

The workloads are completely different, so databases are optimized differently.

---

# My Understanding

- OLTP and OLAP are **concepts**, not products.
- They describe **how data is used**.
- OLTP = running the business.
- OLAP = analyzing the business.
- PostgreSQL and MySQL are optimized for OLTP.
- Redshift, BigQuery, and Snowflake are optimized for OLAP.
- Companies usually use **both**:
  - OLTP database for applications.
  - OLAP database for analytics and reporting.

---

# Interview Questions

### What is OLTP?

A workload designed for processing day-to-day business transactions quickly and safely.

---

### What is OLAP?

A workload designed for analyzing large amounts of historical data.

---

### Why are transactions important?

They ensure that all related operations either succeed together or fail together, keeping data consistent.

---

### Why are indexes important?

They speed up searching by avoiding full table scans.

---

### Why is normalization used in OLTP?

To reduce duplicate data and maintain consistency.

---

### Why don't companies run BI dashboards on PostgreSQL?

Because large analytical queries compete with transactional workloads, slowing down business applications.

---

### Why does Redshift exist?

To handle large analytical queries much faster than traditional OLTP databases.

---

# Key Takeaways

- OLTP = Process business transactions.
- OLAP = Analyze business data.
- OLTP focuses on writes and small reads.
- OLAP focuses on large reads and aggregations.
- Both solve different problems.
- Understanding this difference is the foundation for learning data warehouses like Amazon Redshift.