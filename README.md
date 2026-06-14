# StartupSim MCP

## Project Overview

StartupSim MCP is a startup simulation game powered by MCP (Model Context Protocol), FastAPI, PostgreSQL, and a local LLM running through Ollama.

The user plays as the founder of a startup and makes strategic decisions such as hiring employees, building products, raising funding, and growing the business.

The AI acts as investors, market conditions, competitors, and advisors while the MCP server manages all game state stored in PostgreSQL.

The project is designed primarily as a learning project for MCP while remaining fun, interactive, and portfolio-worthy.

---

# Goals

## Primary Goals

* Learn MCP architecture and best practices.
* Learn FastAPI application design.
* Learn PostgreSQL integration.
* Learn tool-based AI systems.
* Learn stateful AI application development.
* Build a GitHub-worthy project.

## Non-Goals

* Real startup economics simulation.
* Complex financial calculations.
* Enterprise-grade accounting.
* Detailed legal or tax modeling.

The game should remain simple and enjoyable.

---

# Technology Stack

## Backend

* Python
* FastAPI
* SQLAlchemy
* Alembic
* PostgreSQL

## MCP

* FastMCP

## LLM

* Ollama
* Llama 3.1

## Future Enhancements

* pgvector
* Docker
* Frontend UI

---

# Architecture

User
↓
MCP Client
↓
FastMCP Server
↓
Service Layer
↓
Repository Layer
↓
PostgreSQL

FastAPI shares the same Service Layer used by the MCP server.

---

# MVP Features

## Create Startup

Creates a startup with:

* Name
* Industry
* Initial Capital
* Initial Valuation

Default Values:

* Capital: $500,000
* Valuation: $1,000,000

---

## Hire Employee

Supported Roles:

* Engineer
* Designer
* Marketer

Monthly Costs:

* Engineer: $8,000
* Designer: $6,000
* Marketer: $7,000

---

## Build Product

Stages:

Idea
→ MVP
→ Beta
→ Launch

Requirements:

* MVP requires 1 Engineer
* Beta requires 2 Engineers
* Launch requires 3 Engineers

---

## Raise Funding

The LLM evaluates:

* Team Size
* Product Stage
* Customer Count

Possible Outcomes:

* Funding Approved
* Funding Rejected

The result is stored in PostgreSQL.

---

## Startup Status

Displays:

* Capital
* Valuation
* Employee Count
* Product Stage
* Customer Count

---

## Advance Month

Performs:

* Salary deduction
* Revenue generation
* Random event generation

Creates a monthly report.

---

# Random Events

Examples:

Positive:

* Product went viral
* Investor endorsement
* Large customer acquired

Neutral:

* Competitor released a feature
* Customer feedback received

Negative:

* Engineer resigned
* Marketing campaign failed
* Service outage occurred

All events are stored in the event log.

---

# Success Conditions

* Reach 100,000 customers

OR

* Reach $100,000,000 valuation

---

# Failure Conditions

* Capital reaches zero

OR

* No employees for three consecutive months

---

# Database Tables

startup

employees

products

funding_rounds

game_events

---

# MCP Tools

create_startup

hire_employee

build_product

raise_funding

get_status

advance_month

---

# Development Principles

1. Keep game rules simple.
2. Separate API, Service, and Repository layers.
3. Business logic must live in Services.
4. MCP tools must call Services, not Database directly.
5. Use PostgreSQL as the source of truth.
6. Store all important actions in event logs.
7. Build MVP before adding advanced features.
8. Prioritize learning MCP concepts over adding game complexity.

---

# Future Enhancements

Phase 2

* Marketing campaigns
* Customer growth system
* Revenue tracking
* Competitor simulation

Phase 3

* AI-generated market news
* Investor personalities
* Startup acquisition events

Phase 4

* Frontend dashboard
* Docker deployment
* Multiplayer simulation

--------------------------------------
startup-sim-mcp/
│
├── app/
│   ├── api/
│   │   └── v1/
│   │       └── startup.py
│   │
│   ├── database/
│   │   ├── connection.py
│   │   └── base.py
│   │
│   ├── models/
│   │   ├── startup.py
│   │   ├── employee.py
│   │   ├── product.py
│   │   ├── funding.py
│   │   └── event.py
│   │
│   ├── schemas/
│   │   └── startup.py
│   │
│   ├── repositories/
│   │   └── startup_repository.py
│   │
│   ├── services/
│   │   └── startup_service.py
│   │
│   └── core/
│       └── config.py
│
├── mcp/
│   ├── server.py
│   └── tools.py
│
├── alembic/
│
├── .env
├── requirements.txt
├── main.py
└── README.md