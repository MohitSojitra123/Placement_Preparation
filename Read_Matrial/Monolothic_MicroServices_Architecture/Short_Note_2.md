# Monolithic Architecture & Microservices: 100 Interview Questions with Answers

**How to read each question**

- **Technical answer**: the precise definition for a technical round.
- **Simple explanation**: the idea in easy words.
- **Practical example**: a real scenario or code.
- **One-to-one answer**: how to say it aloud to an interviewer.

Code samples are short teaching examples (ASP.NET Core and Node.js). Add validation, error handling and secret management before using them in production.

**Contents:** Part 1 Monolith (1–20) · Part 2 Microservices (21–40) · Part 3 Comparison (41–50) · Part 4 Advanced (51–70) · Part 5 Practical (71–85) · Part 6 Scenarios (86–95) · Part 7 One-to-One (96–100) · Quick Revision

---

## Part 1: Monolithic Architecture

### 1. What is Monolithic Architecture?
**Technical answer:** A monolith is an application whose features are built, packaged and deployed as a single unit, usually running in one process.

**Simple explanation:** Everything lives in one project. Login, products, orders and payments are all shipped together.

**Practical example:** One `Shop.dll` contains `UserController`, `ProductController` and `OrderController`, all using one `ShopDb` database.

**One-to-one answer:** "A monolith is one deployable application. If I change the order logic, I rebuild and redeploy the whole application."

### 2. How does Monolithic Architecture work?
**Technical answer:** A request reaches the application, passes through presentation, business and data access layers inside the same process, queries the database and returns a response.

**Simple explanation:** One request enters one building, visits different rooms and comes out with the answer.

**Practical example:**
```
Browser → OrderController → OrderService → OrderRepository → Database
                                 └→ ProductService (normal method call)
```

**One-to-one answer:** "Modules call each other directly in memory, so there is no network call between them. That makes it fast and easy to debug."

### 3. What are the main characteristics of Monolithic Architecture?
**Technical answer:** Single codebase, single deployment unit, usually a shared database, in-process communication, one technology stack and scaling as a whole.

**Simple explanation:** One code, one build, one deployment, one database.

**Practical example:** A college management system where admissions, fees and results are folders in one solution.

**One-to-one answer:** "The key characteristic is single deployment. The code can still be well organized; monolith does not mean messy."

### 4. What are the advantages of Monolithic Architecture?
**Technical answer:**
- Simple development, testing, deployment and debugging.
- Fast in-process calls with no network failures between modules.
- ACID transactions across modules when they share a database.
- Low infrastructure and operations cost.

**Simple explanation:** Fewer moving parts means fewer things to break.

**Practical example:** Creating an order and reducing stock happens in one database transaction. Either both succeed or both roll back.

**One-to-one answer:** "For a small team, a monolith lets us deliver features quickly without managing service discovery, queues or distributed tracing."

### 5. What are the disadvantages of Monolithic Architecture?
**Technical answer:** As it grows: slower builds and releases, tight coupling, inability to scale one feature alone, one stack for everything, and a large blast radius for bugs.

**Simple explanation:** A big house where repairing one pipe means shutting off water everywhere.

**Practical example:** A small typo fix in the reports module requires redeploying payments too.

**One-to-one answer:** "The problems mostly appear when the codebase and team become large. Many teams then step on each other during releases."

### 6. What is the internal structure of a Monolithic application?
**Technical answer:** Commonly layered: Presentation (API/UI), Business Logic, Data Access and Database. Cross-cutting concerns such as logging and authentication are shared.

**Simple explanation:** Each layer has one job: show, decide, store.

**Practical example:**
```
Shop/
 ├── Controllers/    (receives requests)
 ├── Services/       (business rules)
 ├── Repositories/   (database queries)
 ├── Models/
 └── Program.cs
```

**One-to-one answer:** "I keep controllers thin, put rules in services and keep database code in repositories or the DbContext."

### 7. What is a Modular Monolith?
**Technical answer:** A single deployable application divided into independent modules with clear boundaries and public interfaces. Each module owns its own data.

**Simple explanation:** One building with separate, locked flats. You use the doorbell, not the window.

**Practical example:** `Orders` may call `IInventoryApi.Reserve()`, but may not query Inventory's tables directly.
```csharp
public interface IInventoryApi { Task<bool> Reserve(int productId, int qty); }
```

**One-to-one answer:** "It is often my preferred starting point. We get simple deployment now, and a module can be extracted into a service later."

### 8. What is tight coupling in Monolithic Architecture?
**Technical answer:** Modules depend on each other's internal implementation, so a change in one forces changes in others.

**Simple explanation:** Two things glued together. Move one and the other moves.

**Practical example:**
```csharp
// Tight: OrderService creates a concrete class
var payment = new RazorpayPayment();

// Loose: it depends on an interface
public OrderService(IPaymentGateway payment) => _payment = payment;
```

**One-to-one answer:** "Coupling is not caused by the monolith itself. It comes from poor boundaries, and interfaces with dependency injection reduce it."

### 9. How do different modules communicate in a Monolithic application?
**Technical answer:** Through method calls, interfaces, in-memory domain events and sometimes shared database tables.

**Simple explanation:** Colleagues in the same room just talk. No phone call needed.

**Practical example:** `OrderService` calls `_emailService.SendConfirmation(order)`, or raises an `OrderPlaced` event that the email module handles.

**One-to-one answer:** "I prefer interfaces or events over shared tables, because shared tables create hidden dependencies."

### 10. How is a Monolithic application deployed?
**Technical answer:** It is built into one artifact (publish folder, JAR or container image) and deployed to one or more servers, often through a CI/CD pipeline.

**Simple explanation:** Build once, copy the whole thing, run it.

**Practical example:**
```bash
dotnet publish -c Release -o ./publish
docker build -t shop:1.0 .
docker run -p 8080:8080 shop:1.0
```

**One-to-one answer:** "To avoid downtime, I would use rolling or blue-green deployment behind a load balancer."

### 11. How does database management work in Monolithic Architecture?
**Technical answer:** Usually one central database shared by all modules, with one migration history and ACID transactions.

**Simple explanation:** One common cupboard for everyone.

**Practical example:**
```csharp
using var tx = await db.Database.BeginTransactionAsync();
db.Orders.Add(order);
product.Stock -= order.Quantity;
await db.SaveChangesAsync();
await tx.CommitAsync();
```

**One-to-one answer:** "Joins and transactions are easy. The risk is that any module can touch any table, so I would separate tables by schema."

### 12. What is vertical scaling in Monolithic Architecture?
**Technical answer:** Increasing the CPU, RAM or disk capacity of one machine (scale up).

**Simple explanation:** Buy a bigger computer.

