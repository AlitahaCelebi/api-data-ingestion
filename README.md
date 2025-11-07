# REST API Data Ingestion Pipeline

Automated data ingestion from multiple REST APIs with rate limiting, pagination, authentication, and incremental loading.

## Features

- Multi-source API data extraction
- Authentication (API keys, OAuth2, JWT)
- Rate limiting and retry logic
- Pagination handling
- Incremental data loading
- Data validation and transformation
- Storage to database and files
- Monitoring and logging

## Technologies

- Python 3.9+
- requests / httpx
- pandas
- SQLAlchemy
- PostgreSQL
- Redis (for caching)

## Supported APIs

- GitHub API (repositories, commits, issues)
- OpenWeather API (weather data)
- CoinGecko API (cryptocurrency prices)
- JSONPlaceholder (demo data)

## Project Structure

```
api-data-ingestion/
├── src/
│   ├── api_clients/
│   │   ├── base_client.py        # Base API client
│   │   ├── github_client.py      # GitHub API
│   │   └── weather_client.py     # Weather API
│   ├── extractors/
│   │   └── api_extractor.py      # Data extraction logic
│   ├── storage/
│   │   ├── database.py           # Database operations
│   │   └── file_storage.py       # File storage
│   └── pipeline.py               # Main pipeline
├── config/
│   └── api_config.yaml           # API configurations
├── data/                         # Downloaded data
├── tests/
├── requirements.txt
└── README.md
```

## Quick Start

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Configure API credentials in `.env`:
```
GITHUB_TOKEN=your_token
WEATHER_API_KEY=your_key
```

3. Run the pipeline:
```bash
python src/pipeline.py --source github --days 7
```

## Usage Examples

```python
from src.api_clients.github_client import GitHubClient

client = GitHubClient(token="your_token")
repos = client.get_repositories(org="apache", limit=100)
```

## Author

Alitaha Celebi - Data Engineer
