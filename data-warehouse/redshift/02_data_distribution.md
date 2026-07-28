# Data Distribution in Amazon Redshift

> **Goal**
>
> Understand **how Redshift stores data across multiple Compute Nodes**, why data distribution is important, and how it affects query performance.

---

# Prerequisites

Before learning Data Distribution, you should understand:

- Redshift Fundamentals
- Leader Node
- Compute Nodes
- Slices
- MPP (Massively Parallel Processing)

---

# Why do we need Data Distribution?

Imagine you have a Redshift cluster with **3 Compute Nodes**.

```
             Leader Node
                  │
      ┌───────────┼───────────┐
      │           │           │
      ▼           ▼           ▼
   Compute 1   Compute 2   Compute 3
```

Now suppose you create a table:

```text
bookings
```

with

```
300 million rows
```

### Question

Where should Redshift store these rows?

Option 1

```
Compute 1

300 million rows

Compute 2

Nothing

Compute 3

Nothing
```

Is this good?

No.

Only one Compute Node would do all the work while the others stay idle.

This wastes the power of MPP.

---

Option 2

```
Compute 1

100 million rows

Compute 2

100 million rows

Compute 3

100 million rows
```

Now all Compute Nodes can work at the same time.

This is much faster.

---

This is exactly why **Data Distribution** exists.

Its purpose is to spread table data across Compute Nodes so they can process queries in parallel.

---

# What is Data Distribution?

**Data Distribution** is the process of deciding:

> **Which rows should be stored on which Compute Node?**

Redshift does not randomly place data.

It follows a **Distribution Style**.

---

# Simple Definition

> Data Distribution determines how the rows of a table are divided across Compute Nodes.

---

# Why is it important?

Good distribution means:

- Better parallel processing
- Faster joins
- Less network communication
- Better CPU utilization

Poor distribution means:

- One node does most of the work
- Other nodes wait
- Slow queries

---

# Think of it like a group assignment

Imagine 30 students must solve 300 questions.

### Bad distribution

```
Student 1

300 questions

Student 2

0

Student 3

0
```

Student 1 works for hours.

Everyone else waits.

---

### Good distribution

```
Student 1

100

Student 2

100

Student 3

100
```

Everyone works together.

The assignment finishes much faster.

Redshift works the same way.

---

# How Data Distribution Fits into Redshift

```
                 SQL Query
                      │
                      ▼
                Leader Node
                      │
          Creates Execution Plan
                      │
                      ▼
     ┌───────────┬───────────┬───────────┐
     ▼           ▼           ▼
 Compute 1   Compute 2   Compute 3
      │           │           │
  Part of      Part of     Part of
  the table    the table   the table
```

Instead of storing the whole table on one machine, Redshift stores **parts of the table** on different Compute Nodes.

---

# Distribution Styles

Redshift provides four distribution styles.

```
AUTO

EVEN

KEY

ALL
```

Each style decides **how table rows are placed across Compute Nodes**.

---

# 1. AUTO Distribution

`AUTO` is the default distribution style.

When you choose AUTO, Redshift decides the best distribution style for you.

As your table grows, Redshift may automatically change the distribution style if it thinks another one will perform better.

Example:

```sql
CREATE TABLE bookings (
    booking_id BIGINT,
    customer_id BIGINT,
    price DECIMAL(10,2)
)
DISTSTYLE AUTO;
```

### When should you use AUTO?

- Small projects
- Learning Redshift
- When you are unsure which distribution style is best
- Letting Redshift optimize automatically

### Advantages

- Easy to use
- No manual tuning
- AWS manages optimization

### Disadvantages

- Less control
- You may not know exactly how the table is distributed

---

# 2. EVEN Distribution

With `EVEN`, Redshift distributes rows as evenly as possible across all Compute Nodes.

Example:

Suppose we have 12 rows.

```
Row 1
Row 2
...
Row 12
```

Three Compute Nodes.

Redshift distributes them like this:

```
Compute 1

1
4
7
10
```

```
Compute 2

2
5
8
11
```

```
Compute 3

3
6
9
12
```

Each Compute Node stores approximately the same number of rows.

---

## Why is EVEN useful?

