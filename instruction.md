There is an Apache-style access log at `/app/access.log`. Parse it and write a
summary report to `/app/report.json`.

The report must be a JSON object with exactly these three keys:

1. `total_requests` — the total number of non-empty lines in the log.
2. `unique_ips` — the number of distinct client IP addresses (first field of
   each line).
3. `top_path` — the request path (e.g. `/index.html`) that appears most often
   across all `GET`/`POST`/`PUT`/`DELETE`/`HEAD`/`PATCH` request lines.

Example shape (values are illustrative only, not the answer):

```json
{"total_requests": 128, "unique_ips": 17, "top_path": "/home"}
```
