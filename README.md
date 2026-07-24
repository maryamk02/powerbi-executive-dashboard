# Executive Revenue & Delivery Dashboard

A five-page Power BI dashboard tracking £58.38M in recognised programme revenue across 400 programmes, built to give leadership one view of commercial performance, delivery reliability, and service desk health.

## The Dataset

**Source:** Synthetic dataset modelling a UK Microsoft partner operating environment. No real client, employee, or commercial data appears anywhere in this repository. The Python used to generate it is in `scripts/`.

**Structure:** Star schema — four dimension tables (client, consultant, date, solution area) and three fact tables (projects, tickets, monthly utilisation), generated in Python

**Scale:** 400 projects, 12,000 tickets, 100 clients, 60 consultants, £58.38M recognised programme revenue across 2024–2025

The data was generated to be structurally realistic. Revenue concentrates the way it does in a real services business, SLA breaches cluster in the urgency bands you'd expect, and utilisation varies by grade. The design and analytical decisions are the genuine part of this project.

## Objective

A services business keeps its numbers in different places. Finance holds commercial performance. Delivery status sits with programme managers, service desk health with operations. Each view is accurate on its own terms, and the question a senior leader actually walks in with cuts across all three. Usually some version of "where is this business under strain right now."

I built this to answer that in one place.

I also built it having never opened Power BI before.

## Approach

I started from the decisions rather than the data.

Before building anything, I wrote down the questions a leadership team would need answered in a review meeting, then worked backwards to the visuals that would answer them. Each page exists because it resolves a specific question. Nothing was included because the data happened to support it.

That framing came from economics. A dashboard is worth what it saves the person reading it.

## The Five Pages

### 1. Executive Summary

**Shows:** Recognised programme revenue, on-time delivery rate, SLA conformance, average CSAT, billable utilisation

**Decision it enables:** Is the business healthy at a glance, and what needs a closer look? Designed for a ninety-second read before a meeting.

### 2. Delivery Risk

**Shows:** Average schedule variance over time, planned versus actual effort, client-by-portfolio heat map

**Decision it enables:** Which programmes are slipping, and is it a client problem or a capacity problem? The heat map is the point here. It surfaces where commercial performance and delivery discipline have come apart, which either metric alone will hide.

### 3. Revenue Concentration

**Shows:** Portfolio mix by Microsoft solution area, client-level revenue concentration

**Decision it enables:** How exposed is the business if one client or one solution area drops away? Total revenue looks the same whether it comes from forty clients or four. This page is the difference.

### 4. Service Desk Operations

**Shows:** Ticket intake trends, SLA breaches by urgency band, client routing profiles

**Decision it enables:** Is the service desk absorbing demand, and where are breaches actually happening? A headline conformance figure averages a low-urgency breach together with a critical one, and those two cost the business very different amounts. Splitting by urgency keeps that visible.

### 5. Capacity and Utilisation

**Shows:** Billable utilisation by squad and by grade

**Decision it enables:** Who is over capacity, and where is the bench sitting? Grade-level breakdown catches the case where overall utilisation looks fine while senior people are doing work that should sit lower.

## Design Decisions

### 1. The flat line that wasn't flat

The ticket intake trend first rendered as an almost horizontal line, which suggested demand was stable. It wasn't. The y-axis was scaled from zero, and against a baseline of roughly 500 tickets a month, real movement was invisible. Tightening the axis to 450–550 surfaced a pattern that had been in the data the whole time.

**Interpretation:** A default axis is a decision even when it doesn't feel like one. Zero-baselining produced an accurate chart that hid a real pattern.

### 2. Cutting the pie chart

I built a revenue breakdown as a pie chart early on. It looked finished. But it also told the reader nothing they couldn't get faster from the concentration page.

**Interpretation:** Deleting something already built was harder than keeping it, which is roughly the reason it had to go. 

### 3. Reducing cognitive load

Cross-filtering, exception-flagging annotations, and a consistent visual hierarchy across all five pages.

**Interpretation:** Someone reviewing under time pressure shouldn't be relearning the layout on every tab. Consistency is what makes the dashboard usable at speed.

## Skills & Tools

**Tool:** Power BI Desktop

**Skills used:**
- Dimensional modelling and table relationships
- DAX measures
- Python for synthetic data generation
- Cross-filtering and drill-through
- Conditional formatting and exception flagging
- Report layout and visual hierarchy
- KPI definition and metric selection

This was my first Power BI build. I first completed the BI Dashboards with Power BI certification, then learnt the tool while making the dashboard. 

## If I Had More Time

- Build the data model properly before the first visual. I built pages and reshaped the model underneath them as I went, which worked but meant reworking measures more than once.
- Add a bookmark-driven narrative view, a guided path through the five pages for someone seeing the dashboard for the first time.
- Add period-on-period comparison so the KPIs show direction, not just a level.
- Set up row-level security so a portfolio lead sees only their own programmes.

## Files in This Repo

- `Partner_Performance_Dashboard.pdf` — full export of all five pages, no Power BI required
- `executive-dashboard.pbix` — the dashboard, open in Power BI Desktop
- `scripts/` — Python used to generate the synthetic dataset
- `data/` — the seven generated CSVs
- `screenshots/` — all five pages as images
- `README.md` — project documentation

## Screenshots

### Executive Summary
![Executive Summary](screenshots/01-executive-summary.png)

### Delivery Risk
![Delivery Risk](screenshots/02-delivery-risk.png)

### Revenue Concentration
![Revenue Concentration](screenshots/03-revenue-concentration.png)

### Service Desk Operations
![Service Desk Operations](screenshots/04-service-desk.png)

### Capacity and Utilisation
![Capacity and Utilisation](screenshots/05-utilisation.png)

---

Built: 2026

Skills: Power BI · Python · Dimensional Modelling · DAX · Dashboard Design · Business Intelligence