**Practical example:** Upgrading a server from 4 CPU and 8 GB to 16 CPU and 64 GB.

**One-to-one answer:** "It is the easiest option with no code changes, but hardware has a limit and one machine remains a single point of failure."

### 13. What is horizontal scaling in Monolithic Architecture?
**Technical answer:** Running multiple identical instances behind a load balancer (scale out).

**Simple explanation:** Open more billing counters instead of making one cashier faster.

**Practical example:**
```
          ┌→ App instance 1 ┐
Users → LB ├→ App instance 2 ├→ Database + Redis
          └→ App instance 3 ┘
```

**One-to-one answer:** "The instances should be stateless. I move sessions to Redis or use tokens, and keep uploads in shared object storage."

### 14. Can a Monolithic application handle millions of users?
**Technical answer:** Yes, with horizontal scaling, caching, a CDN, database read replicas, indexing and background jobs. It depends on traffic pattern more than user count.

**Simple explanation:** A well-built monolith can be very strong.

**Practical example:** Add Redis for product pages, a CDN for images, read replicas for searches and a queue for emails.

**One-to-one answer:** "Yes. I would first find the bottleneck, often the database, before deciding that we need microservices."

### 15. What happens if one module fails in a Monolithic application?
**Technical answer:** A handled exception affects only that request. A process-level failure (memory leak, stack overflow, thread starvation) can take down every module in that instance.

**Simple explanation:** A small spark is fine if caught. A short circuit switches off the whole house.

**Practical example:** A report that loads millions of rows uses all the memory, so checkout also stops.

**One-to-one answer:** "I reduce the risk with exception handling, timeouts, resource limits, background workers and multiple instances."

### 16. How is security managed in Monolithic Architecture?
**Technical answer:** Centrally, using one authentication and authorization pipeline, plus HTTPS, input validation, parameterized queries, password hashing and rate limiting.

**Simple explanation:** One main gate with one security guard.

**Practical example:**
```csharp
app.UseAuthentication();
app.UseAuthorization();

[Authorize(Roles = "Admin")]
public IActionResult DeleteProduct(int id) { ... }
```

**One-to-one answer:** "Security is simpler because there is one entry point, but one vulnerability can expose the whole system."

### 17. How is testing performed in a Monolithic application?
**Technical answer:** Unit tests for business rules, integration tests for database and API, and a few end-to-end tests for important journeys.

**Simple explanation:** Test small pieces, then test them together, then test like a user.

**Practical example:**
```csharp
[Fact]
public void Total_applies_10_percent_discount() =>
    Assert.Equal(900, PriceCalculator.Total(1000, 10));
```

**One-to-one answer:** "End-to-end testing is easier than in microservices because I only need to start one application and its database."

### 18. When should we use Monolithic Architecture?
**Technical answer:** For small teams, MVPs, unclear domain boundaries, moderate scale, strong transaction needs or limited DevOps capability.

**Simple explanation:** When the project is young and the team is small.

**Practical example:** A three-developer team building a clinic appointment system.

**One-to-one answer:** "I would start with a modular monolith unless there is a clear reason to distribute."

### 19. What are some real-world examples of Monolithic Architecture?
**Technical answer:** Shopify describes its core as a modular monolith, Stack Overflow is widely cited for serving high traffic with a monolithic design, and Basecamp's makers advocate monoliths. Many companies, including early Amazon and Netflix, started this way. Architectures change, so present these as published examples.

**Simple explanation:** Big and successful systems can also be monoliths.

**Practical example:** Most school ERPs, billing systems and small online shops.

**One-to-one answer:** "Shopify is a good example because it shows that scale and a monolith can go together when boundaries are maintained."

### 20. How would you design a Monolithic e-commerce application?
**Technical answer:** One ASP.NET Core application with modules for Users, Catalog, Cart, Orders, Payments and Notifications, one SQL database with a schema per module, Redis cache, background worker and load balancer.

**Simple explanation:** One app, neatly divided into departments.

**Practical example:**
```
Modules/
 ├── Users/      (register, login)
 ├── Catalog/    (products, search)
 ├── Cart/
 ├── Orders/     (checkout)
 ├── Payments/   (gateway + webhook)
 └── Notifications/
```
Checkout flow: validate cart → reserve stock and create a `Pending` order in one transaction → call payment gateway → mark `Paid` → send email in the background.

**One-to-one answer:** "I would not hold a database transaction open during the payment call. I save a pending order first and confirm it through the gateway's webhook."

---

## Part 2: Microservices Architecture

### 21. What is Microservices Architecture?
**Technical answer:** An architectural style where an application is a set of small, independently deployable services, each built around a business capability and owning its data.

**Simple explanation:** Instead of one big app, many small apps work as a team.

**Practical example:** `UserService`, `ProductService`, `OrderService` and `PaymentService`, each with its own database.

**One-to-one answer:** "The most important word is *independent*. I should be able to deploy one service without deploying the others."

### 22. How does Microservices Architecture work?
**Technical answer:** Clients usually call an API gateway, which routes to services. Services communicate by HTTP/gRPC or asynchronous messages.

**Simple explanation:** A reception desk sends you to the right department, and departments message each other.

**Practical example:**
```
App → Gateway → Order Service → (HTTP) Product Service
                     └→ (event: OrderCreated) → Payment, Notification
```

**One-to-one answer:** "I use synchronous calls when I need an answer immediately and events when work can happen later."

### 23. What are the main characteristics of Microservices?
**Technical answer:** Independent deployment, business-oriented boundaries, decentralized data, network communication, failure isolation, automation and team ownership.

**Simple explanation:** Small, separate, self-owned.

**Practical example:** The payment team releases on Monday without waiting for the catalog team.

**One-to-one answer:** "If all services must be released together, we have built a distributed monolith."

### 24. What are the advantages of Microservices Architecture?
**Technical answer:** Independent releases and scaling, fault isolation, team autonomy, technology flexibility and smaller codebases.

**Simple explanation:** Each team can move and grow on its own.

**Practical example:** During a sale, run 20 Catalog instances but only 3 User instances.

**One-to-one answer:** "The biggest benefit is often organizational: many teams can deliver without blocking each other."

### 25. What are the disadvantages of Microservices Architecture?
**Technical answer:** Network latency and failures, data consistency problems, harder testing and debugging, more infrastructure and higher operational cost.

**Simple explanation:** Many small machines need much more management.

**Practical example:** One checkout may cross five services, so finding an error needs distributed tracing.

**One-to-one answer:** "Microservices move complexity from the code into the network and operations."

### 26. What is loose coupling in Microservices?
**Technical answer:** Services know only each other's contracts (APIs or events), not internal code or databases.

