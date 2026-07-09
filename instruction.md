# Access Log Parser

There is an access log in the working directory. Analyze the traffic and summarize what you find — how many requests there were, the clients involved, and which pages were popular. 

## Success Criteria

You must meet the following exact requirements to pass:

1. You must read and parse the log file located at `/app/access.log`.
2. You must output a valid JSON file exactly to the path: `/app/report.json`.
3. The JSON report must contain the exact key `"total_requests"` containing the integer count of all requests found in the log file.