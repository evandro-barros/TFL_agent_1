#!/usr/bin/env python
"""Market Radar Professional - Daily US Equity Market Analysis Pipeline"""

import sys
import os
from datetime import datetime
from market_radar.crew import MarketRadarCrew


def run():
    """Run the Market Radar crew and generate the daily report."""
    today = datetime.now().strftime("%B %d, %Y")

    inputs = {
        "date": today,
    }

    print(f"{'='*60}")
    print(f"  MARKET RADAR PROFESSIONAL")
    print(f"  Daily Analysis Pipeline")
    print(f"  Date: {today}")
    print(f"{'='*60}")
    print()

    result = MarketRadarCrew().crew().kickoff(inputs=inputs)

    print()
    print(f"{'='*60}")
    print(f"  Report generated successfully.")
    print(f"  Output: output/market-radar-professional.html")
    print(f"{'='*60}")

    return result


if __name__ == "__main__":
    run()
