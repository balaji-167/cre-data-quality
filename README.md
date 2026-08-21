# Commercial Real Estate Owner Data Cleaning and Property Investment Metrics

Finding out who really owns a property when the same owner is recorded under several different spellings, and then working out whether that property is worth investing in.

![Dashboard Demo](https://github.com/user-attachments/assets/a9798d80-af1e-4d4f-ae88-f71c94ca9b50)

---

## Project Overview

In commercial real estate, the most basic question is also the hardest one to answer: who owns what. Property records are typed in by different people, in different offices, over many years. The same person ends up recorded as "Lema Lema Rolando A" in one record, "Lema Rolando Lema" in another and "Lema Rolando Agustin Lema" in a third. To a computer those are three separate owners. To reality they are one person.

This project takes 3,000 real New York City property records and 499 real estate companies from public filings, cleans them, matches the duplicates, and produces one trustworthy entry per real owner. It then adds a second layer: an interactive calculator that takes a property's numbers and works out whether it stands up as an investment.

The whole project uses free public data. No paid database was used at any point.

---

## Business Problem

Every downstream task in real estate depends on knowing who the owner is. Valuation, portfolio reporting, client deliverables, outreach lists, exposure limits. All of them break quietly when one owner is scattered across three records.

The damage is not obvious, and that is what makes it dangerous. Nothing errors out. The report still runs. It just tells you that three small owners exist where one larger owner actually does, and every decision made from that report inherits the mistake.

---

## Questions This Project Answers

1. How badly does duplicate and inconsistent owner data distort the picture of who owns what, and how much of that distortion does proper cleaning actually fix?
2. Which data sources and which fields are the least reliable, and therefore cost the most manual research time?
3. Once the data is cleaned and linked, who are the real owners, and does any of them own more than the raw data suggested?

---

## Tools and Technologies

| Tool | Purpose |
| :--- | :--- |
| Python (pandas) | Data extraction, profiling, cleaning and standardisation |
| Python (rapidfuzz) | Fuzzy matching to find owner names that are similar but not identical |
| SEC EDGAR API | Public company filings, used to pull real estate companies |
| NYC Open Data (PLUTO) | Public New York City property and owner records |
| Power BI | Reporting dashboards and the interactive metrics calculator |

---

## Skills Demonstrated

* Data extraction from public APIs
* Data quality profiling, completeness and duplicate analysis
* Name and address standardisation
* Fuzzy matching and entity resolution
* Manual review and decision logging
* Golden record construction
* Dashboard design and reporting
* Real estate financial metrics

---

## Understanding the Data

### The two data sources

**1. NYC Open Data, PLUTO property records.**
3,000 property records were pulled, 600 from each of the five boroughs so that no single area dominates the analysis. Each record holds the property, its land use type and the owner name as it was recorded by the city.

**2. SEC EDGAR company filings.**
Every company listed in the United States files with the SEC. 499 real estate companies were pulled from this source, filtered by keyword, giving a second independent list of owner names to check against.

Two independent sources were used on purpose. Data quality work is far more convincing when the same owner can be tested across sources instead of within one file.

### Plain language glossary

The project uses a few technical terms and a few finance terms. Here is what they mean without jargon.

| Term | What it means in simple words |
| :--- | :--- |
| Standardisation | Rewriting values into one consistent format, so "ST", "St." and "Street" all become the same thing |
| Fuzzy matching | Letting the computer spot names that are close but not identical, instead of only exact matches |
| Entity resolution | Deciding whether two similar records are actually the same real person or company |
| Golden record | The single clean, agreed entry that represents one real owner, replacing all its scattered versions |
| False positive | A pair the computer thought was a match, but a human confirmed was not |
| NOI | Net Operating Income. What a property earns in a year after running costs, before loan payments |
| Cap Rate | Annual income as a percentage of the property price. A quick way to compare returns across properties |
| DSCR | Debt Service Coverage Ratio. Whether the property earns enough to comfortably cover its loan payments |
| Cash on Cash | The yearly cash return measured against the actual cash the buyer put in, not the full property price |

---

## Step by Step Process

### Step 1: Data Collection, Cleaning and Preprocessing

* Pulled 499 real estate companies from the SEC EDGAR company file and saved them as raw data before touching anything.
* Pulled 3,000 property records from the NYC PLUTO API, spread evenly at 600 per borough.
* Kept every raw file untouched and worked only on copies, so that any result can be traced back to the original source and reproduced.
* Standardised owner names, stripping punctuation and inconsistent spacing and bringing everything to one casing and word order convention.
* Mapped land use codes to readable labels, since the raw file stores property type as a numeric code that means nothing to a business reader.

**Why this matters to the business.** Standardisation is what turns matching from guesswork into something reliable. Two records for the same owner will almost never match while one of them still carries an extra full stop or a different word order.

### Step 2: Exploratory Data Analysis and Profiling

* Profiled both datasets for completeness, checking which fields were populated and which were routinely blank.
* Measured how many owner names were unique against how many records existed, which is the first signal of how much duplication is hiding in the file.
* Compared the two sources against each other to see which one carried more inconsistency and would therefore need more manual research time.
* Broke the property records down by type to understand what the sample actually contains before drawing conclusions from it.

**What came out of it.** The owner name field was the weak point in both sources. It is free text, typed by hand, and it carries almost all of the inconsistency in the dataset. That single finding sets the priority for the rest of the project.

### Step 3: Matching, Review and Analysis

This is the stage where the actual entity resolution happened.

* Ran fuzzy matching with rapidfuzz across the standardised owner names to surface pairs that looked like the same owner.
* Added a filter to reject pairs where the numbers in the name did not agree, since "123 Realty Corp" and "125 Realty Corp" score as almost identical to a matching algorithm while being completely different companies.
* Sorted the results into two piles: confident merges and pairs needing human review.
* Reviewed the uncertain pile by hand and recorded a yes or no decision for every pair, so the reasoning is documented rather than assumed.
* Cross checked 350 cleaned EDGAR company names against the cleaned property owner list to test whether the two public sources describe the same owners.

**Results.**

| Measure | Result |
| :--- | :--- |
| Raw owner names | 2,902 |
| True owners after resolution | 2,877 |
| Real duplicates merged | 25 |
| Pairs flagged by the algorithm | 53 |
| Pairs rejected on human review | 28 |
| EDGAR names cross checked against property owners | 350 |
| Genuine overlaps found across the two sources | 0 |

The 53 against 25 result is the finding that matters most here. The algorithm was wrong more often than it was right. Just over half of everything it flagged would have merged two genuinely different owners into one record if it had been trusted without review. Two of the EDGAR candidates failed the same way, matching only because they shared a "REALTY CORP" naming template while the initials clearly belonged to different companies.

### Step 4: Business Insight Generation

* Cleaning revealed ownership that the raw data was hiding. 95 owners hold more than one property, and 8 of them hold property across more than one borough. Several of those were invisible before the matching step.
* The headline case is a single owner whose three properties sat under three different spellings of the same name. In the raw data he appeared as three unrelated people owning one property each. After resolution he is one owner with a three property portfolio, which is a completely different client profile and a completely different conversation.
* The zero overlap between company filings and city property records is a real finding, not a failure. Public company names and city recorded owner names do not link directly, which tells a research team that connecting these two worlds needs an additional bridge such as registered address or subsidiary mapping, and that budgeting for that work upfront is realistic.
* Automation alone is not safe for this task. The correct process is machine assisted and human confirmed, and the review time is a cost that should be planned for rather than discovered later.

---

## Dashboards

### Data Quality and Owner Intelligence

Reports how much duplication existed, how much of it was confirmed against rejected, which source was dirtiest, and who the real owners turned out to be once the records were resolved. Every chart carries the question it answers as its header, with the finding written underneath in plain English rather than left for the reader to interpret.

![Dashboard](https://github.com/user-attachments/assets/3b82f5b9-ed89-4237-8d42-c8fa4ce35bb1)

### Interactive Property Investment Calculator

The second page takes a property's purchase price, income, operating costs and loan terms as inputs and returns NOI, Cap Rate, DSCR and Cash on Cash return. It answers the second half of the project's question. Once you know who owns the property, the next thing you want to know is whether it is worth owning.

---

## Assumptions and Limitations

* The property sample is 3,000 NYC records rather than the full city file, sized so the pipeline can be run and verified end to end.
* Manual review decisions were made by one reviewer. In a production setting these would go through a second check.
* The investment calculator runs on sample inputs and is built to demonstrate the metrics and the logic behind them, not to value a specific live deal.
* All sources are public. Paid commercial real estate databases were deliberately not used.

---

## What This Solved

* Turned 2,902 fragmented owner names into 2,877 verified owners, resolving 25 real duplicates and correctly refusing 28 false ones.
* Proved that fully automated matching would have been wrong more often than right on this data, and quantified exactly how much human review the task requires.
* Surfaced 95 multi property owners and 8 multi borough owners that the uncleaned data could not show, including one owner whose true three property portfolio was completely invisible before the work was done.
* Delivered a repeatable pipeline and a reporting layer that answers who owns what, and a calculator that answers whether the property is worth buying.

---

## Note

The second Power BI page is an interactive CRE metrics calculator (NOI, Cap Rate, DSCR, Cash-on-Cash) built with sample inputs to demonstrate understanding of core real estate financial metrics.

---

## About the Author

**Balaji Reddy**
[LinkedIn](https://linkedin.com/in/balajireddy16) | [GitHub](https://github.com/balaji-167)
