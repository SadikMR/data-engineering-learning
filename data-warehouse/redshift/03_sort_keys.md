# Sort Keys in Amazon Redshift

> **Goal**
>
> Understand what a Sort Key is, why it improves query performance, and how Redshift skips unnecessary data during scans.

---

# Prerequisites

Before learning Sort Keys, you should understand:

- Redshift Fundamentals
- Data Distribution
- Columnar Storage

---

# Why do we need Sort Keys?

Imagine a `bookings` table with:

```
500 million rows
```

You execute:

```sql
SELECT *
FROM bookings
WHERE booking_date = '2025-01-15';
```

### Question

How should Redshift find those rows?

Option 1:

Read all 500 million rows.

Very slow.

Option 2:

Skip the rows that cannot match.

Much faster.

Sort Keys make Option 2 possible.

---

# What is a Sort Key?

A **Sort Key** tells Redshift how to physically organize rows inside a table.

Example:

```sql
CREATE TABLE bookings (
    booking_id BIGINT,
    booking_date DATE,
    customer_id BIGINT,
    price DECIMAL(10,2)
)
SORTKEY (booking_date);
```

This means Redshift stores rows ordered by `booking_date`.

Example:

```
2025-01-01
2025-01-01
2025-01-02
2025-01-03
2025-01-03
2025-01-04
...
```

---

# Why is sorting useful?

Suppose you search for:

```sql
WHERE booking_date = '2025-01-03'
```

Because the rows are stored together, Redshift can jump directly to the relevant section instead of scanning the whole table.

Without sorting:

```
2025-01-03
2025-01-01
2025-01-10
2025-01-02
2025-01-03
2025-01-05
...
```

The matching rows are scattered everywhere.

Redshift has to scan much more data.

---

# Zone Maps

This is the main reason Sort Keys improve performance.

Redshift stores data in blocks.

For each block, it records:

- Minimum value
- Maximum value

Example:

| Block | Min Date | Max Date |
|------|-----------|-----------|
|1|2025-01-01|2025-01-07|
|2|2025-01-08|2025-01-14|
|3|2025-01-15|2025-01-21|
|4|2025-01-22|2025-01-28|

These min/max values are called **Zone Maps**.

---

# How Zone Maps Work

Suppose we execute:

```sql
SELECT *
FROM bookings
WHERE booking_date = '2025-01-18';
```

Redshift checks the Zone Maps first.

```
Block 1

2025-01-01 → 2025-01-07

Skip
```

```
Block 2

2025-01-08 → 2025-01-14

Skip
```

```
Block 3

2025-01-15 → 2025-01-21

Read
```

```
Block 4

2025-01-22 → 2025-01-28

Skip
```

Only one block needs to be read.

This is much faster than scanning every block.

---

# Block Pruning

Skipping unnecessary blocks is called **Block Pruning**.

Instead of reading:

```
Block 1
Block 2
Block 3
Block 4
```

Redshift reads only:

```
Block 3
```

Less disk I/O means faster queries.

---

# Choosing a Sort Key

Choose a column that is frequently used in:

- `WHERE`
- `BETWEEN`
- Range filters

Good examples:

```sql
WHERE booking_date >= ...
```

```sql
WHERE created_at BETWEEN ...
```

```sql
WHERE event_time > ...
```

These queries benefit greatly from Sort Keys.

---

# Poor Sort Key Choices

Suppose you choose:

```text
customer_name
```

But most queries filter by:

```text
booking_date
```

The Sort Key provides little benefit because it doesn't match your query pattern.

---

# Compound Sort Key

A Compound Sort Key sorts by multiple columns in order.

Example:

```sql
SORTKEY (country, booking_date)
```

Rows are sorted:

1. By `country`
2. Then by `booking_date`

Example:

```
BD
    2025-01-01
    2025-01-02
    2025-01-03

IN
    2025-01-01
    2025-01-02

US
    2025-01-01
```

This works best when queries filter by the first column.

Example:

```sql
WHERE country = 'BD'
```

or

```sql
WHERE country = 'BD'
AND booking_date >= '2025-01-01'
```

---

# Interleaved Sort Key

An Interleaved Sort Key gives equal importance to multiple columns.

Unlike Compound, no column has priority.

Example:

```sql
SORTKEY (country, booking_date)
```

can efficiently support:

```sql
WHERE country = 'BD'
```

and

```sql
WHERE booking_date = '2025-01-15'
```

However:

- It is more expensive to maintain.
- AWS generally recommends **Compound Sort Keys** for most workloads.

Unless you have a specific need, prefer Compound.

---

# Sort Key vs DISTKEY

This is a common confusion.

| DISTKEY | SORTKEY |
|----------|----------|
|Decides **where** rows are stored.|Decides **how** rows are ordered inside each Compute Node.|
|Improves JOIN performance.|Improves filtering and scanning performance.|

Simple way to remember:

- **DISTKEY → Which Compute Node?**
- **SORTKEY → Where inside that Compute Node?**

---

# Real-world Example

Suppose most reports are:

```sql
SELECT SUM(price)
FROM bookings
WHERE booking_date
BETWEEN '2025-01-01'
AND '2025-01-31';
```

A good design is:

```text
DISTKEY(customer_id)
SORTKEY(booking_date)
```

Why?

- `DISTKEY` helps joins with the `customers` table.
- `SORTKEY` helps quickly find January bookings.

Each feature solves a different problem.

---

# Common Confusions

## Does a Sort Key create an index?

No.

A Sort Key is **not** a B-tree index like PostgreSQL.

It improves scans by organizing data and using Zone Maps.

---

## Does a Sort Key make every query faster?

No.

It mainly helps queries that filter or scan using the Sort Key column.

---

## Should every table have a Sort Key?

Usually yes for large analytical tables.

Small lookup tables often gain little benefit.

---

## Can I sort by many columns?

Yes.

But adding too many columns can reduce effectiveness.

Choose columns based on your query patterns.

---

# My Understanding

Imagine a library.

Without sorting:

Books are placed randomly.

Finding a book takes a long time.

With sorting:

Books are arranged by category and title.

You can immediately go to the correct shelf.

A Sort Key works the same way.

It organizes table data so Redshift reads only the sections that matter.

---

# Key Takeaways

- A Sort Key defines how rows are stored inside a table.
- It improves query performance by reducing the amount of data scanned.
- Redshift uses **Zone Maps** (minimum and maximum values) to identify which data blocks might contain matching rows.
- **Block Pruning** skips blocks that cannot satisfy the query.
- Choose Sort Keys based on columns commonly used in `WHERE` clauses and range filters.
- **Compound Sort Keys** are the default and recommended choice for most workloads.
- **DISTKEY** and **SORTKEY** solve different performance problems:
  - `DISTKEY` improves joins.
  - `SORTKEY` improves scans.