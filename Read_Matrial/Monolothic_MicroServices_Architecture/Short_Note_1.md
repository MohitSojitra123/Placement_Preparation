# Monolithic and Microservices Architecture: 100 Interview Questions and Answers

**How to use this guide.** Each question has:
- **Simple explanation:** understand the idea
- **Example:** a practical picture or code
- **Technical answer:** precise wording for a technical round
- **One-to-one answer:** how to say it naturally to an interviewer

The code samples are short teaching examples (Node.js, Express, MongoDB). Add validation, error handling and security before using them in production.

**Contents**
- Section 1: Technical Questions (Q1–Q35)
- Section 2: Practical Questions (Q36–Q70)
- Section 3: One-to-One Questions (Q71–Q100)
- Quick Revision Sheet

---

# Section 1: Technical Interview Questions

## A. Monolithic Architecture

### Q1. What is Monolithic Architecture? Explain its structure with a real-world example.
**Simple explanation:** The whole application is built, run and deployed as **one unit**. Login, products, orders and payments live in one codebase and one server process.

**Real-world example:** A shopping mall under one roof. Every shop shares the same building, electricity and entrance.

```
          Browser / Mobile
                 |
   +-----------------------------+
   |   ONE application           |
   |  Auth | Product | Order     |
   |  Payment | Notification     |
   +-----------------------------+
                 |
           One database
```

**Technical answer:** A monolith is a single deployable unit where all business modules run in the same process, call each other through in-memory function calls and usually share one database.

**One-to-one answer:** "A monolith is one application with all features inside it. In a college project I would keep students, fees and attendance in one Node.js server with one database."

### Q2. What are the main characteristics of Monolithic Architecture?
**Simple explanation:** Everything is together.
- One codebase and one build
- One deployment
- Usually one shared database
- Modules talk by direct function calls
- One technology stack
- The whole app scales together

**Example:** Changing only the salary formula still means redeploying the whole HR application.

**Technical answer:** Single deployable artifact, shared memory and process, centralized data, a uniform stack and coarse-grained scaling.

**One-to-one answer:** "The key point is *one unit*: one repository, one deployment and one place to check logs."

### Q3. What are the advantages and disadvantages of Monolithic Architecture?

| Advantages | Disadvantages |
|---|---|
| Easy to start and develop | Becomes hard to understand as it grows |
| Easy to test end to end | A small change needs a full redeploy |
| Simple deployment | One crash can stop everything |
| Fast in-process calls | Cannot scale one module alone |
| Easy database transactions | Locked into one stack |

**Example:** A 3-person startup ships a monolith in weeks. With 50 developers on the same code, merge conflicts and slow releases appear.

**Technical answer:** It trades operational simplicity and ACID transactions for weaker fault isolation, coupled releases and coarse scaling.

**One-to-one answer:** "For a small team it is a strength. The problems come mainly with size and poor internal structure."

### Q4. Explain the different layers of Monolithic Architecture.
**Simple explanation:** Code is split by responsibility, like a restaurant: waiter, chef, storeroom.
1. **Presentation layer:** UI or API routes and controllers
2. **Business layer:** services with the rules
3. **Data access layer:** repositories and models
4. **Database:** stores the data

**Example:**
```js
// route -> controller -> service -> model
router.post('/salary', salaryController.create);

async function create(req, res) {             // controller: HTTP only
  const salary = await salaryService.generate(req.body.employeeId);
  res.status(201).json(salary);
}

async function generate(employeeId) {         // service: business rule
  const emp = await Employee.findById(employeeId);   // model: data
  return Salary.create({ employeeId, amount: emp.basic * 1.2 });
}
```

**Technical answer:** Layering separates concerns: controllers handle HTTP, services hold domain logic and repositories handle persistence. Dependencies point downward.

**One-to-one answer:** "I keep controllers thin and put logic in services, so I can test the rules without HTTP."

### Q5. What is the difference between Monolithic Architecture and Layered Architecture?
**Simple explanation:** They answer different questions.
- **Monolithic** = *how you deploy* (one unit)
- **Layered** = *how you organise code* (UI, logic, data)

**Example:** A MERN app deployed as one server, with controllers, services and models inside, is **both** monolithic and layered. A single 3,000-line `server.js` is monolithic but not layered. A microservice can also be layered inside.

**Technical answer:** Monolith is a deployment style; layered is a logical code-organisation pattern. They are independent choices.

**One-to-one answer:** "They are not opposites. Most good monoliths are layered."

### Q6. How does communication happen between different modules in a Monolithic Application?
**Simple explanation:** One module just calls another module's function. No network is needed.

**Example:**
```js
// salary.service.js
const attendanceService = require('../attendance/attendance.service');

async function calculate(employeeId, month) {
  const days = await attendanceService.countPresentDays(employeeId, month);
  return days * 1000;
}
```
Other options are **in-process events** (`EventEmitter`) and shared database tables (avoid where possible).

**Technical answer:** In-memory method calls, optionally through interfaces or an internal event bus. They are fast and can share one transaction.

**One-to-one answer:** "Direct service calls. I call another module's service, not its database model, so the boundary stays clean."

### Q7. What is tightly coupled architecture? How does it affect a Monolithic Application?
**Simple explanation:** Parts depend so much on each other's internal details that changing one breaks another. Like earphones tangled together.

**Example:**
```js
// BAD: Salary reads Attendance's internal fields directly
const rows = await AttendanceModel.find({ emp: id, st: 'P' });
```
If Attendance renames `st` to `status`, Salary silently returns zero.

**Effect:** risky changes, hard testing, slow releases, and fear of touching old code.

**Technical answer:** High coupling means modules depend on concrete implementations and shared state, so changes ripple across the system.

**One-to-one answer:** "I reduce it by exposing a small service function per module and hiding the schema behind it."

### Q8. What is the difference between tightly coupled and loosely coupled architecture?

| Tightly coupled | Loosely coupled |
|---|---|
| Knows internal details | Knows only a public contract |
| One change breaks others | Changes stay local |
| Hard to test | Easy to mock and test |
| A wired-in bulb | A plug and socket |

**Example:**
```js
// Loose: Order does not care who sends the email
eventBus.emit('order.placed', { orderId });
eventBus.on('order.placed', sendEmail);
```

**Technical answer:** Loose coupling comes from interfaces, dependency injection, events and clear data ownership.

**One-to-one answer:** "Loose coupling means I can replace one part without rewriting the others. A monolith can be loosely coupled too."

### Q9. How does deployment work in Monolithic Architecture?
**Simple explanation:** Build the whole app once, put it on a server and restart.

**Example:**
```bash
git pull
npm ci
npm run build          # React build
pm2 reload hr-app      # rolling restart in cluster mode
```
Flow: code → tests → build one artifact → staging → production. For zero downtime, run two or more instances behind a load balancer and update them one at a time.

**Technical answer:** A single artifact (such as one Docker image) is released through CI/CD using rolling or blue-green deployment. Rollback means redeploying the previous version.

**One-to-one answer:** "One pipeline, one image. It is simple, but every small change releases everything."

### Q10. What happens if one module fails in a Monolithic Application?
**Simple explanation:** It depends on the failure.
- A handled error in one request: only that request fails.
- A memory leak, infinite loop or unhandled crash: **the whole app** slows or stops, because all modules share one process.

**Example:** A report module with `while(true){}` blocks the Node.js event loop, so even login stops responding.

**Technical answer:** Fault isolation is weak because of shared CPU, memory, event loop and connection pool. Mitigate with error handling, timeouts, worker threads or job queues, and several instances.

**One-to-one answer:** "Not every bug takes down everything, but resource problems can. I move heavy work to a background worker."

### Q11. How do you scale a Monolithic Application?
**Simple explanation:** Get a bigger server, or run more copies of the same app.

```
           Load Balancer
        /        |        \
     App 1     App 2     App 3
        \        |        /
     Database + Redis cache
```

**Steps:** make the app stateless (sessions in Redis or JWT), add a load balancer, add caching and database indexes, add read replicas, and move slow jobs to a queue.

**Technical answer:** Vertical scaling, or horizontal cloning behind a load balancer. The limit is that you replicate every module even if only one is busy.

**One-to-one answer:** "I first find the bottleneck, which is often the database, and only then add instances."

### Q12. What are the common challenges when maintaining a large Monolithic Application?
- Large codebase that is hard to learn
- Hidden dependencies between modules
- Slow builds and tests
- Frequent merge conflicts
- Risky releases
- Hard to upgrade libraries or frameworks

**Example:** Upgrading one library for reports unexpectedly breaks payments.

**Solutions:** module boundaries, ownership per team, automated tests, feature flags, code reviews and a move towards a modular monolith.

**Technical answer:** The main costs are cognitive load, coupling and a shared release train.

**One-to-one answer:** "The real enemy is missing boundaries. I would add them before thinking about microservices."

### Q13. What is a Modular Monolith? How is it different from a traditional Monolith?
**Simple explanation:** Still **one deployment**, but inside it are clearly separated modules with strict rules. Like a house with proper rooms instead of one big hall.

```
src/modules/
  employee/   index.js  (public functions only)
  salary/     index.js
  attendance/ index.js
```
```js
const employee = require('../employee');   // allowed: public API
// require('../employee/employee.model')   // not allowed
```

| Traditional monolith | Modular monolith |
|---|---|
| Anyone calls anything | Only public interfaces |
| Shared tables | Each module owns its data |
| Hard to split later | Easy to extract a service |

**Technical answer:** A single deployable with enforced domain boundaries and data ownership.

**One-to-one answer:** "It is my usual starting point: simple operations now and a clear path to microservices later."

