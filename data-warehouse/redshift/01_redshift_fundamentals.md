# Amazon Redshift Fundamentals

> **Goal**
>
> Understand what Amazon Redshift is, why it exists, and why it is much faster than traditional databases for analytics.

---

# Prerequisites

Before learning Redshift, you should know:

- What is a database
- Basic SQL (`SELECT`, `JOIN`, `GROUP BY`)
- Difference between OLTP and OLAP
- Why a data warehouse is needed

---

# What is Amazon Redshift?

Amazon Redshift is a **fully managed cloud data warehouse** provided by AWS.

It is designed to store and analyze **large amounts of historical data**.

Unlike traditional databases, Redshift is optimized for **analytics (OLAP)** instead of day-to-day application operations.

---

## In one sentence

> **Redshift is a database built for analyzing huge datasets quickly.**

---

# Why does Redshift exist?

Imagine you built an online travel booking website.

Every day your application receives:

- New bookings
- User registrations
- Hotel updates
- Payments
- Cancellations

All of this data is stored in PostgreSQL.

After one year, you have:

```
500 million bookings
```

Now the business team asks:

- What was last month's revenue?
- Which hotel earned the most?
- Which country has the highest bookings?
- What is the average booking price?

These questions require scanning millions of rows.

If these analytical queries run on the same database used by your application:

- Application becomes slower
- Reports become slower
- Database resources become busy

Instead, companies separate operational work from analytical work.

```
Users

↓

Application

↓

PostgreSQL (OLTP)

↓

ETL / ELT

↓

Amazon Redshift (OLAP)

↓

Reports
Dashboards
Analytics
```

This allows:

- PostgreSQL to focus on transactions.
- Redshift to focus on analytics.

---

# What kind of database is Redshift?

Redshift is a **data warehouse**.

Its primary purpose is:

- Store historical data
- Analyze billions of records
- Execute complex SQL queries
- Generate reports and dashboards

It is **not** designed to replace PostgreSQL or MySQL.

---

# PostgreSQL vs Redshift

| PostgreSQL | Amazon Redshift |
|------------|-----------------|
| OLTP | OLAP |
| Application database | Data warehouse |
| Frequent INSERT, UPDATE, DELETE | Large analytical queries |
| Row storage | Columnar storage |
| Single server (typically) | Distributed cluster |
| Optimized for transactions | Optimized for analytics |

---

# Real-world Example

Imagine a travel company.

Every booking is saved into PostgreSQL.

```
Booking

↓

PostgreSQL
```

Every night an ETL pipeline copies the data into Redshift.

```
PostgreSQL

↓

ETL

↓

Amazon Redshift
```

Analysts now execute queries like:

```sql
SELECT
    country,
    SUM(price)
FROM bookings
GROUP BY country;
```

This query runs on Redshift instead of PostgreSQL.

The application remains fast because reporting happens on a different system.

---

# Redshift Architecture

A Redshift cluster consists of:

```
          Client

             │

             ▼

       Leader Node

      /     |      \

     ▼      ▼       ▼

Compute  Compute  Compute
 Node      Node     Node
```

---

# Leader Node

The Leader Node is the coordinator.

It does not perform heavy calculations.

Its responsibilities are:

- Receive SQL queries
- Parse SQL
- Create an execution plan
- Send work to compute nodes
- Collect results
- Return the final result

Think of it as a **project manager**.

It decides:

- what needs to be done
- who should do it

---

# Compute Nodes

Compute Nodes perform the actual work.

They:

- Store table data
- Read data
- Join tables
- Filter rows
- Sort data
- Aggregate results

Think of them as workers.

---

# Slices

Each Compute Node is divided into smaller units called **Slices**.

```
Compute Node

+-----------------------+

Slice 1

Slice 2

Slice 3

Slice 4

+-----------------------+
```

Each slice:

- Stores part of the data
- Uses its own CPU and memory
- Processes its data independently

More slices mean more parallel processing.

---

# Query Execution Flow

Suppose we execute:

```sql
SELECT SUM(price)
FROM bookings;
```

Step 1

The query reaches the Leader Node.

```
Client

↓

Leader Node
```

---

Step 2

Leader Node creates an execution plan.

```
Leader Node

↓

Execution Plan
```

---

Step 3

Leader Node sends work to Compute Nodes.

```
Compute Node 1

Compute Node 2

Compute Node 3
```

Each node processes only the data it stores.

---

Step 4

Each node calculates a partial result.

Example:

```
Node 1

SUM = 1200

Node 2

SUM = 1800

Node 3

SUM = 2000
```

---

Step 5

Leader Node combines them.

```
1200

+

1800

+

2000

=

5000
```

Final result is returned to the client.

---

# Columnar Storage

One of the biggest reasons Redshift is fast.

---

## Traditional Row Storage

Table:

| id | customer | price |
|----|----------|------:|
|1|Alice|100|
|2|Bob|200|
|3|Charlie|300|

