# AI-200 public guide authoring contract

Follow `template/TEMPLATE.md`: each objective has concept, facts, tips, two to
four original practice questions, and Learn links; include relevant original
diagrams and code. Domain, group, objective and wrapper IDs follow `dN`,
`g-N-M`, `o-N-M-K`, and `obj-N-M-K`. The following titles are from the
[official blueprint](https://learn.microsoft.com/en-us/credentials/certifications/resources/study-guides/ai-200),
retrieved 2026-12-10. The bullet items illustrate the skills measured.

## domain1 / d1 — Develop containerized solutions on Azure (20–25%)

### sg-1-1 / g-1-1 — Implement container application hosting

- o-1-1-1 / obj-1-1-1: Build, store, version, and manage container images by using Azure Container Registry
- o-1-1-2 / obj-1-1-2: Build and run images by using Azure Container Registry Tasks
- o-1-1-3 / obj-1-1-3: Deploy containers to Azure App Service, including configuring App Service to supply environment variables and secrets

### sg-1-2 / g-1-2 — Implement container-orchestrated solutions

- o-1-2-1 / obj-1-2-1: Deploy applications to Azure Container Apps, including environment configuration and revision management
- o-1-2-2 / obj-1-2-2: Implement event-driven scaling by using Kubernetes Event‑driven Autoscaling (KEDA) in Container Apps
- o-1-2-3 / obj-1-2-3: Deploy and manage applications to Azure Kubernetes Service (AKS) by using manifest files
- o-1-2-4 / obj-1-2-4: Monitor and troubleshoot solutions on AKS and Container Apps by inspecting logs, events, and end-to-end connectivity

## domain2 / d2 — Develop AI solutions by using Azure data management services (25–30%)

### sg-2-1 / g-2-1 — Develop AI solutions by using Azure Cosmos DB for NoSQL

- o-2-1-1 / obj-2-1-1: Connect to Azure Cosmos DB for NoSQL by using the SDK and run queries
- o-2-1-2 / obj-2-1-2: Optimize query performance and Request Units (RUs) consumption by using indexing policies and consistency levels
- o-2-1-3 / obj-2-1-3: Store and retrieve embeddings and execute vector similarity search for semantic retrieval
- o-2-1-4 / obj-2-1-4: Implement a change feed processor to detect and handle new or updated items

### sg-2-2 / g-2-2 — Develop AI solutions by using Azure Database for PostgreSQL

- o-2-2-1 / obj-2-2-1: Connect and query Azure Database for PostgreSQL by using SDKs
- o-2-2-2 / obj-2-2-2: Model schemas and implement indexing strategies, including designing tables and choosing appropriate data types
- o-2-2-3 / obj-2-2-3: Implement indexing strategies, including optimizing query latency and reducing pgvector compute overhead
- o-2-2-4 / obj-2-2-4: Configure compute, memory, and storage resources to support vector workloads
- o-2-2-5 / obj-2-2-5: Run vector similarity search, including storing embeddings, semantic retrieval, and implementing retrieval-augmented generation (RAG) patterns by using metadata filter
- o-2-2-6 / obj-2-2-6: Implement connection optimization to improve throughput and minimize latency

### sg-2-3 / g-2-3 — Integrate Azure Managed Redis in AI solutions

- o-2-3-1 / obj-2-3-1: Implement Azure Managed Redis data operations, including caching, expiration, and invalidation
- o-2-3-2 / obj-2-3-2: Implement vector indexing to enable similarity search

## domain3 / d3 — Connect to and consume Azure services (20–25%)

### sg-3-1 / g-3-1 — Develop event- and message-based AI solutions

- o-3-1-1 / obj-3-1-1: Queue and process back-end operations by using Azure Service Bus, including dead-letter queue handling, messages, topics, and subscriptions
- o-3-1-2 / obj-3-1-2: Implement event-driven workflows by using Azure Event Grid, including filters, custom events, and retries

### sg-3-2 / g-3-2 — Develop and implement Azure Functions

- o-3-2-1 / obj-3-2-1: Build serverless APIs, including implementing triggers and bindings
- o-3-2-2 / obj-3-2-2: Configure and deploy function apps

## domain4 / d4 — Secure, monitor, troubleshoot Azure solutions (20–25%)

### sg-4-1 / g-4-1 — Implement secure Azure solutions

- o-4-1-1 / obj-4-1-1: Secure secrets by using Azure Key Vault, including rotation and retrieval
- o-4-1-2 / obj-4-1-2: Store and retrieve app configuration information by using Azure App Configuration

### sg-4-2 / g-4-2 — Monitor and troubleshoot Azure solutions

- o-4-2-1 / obj-4-2-1: Trace distributed systems by using OpenTelemetry SDKs
- o-4-2-2 / obj-4-2-2: Write KQL queries to analyze logs and metrics