### Q14. Can a Monolithic Application handle thousands or millions of users? Explain.
**Simple explanation:** **Yes**, if it is designed well. Shopify and Stack Overflow are widely cited examples of large monolith-style systems.

**How:** many stateless instances, load balancer, Redis cache, CDN, indexed database, read replicas, queues, and later partitioning or sharding.

**Example:** A product page served from cache never touches the database, so the same servers handle far more requests.

**Technical answer:** Capacity depends on bottlenecks (usually the database and I/O), not on the architecture label. "Registered users" also differs from requests per second.

**One-to-one answer:** "Yes. I would ask for peak requests per second first, then load test."

### Q15. When should a company choose Monolithic Architecture instead of Microservices?
Choose a monolith when:
- The team is small
- The product is new and requirements keep changing
- Budget and DevOps skills are limited
- Domain boundaries are not clear
- Strong transactions are important

**Example:** A startup building an MVP for a clinic booking app.

**Technical answer:** Prefer a monolith when the cost of distribution (network failures, data consistency, operations) is greater than the benefit of independent scaling and deployment.

**One-to-one answer:** "I start with a modular monolith and split only when there is a real reason."

---

## B. Microservices Architecture

### Q16. What is Microservices Architecture? Explain with a real-world example.
**Simple explanation:** The application is many **small independent services**, each doing one business job, each deployable on its own. Like a food court: each stall has its own kitchen and staff.

```
Client -> API Gateway -> User Service    -> User DB
                      -> Product Service -> Product DB
                      -> Order Service   -> Order DB
                      -> Payment Service -> Payment DB
```

**Real-world example:** Netflix and Amazon are well-known users of this style.

**Technical answer:** A distributed system of independently deployable services organised around business capabilities, owning their data and communicating over the network.

**One-to-one answer:** "Each service owns one business area and its data, and can be released without releasing the others."

### Q17. What are the main characteristics of Microservices Architecture?
- Single business responsibility
- Independent deployment and scaling
- Own database
- Communication by APIs or messages
- Design for failure
- Automation (CI/CD, containers)
- Small team ownership
- Technology freedom

**Example:** Payment service deploys on Tuesday; Product service does not change.

**Technical answer:** Loose coupling, high cohesion, decentralized data and governance, and observability.

**One-to-one answer:** "If two services must always be deployed together, they are not really independent."

### Q18. What are the advantages and disadvantages of Microservices?

| Advantages | Disadvantages |
|---|---|
| Scale only what is busy | Network delays and failures |
| Independent releases | Complex data consistency |
| Better fault isolation | Harder debugging and testing |
| Teams work separately | More infrastructure cost |
| Technology flexibility | Needs monitoring and DevOps skill |

**Example:** During a sale, run 10 copies of Order Service and only 2 of User Service.

**Technical answer:** You gain organisational and scaling independence and pay with distributed-system complexity.

**One-to-one answer:** "They solve team and scale problems, but they are not free."

### Q19. What is the difference between a Monolithic Application and a Microservices Application?

| Point | Monolith | Microservices |
|---|---|---|
| Deployment | One unit | Many units |
| Database | Usually shared | One per service |
| Communication | Function calls | HTTP, gRPC, messages |
| Scaling | Whole app | Per service |
| Failure | Can affect all | Can be isolated |
| Transactions | Easy (ACID) | Saga, eventual consistency |
| Debugging | Easier | Needs tracing |

**Example:** `userService.get(id)` in a monolith becomes `GET http://user-service/users/:id` in microservices.

**Technical answer:** The central difference is the unit of deployment and data ownership.

**One-to-one answer:** "In-process calls become network calls, and that one change creates most of the new problems."

### Q20. What is Service Independence in Microservices?
**Simple explanation:** A service can be developed, deployed, scaled and fail **without forcing others to change**.

**Example:** Notification Service is down. Orders still succeed; emails wait in a queue and go out later.

**Needs:** own database, stable versioned APIs, backward-compatible changes and asynchronous messaging where possible.

**Technical answer:** Independent deployability through loose coupling and contract compatibility.

**One-to-one answer:** "My test is: can I deploy this service on its own today without asking another team?"

### Q21. How do different microservices communicate with each other?
1. **Synchronous:** REST or gRPC (ask and wait)
2. **Asynchronous:** message queue or event stream (send and continue)

```js
// sync
const res = await fetch('http://user-service:4001/users/42',
  { signal: AbortSignal.timeout(2000) });
// async
channel.sendToQueue('order.created', Buffer.from(JSON.stringify({ orderId })));
```

**Technical answer:** Request/response over HTTP or gRPC, or event-based messaging through RabbitMQ or Kafka.

**One-to-one answer:** "If I need the answer right now I use HTTP. If it can happen later, I publish an event."

### Q22. What is the difference between synchronous and asynchronous communication?

| Synchronous | Asynchronous |
|---|---|
| Caller waits | Caller does not wait |
| Like a phone call | Like a WhatsApp message |
| Both must be up | Receiver can be down for a while |
| Simple to follow | Harder to trace; may arrive twice |

**Example:** Checking stock before confirming an order is synchronous. Sending the invoice email is asynchronous.

**Technical answer:** Synchronous creates temporal coupling; asynchronous removes it but brings eventual consistency. Note that JavaScript `await` over HTTP is still synchronous communication between services.

**One-to-one answer:** "I use async for side effects like email, SMS and analytics."

### Q23. What is REST API communication in Microservices?
**Simple explanation:** Services talk using HTTP, URLs, methods and usually JSON.

| Method | Use |
|---|---|
| GET | read |
| POST | create |
| PUT / PATCH | update |
| DELETE | remove |

**Example:**
```js
app.get('/users/:id', async (req, res) => {
  const user = await User.findById(req.params.id).select('name email');
  if (!user) return res.status(404).json({ message: 'User not found' });
  res.json(user);
});
```

**Technical answer:** Stateless, resource-oriented communication over HTTP using standard status codes. Add timeouts, retries for safe operations and versioning.

**One-to-one answer:** "REST is my default for simple request and response. For heavy internal traffic I would consider gRPC."

### Q24. What is API Gateway? Why is it used in Microservices?
**Simple explanation:** One **front door** for all clients, like a hotel reception.

**Jobs:** routing, authentication, rate limiting, logging, TLS, CORS and sometimes combining responses.

```js
const { createProxyMiddleware } = require('http-proxy-middleware');
app.use(createProxyMiddleware({
  target: 'http://user-service:4001', pathFilter: '/users' }));
app.use(createProxyMiddleware({
  target: 'http://order-service:4003', pathFilter: '/orders' }));
```
Tools: Nginx, Kong, AWS API Gateway.

**Technical answer:** A reverse proxy that hides internal topology and centralises cross-cutting concerns. Run several copies so it is not a single point of failure.

**One-to-one answer:** "The client knows one URL. I keep business logic out of the gateway."

### Q25. What is Service Discovery? Why is it required?
**Simple explanation:** A phone book for services. Containers start and stop, so IP addresses change.

**Example:** In Docker Compose or Kubernetes you simply call `http://user-service:4001`, and DNS finds it.

**Types:** client-side (client asks a registry such as Consul or Eureka) and server-side (a load balancer or Kubernetes Service does it).

**Technical answer:** Dynamic resolution of healthy instance addresses through a registry or platform DNS.

**One-to-one answer:** "I never hard-code IPs. On Kubernetes, built-in DNS is usually enough."

### Q26. What is Load Balancing? How does it work in Microservices?
**Simple explanation:** Sharing requests across several copies, like opening more billing counters.

```nginx
upstream order_service {
  least_conn;
  server order1:4003;
  server order2:4003;
}
```
**Methods:** round robin, least connections, weighted, IP hash. Health checks remove broken instances.

**Technical answer:** Distribution at L4 (TCP) or L7 (HTTP), server-side or client-side, for throughput and availability.

**One-to-one answer:** "For it to work well, services should be stateless so any copy can serve any request."

### Q27. What is Database per Service Pattern?
**Simple explanation:** Each service owns its data. Others must ask through its API or events.

```
User Service -> userdb     Order Service -> orderdb
```
**Example:** Order stores `userId`, not the whole user table. It may keep a snapshot such as the delivery address at order time.

**Technical answer:** Private persistence per service (separate database or at least separate schema and credentials), enabling independent schema change and technology choice.

**One-to-one answer:** "Ownership matters more than the number of database servers."

### Q28. Why should microservices avoid sharing the same database?
- A schema change can break other services
- They become secretly coupled
- One heavy query slows everyone
- No clear data owner
- Cannot scale or change database type separately

**Example:** Renaming `users.name` to `full_name` breaks Order, Payment and Report services at once.

**Technical answer:** A shared database is an implicit integration contract that destroys independent deployability, giving a "distributed monolith".

**One-to-one answer:** "It may be acceptable for a short time during migration, but I would not keep it."

### Q29. What is Inter-Service Communication?
**Simple explanation:** Any way one service talks to another.

| Style | Tool | Good for |
|---|---|---|
| Request/response | REST, gRPC | Immediate answers |
| Queue (one consumer) | RabbitMQ | Background jobs |
| Publish/subscribe | Kafka, RabbitMQ exchange | Many interested services |

**Example:** `OrderPlaced` is heard by Inventory, Email and Analytics.

**Technical answer:** Network communication that needs timeouts, retries, idempotency, authentication and versioned contracts.

**One-to-one answer:** "I always assume the network can fail."

### Q30. What is Fault Tolerance in Microservices?
**Simple explanation:** The system keeps working, maybe with fewer features, when something fails. Like a car with a spare tyre.

