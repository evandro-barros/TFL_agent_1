# Market Radar Professional — CrewAI Pipeline

Automated daily US equity market analysis powered by CrewAI multi-agent framework.

## What It Does

Every weekday at 9:00 AM EST, this pipeline automatically:

1. **Researches** the latest US market news, Fed policy, inflation data, AI/tech sentiment, economic indicators, and geopolitical risks
2. **Scores** six market drivers on a 0–100 scale with evidence-based justifications
3. **Generates** a professional HTML report with a radar chart, executive summary, driver analysis table, and index performance
4. **Publishes** the updated HTML to GitHub Pages so your iframe always shows the latest data

## Architecture

| Agent | Role | Tools |
|---|---|---|
| Market Researcher | Searches and scrapes financial news | SerperDevTool, ScrapeWebsiteTool |
| Sentiment Analyst | Scores six drivers (0–100) from research | — |
| Report Writer | Generates HTML report from scores | FileWriterTool |

## Setup

1. Clone this repo
2. Create a `.env` file with your API keys:
   ```
   OPENAI_API_KEY=sk-...
   OPENAI_MODEL_NAME=gpt-4o
   SERPER_API_KEY=your-serper-key
   ```
3. Install: `pip install crewai crewai-tools && pip install -e .`
4. Run: `cd src && python -m market_radar.main`

## GitHub Actions

The workflow at `.github/workflows/daily-update.yml` runs automatically on weekdays at 9 AM EST. Add your API keys as repository secrets (`OPENAI_API_KEY`, `SERPER_API_KEY`).

## GitHub Pages

Enable GitHub Pages from the `docs/` folder on the `main` branch. Your report will be live at:
```
https://evandro-barros.github.io/TFL_agent_1/market-radar-professional.html
```

## Embed

```html
<iframe src="https://evandro-barros.github.io/TFL_agent_1/market-radar-professional.html" width="100%" height="1100" frameborder="0" style="border:none;max-width:1400px;" loading="lazy"></iframe>
```

## License

Private — TheFinanceLab.ai