**Simple explanation:** You use a TV remote without knowing the circuit inside.

**Practical example:** Order Service publishes `OrderCreated`. It does not know which services listen.

**One-to-one answer:** "Stable contracts, private databases and events help keep services loosely coupled."

### 27. What is independent deployment?
**Technical answer:** A service can be built, tested and released without redeploying other services.

**Simple explanation:** Change one bulb without rewiring the house.

**Practical example:** `payment-service:2.3` is released while other services keep running. Its API stays backward compatible.

**One-to-one answer:** "It needs separate pipelines and backward-compatible contracts."

### 28. What is independent scalability?
**Technical answer:** Each service is scaled according to its own load.

**Simple explanation:** Add staff only to the busy counter.

**Practical example:**
```bash
kubectl scale deployment product-service --replicas=10
```

**One-to-one answer:** "I scale based on metrics such as CPU, request rate or queue length, and I also check that the database can cope."

### 29. What is fault isolation in Microservices?
**Technical answer:** A failure in one service is contained and does not cascade, using timeouts, circuit breakers, bulkheads and queues.

**Simple explanation:** Watertight rooms in a ship.

**Practical example:** If Recommendation Service is down, the product page still loads without suggestions.

**One-to-one answer:** "Isolation is not automatic. Without timeouts, one slow service can freeze all its callers."

### 30. What is the Single Responsibility Principle in Microservices?
**Technical answer:** A service should own one cohesive business capability and have one main reason to change.

**Simple explanation:** One service, one job area.

**Practical example:** Payment Service handles charges and refunds, not product search.

**One-to-one answer:** "It does not mean one endpoint per service. It means related behaviour stays together."

### 31. What is a distributed system?
**Technical answer:** Independent computers that communicate over a network and cooperate as one system.

**Simple explanation:** Several machines doing one job together.

**Practical example:** Web app on one server, payment service on another, Kafka on a third.

**One-to-one answer:** "I always assume the network can be slow or fail, and a timeout does not tell me whether the work was done."

### 32. What is Domain-Driven Design (DDD)?
**Technical answer:** A design approach that models software around the business domain, using a shared language, entities, value objects, aggregates and bounded contexts.

**Simple explanation:** Code should speak the same language as the business.

**Practical example:**
```csharp
public class Order {            // aggregate root
    private readonly List<OrderLine> _lines = new();
    public void AddLine(int productId, int qty) {
        if (qty <= 0) throw new ArgumentException("Quantity must be positive");
        _lines.Add(new OrderLine(productId, qty));
    }
}
```

**One-to-one answer:** "DDD helps me find service boundaries from business meaning instead of database tables."

### 33. What is a bounded context?
**Technical answer:** A boundary within which a model and its terms have one consistent meaning.

**Simple explanation:** The same word can mean different things in different departments.

**Practical example:** "Product" in Catalog has images and description; in Shipping it has weight and size.

**One-to-one answer:** "A bounded context is a strong candidate for a service boundary, though not always exactly one service."

### 34. What is a business capability in Microservices?
**Technical answer:** Something the business does to create value, such as order management or billing.

**Simple explanation:** A job the company performs.

**Practical example:** Hospital: Appointments, Billing, Pharmacy, Laboratory.

**One-to-one answer:** "I split by capability, not by technical layer. A 'database service' or 'validation service' is usually a warning sign."

### 35. What is polyglot persistence?
**Technical answer:** Using different database technologies for different data needs.

**Simple explanation:** Choose the right storage box for each item.

**Practical example:** PostgreSQL for orders, MongoDB for catalog, Redis for carts, Elasticsearch for search.

**One-to-one answer:** "It is useful, but every new database adds backup, monitoring and skill requirements."

### 36. Can different Microservices use different programming languages?
**Technical answer:** Yes, because they communicate through language-neutral protocols such as HTTP/JSON, gRPC or messages.

**Simple explanation:** People with different skills can work together if they share a common language for talking.

**Practical example:** Orders in C#, notifications in Node.js, recommendations in Python.

**One-to-one answer:** "Yes, but I would limit the number of stacks so that teams can support each other."

### 37. Can every Microservice have its own database?
**Technical answer:** Yes, and it is the recommended ownership model. It may be a separate server, database or schema, but only the owner accesses it.

**Simple explanation:** Everyone keeps their own diary. To know something, ask the owner.

**Practical example:** Order Service asks Product Service through an API instead of reading `ProductDb`.

**One-to-one answer:** "Private ownership matters more than a separate physical server."

### 38. What is the ideal size of a Microservice?
**Technical answer:** There is no fixed line count. It should be cohesive, owned by one small team, and independently deployable.

**Simple explanation:** Small enough to understand, big enough to be useful.

**Practical example:** If Order and OrderItem services always call each other, merge them.

**One-to-one answer:** "I judge size by boundaries and team ownership, not lines of code."

### 39. When should we use Microservices Architecture?
**Technical answer:** With large or multiple teams, clear domain boundaries, different scaling or availability needs and mature DevOps.

**Simple explanation:** Use it when one app and one team can no longer cope.

**Practical example:** A marketplace where search, payments and delivery are run by separate teams.

**One-to-one answer:** "I adopt microservices to solve a specific problem, not because it is popular."

### 40. What are some real-world examples of Microservices Architecture?
**Technical answer:** Netflix, Amazon and Uber have publicly described using service-based architectures.

**Simple explanation:** Very large platforms split work among many services.

**Practical example:** A streaming platform may separate accounts, recommendations, billing and playback.

**One-to-one answer:** "Netflix is a well-known example. It also invested heavily in tooling, which shows that microservices need strong operations."

---

## Part 3: Monolithic vs Microservices

### 41. What is the difference between Monolithic and Microservices Architecture?
**Technical answer:**

| Point | Monolith | Microservices |
|---|---|---|
| Deployment | One unit | Per service |
| Database | Usually shared | Per service |
| Communication | Method calls | Network calls, messages |
| Scaling | Whole app | Per service |
| Transactions | ACID, easy | Saga, eventual consistency |
| Operations | Simple | Complex |

**Simple explanation:** One big shop versus many specialised shops.

**Practical example:** A payment fix redeploys the whole monolith but only Payment Service in microservices.

**One-to-one answer:** "Neither is always better. A monolith trades independence for simplicity; microservices do the opposite."

### 42. What is the difference between tightly coupled and loosely coupled architecture?
**Technical answer:** Tightly coupled parts depend on internal details; loosely coupled parts depend on stable contracts.

**Simple explanation:** A welded part versus a plug and socket.

**Practical example:** Reading another module's table is tight. Calling its interface is loose.

**One-to-one answer:** "Both monoliths and microservices can be either. Design decides it."