Because every Compute Node receives nearly the same amount of work.

No Compute Node becomes overloaded simply because it stores many more rows than the others.

---

### Example

Suppose you execute

```sql
SELECT COUNT(*)
FROM bookings;
```

Each Compute Node counts only the rows it stores.

```
Compute 1

4 rows
```

```
Compute 2

4 rows
```

```
Compute 3

4 rows
```

Leader Node combines the results.

```
4

+

4

+

4

=

12
```

All Compute Nodes finish at nearly the same time.

---

# When should I use EVEN?

EVEN works well when:

- the table is not frequently joined with other tables
- there is no obvious column to distribute by
- you mainly perform scans and aggregations

Example:

A table storing application logs.

```text
application_logs
```

Each log is mostly analyzed independently.

There are very few joins.

EVEN distribution is often a good choice.

---

# My Understanding

Think of EVEN like dealing cards.

You have three players.

```
Player 1

Card
```

```
Player 2

Card
```

```
Player 3

Card
```

You keep giving one card to each player until all cards are distributed.

Nobody gets significantly more cards than the others.

Similarly, EVEN distribution tries to give each Compute Node nearly the same number of rows.

---

# Common Questions

## Does EVEN look at column values?

No.

It only tries to distribute rows evenly.

It does not care whether two rows have the same `customer_id`, `hotel_id`, or `country`.

---

## Is EVEN always the best choice?

No.

It balances row counts well, but it may lead to slower joins because related rows can end up on different Compute Nodes.

You'll learn why this happens when we study **KEY Distribution** and **Data Movement**.

---

# Common Confusions

### Confusion 1

**Does EVEN mean every node always has exactly the same number of rows?**

Not exactly.

Redshift tries to make the distribution as even as possible, but the counts may differ slightly.

---

### Confusion 2

**Does EVEN duplicate rows?**

No.

Each row is stored only once.

The rows are divided among Compute Nodes—they are not copied.

---

### Confusion 3

**Why not always use EVEN?**

Because balanced row counts do not always mean the fastest joins.

Sometimes keeping related rows together is more important than perfectly balancing the data.

That is the purpose of **KEY Distribution**, which we'll cover next.

---

# Key Takeaways (So Far)

- Data Distribution decides where table rows are stored.
- Good distribution improves parallel processing.
- Poor distribution can slow down queries.
- Redshift supports four distribution styles:
  - AUTO
  - EVEN
  - KEY
  - ALL
- AUTO lets Redshift decide.
- EVEN spreads rows evenly across Compute Nodes.
- EVEN is simple but is not always the best choice for join-heavy workloads.


---

# 3. KEY Distribution

`KEY` Distribution stores rows based on the value of a specific column.

This column is called the **Distribution Key (DISTKEY)**.

Unlike `EVEN`, Redshift does **not** simply spread rows evenly.

Instead, it tries to keep **related rows together** on the same Compute Node.

---

# Why does KEY Distribution exist?

Suppose we have two tables.

```
customers
```

| customer_id | name |
|-------------|------|
|1|Alice|
|2|Bob|
|3|Charlie|

```
bookings
```

| booking_id | customer_id | price |
|------------|-------------|------:|
|101|1|100|
|102|2|200|
|103|1|300|
|104|3|150|

Now we execute:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

This query joins both tables using:

```
customer_id
```

If related rows are already stored on the same Compute Node,

the join becomes much faster.

That is the purpose of KEY Distribution.

---

# What is DISTKEY?

A **DISTKEY** is the column Redshift uses to decide where a row should be stored.

Example:

```sql
CREATE TABLE bookings (
    booking_id BIGINT,
    customer_id BIGINT,
    price DECIMAL(10,2)
)
DISTSTYLE KEY
DISTKEY(customer_id);
```

This tells Redshift:

> Store rows according to `customer_id`.

Rows with the same `customer_id` are much more likely to be placed on the same Compute Node.

---

# Example

Suppose we have three Compute Nodes.

Bookings table

| booking_id | customer_id |
|------------|-------------|
|101|1|
|102|2|
|103|1|
|104|3|
|105|2|

After KEY Distribution:

