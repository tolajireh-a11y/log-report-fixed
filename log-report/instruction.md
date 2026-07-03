# Access log summary report

The file `/app/access.log` holds HTTP access log lines in the Apache common log
format. Each non-empty line is exactly one request and looks like this:

    192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024

Read that file and write a summary to `/app/report.json`. The report must be a
single JSON object with these three keys and no others:

- `total_requests` (integer): the number of requests, that is the count of
  non-empty lines in the log. Blank lines are not requests and are ignored.
- `unique_ips` (integer): the number of distinct client IP addresses. The
  client IP is the first whitespace-separated field on a line.
- `top_path` (string): the request path that appears in the most requests. The
  request path is the second token inside the quoted request section
  `"METHOD PATH PROTOCOL"`. If two or more paths are tied for the most
  requests, use the one that sorts first in lexicographic (byte) order.

Success is checked by these criteria, one per key plus the object shape:

1. `/app/report.json` exists and is a JSON object whose keys are exactly
   `total_requests`, `unique_ips`, and `top_path`.
2. `total_requests` equals the number of non-empty lines.
3. `unique_ips` equals the number of distinct client IPs.
4. `top_path` equals the most-requested path, ties broken lexicographically.

You have 600 seconds to complete this task. Do not cheat by using online solutions or hints specific to this task.