Internally:

```
1 Alice 100

2 Bob 200

3 Charlie 300
```

Each row is stored together.

---

## Columnar Storage

Redshift stores data by columns.

```
id

1
2
3

customer

Alice
Bob
Charlie

price

100
200
300
```

Each column is stored separately.

---

# Why is Column Storage Faster?

Suppose we execute:

```sql
SELECT SUM(price)
FROM bookings;
```

What data is needed?

Only:

```
price
```

---

### Row Storage

Database reads:

```
id

customer

price
```

for every row.

Even though only `price` is required.

---

### Column Storage

Database reads only:

```
price

100

200

300
```

Everything else is skipped.

This means:

- Less data read
- Less disk I/O
- Faster execution

---

# Compression

Columns often contain similar values.

Example:

```
Country

BD

BD

BD

BD

BD
```

Because similar values are stored together,

they compress extremely well.

Benefits:

- Less storage
- Less disk reading
- Faster queries

---

# Massively Parallel Processing (MPP)

MPP means multiple machines process data simultaneously.

Instead of:

```
One Server

↓

Processes everything
```

Redshift uses:

```
Node 1

Node 2

Node 3

↓

All work together
```

---

# Example

Suppose:

```
300 million bookings
```

Stored as:

```
Node 1

100M

Node 2

100M

Node 3

100M
```

Query:

```sql
SELECT SUM(price)
FROM bookings;
```

Execution:

```
Node 1

SUM = 2B

Node 2

SUM = 3B

Node 3

SUM = 4B
```

Leader Node combines:

```
2B

+

3B

+

4B

=

9B
```

Instead of one machine scanning 300 million rows,

three machines scan 100 million rows each at the same time.

---

# How Everything Works Together

```
SQL Query

↓

Leader Node

↓

Execution Plan

↓

Compute Nodes

↓

Slices

↓

Columnar Storage

↓

Parallel Processing (MPP)

↓

Leader Node combines results

↓

Final Result
```

---

# Typical Use Cases

Redshift is commonly used for:

- Business Intelligence (BI)
- Revenue reporting
- Marketing analytics
- Customer behavior analysis
- Sales dashboards
- Historical trend analysis
- Data warehousing

---

# My Understanding

Think of Redshift like a company.

```
Leader Node

↓

Manager
```

```
Compute Nodes

↓

Employees
```

```
Slices

↓

Small teams inside each employee department
```

The manager receives work.

Employees divide the work into teams.

Each team works in parallel.

Finally, the manager collects all results and presents the final answer.

---

# Common Questions

## Is Redshift just PostgreSQL on AWS?

No.

Redshift is based on PostgreSQL, but its architecture and storage are heavily modified for analytics.

---

## Can PostgreSQL execute analytical queries?

Yes.

But Redshift is optimized to execute them much faster on very large datasets.

---

## Does the Leader Node store table data?

Mostly no.

User table data is stored on Compute Nodes.

Leader Node mainly stores metadata and coordinates query execution.

---

## Why is Redshift faster than PostgreSQL?

Because it combines:

- Columnar storage
- Compression
- Multiple Compute Nodes
- Parallel processing (MPP)

---

## Can applications directly use Redshift?

Technically yes, but it is not recommended.

Applications usually use PostgreSQL (or another OLTP database).

Redshift is mainly for analytics and reporting.

---

# Common Confusions

### Confusion 1

**Does every Compute Node store the entire table?**

No.

A table is distributed across Compute Nodes.

Each node stores only part of the table.

> You'll learn exactly how this works in the next topic: **Data Distribution**.

---

### Confusion 2

**If data is split across nodes, how do I get one result?**

Each Compute Node calculates a partial result.

The Leader Node combines all partial results into one final answer.

---

### Confusion 3

**Why doesn't Redshift use row storage like PostgreSQL?**

Analytics often need only a few columns.

Columnar storage avoids reading unnecessary columns, making queries much faster.

---

### Confusion 4

**Is MPP the same as multi-threading?**

No.

Multi-threading uses multiple threads on a single machine.

MPP uses multiple machines (nodes), each processing part of the data in parallel.

---

# Interview Questions

- What is Amazon Redshift?
- Why do companies use Redshift?
- Why is Redshift faster than PostgreSQL for analytics?
- What is a Leader Node?
- What is a Compute Node?
- What is a Slice?
- What is Columnar Storage?
- What is MPP?
- Explain how a query is executed in Redshift.

---

# Key Takeaways

- Redshift is a cloud data warehouse built for OLAP.
- It is optimized for analytics, not transactions.
- A Leader Node coordinates query execution.
- Compute Nodes store data and perform calculations.
- Slices enable parallel processing within each Compute Node.
- Columnar storage reads only the required columns.
- Compression reduces storage and disk I/O.
- MPP allows multiple Compute Nodes to process data simultaneously.
- Together, these features make Redshift extremely fast for analytical workloads.