# Monitoring & Troubleshooting in Amazon Redshift

> **Goal**
>
> Learn how to monitor a Redshift cluster, identify slow queries, and understand the system tables used for troubleshooting.

---

# Prerequisites

Before reading this, you should understand:

- Query Processing
- Performance Optimization
- Maintenance

---

# Why Monitor Redshift?

Even a well-designed cluster can become slow.

Possible reasons include:

- A poorly written query
- Large table scans
- Data movement
- Data skew
- Outdated statistics
- Too many concurrent queries

Monitoring helps answer:

- Which query is slow?
- Why is it slow?
- Is the cluster healthy?

---

# What Can You Monitor?

You can monitor:

- Running queries
- Completed queries
- Query execution time
- Table statistics
- Storage usage
- Data distribution
- Disk usage
- Workload

---

# System Tables

Redshift stores diagnostic information in system tables and views.

The three prefixes you'll see most often are:

| Prefix | Purpose |
|---------|---------|
| STL_ | Historical logs |
| SVL_ | Historical views with additional details |
| SVV_ | Current metadata and cluster information |

You do **not** need to memorize every table.

Just know what each family is used for.

---

# STL Tables

Think of STL as **logs**.

Examples:

- Query history
- Load history
- Error history

Typical question:

> What happened yesterday?

STL tables help answer that.

---

# SVL Views

SVL provides more detailed execution information.

Examples:

- Query execution steps
- Scan information
- Join information
- Data movement

Typical question:

> Why was this query slow?

SVL helps explain the execution.

---

# SVV Views

SVV shows the current state of the cluster.

Examples:

- Table information
- Column information
- Disk usage
- Distribution style
- Sort keys

Typical question:

> How is this table configured?

SVV provides the answer.

---

# Finding Slow Queries

One of the first things you'll check is:

- Which query took the longest?

Example:

```sql
SELECT *
FROM stl_query;
```

This contains information such as:

- Query ID
- Start time
- End time
- Execution duration

From there, you can investigate further.

---

# Using EXPLAIN

Suppose a query is slow.

Instead of running it repeatedly,

inspect the execution plan.

```sql
EXPLAIN

SELECT ...
```

Look for signs such as:

- Large table scans
- Data movement
- Expensive joins

EXPLAIN shows **how** Redshift plans to execute the query.

---

# Common Performance Problems

## Large Table Scans

Problem:

Reading an entire table.

Possible causes:

- Missing filter
- Poor SORTKEY
- Using `SELECT *`

---

## Data Movement

Problem:

Rows are transferred between Compute Nodes before a join.

Possible causes:

- Poor DISTKEY
- Different distribution styles

---

## Data Skew

Problem:

One Compute Node has much more work than the others.

Possible cause:

A DISTKEY with low cardinality.

---

## Outdated Statistics

Problem:

The query planner makes poor decisions.

Solution:

Update statistics (ANALYZE).

---

## Too Many Concurrent Queries

Problem:

Many users run heavy queries simultaneously.

Result:

Queries wait for resources.

---

# Troubleshooting Checklist

When a query is slow, ask:

1. Is it scanning too much data?
2. Does it use `SELECT *`?
3. Does it filter early?
4. Is the SORTKEY appropriate?
5. Is data movement occurring?
6. Is the DISTKEY appropriate?
7. Is there data skew?
8. Are table statistics current?
9. Is the cluster busy?

Following this order usually identifies the root cause.

---

# Example Investigation

A dashboard suddenly becomes slow.

Investigation:

```
Dashboard

↓

Find slow query

↓

EXPLAIN

↓

Large scan found

↓

No date filter

↓

Add WHERE clause

↓

Query becomes much faster
```

Another example:

```
Slow JOIN

↓

EXPLAIN

↓

Data Movement detected

↓

Change DISTKEY

↓

JOIN becomes local

↓

Performance improves
```

---

# Best Practices

- Monitor slow queries regularly.
- Review execution plans with `EXPLAIN`.
- Avoid unnecessary full-table scans.
- Keep statistics current.
- Watch for data skew.
- Design tables based on actual query patterns.

---

# Common Questions

## Do I need to memorize all STL/SVL/SVV tables?

No.

Understand what each family is for.

You can look up specific tables when needed.

---

## Is EXPLAIN enough to solve every problem?

No.

It explains the execution plan, but you also need to understand your table design and query patterns.

---

## What causes most slow queries?

Usually one or more of these:

- Reading too much data
- Data movement
- Poor table design
- Missing filters
- Inefficient SQL

---

# Common Confusions

## Are STL, SVL, and SVV user tables?

No.

They are system tables and views provided by Redshift.

---

## Does every slow query mean Redshift is slow?

No.

Often the SQL or table design is the real issue.

---

# My Understanding

Imagine managing a factory.

If production slows down, you don't immediately buy new machines.

You first ask:

- Which machine is slow?
- Which worker is waiting?
- Where is the bottleneck?

Redshift monitoring works the same way.

Before changing the cluster, identify **where** the slowdown occurs.

---

# Key Takeaways

- Monitoring helps identify performance bottlenecks.
- `STL_` stores historical logs.
- `SVL_` provides detailed execution information.
- `SVV_` shows current cluster metadata.
- `EXPLAIN` helps you understand execution plans.
- Most performance issues involve excessive scanning, data movement, poor table design, or outdated statistics.
- Troubleshoot systematically instead of guessing.