```
Compute 1

customer_id = 1

Booking 101

Booking 103
```

```
Compute 2

customer_id = 2

Booking 102

Booking 105
```

```
Compute 3

customer_id = 3

Booking 104
```

Notice something.

Rows with the same customer stay together.

---

# Why is this useful?

Suppose the Customers table also uses

```
DISTKEY(customer_id)
```

Then

```
Customer 1

↓

Compute 1
```

```
Customer 2

↓

Compute 2
```

```
Customer 3

↓

Compute 3
```

Now when Redshift performs the JOIN,

each Compute Node already has matching rows.

No extra data movement is required.

---

# Real-world Example

Travel company

Two tables:

```
customers
```

```
bookings
```

Relationship:

```
customer_id
```

Every booking belongs to one customer.

If both tables use

```
DISTKEY(customer_id)
```

Then

```
Bookings

Customer 101

↓

Node 1
```

```
Customers

Customer 101

↓

Node 1
```

Joining becomes very fast.

---

# When should I use KEY Distribution?

KEY Distribution is useful when:

- tables are joined frequently
- both tables share a common column
- that column has many unique values
- data is reasonably balanced

Typical examples:

- customer_id
- hotel_id
- product_id
- order_id

---

# When should I NOT use KEY Distribution?

Avoid it if:

- the column has very few unique values

Example:

```
status

SUCCESS

FAILED
```

Only two values.

One Compute Node may receive almost all SUCCESS rows.

Another may receive FAILED rows.

This creates imbalance.

---

Another bad example:

```
country

BD

IN

US
```

Only a few countries.

Not enough variety.

---

# What is Data Skew?

Data Skew happens when one Compute Node stores much more data than the others.

Example

```
Compute 1

200 million rows
```

```
Compute 2

50 million rows
```

```
Compute 3

50 million rows
```

Suppose we execute

```sql
SELECT SUM(price)
FROM bookings;
```

Compute 2 finishes quickly.

Compute 3 finishes quickly.

Compute 1 is still processing.

Leader Node must wait.

Overall query becomes slow.

---

# Good KEY Distribution

```
Node 1

100M
```

```
Node 2

100M
```

```
Node 3

100M
```

Everyone finishes together.

---

# Bad KEY Distribution

```
Node 1

280M
```

```
Node 2

10M
```

```
Node 3

10M
```

Two nodes are almost idle.

One node does nearly all the work.

MPP loses its advantage.

---

# 4. ALL Distribution

`ALL` Distribution copies the **entire table** to every Compute Node.

Instead of splitting rows,

Redshift stores a complete copy on every Compute Node.

---

# Example

Suppose

```
countries
```

contains

```
250 rows
```

With ALL Distribution:

```
Compute 1

All 250 rows
```

```
Compute 2

All 250 rows
```

```
Compute 3

All 250 rows
```

Every Compute Node has the entire table.

---

# Why would we copy the whole table?

Imagine

```
bookings

300 million rows
```

joins with

```
countries

250 rows
```

Instead of moving the huge bookings table,

it is much cheaper to copy the tiny countries table.

This makes joins much faster.

---

# When should I use ALL?

Good for small lookup tables.

Examples:

- countries
- currencies
- languages
- payment_methods
- booking_status

These tables rarely change and are very small.

---

# When should I NOT use ALL?

Never use ALL for large tables.

Imagine

```
bookings

300 million rows
```

If ALL is used,

every Compute Node stores

```
300 million rows
```

Storage usage triples.

Every INSERT and UPDATE becomes slower because every copy must be updated.

---

# Comparing Distribution Styles

| Distribution Style | How data is stored | Best for |
|--------------------|-------------------|----------|
| AUTO | Redshift decides | Most workloads |
| EVEN | Rows spread evenly | Tables with few joins |
| KEY | Rows grouped by DISTKEY | Large joined tables |
| ALL | Full copy on every Compute Node | Small lookup tables |

---

# My Understanding

Think of four ways to distribute books among three libraries.

### EVEN

Every library gets roughly the same number of books.

Balanced.

---

### KEY

Books by the same author always go to the same library.

Related books stay together.

---

### ALL

