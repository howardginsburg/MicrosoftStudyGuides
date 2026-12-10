# AI-200 domain 4 research notes

Research date: 2026-12-10. Facts and links are drawn from public Microsoft Learn.

## 4.1.1 Secure secrets by using Azure Key Vault, including rotation and retrieval

- The Python `SecretClient` authenticates with `DefaultAzureCredential` and
  retrieves a named secret. The identity still needs permission to read it.
- An App Service Key Vault reference without a version uses the latest version;
  App Service caches it and normally refetches within 24 hours. An explicit
  version pins the reference.
- Rotating a secret also requires coordinating the underlying credential and
  consumers; managed identity can eliminate some stored credentials.

Sources:
- https://learn.microsoft.com/azure/key-vault/secrets/quick-create-python
- https://learn.microsoft.com/azure/app-service/app-service-key-vault-references

## 4.1.2 Store and retrieve app configuration information by using Azure App Configuration

- App Configuration stores key-values and supports labels for selecting
  environment-specific settings. Key Vault references leave secret values in
  Key Vault; the application needs access to both services.
- The Python provider's refresh is activity-driven: configure refresh and call
  `refresh()`. A watched sentinel can trigger a complete refresh.

Sources:
- https://learn.microsoft.com/azure/azure-app-configuration/reference-python-provider
- https://learn.microsoft.com/azure/azure-app-configuration/howto-best-practices

## 4.2.1 Trace distributed systems by using OpenTelemetry SDKs

- OpenTelemetry instrumentation creates spans linked by propagated context.
  Azure Monitor Application Insights can receive exported telemetry.
- For new Python applications, Learn recommends the Microsoft OpenTelemetry
  Distro; don't initialize it alongside the Azure Monitor OpenTelemetry Distro.
- Sampling affects what trace data is retained. Avoid exporting secrets or
  sensitive payloads in span attributes.

Sources:
- https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-configuration
- https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable
- https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-filter

## 4.2.2 Write KQL queries to analyze logs and metrics

- Filter the relevant time range before summarizing. `summarize`, `count()`,
  `percentiles`, and `bin()` can describe request volume and latency over time.
- Workspace Application Insights tables include `AppRequests`,
  `AppDependencies`, and `AppMetrics`; resource-context queries can use
  different table and column names such as `requests` and `timestamp`.

Sources:
- https://learn.microsoft.com/azure/azure-monitor/visualize/workbooks-chart-visualizations
- https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-filter
- https://learn.microsoft.com/azure/azure-functions/migration/migrate-plan-consumption-to-flex
