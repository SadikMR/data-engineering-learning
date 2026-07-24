# Data Loading in Amazon Redshift

> **Goal**
>
> Understand how data is loaded into Redshift, why AWS recommends loading from Amazon S3, and why the `COPY` command is much faster than `INSERT`.

---

# Prerequisites

Before learning this topic, you should understand:

- Redshift Fundamentals
- Data Distribution
- Sort Keys

---

# Why do we need Data Loading?

A data warehouse does not create data.

It stores data produced by other systems.

For example:

- Applications
- PostgreSQL
- MySQL
- CSV files
- APIs
- Logs
- IoT devices

That data must be loaded into Redshift before it can be analyzed.

---

# Typical Data Pipeline

A common Redshift pipeline looks like this:

```
Application

↓

PostgreSQL

↓

ETL / ELT

↓

Amazon S3

↓

COPY

↓

Amazon Redshift

↓

Dashboards
Reports
Analytics
```

Each component has a different responsibility.

| Component | Responsibility |
|----------|----------------|
|Application|Creates data|
|PostgreSQL|Stores operational data|
|ETL / ELT|Extracts and transforms data|
|Amazon S3|Temporary storage for files|
|Redshift|Stores analytical data|

---

# Why not load directly into Redshift?

Imagine inserting one row at a time.

```sql
INSERT INTO bookings VALUES (...);

INSERT INTO bookings VALUES (...);

INSERT INTO bookings VALUES (...);
```

Now imagine doing this

```
100 million times
```

Very slow.

Redshift is optimized for loading **large batches**, not individual transactions.

---

# Why Amazon S3?

Amazon S3 acts as a staging area.

Instead of sending millions of individual INSERT statements,

we first upload a file.

```
bookings.csv
```

or

```
bookings.parquet
```

Then Redshift loads the entire file.

```
CSV

↓

S3

↓

COPY

↓

Redshift
```

This is much faster.

---

# What is the COPY Command?

`COPY` is Redshift's primary command for loading data.

Example:

```sql
COPY bookings
FROM 's3://company-data/bookings.csv'
IAM_ROLE 'arn:aws:iam::123456789012:role/MyRedshiftRole'
CSV
IGNOREHEADER 1;
```

You don't need to memorize the syntax now.

Just understand its purpose.

> COPY reads files from S3 and loads them efficiently into Redshift.

---

# Why is COPY Fast?

COPY takes advantage of Redshift's architecture.

Suppose your cluster has:

```
Node 1

Node 2

Node 3
```

Instead of one node reading the file,

all Compute Nodes read different parts of the data simultaneously.

```
S3

↓

Node 1

Node 2

Node 3

↓

Load in parallel
```

This uses MPP during data loading.

---

# COPY vs INSERT

### INSERT

```
Application

↓

One row

↓

Database

↓

Repeat
```

Good for OLTP systems.

---

### COPY

```
Large File

↓

S3

↓

Redshift

↓

Millions of rows loaded together
```

Good for OLAP systems.

---

# CSV vs Parquet

Redshift supports multiple file formats.

The two most common are:

- CSV
- Parquet

---

## CSV

Example

```
booking_id,customer_id,price

101,1,120

102,2,200
```

Advantages

- Easy to read
- Easy to generate
- Works almost everywhere

Disadvantages

- Larger files
- No compression by default
- Reads every column

---

## Parquet

Parquet is a columnar file format.

Advantages

- Compressed
- Smaller files
- Faster loading
- Reads only required columns

Because Redshift is also columnar,

Parquet fits naturally.

For most production ETL pipelines,

Parquet is preferred.

---

# Batch Loading

Redshift performs best when loading data in batches.

Instead of

```
1000 loads

100 rows each
```

prefer

```
1 load

100,000 rows
```

Fewer, larger loads are usually more efficient.

---

# Real-world Example

Travel company

Every night:

```
New bookings

↓

ETL Job

↓

bookings.parquet

↓

Amazon S3

↓

COPY

↓

Redshift
```

The business team starts work in the morning with fresh data already available for reporting.

---

# Common Questions

## Can I load data without S3?

Yes.

But S3 is the recommended approach because it allows Redshift to load data efficiently and in parallel.

---

## Can COPY load multiple files?

Yes.

It can load many files from an S3 location.

This is common in production systems.

---

## Can COPY load compressed files?

Yes.

Redshift supports several compressed formats.

Compression reduces storage and speeds up data transfer.

---

## Does COPY replace ETL?

No.

ETL prepares the data.

COPY loads the prepared data into Redshift.

---

# Common Confusions

## Is S3 a database?

No.

S3 is object storage.

It stores files, not tables.

---

## Why not upload directly from PostgreSQL?

Redshift is optimized to load files efficiently.

Exporting data to files (often Parquet) and then using COPY is generally faster for large datasets.

---

## Does COPY transform the data?

No.

COPY mainly loads data.

Any required transformations are usually done before loading (ETL) or after loading (ELT), depending on the pipeline design.

---

# My Understanding

Think of moving furniture into a house.

### INSERT

Carry one chair at a time.

Many trips.

Slow.

---

### COPY

Load everything into a truck.

Drive once.

Unload everything.

Much faster.

COPY is the truck.

---

# Key Takeaways

- Data must be loaded into Redshift before it can be analyzed.
- The common pipeline is:
  - Source System → ETL/ELT → Amazon S3 → COPY → Redshift
- `COPY` is Redshift's preferred bulk-loading method.
- COPY is faster than INSERT because it loads data in parallel across Compute Nodes.
- Amazon S3 is commonly used as the staging area for data files.
- CSV is simple and widely supported.
- Parquet is usually the better choice for analytical workloads because it is compressed and columnar.
- Batch loading is more efficient than many small loads.