# CRE Owner Data Quality & Entity Resolution

A data research and data quality project on commercial real estate ownership data, built to mirror the work of a Data Quality team: researching entities, cleaning messy records, and revealing ownership hidden by inconsistent data.

![Data Quality Dashboard](shots/screenshot.png)

*[7-second demo of the dashboard](shots/demo.mp4)*

## Business Problem

Commercial real estate data is fragmented. The same owner often appears under several spellings ("Lema Lema Rolando A", "Lema Rolando Lema", "Lema Rolando Agustin Lema"), so no one can reliably answer the most basic question in the business: who actually owns what. That fragmentation breaks valuation, reporting, and client deliverables.

## Business Objectives

1. Measure how badly duplicate and inconsistent owner data distorts the true view of ownership.
2. Identify which data sources and fields are least reliable and need the most manual research.
3. Turn messy records into a clean, deduplicated master list that answers "who owns what" with confidence.

## What I Built

Using free public data (SEC EDGAR company filings and NYC's public property records), I built a pipeline in Python and Power BI that:

- Extracts owner and property records from two independent public sources
- Profiles data quality (completeness, duplicates, inconsistencies)
- Standardizes names and addresses
- Uses fuzzy matching to flag likely duplicate owners, then applies manual review
- Builds a "golden record": one clean, authoritative entry per real owner
- Reports findings in two Power BI dashboards

## What I Solved

- Cleaning and matching cut 2,902 raw owner names down to 2,877 true owners, resolving 25 real duplicates.
- Manual review mattered: of 53 pairs the algorithm flagged, only 25 were real duplicates. The other 28 looked similar but were different owners, and would have been wrongly merged by automation alone.
- The work revealed hidden ownership. One owner's three properties were split across three spellings of their name, making them look like three unrelated single-property owners until the data was cleaned.

## Tools

Python (pandas, rapidfuzz), Power BI, SEC EDGAR API, NYC Open Data (PLUTO).

## Note

The second Power BI page is an interactive CRE metrics calculator (NOI, Cap Rate, DSCR, Cash-on-Cash) built with sample inputs to demonstrate understanding of core real estate financial metrics.