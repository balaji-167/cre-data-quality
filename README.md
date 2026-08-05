# Whose property is it, and is it a good investment?

A commercial real estate data project in two parts: cleaning fragmented ownership data to reveal who truly owns what, and an interactive calculator for judging whether a property is a sound investment.



<img width="1163" height="651" alt="screenshot png" src="https://github.com/user-attachments/assets/3b82f5b9-ed89-4237-8d42-c8fa4ce35bb1" />




*<img width="1280" height="720" alt="demo (1)" src="https://github.com/user-attachments/assets/a9798d80-af1e-4d4f-ae88-f71c94ca9b50" />*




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
