# Build with GraftCode  PS11 (AI Agents & MCP)

## Overview
Python support-ticket backend (`py_svc/ticket_service.py` -> `TicketService`) exposed directly as live MCP tools through Graftcode Gateway (`real-sycamore`) without writing REST routes or custom MCP wrappers.

## Exposed MCP Tools
- `create_ticket(user, issue)`
- `list_tickets()`
- `close_ticket(ticket_id)`

## Local Setup
1. Add `GC_PROJECT_KEY` in `.env` (kept out of Git via `.gitignore`).
2. Start Gateway: `.\gg.exe --runtime python --modules .\py_svc`
3. Open Vision UI at `http://localhost:80`.
4. Connect any MCP client using `.cursor/mcp.json` (`http://localhost/mcp`).
