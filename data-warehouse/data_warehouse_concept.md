# Data Warehouse

## What is a Data Warehouse?

A **Data Warehouse (DWH)** is a database designed for **analytics and reporting**.

Its main purpose is to answer business questions such as:

* How much revenue did we earn this month?
* Which country generated the most bookings?
* What are the top-performing partners?
* How has revenue changed over the last 5 years?

Unlike an application database, a data warehouse is **not** designed for day-to-day operations.

---

# Why Do We Need a Data Warehouse?

Imagine a hotel booking website.

Customers are constantly:

* Booking hotels
* Cancelling bookings
* Making payments
* Updating their profiles

These operations are stored in an **OLTP database** (such as PostgreSQL).

At the same time, the business team wants reports like:

* Revenue by month
* Top 10 countries
* Average booking price
* Yearly growth

These reports require scanning millions of rows.

If the same database handles both:

* Customer transactions
* Large analytical queries

they compete for the same CPU, memory, and disk resources.

As a result:

* The application becomes slower.
* Reports also become slower.

A data warehouse solves this problem by separating the workloads.

---

# How It Works

```text
Application

        ↓

OLTP Database (PostgreSQL)

        ↓
   ETL / ELT Pipeline

        ↓

Data Warehouse (Redshift)

        ↓

BI Tools / Analysts
```

The application continues using PostgreSQL.

Analysts and dashboards query the data warehouse instead.

---

# Why Not Query PostgreSQL Directly?

Suppose the business asks:

> "Show total revenue by country for the last five years."

This query may scan hundreds of millions of rows.

While that query is running, customers are still:

* Booking hotels
* Making payments
* Updating bookings

Running both workloads on the same database can slow everything down.

Keeping analytics in a separate system protects the application's performance.

---

# What Kind of Data Is Stored?

A data warehouse usually stores:

* Historical data
* Cleaned data
* Transformed data
* Data from multiple sources

Example:

```text
Booking System
CRM
Marketing Platform
Payment System

        ↓

ETL / ELT

        ↓

Data Warehouse
```

This gives the business a single place for analysis.

---

# What Is the Difference Between an Application Database and a Data Warehouse?

| Application Database                   | Data Warehouse        |
| -------------------------------------- | --------------------- |
| Runs the application                   | Used for analytics    |
| Many INSERT, UPDATE, DELETE operations | Mostly SELECT queries |
| Current operational data               | Historical data       |
| Fast transactions                      | Fast aggregations     |
| Usually normalized                     | Often denormalized    |

---

# Real-Life Example

Think of a restaurant.

The kitchen prepares food for customers.

If the accountant enters the kitchen every few minutes to calculate yearly sales, the chefs are interrupted and food takes longer to prepare.

A better approach is:

* Kitchen → Cook food
* Office → Analyze sales

A data warehouse is like the office.

It lets analysts work without slowing down the application's database.

---

# Common Questions

## Is a data warehouse just another database?

Yes.

A data warehouse is a database, but it is optimized for **analytics**, not transactions.

---

## Why can't PostgreSQL be the data warehouse?

It can be for small datasets.

As data grows to hundreds of millions or billions of rows, specialized data warehouses such as Amazon Redshift, BigQuery, or Snowflake are usually much faster and more scalable for analytical workloads.

---

## Does a data warehouse replace PostgreSQL?

No.

The OLTP database continues serving the application.

The data warehouse is an additional system used for reporting and analytics.

---

## Is data copied into the data warehouse?

Yes.

An ETL or ELT pipeline periodically copies data from operational systems into the data warehouse.

---

## Is the data always real-time?

Not necessarily.

It depends on the business.

Common update frequencies include:

* Every few minutes
* Every hour
* Daily
* Real-time (streaming)

---

## Why store historical data in the data warehouse?

Operational databases often focus on current business operations.

Businesses need historical data to:

* Identify trends
* Compare performance over time
* Build dashboards
* Generate forecasts

---

## Can multiple applications send data to one data warehouse?

Yes.

A data warehouse commonly combines data from many systems.

Example:

```text
Booking System
Payment System
CRM
Marketing Platform
Support System

        ↓

ETL / ELT

        ↓

Data Warehouse
```

This creates a single source of truth for analytics.

---

# Key Takeaways

* A data warehouse is built for **analytics**, not daily transactions.
* It keeps heavy reporting workloads away from the application's database.
* Data is copied from operational systems using ETL or ELT.
* It stores large amounts of historical data.
* Analysts and BI tools query the data warehouse instead of the application's database.
* Popular cloud data warehouses include Amazon Redshift, BigQuery, Snowflake, and Azure Synapse.

---

# One-Sentence Summary

> A data warehouse is a database designed to store historical data and answer analytical business questions without affecting the performance of the application's operational database.
