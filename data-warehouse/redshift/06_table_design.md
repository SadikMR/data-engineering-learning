# Table Design in Amazon Redshift

> **Goal**
>
> Learn how to design Redshift tables for good query performance by choosing appropriate data types, Distribution Styles, DISTKEYs, and SORTKEYs.

---

# Prerequisites

Before reading this, you should understand:

- Redshift Fundamentals
- Data Distribution
- Sort Keys
- Query Processing

---

# Why is Table Design Important?

In PostgreSQL, performance often depends on indexes.

In Redshift, performance depends heavily on **table design**.

A well-designed table can make queries much faster without changing the SQL.

Table design mainly answers four questions:

1. Which data type should I use?
2. How should data be distributed?
3. Should I use a DISTKEY?
4. Should I use a SORTKEY?

---

# 1. Choose Appropriate Data Types

Always use the smallest data type that can store your data correctly.

Example:

Instead of:

```sql
price FLOAT
```

prefer:

```sql
price DECIMAL(10,2)
```

Instead of:

```sql
booking_date VARCHAR(20)
```

prefer:

```sql
booking_date DATE
```

Benefits:

- Less storage
- Better compression
- Faster queries

---

# Common Data Types

| Data | Recommended Type |
|------|------------------|
| ID | BIGINT / INTEGER |
| Price | DECIMAL |
| Date | DATE |
| Timestamp | TIMESTAMP |
| Name | VARCHAR |
| Status | VARCHAR |

---

# 2. Choose the Right Distribution Style

Distribution decides **where rows are stored**.

Choose based on how the table is used.

### AUTO

Good default.

Use when you're unsure.

---

### EVEN

Good when:

- Few joins
- Mostly full table scans
- No obvious join column

---

### KEY

Good when:

- Large tables
- Frequent joins
- Common join column

Example:

```
bookings

JOIN

customers

ON customer_id
```

Using:

```text
DISTKEY(customer_id)
```

reduces Data Movement.

---

### ALL

Good for:

Small lookup tables.

Examples:

- countries
- currencies
- booking_status

Avoid using ALL for large tables.

---

# 3. Choosing a DISTKEY

A DISTKEY should:

- Be used in JOIN conditions
- Have many unique values
- Distribute rows evenly

Good examples:

```
customer_id
```

```
hotel_id
```

```
product_id
```

Poor examples:

```
status
```

Only a few values.

Can create Data Skew.

---

# Example

Good:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

Use:

```text
DISTKEY(customer_id)
```

Both tables store matching customers on the same Compute Node.

---

# 4. Choosing a SORTKEY

A SORTKEY should match your filtering pattern.

Example:

Most queries:

```sql
WHERE booking_date >= ...
```

Choose:

```text
SORTKEY(booking_date)
```

Now Redshift can use Zone Maps to skip unnecessary blocks.

---

Poor example:

Most queries filter by:

```text
booking_date
```

But the table uses:

```text
SORTKEY(customer_name)
```

Very little benefit.

---

# DISTKEY and SORTKEY Together

Many beginners think they should be the same column.

Not necessarily.

Example:

```sql
Bookings
```

Frequent JOIN:

```text
customer_id
```

Frequent filter:

```text
booking_date
```

A good design is:

```text
DISTKEY(customer_id)

SORTKEY(booking_date)
```

Each solves a different problem.

---

# Compression

Redshift compresses column data automatically.

Compression:

- Saves storage
- Reduces disk I/O
- Improves scan performance

For most workloads, let Redshift choose the encoding automatically.

Manual tuning is usually unnecessary unless you have a specific reason.

---

# Fact Tables and Dimension Tables

Redshift commonly stores data using a star schema.

### Fact Table

Contains measurable events.

Example:

```
bookings
```

Columns:

- booking_id
- customer_id
- hotel_id
- booking_date
- price

Usually:

- Large
- Millions of rows

---

### Dimension Table

Contains descriptive information.

Example:

```
customers
```

Columns:

- customer_id
- customer_name
- country

Usually:

- Smaller
- Joined with fact tables

---

Typical design:

```
customers

↓

Dimension
```

```
bookings

↓

Fact
```

Joined using:

```
customer_id
```

---

# Example Table Design

Bookings

```text
Distribution

KEY(customer_id)
```

```text
Sort

booking_date
```

Customers

```text
Distribution

KEY(customer_id)
```

```text
Sort

customer_id
```

Countries

```text
Distribution

ALL
```

This design supports:

- Fast joins
- Fast date filtering
- Minimal Data Movement

---

# Design Checklist

Before creating a table, ask yourself:

### How large is the table?

Large tables need careful design.

---

### Which tables does it join with?

If joins are frequent,

consider a DISTKEY.

---

### Which columns appear in WHERE clauses?

Those are good SORTKEY candidates.

---

### Is this a small lookup table?

Consider ALL Distribution.

---

### Is there an obvious join column?

If yes,

consider KEY Distribution.

---

# Common Mistakes

## Choosing DISTKEY randomly

DISTKEY should match join patterns,

not random columns.

---

## Choosing SORTKEY randomly

SORTKEY should match filtering patterns.

---

## Using ALL on huge tables

Huge waste of storage.

---

## Using VARCHAR for everything

Use proper data types.

They compress better.

---

## Ignoring query patterns

Design the table based on how it will be queried,

not how it looks.

---

# My Understanding

Think of designing a warehouse.

Before placing products, you decide:

- Which shelf?
- Which aisle?
- Which room?

Good organization means workers find products quickly.

Poor organization means workers waste time searching.

Table design works the same way.

You organize data so Redshift can find it efficiently.

---

# Key Takeaways

- Good table design is one of the biggest factors affecting Redshift performance.
- Choose appropriate data types to reduce storage and improve compression.
- Select the Distribution Style based on how tables are joined.
- Use a DISTKEY for frequently joined, well-distributed columns.
- Use a SORTKEY for columns commonly used in filters and range queries.
- DISTKEY and SORTKEY solve different problems and often use different columns.
- Small lookup tables are good candidates for ALL Distribution.
- Design tables based on actual query patterns, not assumptions.