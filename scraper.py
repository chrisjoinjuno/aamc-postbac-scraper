#!/usr/bin/env python3
"""
AAMC Post-Baccalaureate Programs Scraper

Fetches all post-bac premedical programs from AAMC's public API
and saves them to a CSV file.
"""

import requests
import pandas as pd
from pathlib import Path


API_URL = "https://api.mec.aamc.org/postbac-service/services-rs/programs/"
OUTPUT_PATH = Path(__file__).parent / "data" / "programs.csv"


def fetch_programs():
    """Fetch all programs from the AAMC API."""
    print(f"Fetching programs from {API_URL}...")
    response = requests.get(API_URL, timeout=30)
    response.raise_for_status()
    data = response.json()
    return data.get("programs", [])


def extract_program_data(program):
    """Extract relevant fields from a single program record."""
    # Get focuses (may be a list)
    focuses = program.get("focuses", [])
    focus_descriptions = []
    for focus in focuses:
        ref_focus = focus.get("refFocusType", {})
        desc = ref_focus.get("description", "")
        if desc:
            focus_descriptions.append(desc)
    program_focus = "; ".join(focus_descriptions)

    # Get enrollment data (may be None)
    enrollment = program.get("enrollment") or {}

    # Get contact info (may be None)
    contact = program.get("contact") or {}

    # Get director info (may be None)
    director = program.get("director") or {}
    director_parts = []
    if director.get("prefix"):
        director_parts.append(director["prefix"])
    if director.get("fname"):
        director_parts.append(director["fname"])
    if director.get("lname"):
        director_parts.append(director["lname"])
    director_name = " ".join(director_parts)

    return {
        "program_name": program.get("name", ""),
        "institution_name": program.get("instName", ""),
        "program_focus": program_focus,
        "enrollment": enrollment.get("Enrollment", ""),
        "contact_name": contact.get("name", ""),
        "contact_role": "Program Contact" if contact.get("name") else "",
        "contact_email": contact.get("email", ""),
        "contact_phone": contact.get("phone", ""),
        "director_name": director_name,
        "director_email": director.get("email", ""),
        "director_phone": director.get("phone", ""),
        "avg_months_enrollment": enrollment.get("Average Months Program Enrollment", ""),
        "program_url": program.get("webUrl", ""),
        "pct_applied_med_school": enrollment.get("Applied to Medical School Previous Year", ""),
        "pct_accepted_med_school": enrollment.get("Accepted to Medical School Previous Year", ""),
    }


def main():
    # Fetch all programs
    programs = fetch_programs()
    print(f"Fetched {len(programs)} programs")

    # Extract data from each program
    records = []
    for program in programs:
        record = extract_program_data(program)
        records.append(record)

    # Create DataFrame and save to CSV
    df = pd.DataFrame(records)

    # Ensure output directory exists
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)

    # Save to CSV
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"Saved {len(df)} programs to {OUTPUT_PATH}")

    # Print summary stats
    print("\nSummary:")
    print(f"  - Programs with contact email: {df['contact_email'].notna().sum() - (df['contact_email'] == '').sum()}")
    print(f"  - Programs with director info: {df['director_name'].notna().sum() - (df['director_name'] == '').sum()}")
    print(f"  - Programs with enrollment data: {df['enrollment'].notna().sum() - (df['enrollment'] == '').sum()}")


if __name__ == "__main__":
    main()
