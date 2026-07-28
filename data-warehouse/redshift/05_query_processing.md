# Query Processing in Amazon Redshift

> **Goal**
>
> Understand what happens after you execute a SQL query in Redshift and how Redshift uses its architecture to execute the query efficiently.

---

# Prerequisites

Before reading this, you should know:

- Redshift Fundamentals
- Data Distribution
- Sort Keys
- Data Loading

---

# What happens when I execute a SQL query?

Suppose you execute:

```sql
SELECT SUM(price)
FROM bookings
WHERE booking_date >= '2025-01-01';
```

To you, it's just one SQL query.

Inside Redshift, several steps happen before you receive the answer.

---

# Query Execution Flow

```
SQL Query

↓

Leader Node

↓

Query Planning

↓

Compute Nodes

↓

Parallel Processing

↓

Partial Results

↓

Leader Node

↓

Final Result
```

Let's understand each step.

---

# Step 1 — Leader Node Receives the Query

Everything starts with the Leader Node.

```
Client

↓

Leader Node
```

The Leader Node is responsible for coordinating the entire query.

It does **not** execute the heavy work itself.

---

# Step 2 — Query Planning

The Leader Node analyzes the SQL.

It decides questions like:

- Which tables are needed?
- Which Compute Nodes contain the data?
- Which blocks should be read?
- Can some blocks be skipped?
- Is data movement required?
- How should joins be executed?

This is called the **Query Plan**.

Think of it as creating a roadmap before starting the work.

---

# Step 3 — Send Work to Compute Nodes

The Leader Node sends instructions to Compute Nodes.

Example:

```
Node 1

Read rows 1–100M
```

```
Node 2

Read rows 101M–200M
```

```
Node 3

Read rows 201M–300M
```

Every Compute Node works independently.

---

# Step 4 — Read Only Required Data

Suppose the query is

```sql
SELECT SUM(price)
FROM bookings
WHERE booking_date >= '2025-01-01';
```

Redshift uses:

- Columnar Storage
- Sort Keys
- Zone Maps

Instead of reading the whole table, it reads:

- only the `price` column
- only the blocks that match the date filter

This greatly reduces disk I/O.

---

# Step 5 — Parallel Processing

Each Compute Node processes its own data.

Example

```
Node 1

SUM(price)

=

2.1M
```

```
Node 2

SUM(price)

=

3.4M
```

```
Node 3

SUM(price)

=

1.8M
```

All Compute Nodes work at the same time.

This is the MPP architecture in action.

---

# Step 6 — Join Processing

Suppose the query is

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

Redshift checks whether matching rows are already on the same Compute Node.

If yes:

```
Local JOIN
```

Fast.

If no:

```
Data Movement

↓

JOIN
```

Slower.

This is why choosing the correct `DISTKEY` matters.

---

# Step 7 — Aggregation

Many analytical queries perform aggregations.

Examples:

```sql
SUM()
```

```sql
COUNT()
```

```sql
AVG()
```

```sql
GROUP BY
```

Each Compute Node calculates its own partial result.

Example

```
Node 1

COUNT = 100
```

```
Node 2

COUNT = 120
```

```
Node 3

COUNT = 80
```

The Leader Node combines them.

```
100

+

120

+

80

=

300
```

---

# Step 8 — Return the Result

After all Compute Nodes finish,

the Leader Node collects the results and returns the final answer.

```
Leader Node

↓

Client
```

Your SQL query is complete.

---

# Where does performance come from?

Redshift is fast because several optimizations work together.

| Feature | Benefit |
|---------|----------|
|Columnar Storage|Reads only required columns|
|Sort Key|Skips unnecessary blocks|
|MPP|Many Compute Nodes work simultaneously|
|DISTKEY|Reduces data movement during joins|
|Compression|Reads less data from disk|

No single feature makes Redshift fast.

The combination does.

---

# What is EXPLAIN?

Before running a query, Redshift can show how it plans to execute it.

Example:

```sql
EXPLAIN

SELECT *
FROM bookings
WHERE booking_date >= '2025-01-01';
```

`EXPLAIN` does **not** execute the query.

It only shows the execution plan.

Developers use it to understand:

- join strategy
- scan operations
- estimated work
- possible performance issues

You don't need to learn execution plan details yet.

Just know why `EXPLAIN` exists.

---

# Real-world Example

Suppose a business analyst runs:

```sql
SELECT country,
       SUM(price)
FROM bookings
WHERE booking_date >= '2025-01-01'
GROUP BY country;
```

Internally Redshift:

1. Leader Node receives the query.
2. Creates an execution plan.
3. Compute Nodes scan only the required data.
4. Each Compute Node calculates partial revenue.
5. Leader Node combines all partial results.
6. Final report is returned.

Everything happens automatically.

---

# Common Questions

## Does the Leader Node execute queries?

No.

It coordinates the work.

Compute Nodes perform the heavy processing.

---

## Does every Compute Node process the whole table?

No.

Each Compute Node processes only the data it stores.

---

## Why does Redshift split the work?

To use multiple machines simultaneously.

This is much faster than using one machine.

---

## Does every query require Data Movement?

No.

If related data is already colocated using a good `DISTKEY`, joins can happen locally.

---

## Is EXPLAIN used to optimize queries?

Not directly.

It helps developers understand how Redshift plans to execute a query so they can improve table design or SQL if needed.

---

# My Understanding

Imagine a construction project.

```
Leader Node

↓

Project Manager
```

The manager:

- reads the blueprint
- assigns work
- coordinates teams
- collects progress

Workers:

```
Compute Nodes
```

Each worker builds part of the project.

When everyone finishes,

the manager combines everything into the final building.

That is exactly how Redshift executes queries.

---

# Key Takeaways

- The Leader Node receives every SQL query.
- It creates a query execution plan.
- Compute Nodes execute the work in parallel.
- Columnar Storage and Sort Keys reduce the amount of data read.
- `DISTKEY` helps avoid expensive Data Movement during joins.
- Each Compute Node produces partial results.
- The Leader Node combines those results and returns the final answer.
- `EXPLAIN` shows how Redshift plans to execute a query without actually running it.