**Techniques:** timeouts, retries with backoff, circuit breaker, bulkhead, fallback, redundancy and queues.

**Example:** Recommendation Service fails, so show popular products instead.
```js
const recs = await getRecs(userId).catch(() => popularProducts);
```

**Technical answer:** Containing failures to avoid cascades and degrading gracefully.

**One-to-one answer:** "Failure is normal, so I decide in advance what each screen does when a dependency is down."

### Q31. What is Circuit Breaker Pattern? Explain how it works.
**Simple explanation:** Like an electrical fuse. If a service keeps failing, stop calling it for a while.

```
CLOSED --(too many failures)--> OPEN
OPEN   --(wait some seconds)--> HALF-OPEN
HALF-OPEN --success--> CLOSED
HALF-OPEN --failure--> OPEN
```
- **Closed:** calls pass normally
- **Open:** fail immediately or use fallback
- **Half-open:** a few test calls

**Example:** Payment is down, so reply "Payment pending, we will retry" in milliseconds instead of hanging.

**Technical answer:** A state machine around remote calls that prevents resource exhaustion and gives the dependency time to recover.

**One-to-one answer:** "In Node.js I use the `opossum` library, together with timeouts and a fallback." (Code in Q57.)

### Q32. What is Distributed Tracing? Why is it important?
**Simple explanation:** A tracking number that follows one request through all services, like courier tracking.

```
traceId abc123
Gateway      20 ms
 Order      480 ms
  Payment   430 ms   <- slow part
```
**Tools:** OpenTelemetry with Jaeger, Zipkin or Grafana Tempo.

**Technical answer:** A trace is a tree of timed spans; context is passed in headers such as `traceparent`.

**One-to-one answer:** "Without tracing you guess which service is slow. With it you can see it."

### Q33. What is Event-Driven Architecture? How does it work with Microservices?
**Simple explanation:** A service announces *something happened*; interested services react.

```
Order Service --"OrderPlaced"--> Broker --> Inventory
                                        --> Notification
                                        --> Analytics
```
**Example event:**
```json
{ "eventId": "e-91", "type": "OrderPlaced", "orderId": "o-5", "total": 999 }
```

**Technical answer:** Producers publish immutable facts to a broker; consumers subscribe independently. Delivery is commonly at-least-once, so consumers must be idempotent.

**One-to-one answer:** "I can add a new consumer without touching the Order Service."

### Q34. What is the role of message brokers such as RabbitMQ and Apache Kafka?
**Simple explanation:** A post office between services. It holds messages until they are processed.

| RabbitMQ | Kafka |
|---|---|
| Message queue with flexible routing | Distributed append-only log |
| Message usually removed after acknowledgement (classic and quorum queues) | Kept for a retention period |
| Great for tasks and jobs | Great for high-volume streams and replay |
| Order per queue, affected by redelivery and multiple consumers | Order within a partition |

**Example:** Send-email jobs go to RabbitMQ. A clickstream that analytics must replay goes to Kafka.

**Technical answer:** Brokers give decoupling, buffering, load levelling and redelivery.

**One-to-one answer:** "For simple background tasks I choose RabbitMQ. For event history and huge volume I choose Kafka."

### Q35. What is the difference between Horizontal Scaling and Vertical Scaling in Microservices?

| Horizontal (scale out) | Vertical (scale up) |
|---|---|
| Add more instances | Add CPU or RAM |
| Needs stateless design | Usually no code change |
| Better availability | Single point of failure remains |
| Very high ceiling | Limited by machine size |

**Example:**
```bash
docker compose up -d --scale order-service=3
```
(The service must not fix `container_name` or a single host port.)

**Technical answer:** Microservices allow scaling each service independently on its own metrics.

**One-to-one answer:** "Horizontal for stateless APIs; vertical is often the quick first step for a database."

---

# Section 2: Practical-Based Interview Questions

## A. Monolithic Architecture: Practical Questions

### Q36. You are developing an Employee Management System using MERN Stack. How would you structure the project using Monolithic Architecture?
**Simple explanation:** One Express backend, one MongoDB database, one React frontend, organised **by feature**.

```
React (client)  ->  Express API (all modules)  ->  MongoDB
```
**Steps:** create `client/` and `server/`; give each feature its own routes, controller, service and model; keep auth and error handling shared; serve the React build from Express or Nginx.

**Technical answer:** A feature-based (vertical slice) layered monolith with shared cross-cutting middleware.

**One-to-one answer:** "I group by module, not by file type, so everything about attendance is in one folder."

### Q37. Create a folder structure for a Monolithic Node.js and Express.js application containing User, Employee, Attendance, and Salary modules.
```
ems-server/
├── src/
│   ├── modules/
│   │   ├── user/
│   │   │   ├── user.routes.js
│   │   │   ├── user.controller.js
│   │   │   ├── user.service.js
│   │   │   └── user.model.js
│   │   ├── employee/     (same 4 files)
│   │   ├── attendance/   (same 4 files)
│   │   └── salary/       (same 4 files)
│   ├── middlewares/
│   │   ├── auth.js
│   │   ├── role.js
│   │   └── errorHandler.js
│   ├── config/db.js
│   ├── utils/AppError.js
│   ├── app.js            (express setup and routes)
│   └── server.js         (connect DB, listen)
├── tests/
├── .env.example
└── package.json
```
**Technical answer:** Separating `app.js` from `server.js` lets tests import the app without opening a port.

**One-to-one answer:** "A new developer can open `modules/salary` and see the whole feature."

### Q38. How would you implement authentication and authorization in a Monolithic Application using JWT and RBAC?
**Simple explanation:** **Authentication** = who are you? **Authorization** = what may you do? RBAC gives permissions by role.

```js
const bcrypt = require('bcrypt');
const jwt = require('jsonwebtoken');

async function login(req, res) {
  const { email, password } = req.body;
  const user = await User.findOne({ email: String(email) }).select('+password');
  if (!user || !(await bcrypt.compare(password, user.password)))
    return res.status(401).json({ message: 'Invalid credentials' });
  const token = jwt.sign({ sub: user.id, role: user.role },
    process.env.JWT_SECRET, { expiresIn: '15m' });
  res.json({ token });
}

function auth(req, res, next) {
  const token = req.headers.authorization?.split(' ')[1];
  try {
    req.user = jwt.verify(token, process.env.JWT_SECRET,
      { algorithms: ['HS256'] });
    next();
  } catch {
    res.status(401).json({ message: 'Unauthorized' });
  }
}

const allow = (...roles) => (req, res, next) =>
  roles.includes(req.user.role) ? next()
    : res.status(403).json({ message: 'Forbidden' });

router.post('/salary', auth, allow('admin', 'hr'), createSalary);
```
**Good practice:** hash passwords, short access token, refresh token in an `httpOnly` secure cookie, rate-limit login, and check ownership (an employee sees only their own salary).

**Technical answer:** Stateless JWT verification plus role middleware. 401 means not authenticated; 403 means not permitted.

**One-to-one answer:** "A JWT is signed, not encrypted, so I never put secrets in it."

### Q39. Suppose your application contains 10 modules. How would you manage routing, controllers, services, and models?
**Simple explanation:** Each module has its own set; one central file mounts them.

```js
// src/routes.js
const modules = ['user', 'employee', 'attendance', 'salary', 'leave'];

module.exports = app => {
  modules.forEach(name =>
    app.use(`/api/v1/${name}`, require(`./modules/${name}/${name}.routes`)));
};
```
**Rules:** controller handles request and response only; service holds logic; model is used only by its own module; shared helpers go in `utils`.

**Technical answer:** Modular routers with consistent conventions and public module interfaces, enforced with lint rules.

**One-to-one answer:** "Consistency matters more than cleverness. Every module looks the same."

### Q40. How would you implement communication between the Employee module and Salary module without using APIs?
**Simple explanation:** Call a function directly.

```js
// employee.service.js
exports.getSalaryInfo = async id => {
  const e = await Employee.findById(id).select('basic allowance').lean();
  if (!e) throw new AppError('Employee not found', 404);
  return e;
};

// salary.service.js
const employeeService = require('../employee/employee.service');
exports.generate = async id => {
  const { basic, allowance } = await employeeService.getSalaryInfo(id);
  return Salary.create({ employee: id, amount: basic + allowance });
};
```
For "when something happens" cases, use events:
```js
const bus = require('../../utils/eventBus');   // an EventEmitter
bus.emit('employee.joined', { id });
```
**Technical answer:** In-process service interfaces or an internal event bus. `EventEmitter` is not durable, so events are lost on a crash.

**One-to-one answer:** "I call the service function, never the other module's model."

### Q41. Suppose the Attendance module contains a bug. How could it affect other modules in a Monolithic Application?
| Bug | Effect |
|---|---|
| Wrong day count | Wrong salary (data effect) |
| Unhandled crash | Whole process restarts |
| Infinite loop | All requests freeze |
| Memory leak | App slows, then crashes |
| Slow queries | Database connections run out |

**Handling:** central error handling, unit tests, validation between modules, query timeouts, a process manager (PM2), several instances and quick rollback.

**Technical answer:** Impact spreads through shared runtime resources and shared data.

**One-to-one answer:** "I worry most about the silent bug, because wrong salaries are worse than a visible crash."

### Q42. Your Monolithic Application is becoming slow because thousands of users are accessing it simultaneously. How would you optimize it?
**Order of work:**
1. **Measure** (APM, logs, slow query log, load test)
2. **Database:** indexes, pagination, projection, fix N+1 queries
3. **Cache** with Redis
4. **Code:** do not block the event loop; run independent calls in parallel
5. **Background jobs** for reports and email
6. **Scale out** with a load balancer
7. **CDN** and compression

