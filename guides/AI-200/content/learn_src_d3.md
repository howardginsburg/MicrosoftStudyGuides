# AI-200 domain 3 research notes

Research date: 2026-12-10.

## 3.1.1 Queue and process back-end operations by using Azure Service Bus, including dead-letter queue handling, messages, topics, and subscriptions

Service Bus decouples producers and consumers with durable queues and publish-subscribe topics. Receivers process and settle messages.

- A queue supports competing consumers; a topic has independent subscriptions and optional filtering rules.
- In peek-lock mode complete a successfully processed message before closing the receiver; abandoned or expired locks allow redelivery.
- Each queue and subscription has a dead-letter subqueue. Inspect reason and description, remediate, and explicitly complete or resubmit messages.

Sources:
- https://learn.microsoft.com/azure/service-bus-messaging/service-bus-messaging-overview
- https://learn.microsoft.com/azure/service-bus-messaging/service-bus-dead-letter-queues
- https://learn.microsoft.com/python/api/overview/azure/servicebus-readme?view=azure-python

## 3.1.2 Implement event-driven workflows by using Azure Event Grid, including filters, custom events, and retries

Event Grid routes events to subscriptions. A publisher can emit custom events, and subscriptions select and deliver matching events to handlers.

- Subscriptions can filter by event type, subject prefix or suffix, and advanced fields.
- Delivery is at least once and ordering isn't guaranteed; make handlers idempotent and tolerate reordering.
- Retry limits and event TTL bound delivery attempts. Configure a dead-letter destination if failed deliveries must be retained.

Sources:
- https://learn.microsoft.com/azure/event-grid/event-filtering
- https://learn.microsoft.com/azure/event-grid/delivery-and-retry
- https://learn.microsoft.com/python/api/overview/azure/eventgrid-readme?view=azure-python

## 3.2.1 Build serverless APIs, including implementing triggers and bindings

A function runs when its single trigger fires; bindings declaratively provide inputs or outputs for associated services.

- An HTTP trigger exposes an endpoint and supplies the request to function code.
- Each function has exactly one trigger but may use additional input and output bindings.
- The Python v2 model uses decorators to define routes and bindings; select an appropriate authentication level.

Sources:
- https://learn.microsoft.com/azure/azure-functions/functions-triggers-bindings
- https://learn.microsoft.com/azure/azure-functions/functions-reference-python

## 3.2.2 Configure and deploy function apps

A function app groups functions under shared runtime and application settings. Develop locally, then deploy code and configure the cloud environment separately.

- Local settings can hold sensitive values and are not automatically published with a normal project deployment.
- Configure required connection settings and runtime settings in the Azure function app; protect secrets using appropriate secret-management mechanisms.
- Verify deployed functions, trigger configuration, dependencies, and logs after publishing.

Sources:
- https://learn.microsoft.com/azure/azure-functions/functions-develop-local
- https://learn.microsoft.com/azure/azure-functions/functions-reference-python