### 43. What is the difference between centralized and decentralized databases?
**Technical answer:** Centralized: one shared database. Decentralized: each service owns its data.

**Simple explanation:** One common register versus separate registers.

**Practical example:** With one database you `JOIN Orders, Users`. With separate ones you call an API or keep a copied read model.

**One-to-one answer:** "Centralized gives easy consistency; decentralized gives autonomy but needs a consistency strategy."

### 44. What is the difference between deployment in Monolithic and Microservices?
**Technical answer:** A monolith has one pipeline and one release. Microservices have many pipelines, versioned contracts and usually orchestration.

**Simple explanation:** Moving one truck versus managing a fleet of scooters.

**Practical example:** `shop:2.0` versus `orders:1.4`, `payments:3.1`, `users:2.0`.

**One-to-one answer:** "Microservice releases are smaller but require more automation."

### 45. What is the difference between scalability in Monolithic and Microservices?
**Technical answer:** A monolith replicates the whole app. Microservices replicate only busy services.

**Simple explanation:** Copy the whole restaurant versus add one more chef.

**Practical example:** Search is busy: scale 10 copies of the whole app, or 10 copies of Search only.

**One-to-one answer:** "Selective scaling saves resources when load is uneven. If load is even, the benefit is small."

### 46. What is the difference between communication in Monolithic and Microservices?
**Technical answer:** In-process calls versus HTTP, gRPC or messaging over a network.

**Simple explanation:** Talking across a desk versus phoning another city.

**Practical example:** `productService.Get(5)` versus `GET http://product-service/api/products/5`.

**One-to-one answer:** "A network call needs timeout, retry, authentication and failure handling."

### 47. Which architecture is better for small-scale applications?
**Technical answer:** Usually a monolith.

**Simple explanation:** A small tea stall does not need ten departments.

**Practical example:** A library management system for one college.

**One-to-one answer:** "Monolith, because it is faster to build and cheaper to run."

### 48. Which architecture is better for large-scale applications?
**Technical answer:** Microservices often suit large systems with many teams and uneven load, but a modular monolith can also scale well.

**Simple explanation:** Big organisations benefit from separate departments.

**Practical example:** A marketplace with separate catalog, order, payment and delivery teams.

**One-to-one answer:** "I consider team size and independence needs, not only traffic."

### 49. Which architecture is more cost-effective?
**Technical answer:** A monolith is normally cheaper at small and medium scale. Microservices can save compute when load is very uneven, but add infrastructure and staff cost.

**Simple explanation:** More services mean more bills.

**Practical example:** One app and one database versus ten services, a broker, gateway, logging and tracing.

**One-to-one answer:** "I compare total cost, including developer time and operations, not just servers."

### 50. Which architecture would you choose for a new startup and why?
**Technical answer:** A modular monolith, for speed, low cost and easy change while the domain is still being discovered.

**Simple explanation:** First build the product, then split it if it grows.

**Practical example:** A food delivery MVP with `Orders`, `Restaurants` and `Delivery` modules.

**One-to-one answer:** "I would choose a modular monolith with clear boundaries. If Delivery later needs separate scaling, I extract it."

---

## Part 4: Advanced Microservices

### 51. What is an API Gateway?
**Technical answer:** A single entry point that routes client requests to backend services and handles shared concerns such as authentication, rate limiting and logging.

**Simple explanation:** A hotel reception desk.

**Practical example:** `/api/orders/*` goes to Order Service, `/api/products/*` to Product Service. Tools: YARP, Ocelot, Kong, NGINX.

**One-to-one answer:** "Clients talk to one address and do not need to know our internal services."

### 52. Why do we need an API Gateway?
**Technical answer:** To hide internal topology, centralize cross-cutting concerns, terminate TLS and aggregate responses.

**Simple explanation:** One door is easier to guard than twenty.

**Practical example:** A mobile home screen calls the gateway once, which combines profile, orders and offers.

**One-to-one answer:** "I keep business logic out of the gateway, otherwise it becomes a new monolith."

### 53. What is Service Discovery?
**Technical answer:** A mechanism for services to find healthy instances of other services dynamically, client-side or server-side.

**Simple explanation:** A live phone directory.

**Practical example:** In Kubernetes, call `http://payment-service`; DNS resolves the Service, which forwards to ready pods. Consul and Eureka are other options.

**One-to-one answer:** "Instance IPs change often, so we use names instead of hard-coded addresses."

### 54. What is a Load Balancer?
**Technical answer:** It distributes traffic across instances using round robin, least connections or weights, and skips unhealthy ones. It may work at layer 4 or layer 7.

**Simple explanation:** A queue manager sending people to free counters.

**Practical example:**
```nginx
upstream api { least_conn; server app1:8080; server app2:8080; }
server { listen 80; location / { proxy_pass http://api; } }
```

**One-to-one answer:** "It improves availability and capacity. The load balancer itself must also be redundant."

### 55. What is the Circuit Breaker Pattern?
**Technical answer:** After too many failures the circuit *opens* and calls fail fast. After a wait it becomes *half-open* to test recovery, then *closes* if successful.

**Simple explanation:** An electrical fuse for service calls.

**Practical example (.NET, `Microsoft.Extensions.Http.Resilience`):**
```csharp
builder.Services.AddHttpClient("payment", c =>
        c.BaseAddress = new Uri("http://payment-service"))
    .AddStandardResilienceHandler();  // timeout, retry, circuit breaker
```

**One-to-one answer:** "It stops us from repeatedly calling a sick service and tying up our own threads and connections."

### 56. What is the Retry Pattern?
**Technical answer:** Repeating a failed operation for transient errors, with a limit, exponential backoff and jitter.

**Simple explanation:** Call again after a short wait, but not forever.

**Practical example:**
```js
async function retry(fn, max = 3) {
  for (let i = 1; ; i++) {
    try { return await fn(); }
    catch (e) {
      if (i === max || !e.transient) throw e;
      await new Promise(r => setTimeout(r, 2 ** i * 100 + Math.random() * 100));
    }
  }
}
```

**One-to-one answer:** "I retry only idempotent operations, or use an idempotency key, so a customer is not charged twice."

### 57. What is the Saga Pattern?
**Technical answer:** A sequence of local transactions across services. If a step fails, compensating actions undo earlier steps. It is *choreography* (events) or *orchestration* (a coordinator).

**Simple explanation:** If the hotel booking fails, cancel the flight you already booked.

**Practical example:**
```
Create Order → Reserve Stock → Charge Payment ✗
             ← Release Stock ← Cancel Order
```

**One-to-one answer:** "I use choreography for short flows and orchestration when there are many steps and I need visibility."

