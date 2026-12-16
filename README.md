# BitePool

**Small budgets. Bigger together.**

BitePool is a campus-focused food demand pooling and budget-aware meal optimization platform designed to improve student affordability and delivery efficiency.

The platform matches independent student meal requests based on individual budgets, dietary preferences, pickup locations and preferred delivery windows, enabling consolidated restaurant orders and scheduled campus deliveries.

Developed as a prototype for the **Swiggy Food for Thought 2.0 Challenge**.

## Problem Statement

College students often face high delivery charges, limited meal budgets and difficulties coordinating group food orders.

BitePool addresses these challenges by allowing students to participate in shared food deliveries without requiring them to organize a group themselves.

## Key Features

- Budget-aware meal recommendations
- Automated student demand pooling
- Dietary preference matching
- Scheduled campus delivery windows
- Common campus pickup points
- Shared delivery charge calculation
- Configurable bulk discount simulation
- Pool capacity management
- Business impact and savings dashboard
- Scenario analysis and JSON export
- Unmatched request handling

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python |
| API | REST, JSON |
| Optimization | Constraint-based greedy matching |
| Testing | Python unittest |
| Data Storage | In-memory session management |
| Version Control | Git and GitHub |

## System Architecture

```text
Student Interface
        |
        v
REST API
        |
        v
Demand Pooling Engine
        |
        v
Budget and Constraint Validation
        |
        v
Restaurant and Meal Matching
        |
        v
Optimized Delivery Pools
        |
        v
Results and Business Impact Dashboard
```

## Matching Algorithm

The pooling engine groups student requests according to their preferred pickup location and delivery window.

For each potential pool, the engine:

1. Evaluates compatible restaurant options.
2. Identifies meals matching individual dietary preferences.
3. Calculates applicable discounts and shared delivery charges.
4. Validates individual budget constraints.
5. Evaluates feasible pool sizes within configured capacity limits.
6. Prioritizes larger feasible pools, using modeled savings as a tie-breaker.
7. Prevents duplicate allocation of student requests.

Requests that cannot satisfy the pooling constraints remain unmatched.

The current implementation uses a greedy optimization heuristic rather than a globally optimal assignment algorithm.

## Getting Started

### Prerequisites

- Python 3.10 or above
- Git
- A modern web browser

### Installation

Clone the repository:

```bash
git clone https://github.com/KL2400030218/BitePool.git
```

Navigate to the project directory:

```bash
cd BitePool
```

Start the application:

```bash
python app.py
```

Open the following URL in your browser:

```text
http://127.0.0.1:8000
```

Select **Load 12 demo requests** to explore the default demonstration, or manually enter student requests and configure pooling parameters.

The current prototype uses Python's standard library and does not require additional package installation or external API keys.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Application health status |
| GET | `/api/config` | Menu, pickup locations, delivery windows and demo data |
| POST | `/api/optimize` | Process requests and generate feasible delivery pools |

## Project Structure

```text
BitePool/
├── app.py
├── engine.py
├── README.md
├── .gitignore
├── static/
│   ├── index.html
│   ├── style.css
│   └── app.js
├── tests/
│   └── test_engine.py
└── submission/
    ├── BUSINESS_CASE.md
    ├── TEAM_CHECKLIST.md
    ├── SURVEY_QUESTIONS.md
    ├── survey_template.csv
    └── demo_results.json
```

## Prototype Evaluation

The application was evaluated using synthetic demonstration data and manually configured student requests.

| Metric | Default Scenario | Manual Scenario |
|---|---:|---:|
| Student Requests | 12 | 3 |
| Matched Requests | 10 | 3 |
| Matching Rate | 83.33% | 100% |
| Delivery Pools | 2 | 1 |
| Modeled Student Savings | ₹249 | ₹58 |
| Modeled Checkout Cost Reduction | 19.6% | 15.5% |
| Modeled Delivery Trip Reduction | 80% | 66.7% |

The results demonstrate the potential of demand pooling under the configured simulation assumptions. They do not represent actual Swiggy operational performance or validated commercial savings.

Checkout comparisons exclude unmatched requests, taxes, packaging charges and platform fees.

## Testing

Run the automated test suite:

```bash
python -m unittest discover -s tests -v
```

### Test Coverage

- Budget constraint validation
- Default demonstration scenario
- Empty request handling
- Invalid input handling
- Insufficient pooling demand
- Zero-discount scenario

**Current test status:** All six automated tests passed. Manual request creation, pooling and scenario export have also been tested successfully.

## Potential Business Impact

BitePool explores opportunities to:

- Improve food affordability for students.
- Increase student engagement and ordering frequency.
- Reduce repeated delivery trips to campus locations.
- Enable predictable demand for restaurant partners.
- Improve campus delivery coordination.
- Support sustainable campus-focused food ordering experiences.

These potential benefits require campus research, operational validation and pilot testing.

## Current Limitations

- Uses synthetic student requests and restaurant menu data.
- Does not currently integrate with live Swiggy services or MCP capabilities.
- Does not process actual orders or payments.
- Uses session-based storage without a persistent database.
- Delivery costs and restaurant discounts are configurable simulation assumptions.
- Dietary classifications do not constitute allergen safety verification.
- Intended for local prototype demonstration rather than production deployment.

## Development Roadmap

- Enhanced student-facing ordering experience
- Available pool discovery and joining
- Simulated checkout and order confirmation
- Separate business analytics dashboard
- Relevant Swiggy MCP integration, subject to access and supported capabilities
- Campus-level research and validation
- Restaurant feasibility and unit economics assessment
- Pilot implementation and scalability planning

## Team Collaboration

BitePool is maintained as a collaborative project using Git and GitHub. Development includes backend optimization, frontend improvements, testing, campus research and business feasibility analysis.

Development changes should be reviewed before merging into the main branch. Personal survey information, credentials and confidential data must not be committed to the repository.

## Competition and Usage

This project is an independent concept prototype developed for the Swiggy Food for Thought 2.0 Challenge and is not an official Swiggy product.

Public distribution, publication or showcasing of submitted competition materials is subject to Swiggy's applicable approval requirements.

AI assistance used during development must be disclosed in accordance with the competition's rules.
