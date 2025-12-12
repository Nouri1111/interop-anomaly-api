# Jira Tickets: Interop OI Anomalie d'Adresse API

## 1. Implement Workflow Engine
- **Description:** Add state machine for anomaly lifecycle: OC -> ACKNOWLEDGED -> IN_PROGRESS -> RESOLVED -> CLOSED (+ CANCELED)
- **Acceptance:** State transitions enforced, extensible config
- **Subtasks:**
  - Design state model
  - Implement transition logic
  - Unit tests
- **Depends on:** Domain model

## 2. Kafka Integration: Event Publishing
- **Description:** Publish anomaly events (created, status changed) to Kafka topics
- **Acceptance:** Events published on create/cancel/transition
- **Subtasks:**
  - Define message schema
  - Add Kafka client
  - Integration tests
- **Depends on:** Workflow engine

## 3. Kafka Integration: Event Consumption
- **Description:** Consume anomaly-related events from Kafka
- **Acceptance:** Events processed, state updated
- **Subtasks:**
  - Add consumer logic
  - Error handling, retries
- **Depends on:** Kafka publishing

## 4. ITSM Integration
- **Description:** Sync anomaly status with ITSM system
- **Acceptance:** Status changes reflected in ITSM
- **Subtasks:**
  - Define ITSM API contract
  - Implement sync logic
- **Depends on:** Workflow engine

## 5. Persistence: PostgreSQL & Migrations
- **Description:** Replace in-memory repo with PostgreSQL, add Alembic migrations
- **Acceptance:** Data persisted, migrations managed
- **Subtasks:**
  - SQLAlchemy models
  - Alembic setup
  - Migration scripts
- **Depends on:** Domain model

## 6. Idempotency & Retries
- **Description:** Ensure idempotent API, add retry logic for external calls
- **Acceptance:** Duplicate requests handled, retries on failure
- **Subtasks:**
  - Idempotency keys
  - Retry middleware
- **Depends on:** API endpoints

## 7. Dead Letter Queue (DLQ)
- **Description:** Route failed Kafka/ITSM events to DLQ
- **Acceptance:** Failed events visible in DLQ
- **Subtasks:**
  - DLQ topic setup
  - Error handling
- **Depends on:** Kafka, ITSM integration

## 8. Observability: Metrics
- **Description:** Expose Prometheus metrics for API and workflow
- **Acceptance:** Metrics endpoint, basic counters
- **Subtasks:**
  - Add metrics middleware
  - Prometheus exporter
- **Depends on:** API endpoints

## 9. Observability: Logging & Tracing
- **Description:** Structured logging, distributed tracing (OpenTelemetry)
- **Acceptance:** Trace IDs in logs, trace propagation
- **Subtasks:**
  - Integrate OpenTelemetry
  - Log enrichment
- **Depends on:** Correlation ID middleware

## 10. Security: Auth & Permissions
- **Description:** Add authentication and role-based access
- **Acceptance:** Endpoints secured, roles enforced
- **Subtasks:**
  - OAuth2/JWT setup
  - Role checks
- **Depends on:** API endpoints

## 11. Contract Tests vs Swagger
- **Description:** Ensure API implementation matches swagger contract
- **Acceptance:** Contract tests pass
- **Subtasks:**
  - Generate contract tests
  - Integrate in CI
- **Depends on:** API endpoints

## 12. CI Pipeline
- **Description:** Add CI for lint, test, coverage, build
- **Acceptance:** PRs blocked on failures
- **Subtasks:**
  - GitHub Actions config
  - Coverage threshold
- **Depends on:** All above

## 13. API Pagination & Filtering
- **Description:** Add pagination/filtering to anomaly list endpoint
- **Acceptance:** List endpoint supports params
- **Subtasks:**
  - Query params
  - Tests
- **Depends on:** API endpoints

## 14. API Versioning
- **Description:** Add versioning to API routes
- **Acceptance:** v1/v2 routes coexist
- **Subtasks:**
  - Versioned routers
  - Deprecation policy
- **Depends on:** API endpoints

## 15. Documentation: OpenAPI & Usage
- **Description:** Improve OpenAPI docs, add usage examples
- **Acceptance:** Docs up-to-date
- **Subtasks:**
  - OpenAPI schema
  - Example requests
- **Depends on:** API endpoints

## 16. Load & Performance Testing
- **Description:** Add load tests for API
- **Acceptance:** Meets SLOs
- **Subtasks:**
  - Locust config
  - Report generation
- **Depends on:** API endpoints

## 17. Error Handling & Standardization
- **Description:** Standardize error responses, document error codes
- **Acceptance:** All errors follow schema
- **Subtasks:**
  - Error model
  - Docs update
- **Depends on:** API endpoints

## 18. API Idempotency Keys
- **Description:** Implement idempotency keys for POST endpoints
- **Acceptance:** Duplicate POSTs do not create duplicates
- **Subtasks:**
  - Key storage
  - Middleware
- **Depends on:** Persistence