### 58. What is the Database per Service Pattern?
**Technical answer:** Each service exclusively owns its data; others access it only through APIs or events.

**Simple explanation:** No entering another person's room.

**Practical example:** `order_db` and `product_db` with separate credentials.

**One-to-one answer:** "It allows independent schema changes, but cross-service joins and transactions become harder."

### 59. What is eventual consistency?
**Technical answer:** Copies of data may differ temporarily but converge when updates stop and all events are processed.

**Simple explanation:** Everyone gets the news, just not at the same second.

**Practical example:** A product price changes; the search page shows the old price for two seconds.

**One-to-one answer:** "It is fine for search or notifications. For the final price at checkout I verify with the owning service."

### 60. What is distributed transaction management?
**Technical answer:** Keeping data correct across several services or databases, using Saga, outbox and idempotency, or Two-Phase Commit (2PC).

**Simple explanation:** Making sure a multi-step job does not stay half done.

**Practical example:** In the **outbox pattern**, the order and its event are saved in one local transaction; a worker then publishes the event.

**One-to-one answer:** "2PC gives stronger consistency but blocks and couples participants, so I usually prefer Saga."

### 61. What is synchronous communication?
**Technical answer:** The caller sends a request and needs the response before it can complete its work.

**Simple explanation:** A phone call.

**Practical example:** `GET /api/products/5` before creating an order. With `async/await` the thread is free, but the flow still depends on the reply.

**One-to-one answer:** "Simple and immediate, but both services must be available."

### 62. What is asynchronous communication?
**Technical answer:** The sender publishes a message and continues; the receiver processes it later.

**Simple explanation:** Sending a WhatsApp message.

**Practical example:** Order Service publishes `OrderPlaced`; Email Service processes it whenever it is ready.

**One-to-one answer:** "It reduces temporal coupling, but I must handle duplicates, ordering and failed messages."

### 63. What is the difference between REST API and gRPC?
**Technical answer:**

| Point | REST | gRPC |
|---|---|---|
| Format | Usually JSON | Protocol Buffers (binary) |
| Transport | HTTP/1.1, 2 or 3 | HTTP/2 or later |
| Contract | OpenAPI (optional) | `.proto` (required) |
| Streaming | Limited | Built in, both directions |
| Browser | Direct | Needs gRPC-Web |

**Simple explanation:** REST is a readable letter; gRPC is a compact coded message.

**Practical example:**
```proto
service ProductService { rpc GetProduct (ProductRequest) returns (ProductReply); }
```

**One-to-one answer:** "REST for public APIs, gRPC for fast internal calls."

### 64. What is event-driven architecture?
**Technical answer:** Components react to events (facts that happened) published by producers and consumed by subscribers.

**Simple explanation:** A school bell: it rings and each person knows what to do.

**Practical example:** `PaymentCompleted` triggers invoice, shipping and notification.

**One-to-one answer:** "I can add a new consumer without changing the producer, but the flow is harder to trace."

### 65. What is a message broker?
**Technical answer:** Middleware that receives, stores, routes and delivers messages between producers and consumers.

**Simple explanation:** A post office.

**Practical example:** RabbitMQ, Apache Kafka, Azure Service Bus, Amazon SQS.

**One-to-one answer:** "It buffers spikes. With durable settings and acknowledgements, messages survive a consumer outage."

### 66. What is the role of RabbitMQ in Microservices?
**Technical answer:** A broker using exchanges, bindings and queues, good for task distribution and flexible routing, with acknowledgements and dead-letter queues.

**Simple explanation:** It hands out jobs to workers.

**Practical example:** Exchange `orders` routes to `email-queue` and `invoice-queue`.

**One-to-one answer:** "I use RabbitMQ for background jobs and commands. Delivery can repeat, so consumers must be idempotent."

### 67. What is the role of Apache Kafka in Microservices?
**Technical answer:** A distributed, partitioned, replicated event log. Consumers track offsets and can replay retained events. Order is guaranteed within a partition.

**Simple explanation:** A diary of events that many readers can read at their own pace.

**Practical example:** Topic `orders`, keyed by `orderId`, consumed by billing and analytics groups.

**One-to-one answer:** "I choose Kafka for high-throughput streams and replay, and RabbitMQ for classic work queues and routing."

### 68. What is centralized logging?
**Technical answer:** Collecting logs from all services into one searchable store.

**Simple explanation:** All diaries in one library.

**Practical example:** Serilog → Elasticsearch → Kibana, or Grafana Loki.
```csharp
logger.LogInformation("Order {OrderId} created", order.Id);
```

**One-to-one answer:** "I use structured logs with a correlation ID and never log passwords or tokens."

### 69. What is distributed tracing?
**Technical answer:** Following one request across services using a trace ID and spans with timings.

**Simple explanation:** Parcel tracking for a request.

**Practical example:** OpenTelemetry with Jaeger shows Gateway 20 ms, Order 50 ms, Payment 1,800 ms.

**One-to-one answer:** "Tracing tells me where time is spent; logs tell me what happened there."

### 70. What is the CQRS Pattern?
**Technical answer:** Command Query Responsibility Segregation separates the write model from the read model. Separate databases and event sourcing are optional.

**Simple explanation:** One counter for deposits, another for enquiries.

**Practical example:**
```csharp
record CreateOrderCommand(int ProductId, int Qty);   // changes data
record GetOrderQuery(int OrderId);                   // only reads
```

**One-to-one answer:** "I use it when reads and writes have very different needs. For simple CRUD it is unnecessary."

---

## Part 5: Practical-Based Questions

### 71. How would you implement Monolithic Architecture using ASP.NET Core?
**Technical answer:** One Web API project with layers or feature modules, dependency injection, EF Core and one deployment.

**Simple explanation:** One project, clean folders.

**Practical example:**
```bash
dotnet new webapi -n Shop
dotnet add package Microsoft.EntityFrameworkCore.SqlServer
```
```csharp
var builder = WebApplication.CreateBuilder(args);
builder.Services.AddDbContext<ShopDb>(o =>
    o.UseSqlServer(builder.Configuration.GetConnectionString("Shop")));
builder.Services.AddScoped<IOrderService, OrderService>();

var app = builder.Build();
app.MapPost("/api/orders", async (OrderDto dto, IOrderService s) =>
    Results.Ok(await s.CreateAsync(dto)));
app.Run();
```

**One-to-one answer:** "I organize by feature, inject services through interfaces and use EF Core migrations."

### 72. How would you implement Microservices using ASP.NET Core Web API?
**Technical answer:** A separate Web API per capability, each with its own DbContext, database, configuration, health check and pipeline; a gateway in front and a broker for events.

**Simple explanation:** Several small projects instead of one.

