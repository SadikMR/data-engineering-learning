# Performance Optimization in Amazon Redshift

> **Goal**
>
> Learn the common techniques used to make Redshift queries faster and understand why some queries perform better than others.

---

# Prerequisites

Before reading this, you should understand:

- Redshift Fundamentals
- Data Distribution
- Sort Keys
- Data Loading
- Query Processing
- Table Design

---

# What Determines Query Performance?

When a query is slow, it's usually because Redshift has to:

- Read too much data
- Move too much data between Compute Nodes
- Perform expensive joins
- Scan unnecessary columns
- Process more rows than needed

Performance optimization is about reducing these costs.

---

# 1. Read Only What You Need

Consider these two queries.

Good:

```sql
SELECT price
FROM bookings;
```

Bad:

```sql
SELECT *
FROM bookings;
```

Why?

Redshift is a **columnar database**.

If you request only `price`, Redshift reads only the `price` column.

If you use `SELECT *`, it must read every column, even if most of them are unused.

**Best Practice**

Select only the columns your query actually needs.

---

# 2. Filter Early

Good:

```sql
SELECT customer_id, price
FROM bookings
WHERE booking_date >= '2025-01-01';
```

Instead of reading every row, Redshift can use the `SORTKEY` and Zone Maps to skip blocks that don't match the date filter.

Filtering early reduces the amount of data that flows through the rest of the query.

---

# 3. Use an Appropriate SORTKEY

Suppose most reports filter by date.

Good table design:

```text
SORTKEY(booking_date)
```

Now queries like:

```sql
WHERE booking_date >= '2025-01-01'
```

can skip large parts of the table.

Poor choice:

```text
SORTKEY(customer_name)
```

If your queries rarely filter by customer name, the sort key provides little benefit.

---

# 4. Minimize Data Movement

Suppose you run:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

If both tables use:

```text
DISTKEY(customer_id)
```

the join can often happen locally on each Compute Node.

If not, Redshift may need to redistribute data across the cluster before joining, which is much slower.

**Best Practice**

Use the same `DISTKEY` on large tables that are frequently joined.

---

# 5. Avoid Data Skew

Imagine three Compute Nodes.

Good distribution:

```text
Node 1 → 10 million rows
Node 2 → 10 million rows
Node 3 → 10 million rows
```

Bad distribution:

```text
Node 1 → 28 million rows
Node 2 → 1 million rows
Node 3 → 1 million rows
```

The slowest node determines the overall query time.

Choose a `DISTKEY` with many distinct values so work is distributed evenly.

---

# 6. Join Smaller Datasets

Instead of:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

filter first:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id
WHERE b.booking_date >= '2025-01-01';
```

Fewer rows enter the join, so less work is required.

---

# 7. Use Appropriate Data Types

Good:

```text
DATE
INTEGER
BIGINT
DECIMAL
```

Avoid storing everything as:

```text
VARCHAR
```

Proper data types:

- reduce storage
- improve compression
- improve scan performance

---

# 8. Prefer Bulk Loads

Good:

```text
1 COPY

↓

10 million rows
```

Less efficient:

```text
10 million INSERT statements
```

Redshift is optimized for loading large batches of data using `COPY`.

---

# 9. Understand EXPLAIN

Before running a query, you can inspect the execution plan.

```sql
EXPLAIN

SELECT *
FROM bookings
WHERE booking_date >= '2025-01-01';
```

Use `EXPLAIN` to answer questions like:

- Which tables are scanned?
- Are joins required?
- Is data movement occurring?
- Which operations are likely to be expensive?

You don't need to memorize every plan node. Learn to identify obvious inefficiencies.

---

# 10. Reduce Expensive Joins

Generally:

Good:

- INNER JOIN
- LEFT JOIN (when necessary)

Be cautious with:

```sql
CROSS JOIN
```

A cross join returns every combination of rows.

Example:

```
1,000 customers

×

5,000 bookings

=

5,000,000 rows
```

Only use it when that behavior is intentional.

---

# Example

Suppose this query is slow:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id
WHERE booking_date >= '2025-01-01';
```

Checklist:

- Is `customer_id` the `DISTKEY`?
- Is `booking_date` the `SORTKEY`?
- Are only required columns selected?
- Can the filter be applied before the join?
- Is data movement occurring?

Often, one or more of these explains the slowdown.

---

# Performance Checklist

When a query is slow, ask:

- Am I using `SELECT *` unnecessarily?
- Can I filter earlier?
- Does the table have a suitable `SORTKEY`?
- Does the join use an appropriate `DISTKEY`?
- Is data movement happening?
- Are rows evenly distributed?
- Am I reading only the columns I need?
- Are my data types appropriate?

---

# Common Mistakes

## Selecting every column

```sql
SELECT *
```

Often reads much more data than necessary.

---

## Ignoring SORTKEY

Without a useful sort key, Redshift may scan far more blocks.

---

## Poor DISTKEY choice

A poor distribution key can cause unnecessary data movement or skew.

---

## Using many small INSERTs

Bulk loading with `COPY` is much more efficient.

---

## Designing tables without considering query patterns

Table design should reflect how the data is queried, not just how it's stored.

---

# My Understanding

Imagine a library.

A slow search happens when you:

- walk every aisle
- open every book
- carry books between rooms
- read every page

A fast search happens when:

- you know the correct shelf
- you skip irrelevant sections
- each librarian searches a different area
- nobody carries books unnecessarily

Redshift optimization follows the same principles:

- Read less data.
- Move less data.
- Process data in parallel.
- Organize data to match query patterns.

---

# Key Takeaways

- Read only the columns you need.
- Filter data as early as possible.
- Use `SORTKEY` for common filtering columns.
- Use `DISTKEY` to reduce data movement during joins.
- Avoid data skew by choosing well-distributed keys.
- Prefer `COPY` over many `INSERT` statements.
- Use appropriate data types.
- Use `EXPLAIN` to understand how Redshift plans to execute a query.
- Most performance problems come from reading or moving more data than necessary.