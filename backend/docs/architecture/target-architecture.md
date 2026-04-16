# Target Architecture

## Chosen pattern

- Modular Monolith
- Clean Architecture
- Practical Domain-Driven Design

## Layer boundaries

### API

- Receives requests
- Performs schema-level validation
- Calls application services
- Returns unified response objects

### Application

- Orchestrates use cases
- Defines transaction boundaries
- Calls repositories and domain services
- Emits workflow and posting events

### Domain

- Holds business rules and invariants
- Owns entities and value objects
- Remains framework-agnostic

### Infrastructure

- Implements persistence
- Adapts external services
- Contains ORM and messaging adapters

## Phase-1 module sequence

1. `document_workflow`
2. `branches`
3. `inventory`
4. `purchase_requests`
5. `sales_orders`
6. `accounting`

## Rule of dependency

- API depends on Application
- Application depends on Domain
- Infrastructure depends on Domain
- Domain depends on nothing outside `shared`
