import sys
import os
sys.path.append(os.path.dirname(__file__))

from retrieval.web_search import multi_query_search
from retrieval.rank_sources import rank_and_filter_sources
from retrieval.citation_formatter import format_citations, format_citations_as_text

# Test search
queries = ["LangGraph tutorial", "LangGraph multi-agent example"]
print("🔍 Searching...")
results = multi_query_search(queries, max_results_per_query=3)
print(f"✅ Got {len(results)} results\n")

# Rank
ranked = rank_and_filter_sources(results)
print(f"✅ Ranked {len(ranked)} sources\n")

# Citations
citations = format_citations(ranked)
print("📚 Citations:")
print(format_citations_as_text(citations))