**Practical example:**
```bash
dotnet new webapi -n ProductService
dotnet new webapi -n OrderService
```
```csharp
builder.Services.AddHttpClient<ProductClient>(c =>
    c.BaseAddress = new Uri(builder.Configuration["Services:Product"]!));
builder.Services.AddHealthChecks();
app.MapHealthChecks("/health");
```

**One-to-one answer:** "I avoid sharing domain model libraries between services. I share contracts carefully."

### 73. How would you implement Microservices using Node.js and Express.js?
**Technical answer:** One Express app per service, each with its own `package.json`, database, port and Dockerfile.

**Simple explanation:** Each folder is its own small server.

**Practical example:**
```js
// product-service/index.js
const express = require('express');
const app = express();
const products = { 1: { id: 1, name: 'Pen', price: 10 } };

app.get('/products/:id', (req, res) => {
  const p = products[req.params.id];
  p ? res.json(p) : res.status(404).json({ error: 'Not found' });
});
app.listen(3001);
```

**One-to-one answer:** "Node suits I/O-heavy services. CPU-heavy work goes to worker threads or another service."

### 74. How would you create separate databases for each Microservice?
**Technical answer:** Give each service its own database, user account, connection string and migrations.

**Simple explanation:** Separate lockers with separate keys.

**Practical example:**
```yaml
services:
  order-db:
    image: postgres:17
    environment: { POSTGRES_DB: orders, POSTGRES_PASSWORD: "${ORDER_DB_PWD}" }
  product-db:
    image: postgres:17
    environment: { POSTGRES_DB: products, POSTGRES_PASSWORD: "${PRODUCT_DB_PWD}" }
```
```bash
dotnet ef migrations add Init --project OrderService
dotnet ef database update --project OrderService
```

**One-to-one answer:** "No cross-database queries. Data from another service comes through its API or events."

### 75. How would you implement an API Gateway in a Microservices application?
**Technical answer:** Use YARP in .NET: define routes and clusters in configuration.

**Simple explanation:** A rule book saying which request goes where.

**Practical example:** `dotnet add package Yarp.ReverseProxy`
```csharp
builder.Services.AddReverseProxy()
    .LoadFromConfig(builder.Configuration.GetSection("ReverseProxy"));
app.MapReverseProxy();
```
```json
{ "ReverseProxy": {
  "Routes": { "orders": { "ClusterId": "orders",
      "Match": { "Path": "/api/orders/{**rest}" } } },
  "Clusters": { "orders": { "Destinations": {
      "d1": { "Address": "http://order-service:8080" } } } } } }
```

**One-to-one answer:** "I add authentication and rate limiting at the gateway and run at least two instances."

### 76. How would you implement JWT authentication across multiple Microservices?
**Technical answer:** An identity service issues tokens signed with a private key. Every service validates signature, issuer, audience and expiry using the public key.

**Simple explanation:** One office issues ID cards; every department checks them.

**Practical example:**
```csharp
builder.Services.AddAuthentication(JwtBearerDefaults.AuthenticationScheme)
    .AddJwtBearer(o => {
        o.Authority = "https://auth.example.com";
        o.Audience  = "order-api";
    });
```

**One-to-one answer:** "I prefer asymmetric signing so services can verify but not create tokens. Tokens are short-lived, with refresh tokens."

### 77. How would you implement Role-Based Access Control in Microservices?
**Technical answer:** Put role or permission claims in the token and enforce policies inside each service, including ownership checks.

**Simple explanation:** Your badge decides which rooms you can enter.

**Practical example:**
```csharp
builder.Services.AddAuthorization(o =>
    o.AddPolicy("ManageProducts", p => p.RequireRole("Admin", "Manager")));

app.MapDelete("/products/{id}", (int id) => Results.NoContent())
   .RequireAuthorization("ManageProducts");
```

**One-to-one answer:** "The gateway check is not enough. A customer must also be prevented from reading another customer's order."

### 78. How would you communicate between two Microservices using HTTP?
**Technical answer:** A typed `HttpClient` with timeout and resilience policies.

**Simple explanation:** One service calls another's web address.

**Practical example:**
```csharp
public record Product(int Id, string Name, decimal Price);

public class ProductClient(HttpClient http)
{
    public Task<Product?> GetAsync(int id) =>
        http.GetFromJsonAsync<Product>($"/api/products/{id}");
}
// registration
builder.Services.AddHttpClient<ProductClient>(c =>
    c.BaseAddress = new Uri("http://product-service"))
    .AddStandardResilienceHandler();
```

**One-to-one answer:** "I use `IHttpClientFactory`, pass the correlation context and handle 404 and timeouts explicitly."

### 79. How would you implement asynchronous communication using RabbitMQ?
**Technical answer:** Declare a durable queue, publish persistent messages, consume with manual acknowledgement and dead-letter failures.

**Simple explanation:** Put a task in a box; a worker picks it up.

**Practical example (Node.js, `amqplib`):**
```js
const amqp = require('amqplib');

async function main() {
  const conn = await amqp.connect('amqp://localhost');
  const ch = await conn.createConfirmChannel();
  await ch.assertQueue('orders', { durable: true });

  // producer
  ch.sendToQueue('orders', Buffer.from(JSON.stringify({ orderId: 1 })),
                 { persistent: true });
  await ch.waitForConfirms();

  // consumer
  ch.prefetch(10);
  ch.consume('orders', msg => {
    try {
      console.log('Processing', JSON.parse(msg.content));
      ch.ack(msg);
    } catch {
      ch.nack(msg, false, false); // dead-letters if a DLX is configured
    }
  });
}
main();
```

**One-to-one answer:** "I store processed message IDs so a redelivery does not repeat the work."

### 80. How would you containerize Microservices using Docker?
**Technical answer:** A multi-stage Dockerfile per service; Docker Compose for local development.

**Simple explanation:** Pack the app with everything it needs in one box.

**Practical example:**
```dockerfile
FROM mcr.microsoft.com/dotnet/sdk:10.0 AS build
WORKDIR /src
COPY . .
RUN dotnet publish -c Release -o /app

FROM mcr.microsoft.com/dotnet/aspnet:10.0
WORKDIR /app
COPY --from=build /app .
USER $APP_UID
ENTRYPOINT ["dotnet", "OrderService.dll"]
```
```bash
docker compose up --build
```

**One-to-one answer:** "I keep images small, run as non-root and pass configuration through environment variables."

### 81. How would you deploy Microservices using Kubernetes?
**Technical answer:** A Deployment and Service per microservice, with ConfigMaps, Secrets, probes, resource limits, autoscaling and an Ingress or Gateway.

**Simple explanation:** Kubernetes is a manager that keeps the requested number of copies running.

