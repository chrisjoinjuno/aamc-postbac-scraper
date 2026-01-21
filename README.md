# AAMC Post-Baccalaureate Programs Scraper

Scrapes data from 335+ AAMC post-baccalaureate premedical programs using their public API.

## Quick Start

```bash
# Clone the repository
git clone https://github.com/chrisjoinjuno/aamc-postbac-scraper.git
cd aamc-postbac-scraper

# Set up virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the scraper
python scraper.py
```

## Output

The scraper saves data to `data/programs.csv` with the following columns:

| Column | Description |
|--------|-------------|
| program_name | Name of the post-bac program |
| institution_name | Name of the institution |
| program_focus | Program focus areas (e.g., Career Changers, Academic Enhancers) |
| enrollment | Current enrollment numbers |
| contact_name | Program contact name |
| contact_role | Contact role (Program Contact) |
| contact_email | Contact email address |
| contact_phone | Contact phone number |
| director_name | Program director name |
| director_email | Director email address |
| director_phone | Director phone number |
| avg_months_enrollment | Average months of program enrollment |
| program_url | Program website URL |
| pct_applied_med_school | % of students who applied to medical school |
| pct_accepted_med_school | % of students accepted to medical school |

## Data Source

Data is fetched from the AAMC Medical Education Consortium API:
- Website: https://mec.aamc.org/postbac/
- API: `https://api.mec.aamc.org/postbac-service/services-rs/programs/`

## Refreshing Data

To update the data, simply re-run the scraper:

```bash
python scraper.py
git add data/programs.csv
git commit -m "Update program data"
git push
```