Every library gets a complete copy of every book.

Fast to find any book, but uses much more storage.

---

### AUTO

The librarian decides which strategy works best.

---

# Common Questions

## Does DISTKEY sort the table?

No.

DISTKEY only decides **where rows are stored**.

Sorting is handled by **SORTKEY**, which is a different concept.

---

## Can two tables use the same DISTKEY?

Yes.

In fact, they often should if they are frequently joined on that column.

---

## Does KEY guarantee perfectly balanced data?

No.

If the DISTKEY values are unevenly distributed, Data Skew can still happen.

---

## Why not always use ALL?

Because copying large tables to every Compute Node wastes storage and slows writes.

---

# Common Confusions

### Confusion 1

**Does KEY Distribution keep every matching row on the same Compute Node?**

It uses the DISTKEY value to determine placement, so rows with the same DISTKEY value are intended to be colocated.

---

### Confusion 2

**Is ALL Distribution the same as backup or replication?**

No.

ALL Distribution exists to improve query performance, not for fault tolerance.

---

### Confusion 3

**Is AUTO always the best choice?**

AUTO is a good default, but understanding KEY and ALL helps you design tables for predictable performance.



---

# Data Movement

Data Movement is one of the most important Redshift concepts.

Many beginners think:

> "If every Compute Node stores part of the table, how can Redshift join two tables?"

The answer is:

> Sometimes Redshift must move data between Compute Nodes before it can perform the join.

Data movement is expensive.

A good table design tries to avoid it.

---

# Why does Data Movement happen?

Suppose we have two tables.

```
customers
```

| customer_id | name |
|-------------|------|
|1|Alice|
|2|Bob|
|3|Charlie|

```
bookings
```

| booking_id | customer_id |
|------------|-------------|
|101|1|
|102|2|
|103|3|

Now imagine the data is stored like this.

Bookings

```
Node 1

Booking 101

(customer_id = 1)
```

```
Node 2

Booking 102

(customer_id = 2)
```

```
Node 3

Booking 103

(customer_id = 3)
```

Customers

```
Node 1

Customer 2
```

```
Node 2

Customer 3
```

```
Node 3

Customer 1
```

Now execute:

```sql
SELECT *
FROM bookings b
JOIN customers c
ON b.customer_id = c.customer_id;
```

Problem:

Node 1 has

```
Booking 101
```

but

```
Customer 1
```

is on Node 3.

The rows needed for the join are on different Compute Nodes.

---

# What happens?

Before joining,

Redshift must move rows over the network.

```
Node 3

Customer 1

────────────►

Node 1
```

or

```
Booking 101

────────────►

Node 3
```

Only after the data arrives can the JOIN happen.

This extra network communication takes time.

---

# Why is Data Movement expensive?

Moving data between Compute Nodes means:

- Extra network traffic
- Extra waiting
- More memory usage
- Slower queries

Reading local data is much faster than moving data across machines.

---

# How does KEY Distribution help?

Suppose both tables use

```
DISTKEY(customer_id)
```

Now the data looks like this.

```
Node 1

Customer 1

Booking 101
```

```
Node 2

Customer 2

Booking 102
```

```
Node 3

Customer 3

Booking 103
```

Now each Compute Node already has the rows it needs.

The JOIN happens locally.

No network communication.

No Data Movement.

Much faster.

---

# Local Join vs Data Movement

## Local Join

```
Node 1

Bookings

+

Customers

↓

JOIN
```

Everything happens inside one Compute Node.

Fast.

---

## Join with Data Movement

```
Node 1

Bookings

↓

Wait...

↓

Receive Customers

↓

JOIN
```

Much slower.

---

# Choosing the Right Distribution Style

There is no single best distribution style.

It depends on the table.

---

## AUTO

Choose when:

- you are unsure
- table design is still evolving
- small or medium workloads

---

## EVEN

Choose when:

- few joins
- simple scans
- aggregation queries
- no obvious DISTKEY

Example:

```
application_logs
```

---

## KEY

Choose when:

- large tables
- frequent joins
- common join column
- many unique values

Example:

```
customers

JOIN

bookings
```

using

```
customer_id
```

---

## ALL

