from __future__ import annotations

import os
import random
from datetime import timedelta
from pathlib import Path

import numpy as np
import pandas as pd
from faker import Faker

    
def clamp(value: float, low: float, high: float) -> float:
    return max(low, min(high, value))


def main() -> None:
    random.seed(42)
    np.random.seed(42)
    fake = Faker("en_GB")

    base_dir = Path(__file__).resolve().parent.parent
    out_dir = base_dir / "data_final"
    out_dir.mkdir(parents=True, exist_ok=True)

    n_clients = 100
    n_consultants = 60
    n_projects = 400
    n_tickets = 12_000

    start_date = pd.Timestamp("2024-01-01")
    end_date = pd.Timestamp("2025-12-31")
    all_dates = pd.date_range(start_date, end_date, freq="D")

    solution_areas = [
        "Power Platform",
        "Dynamics 365 CE",
        "Dynamics 365 F&O",
        "Azure Data & AI",
        "M365 Modern Work",
    ]
    industries = [
        "Financial Services",
        "Healthcare",
        "Retail",
        "Manufacturing",
        "Public Sector",
        "Education",
    ]
    regions = ["London", "UK South", "UK North", "Midlands", "Scotland"]
    tiers = ["Strategic", "Enterprise", "Growth"]

    roles = [
        "Consultant",
        "Senior Consultant",
        "Data Analyst",
        "BI Analyst",
        "Project Manager",
    ]
    grades = ["Junior", "Mid", "Senior"]

    # ------------------------------------------------------------------
    # DimDate
    # ------------------------------------------------------------------
    dim_date = pd.DataFrame({"Date": all_dates})
    dim_date["Year"] = dim_date["Date"].dt.year
    dim_date["Quarter"] = "Q" + dim_date["Date"].dt.quarter.astype(str)
    dim_date["MonthNumber"] = dim_date["Date"].dt.month
    dim_date["MonthName"] = dim_date["Date"].dt.strftime("%b")
    dim_date["YearMonth"] = dim_date["Date"].dt.strftime("%Y-%m")
    dim_date.to_csv(out_dir / "DimDate.csv", index=False)

    # ------------------------------------------------------------------
    # DimSolutionArea
    # ------------------------------------------------------------------
    dim_solution = pd.DataFrame(
        {
            "SolutionAreaID": list(range(1, len(solution_areas) + 1)),
            "SolutionAreaName": solution_areas,
        }
    )
    dim_solution.to_csv(out_dir / "DimSolutionArea.csv", index=False)

    # ------------------------------------------------------------------
    # DimClient
    # ------------------------------------------------------------------
    clients: list[dict] = []
    for client_id in range(1, n_clients + 1):
        clients.append(
            {
                "ClientID": client_id,
                "ClientName": f"{fake.company()} Ltd",
                "Industry": random.choice(industries),
                "Region": random.choice(regions),
                "ClientTier": np.random.choice(tiers, p=[0.15, 0.35, 0.50]),
            }
        )
    dim_client = pd.DataFrame(clients)
    dim_client.to_csv(out_dir / "DimClient.csv", index=False)

    # ------------------------------------------------------------------
    # DimConsultant
    # ------------------------------------------------------------------
    consultants: list[dict] = []
    for consultant_id in range(1, n_consultants + 1):
        consultants.append(
            {
                "ConsultantID": consultant_id,
                "ConsultantName": fake.name(),
                "Role": np.random.choice(roles, p=[0.35, 0.25, 0.15, 0.15, 0.10]),
                "Grade": np.random.choice(grades, p=[0.30, 0.50, 0.20]),
                "Team": random.choice(solution_areas),
                "CapacityHoursPerMonth": int(
                    np.random.choice([140, 150, 160], p=[0.20, 0.50, 0.30])
                ),
            }
        )
    dim_consultant = pd.DataFrame(consultants)
    dim_consultant.to_csv(out_dir / "DimConsultant.csv", index=False)

    top_clients = set(
        np.random.choice(dim_client["ClientID"], size=int(0.2 * n_clients), replace=False).tolist()
    )

    # ------------------------------------------------------------------
    # FactProjects
    # ------------------------------------------------------------------
    projects: list[dict] = []
    for project_id in range(1, n_projects + 1):
        client_id = int(np.random.choice(dim_client["ClientID"]))
        solution_id = int(np.random.choice(dim_solution["SolutionAreaID"]))
        pm_id = int(np.random.choice(dim_consultant["ConsultantID"]))

        start = pd.Timestamp(np.random.choice(all_dates[:-180]))
        planned_days = int(np.random.randint(45, 180))
        planned_end = start + pd.Timedelta(days=planned_days)

        delay = int(np.random.normal(loc=6, scale=18))
        delay = int(clamp(delay, -20, 60))
        actual_end = planned_end + pd.Timedelta(days=delay)

        if actual_end <= end_date:
            status = "Completed"
            actual_end_value = actual_end.date().isoformat()
        else:
            actual_end_value = ""
            status = "At Risk" if delay > 20 else "In Progress"

        planned_hours = int(np.random.randint(180, 1500))
        actual_hours = int(max(80, round(planned_hours * float(np.random.uniform(0.85, 1.35)))))

        base_revenue = float(np.random.uniform(20_000, 220_000))
        if client_id in top_clients:
            base_revenue *= float(np.random.uniform(1.4, 2.0))

        planned_revenue = round(base_revenue, 2)
        actual_revenue = round(planned_revenue * float(np.random.uniform(0.9, 1.2)), 2)

        projects.append(
            {
                "ProjectID": project_id,
                "ClientID": client_id,
                "SolutionAreaID": solution_id,
                "ProjectManagerID": pm_id,
                "StartDate": start.date().isoformat(),
                "PlannedEndDate": planned_end.date().isoformat(),
                "ActualEndDate": actual_end_value,
                "PlannedHours": planned_hours,
                "ActualHours": actual_hours,
                "PlannedRevenue": planned_revenue,
                "ActualRevenue": actual_revenue,
                "Status": status,
            }
        )

    fact_projects = pd.DataFrame(projects)
    fact_projects.to_csv(out_dir / "FactProjects.csv", index=False)

    # ------------------------------------------------------------------
    # FactTickets
    # ------------------------------------------------------------------
    priority_levels = ["Low", "Medium", "High", "Critical"]
    priority_probs = [0.35, 0.40, 0.20, 0.05]
    sla_map = {"Low": 72, "Medium": 48, "High": 24, "Critical": 8}

    tickets: list[dict] = []
    for ticket_id in range(1, n_tickets + 1):
        client_id = int(np.random.choice(dim_client["ClientID"]))
        solution_id = int(np.random.choice(dim_solution["SolutionAreaID"]))
        created = pd.Timestamp(np.random.choice(all_dates))
        priority = str(np.random.choice(priority_levels, p=priority_probs))
        sla_target = int(sla_map[priority])

        resolution_hours = int(
            max(1, round(np.random.normal(loc=sla_target * 0.90, scale=sla_target * 0.45)))
        )
        breached = 1 if resolution_hours > sla_target else 0
        resolved = created + timedelta(hours=resolution_hours)

        csat = float(np.random.normal(loc=4.3, scale=0.35))
        if breached == 1:
            csat -= float(np.random.uniform(0.4, 1.0))
        csat = round(float(clamp(csat, 1.0, 5.0)), 1)

        tickets.append(
            {
                "TicketID": ticket_id,
                "ClientID": client_id,
                "SolutionAreaID": solution_id,
                "CreatedDate": created.date().isoformat(),
                "ResolvedDate": resolved.date().isoformat(),
                "Priority": priority,
                "SLAHoursTarget": sla_target,
                "ResolutionHours": resolution_hours,
                "SLABreached": breached,
                "CSATScore": csat,
            }
        )

    fact_tickets = pd.DataFrame(tickets)
    fact_tickets.to_csv(out_dir / "FactTickets.csv", index=False)

    # ------------------------------------------------------------------
    # FactUtilisationMonthly
    # ------------------------------------------------------------------
    months = pd.date_range("2024-01-01", "2025-12-01", freq="MS")

    util_rows: list[dict] = []
    for _, row in dim_consultant.iterrows():
        consultant_id = int(row["ConsultantID"])
        capacity = int(row["CapacityHoursPerMonth"])

        for month_start in months:
            ym = month_start.strftime("%Y-%m")
            month_num = int(month_start.month)

            season_factor = 0.90 if month_num in (8, 12) else 1.00
            util_pct = float(np.random.normal(loc=0.78 * season_factor, scale=0.12))
            util_pct = float(clamp(util_pct, 0.45, 0.98))

            billable = int(round(capacity * util_pct))

            util_rows.append(
                {
                    "YearMonth": ym,
                    "ConsultantID": consultant_id,
                    "BillableHours": billable,
                    "CapacityHours": capacity,
                }
            )

    fact_util = pd.DataFrame(util_rows)
    fact_util.to_csv(out_dir / "FactUtilisationMonthly.csv", index=False)

    print("Wrote CSV files to:", out_dir)
    for name in sorted(os.listdir(out_dir)):
        print("-", name)


if __name__ == "__main__":
    main()
