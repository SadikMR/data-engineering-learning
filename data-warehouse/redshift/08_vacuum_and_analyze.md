# Redshift Maintenance

> **Goal**
>
> Understand why Redshift requires maintenance, what `VACUUM` and `ANALYZE` do, and how modern Redshift automates much of this work.

---

# Prerequisites

Before reading this, you should understand:

- Table Design
- Query Processing
- Performance Optimization

---

# Why Does Redshift Need Maintenance?

Data in a data warehouse is not static.

Every day:

- New data is loaded
- Existing data may be updated
- Old data may be deleted

Over time, this can affect query performance.

Maintenance helps Redshift keep data organized and make better decisions when executing queries.

The two most important maintenance operations are:

- VACUUM
- ANALYZE

---

# VACUUM

## Why do we need VACUUM?

Imagine a table:

```
Booking 1
Booking 2
Booking 3
Booking 4
Booking 5
```

Now suppose Booking 2 and Booking 4 are deleted.

```
Booking 1

(empty)

Booking 3

(empty)

Booking 5
```

The empty space still exists.

As more updates and deletes happen, the table becomes fragmented.

Scanning fragmented data is less efficient.

---

## What does VACUUM do?

VACUUM reorganizes table storage.

It:

- Removes space left by deleted rows
- Restores sort order
- Makes scanning more efficient

Think of it as cleaning and reorganizing a warehouse after products have been moved.

---

## Does VACUUM change my data?

No.

It reorganizes how data is stored.

The actual rows remain the same.

---

# ANALYZE

## Why do we need ANALYZE?

When Redshift plans a query, it estimates things like:

- How many rows match a filter?
- Which join strategy is best?
- Which table should be scanned first?

To make good decisions, it needs statistics about the data.

---

## What statistics?

Examples:

- Number of rows
- Number of distinct values
- Distribution of values
- Percentage of NULL values

These statistics help the query planner choose an efficient execution plan.

---

## What does ANALYZE do?

ANALYZE updates those statistics.

After large data loads or significant data changes, updated statistics help Redshift generate better query plans.

---

# Example

Suppose yesterday a table had:

```
1 million rows
```

Today you load:

```
20 million new rows
```

If Redshift still thinks the table has only 1 million rows, it may choose an inefficient execution plan.

Running ANALYZE updates its understanding of the table.

---

# VACUUM vs ANALYZE

| Operation | Purpose |
|-----------|---------|
| VACUUM | Reorganizes table storage and restores sort order |
| ANALYZE | Updates table statistics used by the query planner |

A simple way to remember them:

- **VACUUM cleans the table.**
- **ANALYZE informs the planner.**

---

# Automatic Maintenance

Modern Amazon Redshift performs many maintenance tasks automatically.

Examples include:

- Automatic VACUUM
- Automatic ANALYZE

In many workloads, you rarely need to run these commands manually.

However, it's still important to understand what they do, because:

- You may encounter older clusters.
- Some workloads benefit from manual intervention.
- Interview questions often cover these concepts.

---

# When Might Manual Maintenance Be Needed?

Examples:

- A very large batch of updates or deletes
- Significant changes to data distribution
- Performance issues after heavy data modification
- Troubleshooting a poorly performing table

Always investigate before running maintenance commands unnecessarily.

---

# Best Practices

- Load data in batches rather than many small updates.
- Let automatic maintenance handle routine work when possible.
- Monitor query performance instead of running maintenance on a schedule without reason.
- Keep table statistics up to date.

---

# Common Questions

## Should I run VACUUM after every COPY?

Usually no.

COPY appends new data efficiently.

VACUUM is more relevant after many updates or deletes.

---

## Should I run ANALYZE after every load?

Modern Redshift often updates statistics automatically.

Manual ANALYZE is mainly needed when automatic maintenance hasn't yet refreshed statistics or during troubleshooting.

---

## Which is more important?

They solve different problems.

- VACUUM improves physical storage.
- ANALYZE improves query planning.

---

# Common Confusions

## Does VACUUM make queries faster?

Not directly.

It improves the physical organization of data, which can reduce scan costs.

---

## Does ANALYZE change the data?

No.

It updates metadata (statistics), not the table contents.

---

## Does modern Redshift still require lots of manual maintenance?

Generally no.

Automatic maintenance handles many routine tasks.

Your role is usually to monitor performance and understand when manual action is justified.

---

# My Understanding

Imagine a warehouse.

**VACUUM**

Workers reorganize shelves and remove empty boxes.

The warehouse becomes easier to navigate.

---

**ANALYZE**

The warehouse manager updates the inventory system.

Now everyone knows:

- how many items exist
- where they are
- how they are distributed

The next delivery or search can be planned efficiently.

---

# Key Takeaways

- Maintenance helps keep Redshift performing well over time.
- VACUUM reorganizes table storage and restores sort order.
- ANALYZE updates statistics used by the query planner.
- VACUUM changes storage layout, not data.
- ANALYZE changes metadata, not data.
- Modern Redshift performs much of this maintenance automatically.
- Understanding these operations is still important for troubleshooting and interviews.