```js
attendanceSchema.index({ employee: 1, date: -1 });

async function getDepartments() {
  const hit = await redis.get('departments');
  if (hit) return JSON.parse(hit);
  const data = await Department.find().lean();
  await redis.set('departments', JSON.stringify(data), { EX: 300 });
  return data;
}
```
**Technical answer:** Profile first, then remove the bottleneck with indexing, caching, asynchronous processing and horizontal scaling.

**One-to-one answer:** "I would not jump to microservices. Most slowness is a missing index or an uncached query."

### Q43. How would you implement database transactions when updating employee attendance and salary records together?
**Simple explanation:** **All or nothing**. Both updates succeed, or both are cancelled.

```js
const session = await mongoose.startSession();
try {
  await session.withTransaction(async () => {
    await Attendance.updateOne({ _id: attId },
      { status: 'present' }, { session });
    await Salary.updateOne({ employee: empId, month },
      { $inc: { presentDays: 1, amount: perDay } }, { session });
  });
} finally {
  await session.endSession();
}
```
**Important:** MongoDB multi-document transactions need a replica set or sharded cluster. Pass `session` to every operation. Do not send emails inside the callback, because it may be retried. Make sure marking the same day twice cannot add salary twice.

**Technical answer:** ACID transaction with commit on success and abort on error.

**One-to-one answer:** "One database makes this easy. This is a real strength of a monolith."

### Q44. How would you manage centralized error handling in a Monolithic Express.js Application?
```js
class AppError extends Error {
  constructor(message, status = 500) {
    super(message);
    this.status = status;
  }
}

const wrap = fn => (req, res, next) =>
  Promise.resolve(fn(req, res, next)).catch(next);

router.get('/:id', wrap(async (req, res) => {
  const emp = await Employee.findById(req.params.id);
  if (!emp) throw new AppError('Employee not found', 404);
  res.json(emp);
}));

// register LAST
app.use((err, req, res, next) => {
  const status = err.status || 500;
  console.error({ path: req.path, message: err.message, stack: err.stack });
  res.status(status).json({
    success: false,
    message: status < 500 ? err.message : 'Something went wrong'
  });
});
```
Express 5 forwards rejected promises automatically; Express 4 needs the wrapper.

**Technical answer:** One error middleware, typed operational errors, safe client messages and full server logs.

**One-to-one answer:** "Users never see stack traces; developers always do."

### Q45. How would you deploy a Monolithic MERN Application to a production server?
**Steps:**
1. Build React (`npm run build`)
2. Copy code to a Linux server or build a Docker image
3. Set environment variables
4. Run Node with PM2
5. Put Nginx in front with HTTPS
6. Use a managed database such as MongoDB Atlas
7. Add backups, logs, monitoring and CI/CD

```nginx
server {
  server_name ems.example.com;
  root /var/www/ems/dist;
  location /api/ { proxy_pass http://localhost:5000; }
  location / { try_files $uri /index.html; }
}
```
```bash
pm2 start src/server.js -i max --name ems
pm2 save
```
**Technical answer:** Reverse proxy, process manager, TLS, externalised secrets and automated rollback.

**One-to-one answer:** "Nginx serves React and forwards `/api` to Node."

---

## B. Microservices Architecture: Practical Questions

### Q46. You are developing an E-commerce Application. How would you divide it into different microservices?
**Simple explanation:** Split by **business job**, not by technical layer.

| Service | Owns |
|---|---|
| User/Auth | accounts, profiles |
| Product | catalogue, prices |
| Inventory | stock |
| Cart | cart items |
| Order | orders and status |
| Payment | transactions, refunds |
| Shipping | delivery |
| Notification | email, SMS |

**Technical answer:** Decompose by business capability or DDD bounded context, with high cohesion and minimal cross-service chatter.

**One-to-one answer:** "I would not create all of these on day one. I would start with fewer and split when needed."