**Practical example:**
```yaml
apiVersion: apps/v1
kind: Deployment
metadata: { name: order-service }
spec:
  replicas: 3
  selector: { matchLabels: { app: order } }
  template:
    metadata: { labels: { app: order } }
    spec:
      containers:
      - name: order
        image: myrepo/order:1.0
        ports: [{ containerPort: 8080 }]
        readinessProbe: { httpGet: { path: /health, port: 8080 } }
        resources: { requests: { cpu: 100m, memory: 128Mi } }
---
apiVersion: v1
kind: Service
metadata: { name: order-service }
spec:
  selector: { app: order }
  ports: [{ port: 80, targetPort: 8080 }]
```
```bash
kubectl apply -f order.yaml
kubectl rollout status deployment/order-service
```

**One-to-one answer:** "Rolling updates and readiness probes help me release without downtime, and `rollout undo` rolls back."

### 82. How would you implement centralized exception handling?
**Technical answer:** A global handler in each service returning a standard `ProblemDetails` response, with logs sent to a central store.

**Simple explanation:** One common complaint desk.

**Practical example:**
```csharp
public class GlobalHandler(ILogger<GlobalHandler> log) : IExceptionHandler
{
    public async ValueTask<bool> TryHandleAsync(
        HttpContext ctx, Exception ex, CancellationToken ct)
    {
        log.LogError(ex, "Unhandled error {TraceId}", ctx.TraceIdentifier);
        ctx.Response.StatusCode = 500;
        await ctx.Response.WriteAsJsonAsync(new {
            title = "Something went wrong", traceId = ctx.TraceIdentifier }, ct);
        return true;
    }
}
builder.Services.AddExceptionHandler<GlobalHandler>();
builder.Services.AddProblemDetails();
app.UseExceptionHandler();
```

**One-to-one answer:** "I never expose stack traces to clients; I return a trace ID that support can search."

### 83. How would you perform unit and integration testing for Microservices?
**Technical answer:** Unit tests with xUnit and mocks, integration tests with `WebApplicationFactory` and Testcontainers, contract tests with Pact, and a few end-to-end tests.

**Simple explanation:** Test each service alone, then test the agreements between them.

**Practical example:**
```csharp
public class HealthTests(WebApplicationFactory<Program> f)
    : IClassFixture<WebApplicationFactory<Program>>
{
    [Fact]
    public async Task Health_returns_200()
    {
        var res = await f.CreateClient().GetAsync("/health");
        Assert.Equal(HttpStatusCode.OK, res.StatusCode);
    }
}
```

**One-to-one answer:** "Contract tests catch breaking API changes without starting every service."

### 84. How would you implement a CI/CD pipeline for Microservices?
**Technical answer:** A pipeline per service: build, test, scan, build image, push, deploy to staging, verify, then production with rollback.

**Simple explanation:** An automatic assembly line from code to server.

**Practical example (GitHub Actions):**
```yaml
name: order-service
on:
  push:
    branches: [main]
    paths: ['OrderService/**']
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-dotnet@v4
        with: { dotnet-version: '10.0.x' }
      - run: dotnet test OrderService.Tests
      - run: docker build -t order-service:${{ github.sha }} OrderService
      # next: registry login, push, deploy
```

**One-to-one answer:** "Path filters build only what changed, and I deploy the same tested image to every environment."

### 85. How would you convert an existing Monolithic application into Microservices?
**Technical answer:** Incrementally, using the **Strangler Fig** pattern: find boundaries, modularize, add tests, place a gateway in front, extract one service and its data, shift traffic, repeat.

**Simple explanation:** Renovate one room at a time while still living in the house.

**Practical example:** Extract Notification first: the monolith publishes `OrderPlaced`, the new service sends the email, then the old code is removed.

**One-to-one answer:** "I would not rewrite everything at once. I start with a low-risk module that gives clear value."

---

## Part 6: Scenario-Based Questions

### 86. If one Microservice goes down, how will you prevent the entire application from failing?
**Technical answer:** Multiple replicas, health checks, timeouts, circuit breakers, bulkheads, fallbacks and queues.

**Simple explanation:** One closed counter should not close the whole bank.

**Practical example:**
```js
let suggestions = [];
try {
  const r = await fetch('http://recommend/api', { signal: AbortSignal.timeout(500) });
  if (r.ok) suggestions = await r.json();
} catch { /* show the page without suggestions */ }
```

**One-to-one answer:** "I separate critical from optional dependencies. Optional ones degrade gracefully; critical ones fail quickly with a clear message."

### 87. If the Payment Service fails after an order is created, how will you handle it?
**Technical answer:** Keep the order as `PaymentPending`, retry safely with an idempotency key, check the gateway's status, and compensate (cancel, release stock) if it definitely fails.

**Simple explanation:** Do not guess. Check whether money moved.

**Practical example:**
```
Pending ── success ─→ Paid
        ── declined ─→ Cancelled + release stock
        ── timeout ──→ query gateway / wait for webhook → reconcile
```

**One-to-one answer:** "A timeout is not a failure. The customer may already be charged, so I verify before retrying or cancelling."

### 88. If the Product Service receives one million requests, how will you scale it?
**Technical answer:** First ask over what period. Then use CDN and Redis caching, horizontal autoscaling, database indexes, read replicas, a search engine, rate limiting and load testing.

**Simple explanation:** Answer common questions from memory instead of the database.

**Practical example:**
```csharp
var json = await cache.GetStringAsync($"product:{id}");
if (json is null) {
    var p = await db.Products.FindAsync(id);
    if (p is null) return Results.NotFound();
    json = JsonSerializer.Serialize(p);
    await cache.SetStringAsync($"product:{id}", json,
        new DistributedCacheEntryOptions {
            AbsoluteExpirationRelativeToNow = TimeSpan.FromMinutes(5) });
}
return Results.Content(json, "application/json");
```

**One-to-one answer:** "One million per day averages about 12 requests per second; one million per minute is about 16,700. The design is very different, so I ask first."

### 89. If two Microservices need the same data, how will you manage it?
**Technical answer:** One service owns it. Others call its API or keep a read-only copy updated by events.

**Simple explanation:** One original, others keep photocopies.

**Practical example:** User Service publishes `UserAddressChanged`; Delivery Service updates its local copy.

**One-to-one answer:** "I avoid a shared database and decide how much staleness the business accepts."

### 90. If a database transaction fails across multiple Microservices, how will you handle it?
**Technical answer:** Use a Saga with compensating actions, an outbox, idempotent consumers, retries, dead-letter queues and reconciliation.

**Simple explanation:** Undo the earlier steps in a planned way.

**Practical example:** Shipping fails → refund payment → release stock → mark order cancelled.

