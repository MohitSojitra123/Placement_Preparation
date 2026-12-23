# Monolithic vs Microservices: Revision Cheatsheet

## 1. Monolithic Architecture

All features live in **one codebase** and are deployed as **one unit**.

```
[ Client ] -> [ Auth | Product | Order | Payment | Notification ] -> [ One DB ]
                          (single application)
```

| Pros | Cons |
|---|---|
| Easy for a small team to manage | Must scale the whole app, not one part |
| Simple deployment and pipeline | Tightly coupled |
| Fast: modules call each other in memory | Merge conflicts and coordination in big teams |
| Easy testing and debugging | Hard to adopt new tech |
| Simple data consistency (one DB) | One bad deploy or crash can stop everything |

**Example:** if Order gets far more traffic than Auth, you still have to run more copies of the *entire* app, or use a bigger server.

## 2. Microservices Architecture

The app is split into **small independent services**, each developed, deployed and scaled on its own.

```
                      +-> Auth Service    -> Auth DB
[ Client ] -> [ API   +-> Order Service   -> Order DB
              Gateway]+-> Payment Service -> Payment DB
                             |
                        [ Message Queue ] -> Notification Service
```

| Pros | Cons |
|---|---|
| Scale only the busy service | Complex communication between services |
| Independent deployment | DevOps overhead (CI/CD, monitoring, logging) |
| Failure can be isolated | Network latency |
| Services are reusable | Data consistency is harder |
| Each service can use a different language | Debugging across services is harder |

## 3. Quick Comparison

| Point | Monolithic | Microservices |
|---|---|---|
| Codebase | One | One per service (or a monorepo) |
| Deployment | All together | Service by service |
| Scaling | Whole app | Per service |
| Database | Usually shared | Usually one per service |
| Communication | Function calls | REST, gRPC, messages |
| Failure impact | Can stop the whole app | Limited, if designed well |
| Best for | MVPs, small teams | Large apps, many teams |

## 4. Related Topics

### Modular Monolith
One deployment, but with strict module boundaries. A good middle step.

### SOA (Service-Oriented Architecture)
Larger shared services, often connected through an Enterprise Service Bus (ESB).

### API Gateway
Single entry point: routing, authentication, rate limiting. *Examples: Kong, NGINX, AWS API Gateway.*

### Service Communication
- **Synchronous:** caller waits (REST, gRPC)
- **Asynchronous:** caller does not wait (Kafka, RabbitMQ)

### Service Discovery
Lets services find each other's current address. *Examples: Consul, Eureka, Kubernetes DNS.*

### Load Balancer
Spreads requests across copies of an app or service.

### Scaling
- **Vertical:** bigger server
- **Horizontal:** more servers or instances

### Data Patterns
- **Database per Service:** each service owns its data
- **Saga:** a chain of local transactions, with undo steps on failure
- **CQRS:** separate models for reading and writing
- **Eventual Consistency:** data matches after a short delay

### Fault Tolerance
- **Timeout:** stop waiting after a limit
- **Retry:** try again, with increasing delay
- **Circuit Breaker:** stop calling a failing service for a while
- **Bulkhead:** isolate resources so one failure does not spread

### DevOps and Observability
- **Docker:** packages a service into a container
- **Kubernetes:** runs, scales and restarts containers
- **CI/CD:** automated build, test and deploy
- **Logs, Metrics, Traces:** what happened, how much, and where a request went

### Migration: Strangler Fig Pattern
Move one feature at a time from the monolith into a service until the old part can be removed.

## 5. When to Choose

- **Monolith:** new product, small team, unclear requirements
- **Modular monolith:** growing app that needs cleaner structure
- **Microservices:** clear business boundaries, several teams, uneven scaling needs, strong DevOps

## 6. Interview Quick Revision

1. **Main difference?** One deployable unit vs many independent ones.
2. **Does one failed service never affect others?** It can. Use timeouts and circuit breakers.
3. **Must each service run on a separate server?** No. It needs to be a separate process or container.
4. **Must each service use a different language?** No. It is allowed, not required.
5. **Are microservices always better?** No. They add complexity.
6. **Is code reuse impossible in a monolith?** No. Modules can be reused inside it, but not deployed separately.

**Memory line:** *Monolith = simple to start, hard to scale. Microservices = easy to scale, hard to operate.*