### Q47. Design an E-commerce Microservices Architecture containing User, Product, Order, Payment, and Notification services.
```
        Web / Mobile
             |
        API Gateway  (auth, rate limit, routing)
   /        |          |            \
 User    Product     Order  -----> Payment ---> Payment provider
  |         |          |              |
userdb  productdb   orderdb       paymentdb
                       \              /
                        Message Broker
                             |
                      Notification Service -> Email/SMS
```
**Order flow:**
1. Order Service gets the price from Product Service (never trust the client's price)
2. It saves the order as `PENDING`
3. It asks Payment Service to charge
4. Payment publishes `PaymentSucceeded` or `PaymentFailed`
5. Order becomes `CONFIRMED` or `CANCELLED`
6. Notification sends the message

**Technical answer:** Gateway at the edge, database per service, synchronous calls where an answer is needed, events for side effects, plus logs, metrics and traces.

**One-to-one answer:** "I design the failure path along with the success path."

### Q48. How would you implement communication between User Service and Order Service?
```js
// inside Order Service
async function getUser(userId) {
  const res = await fetch(`${process.env.USER_URL}/internal/users/${userId}`, {
    headers: { 'x-service-token': process.env.SERVICE_TOKEN },
    signal: AbortSignal.timeout(2000)
  });
  if (res.status === 404) return null;
  if (!res.ok) throw new Error('User service error');
  return res.json();
}
```
Also: Order Service can keep a small copy of user data, updated by `UserUpdated` events.

**Technical answer:** REST or gRPC with timeout, service authentication and error handling; events for replicated read data.

**One-to-one answer:** "HTTP for fresh data now; events when I want to survive User Service downtime."

### Q49. Suppose you have five microservices. How would you implement a separate database for each service using MongoDB?
**Simple explanation:** Give each service its own database and its own username.

```
# user-service .env
MONGO_URI=mongodb://userSvc:pass@mongo:27017/userdb?authSource=admin
# order-service .env
MONGO_URI=mongodb://orderSvc:pass@mongo:27017/orderdb?authSource=admin
```
```js
db.getSiblingDB('admin').createUser({
  user: 'orderSvc', pwd: passwordPrompt(),
  roles: [{ role: 'readWrite', db: 'orderdb' }]
});
```
Five databases: `userdb`, `productdb`, `orderdb`, `paymentdb`, `notificationdb`. They can share one cluster at first and move to separate clusters later.

**Technical answer:** Logical isolation with least-privilege credentials; physical isolation when load or compliance requires it. No cross-database `$lookup` between services.

**One-to-one answer:** "Separate credentials stop a developer from quietly reading another service's data."

### Q50. How would you implement API Gateway in a Node.js Microservices Application?
```js
const express = require('express');
const rateLimit = require('express-rate-limit');
const jwt = require('jsonwebtoken');
const { createProxyMiddleware } = require('http-proxy-middleware');
const app = express();

app.use(rateLimit({ windowMs: 60_000, limit: 100 }));

app.use((req, res, next) => {
  if (req.path.startsWith('/api/auth')) return next();   // public
  try {
    jwt.verify(req.headers.authorization?.split(' ')[1],
      process.env.JWT_PUBLIC_KEY, { algorithms: ['RS256'] });
    next();
  } catch { res.status(401).json({ message: 'Unauthorized' }); }
});

const proxy = (path, target) => app.use(createProxyMiddleware({
  target, changeOrigin: true, pathFilter: path, proxyTimeout: 5000 }));

proxy('/api/auth', process.env.USER_URL);
proxy('/api/users', process.env.USER_URL);
proxy('/api/products', process.env.PRODUCT_URL);
proxy('/api/orders', process.env.ORDER_URL);

app.listen(8080);
```
Here services receive the full path such as `/api/orders/1`. Do not add `express.json()` before the proxy, as it consumes the request body.

**Technical answer:** Reverse proxy with authentication, rate limiting and timeouts.

**One-to-one answer:** "For learning I write it in Express; in production I would consider Kong, Nginx or a cloud gateway."

### Q51. How would you manage authentication and authorization across multiple microservices using JWT?
**Simple explanation:** One Auth Service **creates** tokens. Every service can **check** them.

```
Auth Service signs with PRIVATE key
Gateway and services verify with PUBLIC key
```
```js
// Auth Service
const token = jwt.sign({ sub: user.id, roles: ['customer'] }, PRIVATE_KEY,
  { algorithm: 'RS256', expiresIn: '15m', issuer: 'auth', audience: 'shop' });

// any service
const claims = jwt.verify(token, PUBLIC_KEY,
  { algorithms: ['RS256'], issuer: 'auth', audience: 'shop' });
```
**Authorization:** the gateway does coarse checks; each service checks its own rules, for example "is this *your* order?".

**Technical answer:** Asymmetric signing so only the issuer can mint tokens; short expiry, refresh rotation and revocation for logout.

**One-to-one answer:** "I avoid sharing one secret everywhere, because any leaked service could then forge tokens."

### Q52. Suppose the Payment Service is down. How would you prevent the entire E-commerce Application from failing?
- **Timeout** on every call
- **Circuit breaker** to fail fast
- Save the order as **`PAYMENT_PENDING`**
- **Queue** the payment request and process it later
- Browsing and cart keep working
- Show a clear message to the user
- Run several Payment instances and alert the team

```js
try {
  await paymentBreaker.fire(order);
} catch {
  await Order.updateOne({ _id: order.id }, { status: 'PAYMENT_PENDING' });
}
```
**Technical answer:** Isolation and graceful degradation. A timeout does **not** prove the charge failed, so check status with the same idempotency key before retrying.

**One-to-one answer:** "Never show 'success' for money you have not confirmed."

### Q53. How would you implement asynchronous communication between Order Service and Notification Service?
**Flow:** Order saves the order → publishes `order.created` → Notification consumes it → sends email.

```js
// order service
await ch.assertExchange('orders', 'topic', { durable: true });
ch.publish('orders', 'order.created',
  Buffer.from(JSON.stringify({ eventId, orderId, email })),
  { persistent: true });
```
The order API replies immediately; the email follows a little later.

**Technical answer:** Publish/subscribe with durable queues, manual acknowledgement, idempotent consumer, retry and dead-letter queue.

**One-to-one answer:** "If the email server is slow, the customer's checkout is not."

### Q54. How would you implement RabbitMQ or Kafka in a Node.js Microservices Application?
**RabbitMQ with `amqplib`:**
```js
const amqp = require('amqplib');

async function start() {
  const conn = await amqp.connect(process.env.RABBIT_URL);
  const ch = await conn.createConfirmChannel();
  await ch.assertExchange('orders', 'topic', { durable: true });
  await ch.assertExchange('dlx', 'fanout', { durable: true });
  await ch.assertQueue('email.dead', { durable: true });
  await ch.bindQueue('email.dead', 'dlx', '');
  await ch.assertQueue('email', { durable: true, deadLetterExchange: 'dlx' });
  await ch.bindQueue('email', 'orders', 'order.created');
  ch.prefetch(10);

  ch.consume('email', async msg => {
    if (!msg) return;
    try {
      await sendEmail(JSON.parse(msg.content.toString()));
      ch.ack(msg);
    } catch {
      ch.nack(msg, false, false);   // goes to dead-letter queue
    }
  });
}
```
**Kafka with `kafkajs`:**
```js
const { Kafka } = require('kafkajs');
const kafka = new Kafka({ brokers: [process.env.KAFKA_BROKER] });

async function run() {
  const producer = kafka.producer();
  await producer.connect();
  await producer.send({ topic: 'orders',
    messages: [{ key: orderId, value: JSON.stringify(event) }] });

  const consumer = kafka.consumer({ groupId: 'email-service' });
  await consumer.connect();
  await consumer.subscribe({ topic: 'orders' });
  await consumer.run({ eachMessage: async ({ message }) =>
    sendEmail(JSON.parse(message.value.toString())) });
}
```
**Technical answer:** Kafka uses the message key to choose a partition, so events for one order stay in order. Each consumer group gets every event.

**One-to-one answer:** "I also handle reconnection, duplicates and poisoned messages, not only the happy path."

### Q55. How would you handle duplicate requests when a client sends the same payment request multiple times?
**Simple explanation:** Use an **idempotency key**: one key per payment attempt. Same key means same result, charged once.

```js
paymentSchema.index({ userId: 1, idempotencyKey: 1 }, { unique: true });

app.post('/payments', auth, wrap(async (req, res) => {
  const key = req.header('Idempotency-Key');
  if (!key) return res.status(400).json({ message: 'Key required' });
  let payment;
  try {
    payment = await Payment.create({ userId: req.user.sub,
      idempotencyKey: key, orderId: req.body.orderId, status: 'PROCESSING' });
  } catch (e) {
    if (e.code !== 11000) throw e;
    const old = await Payment.findOne({ userId: req.user.sub,
      idempotencyKey: key });
    return res.status(200).json(old);
  }
  const result = await provider.charge(payment, key);  // pass key onward
  payment.status = result.status;
  await payment.save();
  res.status(201).json(payment);
}));
```
Also check that a reused key has the same request data, and reconcile records stuck in `PROCESSING`.

**Technical answer:** The unique index makes the check atomic, so two parallel requests cannot both charge.

**One-to-one answer:** "Disabling the Pay button helps, but the real protection must be on the server."

### Q56. Suppose Order Service successfully creates an order, but Payment Service fails. How would you handle this situation?
**Simple explanation:** You cannot roll back another service's database. Use a **compensating action**.

```
Create order (PENDING) -> Reserve stock -> Charge payment
                                           FAILED
Release stock <- Cancel order <------------+
```
1. Keep the order `PENDING`
2. Retry temporary errors safely
3. If payment is declined, cancel and release stock
4. If the result is unknown, query the provider
5. Notify the user

**Technical answer:** Saga with compensating transactions and a clear order state machine.

**One-to-one answer:** "Declined and timed out are different. I cancel on the first and verify on the second."

### Q57. How would you implement the Circuit Breaker Pattern in a Microservices Application?
```js
const CircuitBreaker = require('opossum');

async function charge(order) {
  const res = await fetch(`${process.env.PAYMENT_URL}/payments`, {
    method: 'POST',
    headers: { 'content-type': 'application/json',
               'idempotency-key': order.id },
    body: JSON.stringify({ orderId: order.id }),
    signal: AbortSignal.timeout(3000)
  });
  if (!res.ok) throw new Error(`Payment ${res.status}`);
  return res.json();
}

const breaker = new CircuitBreaker(charge, {
  timeout: 3500,
  errorThresholdPercentage: 50,
  volumeThreshold: 10,
  resetTimeout: 10000
});
breaker.fallback(() => ({ status: 'PENDING' }));
breaker.on('open', () => console.warn('Payment circuit OPEN'));

const result = await breaker.fire(order);
```
**Technical answer:** Opens when the failure rate passes 50% after a minimum number of calls, then tests again after 10 seconds.

**One-to-one answer:** "The breaker protects my service; the fallback protects the user."

### Q58. How would you implement centralized logging for all microservices?
**Simple explanation:** All services send logs to **one place**, with the same request ID.

```js
const pino = require('pino');
const { randomUUID } = require('crypto');
const logger = pino({ base: { service: 'order-service' } });

app.use((req, res, next) => {
  req.id = req.header('x-request-id') || randomUUID();
  res.set('x-request-id', req.id);
  req.log = logger.child({ requestId: req.id });
  next();
});
```
Forward the ID in outgoing calls. **Stacks:** ELK (Elasticsearch, Logstash, Kibana), Grafana Loki or CloudWatch. Never log passwords, tokens or card data.

**Technical answer:** Structured JSON logs to stdout, collected by an agent, indexed centrally and correlated by trace ID.

**One-to-one answer:** "I search one ID and see the whole journey."

### Q59. How would you monitor the health and availability of multiple microservices?
```js
app.get('/health/live', (req, res) => res.send('OK'));
app.get('/health/ready', (req, res) =>
  mongoose.connection.readyState === 1
    ? res.send('READY') : res.status(503).send('NOT READY'));
```
- **Liveness:** is the process alive? (else restart)
- **Readiness:** can it take traffic?
- **Metrics:** Prometheus and Grafana
- **Golden signals:** latency, traffic, errors, saturation
- **Alerts:** for example, error rate above an agreed limit for 5 minutes

**Technical answer:** Health probes, metrics, logs, traces and SLO-based alerting, plus external uptime checks.

**One-to-one answer:** "I alert on what users feel, not on every CPU spike."

### Q60. How would you deploy multiple Node.js microservices using Docker?
```dockerfile
FROM node:24-alpine
WORKDIR /app
COPY package*.json ./
RUN npm ci --omit=dev
COPY . .
ENV NODE_ENV=production
USER node
EXPOSE 4001
CMD ["node", "server.js"]
```
**Steps:** one Dockerfile per service → add `.dockerignore` → CI builds and tags images → push to a registry → deploy with Compose (small) or Kubernetes (large).
```bash
docker build -t myrepo/user-service:1.0.0 ./user-service
docker push myrepo/user-service:1.0.0
```
**Technical answer:** Immutable, versioned images; non-root user; configuration injected at runtime.

**One-to-one answer:** "The same image goes from testing to production; only the configuration changes."

### Q61. How would you use Docker Compose to run API Gateway, User Service, Product Service, and Order Service together?
```yaml
services:
  gateway:
    build: ./gateway
    ports: ["8080:8080"]
    environment:
      USER_URL: http://user-service:4001
      PRODUCT_URL: http://product-service:4002
      ORDER_URL: http://order-service:4003
      JWT_PUBLIC_KEY: ${JWT_PUBLIC_KEY}
    depends_on: [user-service, product-service, order-service]

  user-service:
    build: ./user-service
    environment:
      MONGO_URI: mongodb://mongo:27017/userdb
    depends_on:
      mongo: { condition: service_healthy }

  product-service:
    build: ./product-service
    environment:
      MONGO_URI: mongodb://mongo:27017/productdb
    depends_on:
      mongo: { condition: service_healthy }

  order-service:
    build: ./order-service
    environment:
      MONGO_URI: mongodb://mongo:27017/orderdb
    depends_on:
      mongo: { condition: service_healthy }

  mongo:
    image: mongo:8
    volumes: [mongo-data:/data/db]
    healthcheck:
      test: ["CMD", "mongosh", "--quiet", "--eval", "db.adminCommand('ping')"]
      interval: 10s
      retries: 5

volumes:
  mongo-data:
```
Run `docker compose up --build`. Only the gateway is exposed. This file is for local development: add database authentication for real use.

**Technical answer:** Services share a network and resolve each other by name. Plain `depends_on` controls start order only; use health checks for readiness.

**One-to-one answer:** "One command starts the whole system on a new laptop."

### Q62. How would you manage environment variables and secrets across multiple microservices?
**Simple explanation:** Settings go outside the code. Passwords go in a secure vault.

- Each service gets **only** its own secrets
- `.env` for local work, listed in `.gitignore` and `.dockerignore`
- Commit `.env.example` without real values
- Production: AWS Secrets Manager, HashiCorp Vault or Kubernetes Secrets (enable encryption at rest)
- Rotate secrets regularly

```js
for (const k of ['MONGO_URI', 'JWT_PUBLIC_KEY']) {
  if (!process.env[k]) throw new Error(`Missing env ${k}`);
}
```
**Technical answer:** Externalised configuration, least privilege, rotation and fail-fast validation.

**One-to-one answer:** "If a secret reaches Git, I rotate it. Deleting the commit is not enough."

### Q63. How would you implement inter-service authentication so that unauthorized services cannot access internal APIs?
**Options:**
1. **mTLS** (both sides show certificates), often through a service mesh
2. **Service JWT** (OAuth2 client credentials)
3. **Network policies** and private networks as an extra layer

```js
function onlyServices(...allowed) {
  return (req, res, next) => {
    try {
      const c = jwt.verify(req.header('x-service-token'), SERVICE_PUBLIC_KEY,
        { algorithms: ['RS256'], audience: 'user-service' });
      if (!allowed.includes(c.sub)) return res.sendStatus(403);
      next();
    } catch { res.sendStatus(401); }
  };
}
app.get('/internal/users/:id', onlyServices('order-service'), getUser);
```
Also block `/internal` at the gateway.

**Technical answer:** Zero-trust: authenticate and authorize every call, with short-lived credentials.

**One-to-one answer:** "Being inside the network is not proof of identity."

### Q64. How would you handle a situation where one microservice takes 30 seconds to respond?
**Now:** set a short timeout, use a circuit breaker and fallback.
**Then find the cause:** traces, slow queries, CPU, memory, connection pool, third-party API.
**If the job is really long:** make it asynchronous.

```js
app.post('/reports', async (req, res) => {
  const job = await Job.create({ status: 'QUEUED' });
  await queue.add('report', { jobId: job.id });
  res.status(202).json({ jobId: job.id, statusUrl: `/jobs/${job.id}` });
});
```
**Technical answer:** Timeouts and bulkheads to protect callers; `202 Accepted` with polling or webhooks for long tasks.

**One-to-one answer:** "A user should not watch a spinner for 30 seconds."

### Q65. How would you implement retry logic when one microservice fails to respond?
```js
const sleep = ms => new Promise(r => setTimeout(r, ms));

async function withRetry(fn, attempts = 3, base = 200) {
  for (let i = 1; ; i++) {
    try {
      return await fn();
    } catch (err) {
      const temporary = !err.status || [429, 502, 503, 504].includes(err.status);
      if (!temporary || i === attempts) throw err;
      await sleep(base * 2 ** (i - 1) + Math.random() * 100);
    }
  }
}
```
**Rules:** retry only temporary errors; only safe or idempotent operations; exponential backoff plus random **jitter**; small limit; retry at one layer only.

**Technical answer:** Unbounded retries cause a retry storm. Combine with timeouts and a circuit breaker.

**One-to-one answer:** "Retrying a payment without an idempotency key can charge twice."

---

## C. Architecture Design and Real-World Scenarios

### Q66. You have a Monolithic Application with 20 modules. The Payment module requires independent scaling. How would you migrate it to Microservices?
**Do not split all 20.** Extract only Payment.
1. Define a clear interface around Payment inside the monolith
2. Find every dependency and table it uses
3. Build the Payment Service with its own database
4. Migrate data and keep it in sync
5. Replace direct calls with API calls or events
6. Route a small share of traffic through a feature flag
7. Monitor, then increase; keep a rollback plan

```js
const payments = flags.newPayment ? remotePaymentClient : localPaymentModule;
await payments.charge(order);
```
**Technical answer:** Strangler Fig with branch-by-abstraction, idempotency and reconciliation.

**One-to-one answer:** "First I would confirm that adding monolith instances cannot solve it."

### Q67. Your company wants to migrate its existing Monolithic Application to Microservices without stopping the existing application. How would you approach this?
**Strangler Fig pattern:** new services grow around the old system.

```
Client -> Gateway --/notifications--> New Service
                  --everything else-> Monolith
```
**Plan:** add tests and monitoring → add a gateway → extract a low-risk module first → sync data (change data capture or outbox) → shift traffic gradually (canary) → remove old code → repeat.

For the data, keep **one source of truth** at any moment and compare both sides before switching.

**Technical answer:** Incremental migration with routing, backward-compatible schema changes and reversible steps.

**One-to-one answer:** "No big-bang rewrite. Small steps that I can undo."

### Q68. How would you maintain data consistency when multiple microservices have their own databases?
**Simple explanation:** Accept that services become consistent **after a short time**, and make sure nothing is lost.

- **Saga** for multi-step business flows
- **Transactional outbox** for reliable events
- **Idempotent consumers** for duplicates
- **Reconciliation jobs** to find mismatches

```js
await session.withTransaction(async () => {
  const [order] = await Order.create([data], { session });
  await Outbox.create([{ type: 'OrderCreated',
    payload: { orderId: order.id }, sent: false }], { session });
});
// a separate worker publishes unsent outbox rows
```
**Technical answer:** Eventual consistency with sagas and outbox. Two-phase commit is usually avoided because it blocks and couples services.

**One-to-one answer:** "The outbox solves the case where I save the data but crash before publishing."

### Q69. How would you implement the Saga Pattern in an E-commerce Application?
**Simple explanation:** A big transaction becomes small local steps. Each step has an **undo** step.

| Step | Undo |
|---|---|
| Create order | Cancel order |
| Reserve stock | Release stock |
| Charge payment | Refund |
| Create shipment | Cancel shipment |

**Two styles:**
- **Choreography:** services react to each other's events (good for few steps)
- **Orchestration:** one coordinator tells each service what to do (clear for complex flows)

```js
async function orderSaga(order) {
  const undo = [];
  try {
    await inventory.reserve(order);
    undo.push(() => inventory.release(order));
    await payment.charge(order);
    undo.push(() => payment.refund(order));
    await shipping.create(order);
    await orders.confirm(order);
  } catch (err) {
    for (const step of undo.reverse()) await step();
    await orders.cancel(order);
  }
}
```
This shows the idea only. A real orchestrator saves its state after every step, retries compensations and treats timeouts as "unknown".

**Technical answer:** A sequence of local transactions with compensations; no global isolation, so use status flags such as `PENDING`.

**One-to-one answer:** "A refund is not a rollback. It is a new action that fixes the business result."

### Q70. Your Microservices Application has 15 services, and one service is continuously failing. How would you identify the root cause and resolve it?
1. **Contain:** roll back a recent release, open the circuit, scale if needed
2. **Check what changed:** deployment, config, secrets, traffic
3. **Metrics:** errors, latency, CPU, memory, restarts
4. **Logs and traces:** first error, not the last one
5. **Dependencies:** database, broker, DNS, third party
6. **Reproduce**, fix, test, release gradually
7. **Postmortem:** add a test or alert

```bash
kubectl get pods
kubectl logs order-7d9f --previous
kubectl describe pod order-7d9f   # e.g. OOMKilled, failed probe
docker compose logs -f order-service
```
**Technical answer:** Mitigate first, then correlate signals by time and trace ID.

**One-to-one answer:** "My first question is always: what changed just before it started?"

---

# Section 3: One-to-One Technical Interview Questions

**Tip:** answer in this order: **decision → reason → example → trade-off.**

## A. Architecture Understanding

### Q71. Suppose I ask you to develop a new project from scratch. Would you choose Monolithic Architecture or Microservices? Why?
**Simple explanation:** Usually start with a **modular monolith**, unless there is a strong reason not to.

**Example:** For a new food ordering app with 4 developers: one backend with `user`, `menu`, `order`, `payment` modules.

**Technical answer:** Boundaries are uncertain early, and distribution adds operational cost. Modules keep extraction possible.

**One-to-one answer:** "I would ask about team size, expected load, deadline and budget. With a small team I'd build a modular monolith, and extract a service when a module needs separate scaling or releases."

### Q72. Can you explain a situation where Microservices would be a bad architectural choice?
**Bad when:** 2 developers, an unproven idea, no DevOps skill, low traffic, or heavily connected data needing instant consistency.

**Example:** A library management system split into 8 services. One "issue book" action now needs 4 network calls and a saga.

**Technical answer:** It risks a distributed monolith: network cost without independence.

**One-to-one answer:** "If the team cannot monitor and deploy many services, microservices will slow them down."

### Q73. Is Microservices Architecture always better than Monolithic Architecture?
**No.** It is a trade-off.

| Need | Better fit |
|---|---|
| Fast MVP | Monolith |
| Many independent teams | Microservices |
| Simple operations | Monolith |
| One part needs huge scale | Microservices |

**Example:** Amazon Prime Video's engineering team publicly described moving one monitoring tool from a distributed design to a single process to cut cost.

**Technical answer:** Choose based on constraints, not popularity.

**One-to-one answer:** "No. Good design inside a monolith beats badly designed services."

### Q74. If you are developing a small college management system, which architecture would you choose and why?
**Choice:** Modular monolith.

```
modules: auth, student, faculty, course, attendance, exam, fees
React -> Node/Express -> MongoDB or PostgreSQL
```
**Reasons:** modest users, small team, low cost, connected data, easy deployment.

**Technical answer:** Feature modules with RBAC (admin, faculty, student). Use a queue for bulk results or emails if required.

**One-to-one answer:** "A modular monolith. Result day brings a traffic spike, so I'd add caching and a second instance, not microservices."

### Q75. If a company has 100 developers working on a single application, would you recommend Monolithic or Microservices Architecture?
**Answer:** Likely service-based or microservices, **if** domains are clear and there is platform support. A strict modular monolith can also work.

**Example:** 10 teams of 10, each owning a domain: catalogue, checkout, payment, search and so on.

**Technical answer:** Conway's Law: system structure tends to mirror team communication. Independent ownership reduces release conflicts.

**One-to-one answer:** "I'd first look at where teams block each other. I would not create 100 services."

### Q76. Can you explain the difference between a Modular Monolith and Microservices with an example?
| | Modular monolith | Microservices |
|---|---|---|
| Deploy | Together | Separately |
| Call | Function | Network |
| Database | One server, owned tables | One per service |
| Failure | Shared process | Isolated |

**Example:**
```js
// modular monolith
await payment.charge(order);
// microservices
await fetch('http://payment-service/payments', { method: 'POST', body });
```
**Technical answer:** Both have logical boundaries; only microservices have physical ones.

**One-to-one answer:** "Same rooms in one house, versus separate houses."

### Q77. If two modules in a Monolithic Application are tightly coupled, how would you reduce that dependency?
**Steps:** find the dependency → define a small public interface → inject it → use events for side effects → give each module its own data → add tests.

```js
// before: order.service directly uses nodemailer
// after: dependency is injected
function makeOrderService({ orderRepo, notifier }) {
  return {
    async place(data) {
      const order = await orderRepo.save(data);
      await notifier.orderPlaced(order);
      return order;
    }
  };
}
```
**Technical answer:** Dependency inversion, facades, domain events and removal of circular dependencies.

**One-to-one answer:** "I'd write tests around the current behaviour first, then separate them in small steps."

### Q78. If a single microservice becomes unavailable, should the complete application stop working? Explain your approach.
**No**, except for truly critical paths, and even then fail politely.

| Service down | Behaviour |
|---|---|
| Recommendation | Show popular items |
| Notification | Queue messages |
| Review | Hide reviews |
| Payment | Keep browsing; order pending |
| Auth | Existing valid tokens still work if verified locally; new logins fail |

**Technical answer:** Classify dependencies as critical or optional; apply timeouts, breakers, fallbacks and redundancy.

**One-to-one answer:** "Optional features should disappear quietly. Critical ones get redundancy."

### Q79. Which architecture is easier to debug: Monolithic or Microservices? Explain your answer.
**Monolith is usually easier:** one process, one log, one stack trace, a normal debugger.

**Example:** In a monolith, a stack trace shows `order → payment`. In microservices, you search logs of several services using a trace ID.

**Technical answer:** Distributed systems add partial failure, latency and clock differences, so they need centralized logs, metrics and tracing. A very tangled monolith can still be hard.

**One-to-one answer:** "Monolith, generally. With microservices I set up observability before I need it."

### Q80. Which architecture is more cost-effective for a startup with limited infrastructure and development resources?
**Monolith.** One server, one pipeline, one database and less monitoring.

**Example:** One small server plus a managed database, compared with many containers, a gateway, a broker and tracing tools.

**Technical answer:** Lower infrastructure and, more importantly, lower engineering time cost.

**One-to-one answer:** "Developer time is the biggest cost. I'd spend it on the product."

---

## B. Technical Decision-Making

### Q81. Suppose your Order Service needs user information from User Service. Would you call its REST API every time or maintain a local copy of required data? Why?
**It depends on freshness.**

| Data | Choice |
|---|---|
| Shipping address for this order | Save a snapshot (history must not change) |
| Name and email for display | Local copy updated by events |
| "Is this account blocked?" | Ask live, or short cache |

```js
bus.subscribe('UserUpdated', u =>
  UserCopy.updateOne({ _id: u.id, version: { $lt: u.version } },
    { name: u.name, email: u.email, version: u.version }));
```
(Create the copy on `UserCreated`.)

**Technical answer:** Data replication improves availability and latency at the cost of staleness.

**One-to-one answer:** "I copy only the few fields I need, and User Service stays the owner."

### Q82. What would you do if two microservices update the same business information simultaneously?
**Fix the design first:** one service should own each piece of data. Others send requests or events to the owner.

For concurrent updates, use **optimistic locking**:
```js
const r = await Product.updateOne(
  { _id: id, version: oldVersion },
  { $set: { price }, $inc: { version: 1 } });
if (r.modifiedCount === 0) throw new AppError('Conflict, reload', 409);
```
For stock, use an atomic condition:
```js
await Stock.updateOne({ sku, qty: { $gte: n } }, { $inc: { qty: -n } });
```
**Technical answer:** Single writer, version checks, atomic operations; distributed locks only when unavoidable.

**One-to-one answer:** "Shared writing usually means the boundary is wrong."

### Q83. If one microservice is dependent on three other services, how would you avoid cascading failures?
```js
const [user, stock, offers] = await Promise.allSettled([
  getUser(id), getStock(sku), getOffers(id)
]);
if (user.status === 'rejected' || stock.status === 'rejected')
  return res.status(503).json({ message: 'Please try again' });
const discount = offers.status === 'fulfilled' ? offers.value : [];
```
Also: timeout each call, breaker per dependency, separate connection limits (bulkheads), limited retries, caching and load shedding.

**Technical answer:** Bound waiting and resource use, and separate critical from optional dependencies.

**One-to-one answer:** "One slow service must not use up all my connections."

### Q84. How would you handle authentication when a user logs in through API Gateway and accesses multiple microservices?
```
1. Login -> Auth Service returns access + refresh tokens
2. Client sends access token to Gateway
3. Gateway verifies it
4. Gateway forwards it
5. Each service verifies it and checks permissions
```
**Example:** The same token lets a customer call `/orders` and `/profile`, but not `/admin`.

**Technical answer:** OAuth2/OpenID Connect style, asymmetric keys, short-lived tokens. Do not trust identity headers from outside; strip them at the gateway.

**One-to-one answer:** "Login once, verify everywhere."

### Q85. Suppose a user places an order, payment succeeds, but the Order Service crashes before saving the order. How would you recover?
**Prevention (best):** save the order as `PENDING` **before** charging.

**Recovery:**
- Payment Service stores the payment with `orderId` and publishes `PaymentSucceeded`
- The broker keeps the message until Order Service returns and acknowledges it
- A reconciliation job matches payments with orders
- If the order cannot be completed, refund automatically

```js
async function reconcile() {
  const paid = await paymentClient.listSucceededSince(lastCheck);
  for (const p of paid) {
    const order = await Order.findById(p.orderId);
    if (!order || order.status === 'PENDING') await recover(p, order);
  }
}
```
**Technical answer:** Persist intent first, durable events, idempotent handlers, reconciliation and compensation.

**One-to-one answer:** "Money must never be taken without a record that I can trace."

### Q86. How would you ensure that an event published by one microservice is not lost?
**Protect every step:**

| Stage | Protection |
|---|---|
| Producer | Transactional outbox |
| Sending | Publisher confirms (RabbitMQ) or `acks=all` (Kafka) |
| Broker | Durable queues, persistent messages, replication |
| Consumer | Acknowledge only **after** processing |
| Failures | Retry and dead-letter queue |

```js
for (const row of await Outbox.find({ sent: false })) {
  channel.publish('orders', row.type,
    Buffer.from(JSON.stringify(row.payload)), { persistent: true });
  await channel.waitForConfirms();   // needs a confirm channel
  await Outbox.updateOne({ _id: row._id }, { sent: true });
}
```
The worker may publish twice after a crash, so consumers must ignore duplicate event IDs.

**Technical answer:** At-least-once delivery plus idempotent consumers gives an effectively-once result.

**One-to-one answer:** "I accept duplicates, because losing an event is worse."

### Q87. What is the difference between Eventual Consistency and Strong Consistency? Which would you use in an E-commerce Application?
- **Strong:** after a write, every read sees the new value (bank balance)
- **Eventual:** copies catch up after a short time (like count)

| E-commerce data | Choice |
|---|---|
| Payment records, final stock reservation | Strong (within the owning service) |
| Search index, reviews, analytics, emails | Eventual |

**Example:** The product page may show "in stock" slightly late, but checkout must verify stock atomically.

**Technical answer:** Both, chosen per operation. Under a network partition, a system must trade consistency against availability (CAP).

**One-to-one answer:** "Strong where mistakes cost money, eventual where a short delay is harmless."

### Q88. Suppose your application has 10 microservices. Would you create 10 separate repositories or use a Monorepo? Explain the trade-offs.

| Monorepo | Many repos (polyrepo) |
|---|---|
| Easy shared code and atomic changes | Clear ownership and access control |
| One set of tooling | Independent pipelines |
| Needs smart CI (build only what changed) | Version and dependency drift |

```
repo/
  services/user/  services/order/
  packages/logger/  packages/contracts/
```
**Technical answer:** Repository layout is separate from deployment: a monorepo can still deploy services independently. Tools include Nx and Turborepo.

**One-to-one answer:** "For a small team I'd use a monorepo. With many autonomous teams I'd consider separate repos."

### Q89. How would you manage API versioning when multiple microservices depend on one service?
**Rule:** do not break existing callers.
- Adding an optional field is usually safe
- Removing or renaming needs a new version
- Run v1 and v2 together, announce deprecation, track who still uses v1
- Use contract tests (for example Pact)

```js
app.get('/v1/users/:id', (req, res) => res.json({ name: 'Ravi Kumar' }));
app.get('/v2/users/:id', (req, res) =>
  res.json({ firstName: 'Ravi', lastName: 'Kumar' }));
```
**Technical answer:** Backward compatibility, expand-then-contract and tolerant readers. Version events too.

**One-to-one answer:** "I remove v1 only when the metrics show nobody calls it."

### Q90. How would you perform zero-downtime deployment when updating a microservice?
**Methods:**
- **Rolling:** replace instances one by one
- **Blue-green:** run old and new, then switch
- **Canary:** send 5% of traffic first

**Needs:** readiness checks, graceful shutdown, compatible database changes (add, move data, remove later) and rollback.

```js
const server = app.listen(4001);
process.on('SIGTERM', () => {
  server.close(async () => {
    await mongoose.connection.close();
    process.exit(0);
  });
});
```
```yaml
strategy:
  rollingUpdate: { maxUnavailable: 0, maxSurge: 1 }
```
**Technical answer:** New instances must be ready before old ones drain; versions must coexist.

**One-to-one answer:** "The database change is the tricky part, so I make it in stages."

---

## C. Experience and Project-Based Questions

> **Important:** Questions 91, 92 and 95 ask about *your* experience. The answers below are **sample answers**. Change them to match what you have really built, because interviewers ask follow-ups.

### Q91. Have you ever developed a project using Monolithic Architecture? Explain its folder structure and working flow.
**Sample answer (adapt it):** "Yes, a MERN task management app. The backend had `modules/auth`, `modules/project` and `modules/task`, each with routes, controller, service and model."

**Flow:**
```
React -> Axios -> Express route -> auth middleware
-> controller -> service -> Mongoose model -> MongoDB -> JSON response
```
**Technical point:** explain one real decision (JWT, pagination, error handler) and one problem you solved.

**One-to-one answer:** "Everything was deployed as one Node app. The module structure kept it manageable." If you have not built one, say so and describe how you would.

### Q92. Explain how you would convert your existing MERN Stack project from Monolithic Architecture to Microservices.
**Steps:**
1. Ask **why** (scaling, team, releases)
2. Clean module boundaries; add tests
3. Add an API gateway, so React keeps one URL
4. Extract an easy service first (Notification)
5. Then Auth/User, then others
6. Separate databases; replace `populate` across services with API calls or events
7. Add logging, tracing, Docker and CI/CD

```js
// before
await Task.findById(id).populate('assignee');
// after
const task = await Task.findById(id).lean();
task.assignee = await userClient.get(task.assignee);
```
**Technical answer:** Incremental Strangler Fig with data ownership moved one domain at a time.

**One-to-one answer:** "I'd move one module, prove it in production, then decide about the next."

### Q93. If I give you an existing Monolithic Node.js application, how would you identify which modules should become independent microservices?
**Look for modules that:**
- Need different scaling
- Change very often
- Belong to a separate team
- Cause failures that hurt others
- Have special security or compliance needs
- Have few dependencies and clear data

**How:** read the code, draw a dependency graph (for example with `madge`), check Git history, APM metrics and talk to business users.

**Example:** `notification` and `report-export` are good first candidates; `order` and `order-item` are not to be split.

**Technical answer:** Identify bounded contexts and measure coupling and load.

**One-to-one answer:** "I use evidence, not folder names."

### Q94. How would you decide whether two modules should remain in the same service or be separated into different microservices?

| Keep together if | Separate if |
|---|---|
| They change together | They change independently |
| They need one transaction | Eventual consistency is acceptable |
| They call each other constantly | They interact occasionally |
| Same team | Different teams |
| Similar load | Very different load |

**Example:** Order and OrderItem stay together. Order and Notification separate.

**Technical answer:** High cohesion inside, loose coupling outside.

**One-to-one answer:** "If one feature always means editing both, they belong together."

### Q95. What problems have you faced while handling database operations in a large application, and how would you solve them?
**Common problems and fixes:**

| Problem | Fix |
|---|---|
| Slow queries | Indexes, `explain()` |
| N+1 queries | Batch with `$in` or joins |
| Loading too much | Pagination, projection |
| Partial updates | Transactions |
| Lost updates | Atomic operators, versioning |
| Too many connections | Connection pooling |

```js
const users = await User.find({ _id: { $in: ids } }).lean();   // not one per id
```
**Sample answer (use only if true):** "A list page was slow. `explain()` showed a full collection scan, so I added a compound index and pagination."

**One-to-one answer:** "I measure before and after, so I can show the improvement."

### Q96. Suppose your application works perfectly on your local machine but fails after deploying multiple microservices. How would you debug it?
**Checklist:**
1. Container status and logs
2. Environment variables and secrets
3. `localhost` used instead of the service name (very common)
4. Ports, network, DNS, firewall
5. Database access and IP allow-list
6. CORS and HTTPS
7. Versions (Node, images) and file-name letter case
8. Startup order and health checks

```bash
docker compose ps
docker compose logs order-service
docker compose exec order-service wget -qO- http://user-service:4001/health/live
```
**Technical answer:** Trace one failing request hop by hop using a request ID.

**One-to-one answer:** "Inside a container, `localhost` means that container, so I check service URLs early."

### Q97. If you were the lead developer of a team, how would you divide development responsibilities among developers working on different microservices?
**Approach:** ownership by **business domain**, end to end.

**Example:** Pair A owns User/Auth, Pair B Product/Inventory, Pair C Order/Payment. One person handles platform and DevOps, shared by all.

**Shared rules:** API contracts first (OpenAPI), coding and logging standards, code reviews, mock services, and at least two people who know each service.

**Technical answer:** Domain-aligned ownership reduces hand-offs; contracts allow parallel work.

**One-to-one answer:** "Teams own features, not just layers. I agree the API contract before coding starts."

### Q98. What architecture would you recommend for a Blood Bank Management System containing Admin, Patient, Donor, NGO, and Blood Bank modules? Explain your reasoning.
**Recommendation:** Modular monolith.

Admin, Patient, Donor and NGO are largely **user roles**, so I would model them with RBAC, and make modules by business job:
```
auth, donor, patient, ngo, bloodBank, inventory,
request, donationCamp, notification, audit
```
**Key points:**
- Atomic stock update so one unit is not issued twice
- Audit log for every unit
- Protect health data: encryption, least access, consent
- Queue for urgent SMS and email
- Database replicas and backups for availability

```js
await Unit.findOneAndUpdate(
  { bloodGroup: 'O-', status: 'AVAILABLE', expiresAt: { $gt: new Date() } },
  { status: 'RESERVED', requestId });
```
Real matching must also follow medical compatibility and testing rules set by qualified staff.

**One-to-one answer:** "Correct stock and privacy matter more than architecture fashion. I'd extract Notification first if load grows."

### Q99. If your application grows from 1,000 users to 1 million users, what architectural changes would you consider?
**Step by step, based on measurements:**

| Stage | Changes |
|---|---|
| Early | Indexes, caching, monitoring |
| Growing | Stateless app, load balancer, CDN |
| Larger | Read replicas, queues, autoscaling |
| Very large | Sharding, extract hot services, multi-zone |

**Example:** If search is the heavy part, move it to a search engine such as OpenSearch and scale it alone.

**Technical answer:** Estimate peak requests per second and data growth, load test, then remove bottlenecks. Also add rate limiting and disaster recovery.

**One-to-one answer:** "I don't redesign everything. I fix the next bottleneck."

### Q100. Imagine you are the senior backend developer. Design a scalable application from scratch: architecture, technology stack, database design, communication, security, deployment and scaling.
**Example problem:** an online shop.

**1. Clarify first:** users, peak load, features, budget, availability target.

**2. Architecture:** modular monolith first, with separate workers. Extract Payment, Search and Notification when needed.
```
Users -> CDN -> Load Balancer -> API instances (modules)
                                   |      |       |
                              PostgreSQL Redis  Broker -> Workers
```
**3. Stack:** React, Node.js with TypeScript and Express or NestJS, PostgreSQL, Redis, RabbitMQ, Docker, GitHub Actions, a cloud provider.

**4. Database design:**
```sql
users(id, email UNIQUE, password_hash, role)
products(id, name, price, stock CHECK (stock >= 0))
orders(id, user_id REFERENCES users, status, total, created_at)
order_items(order_id REFERENCES orders, product_id REFERENCES products,
            qty, unit_price, PRIMARY KEY (order_id, product_id))
payments(id, order_id REFERENCES orders, idempotency_key UNIQUE, status)
```
(This is a compact outline, not runnable SQL.) Index `orders(user_id, created_at)`.

**5. Communication:** REST for clients, function calls between modules, events for email and analytics.

**6. Security:** HTTPS, hashed passwords, short JWT plus refresh cookie, RBAC and ownership checks, input validation, parameterised queries, rate limiting, secrets manager, payment handled by a certified provider.

**7. Deployment:** containers, CI/CD with tests, staging, rolling or canary release, backups that are tested.

**8. Scaling and operations:** autoscaling, caching, replicas, later sharding; logs, metrics, traces and alerts.

**One-to-one answer:** "I'd start simple, keep clear boundaries, and add complexity only when numbers justify it. The trade-off is that I will have to extract services later."

---

# Quick Revision Sheet

| Term | One line |
|---|---|
| Monolith | One deployable application |
| Modular monolith | One deployment, strict modules |
| Microservices | Independently deployable services |
| API Gateway | Single entry point |
| Service Discovery | Finds service addresses |
| Load Balancer | Shares traffic |
| Circuit Breaker | Stops calling a failing service |
| Saga | Local steps with compensations |
| Outbox | Saves data and event together |
| Idempotency | Repeating gives the same result |
| Eventual consistency | Data matches after a short delay |
| Strangler Fig | Replace a monolith gradually |

**Final interview tips**
1. Never say one architecture is always best.
2. Mention a trade-off in every answer.
3. Give a small example.
4. Say what you have really done, and what you only know in theory.
5. Ask about team size, load and budget before designing.