Choose when:

- very small lookup tables
- table rarely changes
- table joins with many large tables

Examples

```
countries
```

```
currencies
```

```
booking_status
```

---

# Typical Example

Travel Company

Large table

```
bookings

500 million rows
```

Small table

```
countries

250 rows
```

Best choice

```
bookings

↓

KEY
```

```
countries

↓

ALL
```

Now every Compute Node already has

```
countries
```

No need to move it.

---

# Common Mistakes

## Mistake 1

Using ALL for huge tables.

Bad.

Storage increases.

Writes become slower.

---

## Mistake 2

Choosing a DISTKEY with very few unique values.

Example

```
status

SUCCESS

FAILED
```

One Compute Node may receive far more rows than another.

This creates Data Skew.

---

## Mistake 3

Ignoring joins.

Distribution should be chosen based on how tables are queried, not just how they are stored.

---

## Mistake 4

Thinking EVEN is always best.

Balanced rows are useful,

but avoiding Data Movement is often more important.

---

# My Understanding

Imagine three offices.

Employees need customer files.

### Bad design

Customer files are stored in different offices.

Whenever someone needs a file,

another office must send it.

Lots of waiting.

---

### Good design

Each office stores both

- customer
- booking

for the same customer.

Everything needed is already there.

No waiting.

That's exactly what KEY Distribution tries to achieve.

---

# Common Questions

## Does Data Movement permanently move data?

No.

It happens during query execution.

The original table distribution does not change.

---

## Does Data Movement copy the whole table?

Usually not.

Redshift moves only the data required for that query.

---

## Can I completely avoid Data Movement?

Not always.

Complex queries may still require it.

The goal is to minimize it.

---

## Is Data Movement always bad?

Sometimes it is unavoidable.

But excessive Data Movement is one of the biggest reasons analytical queries become slow.

---

## Should every table have a DISTKEY?

No.

Some tables work perfectly with AUTO or EVEN.

Choose a DISTKEY only when it improves joins.

---

# Common Confusions

### Confusion 1

**Does KEY Distribution make queries faster by itself?**

Not directly.

It makes joins faster by reducing Data Movement.

---

### Confusion 2

**Does ALL Distribution improve every query?**

No.

It mainly improves joins involving small lookup tables.

---

### Confusion 3

**Can I use different DISTKEY columns for two tables that I join?**

Yes, but Redshift may need Data Movement because matching rows are no longer colocated.

---

### Confusion 4

**If two tables have the same DISTKEY, will joins always be perfect?**

Not necessarily.

It greatly helps, but join performance also depends on query patterns, table size, filters, and other design choices.

---

# Interview Questions

- What is Data Distribution?
- Why is Data Distribution important?
- Explain AUTO Distribution.
- Explain EVEN Distribution.
- Explain KEY Distribution.
- What is a DISTKEY?
- Explain ALL Distribution.
- What is Data Skew?
- What is Data Movement?
- Why is Data Movement expensive?
- How does DISTKEY improve JOIN performance?
- When should you choose ALL Distribution?
- Which Distribution Style would you choose for a lookup table?
- Which Distribution Style would you choose for two frequently joined fact tables?

---

# Final Mental Model

```
Application

↓

Large Tables

↓

Choose Distribution Style

↓

Rows stored across Compute Nodes

↓

Leader Node receives SQL

↓

Compute Nodes process data

↓

If needed

↓

Data Movement

↓

JOIN

↓

Leader combines results

↓

Result
```

---

# Key Takeaways

- **Data Distribution** decides where table rows are stored.
- **AUTO** lets Redshift choose the distribution strategy.
- **EVEN** balances rows evenly across Compute Nodes.
- **KEY** groups related rows using a `DISTKEY`, reducing Data Movement during joins.
- **ALL** copies a small table to every Compute Node, making joins with large tables faster.
- **Data Skew** happens when one Compute Node stores much more data than the others, reducing parallelism.
- **Data Movement** occurs when Redshift must transfer data between Compute Nodes during query execution.
- The best distribution strategy depends on **how your tables are queried**, especially their join patterns.
- In Redshift, **good table design is one of the biggest factors affecting performance**.