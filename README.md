# Men's Wellness Resources Web Scraper

A comprehensive Python web scraper that collects and organizes resources for men's well-being, including mental health support, physical health information, and support groups.

## Features

- **Multiple Resource Categories**: Scrapes resources across mental health, physical health, support groups, fatherhood, addiction recovery, and more
- **Configurable Sources**: Pre-configured to scrape from trusted organizations like NAMI, CDC, Movember, SAMHSA, and others
- **Multiple Export Formats**: Export to JSON, CSV, or Excel
- **Rate Limiting**: Built-in rate limiting to be respectful to source websites
- **Search & Filter**: Filter resources by category, free/paid, or search terms

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd mens-wellness-scraper
```

2. Create a virtual environment:
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

## Usage

### Run All Scrapers

```bash
python main.py scrape
```

### Run Specific Scraper

```bash
python main.py scrape --scraper mental_health
python main.py scrape --scraper physical_health
python main.py scrape --scraper support_groups
```

### Export to Different Formats

```bash
python main.py scrape --format json    # Default
python main.py scrape --format csv
python main.py scrape --format excel
```

### Custom Output

```bash
python main.py scrape --output my_resources --output-dir ./exports
```

### Filter Resources

```bash
# Filter by category
python main.py filter --category mental_health

# Show only free resources
python main.py filter --free-only

# Search resources
python main.py filter --search "depression"
```

### List Available Sources

```bash
python main.py list-sources
```

### List Categories

```bash
python main.py categories
```

## Resource Categories

- `mental_health` - Mental health support and crisis resources
- `physical_health` - Physical health and wellness information
- `support_groups` - Men's support groups and communities
- `counseling` - Professional counseling services
- `fitness` - Fitness and exercise resources
- `nutrition` - Nutrition and diet information
- `addiction_recovery` - Addiction and recovery support
- `relationships` - Relationship and communication resources
- `career_stress` - Career and workplace stress management
- `fatherhood` - Resources for fathers
- `general_wellness` - General wellness information

## Data Sources

### Mental Health
- MentalHealth.gov
- SAMHSA National Helpline
- NAMI (National Alliance on Mental Illness)
- Movember Foundation
- HeadsUpGuys

### Physical Health
- Men's Health Network
- CDC Men's Health
- NIH Men's Health
- Prostate Cancer Foundation
- American Heart Association

### Support Groups
- The ManKind Project
- EVRYMAN
- Fatherhood.gov
- US Men's Sheds Association
- Veterans Crisis Line
- Alcoholics Anonymous

## Project Structure

```
.
├── main.py                 # CLI entry point
├── requirements.txt        # Python dependencies
├── src/
│   ├── __init__.py
│   ├── scraper_manager.py  # Coordinates scrapers and exports
│   ├── models/
│   │   ├── __init__.py
│   │   └── resource.py     # WellnessResource data model
│   ├── scrapers/
│   │   ├── __init__.py
│   │   ├── base.py         # Base scraper class
│   │   ├── mental_health.py
│   │   ├── physical_health.py
│   │   └── support_groups.py
│   └── exporters/
│       ├── __init__.py
│       ├── base.py
│       ├── json_exporter.py
│       ├── csv_exporter.py
│       └── excel_exporter.py
└── data/                   # Default output directory
```

## Adding New Sources

To add a new source to an existing scraper:

1. Add the source URL to the `SOURCES` dictionary in the appropriate scraper
2. Optionally create a custom parser method `_parse_<source_name>` for better extraction

To create a new scraper category:

1. Create a new scraper class in `src/scrapers/`
2. Inherit from `BaseScraper`
3. Register it in `ScraperManager.SCRAPERS`

## Ethical Considerations

This scraper is designed to respect website policies:

- Rate limiting (configurable, default 1 second between requests)
- User-Agent header identifies as a browser
- Retry logic with exponential backoff
- Only scrapes publicly available information

Please review each website's terms of service before scraping.

## License

MIT License
