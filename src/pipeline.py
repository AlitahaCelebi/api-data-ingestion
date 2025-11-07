"""
Main API Data Ingestion Pipeline
"""
import logging
import argparse
from datetime import datetime, timedelta
import pandas as pd
from pathlib import Path

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class APIDataPipeline:
    """Main pipeline for API data ingestion"""

    def __init__(self, output_dir: str = 'data'):
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

    def ingest_github_data(self, org: str, days: int = 7):
        """
        Ingest data from GitHub API

        Args:
            org: GitHub organization
            days: Number of days of data to fetch
        """
        logger.info(f"Starting GitHub data ingestion for {org}")

        try:
            # Import here to avoid circular imports
            import sys
            sys.path.append('src/api_clients')
            from github_client import GitHubClient

            client = GitHubClient()

            # Get repositories
            repos = client.get_repositories(org=org, limit=50)
            logger.info(f"Retrieved {len(repos)} repositories")

            # Convert to DataFrame
            df_repos = pd.DataFrame(repos)

            # Select relevant columns
            if not df_repos.empty:
                columns = ['name', 'full_name', 'description', 'stargazers_count',
                          'forks_count', 'language', 'created_at', 'updated_at']
                available_columns = [col for col in columns if col in df_repos.columns]
                df_repos = df_repos[available_columns]

            # Save to CSV
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            output_file = self.output_dir / f'github_{org}_{timestamp}.csv'
            df_repos.to_csv(output_file, index=False)

            logger.info(f"Data saved to {output_file}")
            logger.info(f"Total records: {len(df_repos)}")

            return df_repos

        except Exception as e:
            logger.error(f"GitHub ingestion failed: {str(e)}")
            raise

    def run(self, source: str, **kwargs):
        """
        Run the ingestion pipeline

        Args:
            source: Data source (github, weather, etc.)
            **kwargs: Additional arguments for the source
        """
        logger.info("="*50)
        logger.info(f"API Data Ingestion Pipeline - Source: {source}")
        logger.info("="*50)

        if source == 'github':
            org = kwargs.get('org', 'apache')
            days = kwargs.get('days', 7)
            return self.ingest_github_data(org, days)
        else:
            logger.error(f"Unknown source: {source}")
            raise ValueError(f"Unknown source: {source}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='API Data Ingestion Pipeline')
    parser.add_argument('--source', type=str, default='github',
                       help='Data source (github, weather)')
    parser.add_argument('--org', type=str, default='apache',
                       help='GitHub organization')
    parser.add_argument('--days', type=int, default=7,
                       help='Number of days to fetch')

    args = parser.parse_args()

    pipeline = APIDataPipeline()
    pipeline.run(source=args.source, org=args.org, days=args.days)
