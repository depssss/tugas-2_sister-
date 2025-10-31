from prometheus_client import Counter, Histogram

LOCK_ACQUIRE = Counter('dss_lock_acquire_total', 'Total lock acquires')
LOCK_RELEASE = Counter('dss_lock_release_total', 'Total lock releases')
CACHE_HITS = Counter('dss_cache_hits_total', 'Cache hits')
CACHE_MISSES = Counter('dss_cache_misses_total', 'Cache misses')
REQUEST_LATENCY = Histogram('dss_request_latency_seconds', 'Request latency')
