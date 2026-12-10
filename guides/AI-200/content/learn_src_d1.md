# AI-200 domain 1 research notes

Research date: 2026-12-10.

## 1.1.1 Build, store, version, and manage container images by using Azure Container Registry

Azure Container Registry (ACR) stores image repositories for deployment. Tags identify convenient versions, while a digest identifies a specific image manifest.

- A stable tag can move to a newer manifest; a build-specific tag makes deployments traceable.
- A manifest digest identifies the image content; image locking protects deployed artifacts from accidental changes or deletion.
- Ensure the runtime can authenticate and reach the registry before deploying the image.

Sources:
- https://learn.microsoft.com/azure/container-registry/container-registry-image-tag-version

## 1.1.2 Build and run images by using Azure Container Registry Tasks

ACR Tasks offloads container build and run steps to Azure. A quick task can build from a context and push the resulting image to the registry.

- A quick build can use a local directory as its source context without a local Docker engine.
- Triggered tasks can respond to source changes, base-image updates, or schedules.
- Multi-step task definitions can build, run, and test containers; avoid placing secrets in command lines or build contexts.

Sources:
- https://learn.microsoft.com/azure/container-registry/container-registry-tasks-overview

## 1.1.3 Deploy containers to Azure App Service, including configuring App Service to supply environment variables and secrets

App Service runs a configured custom image and supplies app settings to the process as environment variables. Keep secret values outside the image.

- The image must be available to App Service with appropriate registry access; configure the container listening port as needed.
- App settings expose configuration to the app; Key Vault references let an app use vault secrets as settings.
- The reference identity needs secret-read permission and network reachability; versionless references are cached before refresh.

Sources:
- https://learn.microsoft.com/azure/app-service/configure-custom-container
- https://learn.microsoft.com/azure/app-service/app-service-key-vault-references

## 1.2.1 Deploy applications to Azure Container Apps, including environment configuration and revision management

A Container Apps environment provides a shared boundary for container apps. A revision is an immutable snapshot of revision-scoped application configuration.

- Changes under the revision template, such as a container image or scale rule, produce a new revision.
- In single revision mode, traffic moves after the new revision is ready; multiple mode supports simultaneous revisions and traffic splitting.
- Secret values are application-scoped; revisions consuming changed secrets must be restarted to recognize the new value.

Sources:
- https://learn.microsoft.com/azure/container-apps/revisions

## 1.2.2 Implement event-driven scaling by using Kubernetes Event‑driven Autoscaling (KEDA) in Container Apps

Container Apps uses KEDA-backed declarative rules to scale replicas according to demand or supported event sources.

- Rules can use HTTP, queue, and other supported metrics; define a source, trigger metadata, and authentication where required.
- Minimum and maximum replicas bound scaling; scale-to-zero behavior depends on the selected rule and configuration.
- Changing a scale rule creates a new revision; inspect source connectivity and scaler credentials when expected scaling fails.

Sources:
- https://learn.microsoft.com/azure/container-apps/scale-app

## 1.2.3 Deploy and manage applications to Azure Kubernetes Service (AKS) by using manifest files

Kubernetes manifests describe desired resources such as Deployments and Services. Apply them to an AKS cluster and observe the resulting workloads.

- A Deployment declares the desired pod template and replica count; a Service exposes selected pods.
- Use kubectl apply against a manifest, then inspect pods, rollout status, and service endpoints.
- Registry authorization, image path, labels, ports, and probes must match the runtime configuration.

Sources:
- https://learn.microsoft.com/azure/aks/tutorial-kubernetes-deploy-application
- https://learn.microsoft.com/azure/aks/app-routing-default-domain

## 1.2.4 Monitor and troubleshoot solutions on AKS and Container Apps by inspecting logs, events, and end-to-end connectivity

Troubleshoot from the failing request through ingress, workload readiness, service discovery, and dependencies rather than assuming a single cause.

- Container Apps console logs capture stdout and stderr; system logs expose platform events.
- On AKS inspect pod status, events, descriptions, and container logs for image pulls, startup failures, and probe errors.
- Verify DNS, ports, routing, authentication, and dependency reachability from the appropriate network context.

Sources:
- https://learn.microsoft.com/azure/container-apps/troubleshooting
- https://learn.microsoft.com/azure/aks/tutorial-kubernetes-deploy-application