**One-to-one answer:** "I cannot roll back another service's committed data, so I run a business-level reversal, and it must be retryable."

### 91. If an API Gateway goes down, what will happen?
**Technical answer:** With a single instance, external clients cannot reach services even though they are running. It is a single point of failure.

**Simple explanation:** If the only door is locked, nobody gets in.

**Practical example:** Run several gateway replicas across zones behind a redundant load balancer with health checks.

**One-to-one answer:** "I keep the gateway stateless and lightweight so it is easy to replicate. Internal service and queue processing can continue."

### 92. If multiple users purchase the last available product simultaneously, how will you handle it?
**Technical answer:** Use an atomic conditional update or optimistic concurrency, owned by the Inventory Service.

**Simple explanation:** Only the first person gets the last item.

**Practical example:**
```sql
UPDATE Inventory SET Stock = Stock - 1
WHERE ProductId = @id AND Stock >= 1;
-- 1 row affected: success. 0 rows: out of stock.
```

**One-to-one answer:** "I do not read stock and then write it in two unprotected steps. For flash sales I may add a queue and a temporary reservation with expiry."

### 93. If a Microservice response is very slow, how will you troubleshoot it?
**Technical answer:** Check metrics and recent deployments, follow a trace, read logs, then examine queries, dependencies, CPU, memory, thread and connection pools.

**Simple explanation:** Find where the time goes before fixing anything.

**Practical example:** A trace shows 1.8 s in one query; adding an index fixes it.
```sql
CREATE INDEX IX_Orders_UserId ON Orders(UserId);
```

**One-to-one answer:** "I measure first, mitigate the user impact (rollback or scale), then fix the root cause and add an alert."

### 94. If a developer changes an API contract, how will you prevent breaking other services?
**Technical answer:** Backward-compatible changes, versioning, contract tests in CI and a deprecation period.

**Simple explanation:** Add new things; do not suddenly remove old ones.

**Practical example:** Add `fullName` but keep `name`; introduce `/api/v2/users` for breaking changes.

**One-to-one answer:** "I use expand and contract: add the new field, migrate consumers, then remove the old one."

### 95. If a Monolithic application becomes difficult to maintain, how will you migrate it to Microservices?
**Technical answer:** Diagnose the pain first, modularize, then use Strangler Fig with data separation, monitoring and rollback.

**Simple explanation:** Clean the house before moving rooms out.

**Practical example:** Add tests → define module interfaces → extract Reports → route `/reports` to the new service → increase traffic gradually.

**One-to-one answer:** "If the problem is only messy code, a modular monolith may be enough. I migrate only where independence brings value."

---

## Part 7: One-to-One Technical Interview

### 96. Explain Monolithic Architecture and Microservices Architecture with a real-world example.
**Technical answer:** A monolith is one deployable unit; microservices are independently deployable, business-focused services.

**Simple explanation:** A monolith is a single chef doing everything in one kitchen. Microservices are a food court where each stall runs itself.

**Practical example:** In a food app, a monolith holds users, menu, orders, payment and delivery together. In microservices, each is a separate service.

**One-to-one answer:** "In a monolith, a payment change redeploys the whole food app. With microservices I deploy only Payment, but I must handle network failures and data consistency."

### 97. Explain the complete request-response flow in Microservices Architecture.
**Technical answer:** Client → DNS → load balancer → API gateway (TLS, token check, rate limit, routing) → service → its database and other services → response back the same way. Slow follow-up work goes through a broker.

**Simple explanation:** Reception, department, records, reply.

**Practical example:**
```
1. POST /api/orders with JWT
2. Load balancer → Gateway (validate, route)
3. Order Service validates token and input
4. Calls Product/Inventory to check and reserve stock
5. Saves order (Pending) + outbox event
6. Returns 202 Accepted with orderId
7. Broker → Payment → PaymentCompleted → Order = Paid → Notification
```

**One-to-one answer:** "A correlation ID travels with every call and message, so I can trace the whole journey."

### 98. If you were asked to design a BloodFinder application using Microservices, how would you divide its services?
**Technical answer:** Split by capability:

| Service | Responsibility | Data |
|---|---|---|
| Identity | Login, roles | Accounts |
| Donor | Profile, blood group, eligibility, consent, availability | Donors |
| Blood Request | Create and track requests | Requests |
| Matching | Find compatible nearby donors | Geo index |
| Blood Bank | Hospital and bank stock | Inventory |
| Notification | SMS, email, push | Delivery log |

**Simple explanation:** Each service handles one part of finding blood.

**Practical example:** `BloodRequestCreated` → Matching finds compatible donors → Notification alerts them → donor accepts → request updated.

**One-to-one answer:** "I would protect health and location data, share contact details only with consent, and leave final medical screening to qualified staff. For a first version I would likely build a modular monolith with these same modules."

### 99. What challenges have you faced while implementing Monolithic or Microservices Architecture?
**Technical answer:** Use the STAR method: Situation, Task, Action, Result.

**Simple explanation:** Tell one true story: the problem, what *you* did and what improved.

**Practical example (template, replace with your own facts):**
> "In my [project], [problem, such as duplicate orders after retries]. I was responsible for [task]. I [action, such as added an idempotency key and a unique index]. As a result, [measured or observed result]."

**One-to-one answer:** Only describe work you really did, because follow-up questions go deep. If you are a fresher, say: "I have not run microservices in production. In my practice project, the challenge was..."

### 100. If you were given a new project, how would you decide between Monolithic and Microservices Architecture?
**Technical answer:** Evaluate team size, domain clarity, scaling and availability needs, consistency needs, release frequency, DevOps maturity, budget and deadline.

**Simple explanation:** Choose what fits the need, not the fashion.

**Practical example:**

| Factor | Favours monolith | Favours microservices |
|---|---|---|
| Team | Small | Many teams |
| Domain | Still changing | Well understood |
| Load | Fairly even | Very uneven |
| DevOps | Limited | Mature |

**One-to-one answer:** "I would ask those questions, start with a modular monolith by default, and record the reasons and the triggers for splitting later."

---

## Quick Revision

| Term | One line |
|---|---|
| Monolith | One deployable unit |
| Microservices | Independently deployable services |
| API Gateway | Single entry point |
| Circuit Breaker | Fail fast when a dependency is unhealthy |
| Saga | Local transactions with compensation |
| Outbox | Save data and event together |
| Idempotency | Repeating a request has the same effect as once |
| CQRS | Separate read and write models |
| Strangler Fig | Replace a monolith step by step |

**Interview formula:** Define → give an example → state the trade-off → say when you would use it.

**Follow-ups to prepare:** How do you avoid duplicate messages? What is the difference between choreography and orchestration? Why not start with microservices?
