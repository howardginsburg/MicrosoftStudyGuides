# Study Guide — PUBLIC EDITION — CONTENT TEMPLATE CONTRACT

> AZ-305 exam-specific authoring outline. Public Learn only; paraphrase all technical facts and use the citations in the assigned domain research pack.

## Clean-room and structure requirements
- Author original explanations, diagrams, scenarios, and questions. Never reproduce exam questions, decks, courseware, or Microsoft illustrations.
- Use one `<section class="domain">` per domain fragment; h1 = domain, h2 = skill group, h3 = objective. Preserve the stable IDs below.
- For each objective, include concept, key facts, diagram where useful, callouts, exam tips, original practice prompts, and Learn links from `learn_src_dN.md`.
- Every external citation must link to `learn.microsoft.com`.
- Keep coverage to the official measured skills and follow the template structure in `template/TEMPLATE.md`.

## Objective outline and required IDs

## Design identity, governance, and monitoring solutions (25–30%) <!-- domain1 / d1 -->

### Design solutions for logging and monitoring <!-- g-1-1 / sg-1-1 -->

- **1.1.1** Recommend a logging solution <!-- o-1-1-1 / obj-1-1-1 -->
- **1.1.2** Recommend a solution for routing logs <!-- o-1-1-2 / obj-1-1-2 -->
- **1.1.3** Recommend a monitoring solution <!-- o-1-1-3 / obj-1-1-3 -->

### Design authentication and authorization solutions <!-- g-1-2 / sg-1-2 -->

- **1.2.1** Recommend an authentication solution <!-- o-1-2-1 / obj-1-2-1 -->
- **1.2.2** Recommend an identity management solution <!-- o-1-2-2 / obj-1-2-2 -->
- **1.2.3** Recommend a solution for authorizing access to Azure resources <!-- o-1-2-3 / obj-1-2-3 -->
- **1.2.4** Recommend a solution for authorizing access to on-premises resources <!-- o-1-2-4 / obj-1-2-4 -->
- **1.2.5** Recommend a solution to manage secrets, certificates, and keys <!-- o-1-2-5 / obj-1-2-5 -->

### Design governance <!-- g-1-3 / sg-1-3 -->

- **1.3.1** Recommend a structure for management groups, subscriptions, and resource groups, and a strategy for resource tagging <!-- o-1-3-1 / obj-1-3-1 -->
- **1.3.2** Recommend a solution for managing compliance <!-- o-1-3-2 / obj-1-3-2 -->
- **1.3.3** Recommend a solution for identity governance <!-- o-1-3-3 / obj-1-3-3 -->

## Design data storage solutions (20–25%) <!-- domain2 / d2 -->

### Design data storage solutions for relational data <!-- g-2-1 / sg-2-1 -->

- **2.1.1** Recommend a solution for storing relational data <!-- o-2-1-1 / obj-2-1-1 -->
- **2.1.2** Recommend a database service tier and compute tier <!-- o-2-1-2 / obj-2-1-2 -->
- **2.1.3** Recommend a solution for database scalability <!-- o-2-1-3 / obj-2-1-3 -->
- **2.1.4** Recommend a solution for data protection <!-- o-2-1-4 / obj-2-1-4 -->

### Design data storage solutions for semi-structured and unstructured data <!-- g-2-2 / sg-2-2 -->

- **2.2.1** Recommend a solution for storing semi-structured data <!-- o-2-2-1 / obj-2-2-1 -->
- **2.2.2** Recommend a solution for storing unstructured data <!-- o-2-2-2 / obj-2-2-2 -->
- **2.2.3** Recommend a data storage solution to balance features, performance, and costs <!-- o-2-2-3 / obj-2-2-3 -->
- **2.2.4** Recommend a data solution for protection and durability <!-- o-2-2-4 / obj-2-2-4 -->

### Design data integration <!-- g-2-3 / sg-2-3 -->

- **2.3.1** Recommend a solution for data integration <!-- o-2-3-1 / obj-2-3-1 -->
- **2.3.2** Recommend a solution for data analysis <!-- o-2-3-2 / obj-2-3-2 -->

## Design business continuity solutions (15–20%) <!-- domain3 / d3 -->

### Design solutions for backup and disaster recovery <!-- g-3-1 / sg-3-1 -->

- **3.1.1** Recommend a recovery solution for Azure and hybrid workloads that meets recovery objectives <!-- o-3-1-1 / obj-3-1-1 -->
- **3.1.2** Recommend a backup and recovery solution for compute <!-- o-3-1-2 / obj-3-1-2 -->
- **3.1.3** Recommend a backup and recovery solution for databases <!-- o-3-1-3 / obj-3-1-3 -->
- **3.1.4** Recommend a backup and recovery solution for unstructured data <!-- o-3-1-4 / obj-3-1-4 -->

### Design for high availability <!-- g-3-2 / sg-3-2 -->

- **3.2.1** Recommend a high availability solution for compute <!-- o-3-2-1 / obj-3-2-1 -->
- **3.2.2** Recommend a high availability solution for relational data <!-- o-3-2-2 / obj-3-2-2 -->
- **3.2.3** Recommend a high availability solution for semi-structured and unstructured data <!-- o-3-2-3 / obj-3-2-3 -->

## Design infrastructure solutions (30–35%) <!-- domain4 / d4 -->

### Design compute solutions <!-- g-4-1 / sg-4-1 -->

- **4.1.1** Specify components of a compute solution based on workload requirements <!-- o-4-1-1 / obj-4-1-1 -->
- **4.1.2** Recommend a virtual machine-based solution <!-- o-4-1-2 / obj-4-1-2 -->
- **4.1.3** Recommend a container-based solution <!-- o-4-1-3 / obj-4-1-3 -->
- **4.1.4** Recommend a serverless-based solution <!-- o-4-1-4 / obj-4-1-4 -->
- **4.1.5** Recommend a compute solution for batch processing <!-- o-4-1-5 / obj-4-1-5 -->

### Design an application architecture <!-- g-4-2 / sg-4-2 -->

- **4.2.1** Recommend a messaging architecture <!-- o-4-2-1 / obj-4-2-1 -->
- **4.2.2** Recommend an event-driven architecture <!-- o-4-2-2 / obj-4-2-2 -->
- **4.2.3** Recommend a solution for API integration <!-- o-4-2-3 / obj-4-2-3 -->
- **4.2.4** Recommend a caching solution for applications <!-- o-4-2-4 / obj-4-2-4 -->
- **4.2.5** Recommend an application configuration management solution <!-- o-4-2-5 / obj-4-2-5 -->
- **4.2.6** Recommend an automated deployment solution for applications <!-- o-4-2-6 / obj-4-2-6 -->

### Design migrations <!-- g-4-3 / sg-4-3 -->

- **4.3.1** Evaluate a migration solution that leverages the Microsoft Cloud Adoption Framework for Azure <!-- o-4-3-1 / obj-4-3-1 -->
- **4.3.2** Evaluate on-premises servers, data, and applications for migration <!-- o-4-3-2 / obj-4-3-2 -->
- **4.3.3** Recommend a solution for migrating workloads to infrastructure as a service (IaaS) and platform as a service (PaaS) <!-- o-4-3-3 / obj-4-3-3 -->
- **4.3.4** Recommend a solution for migrating databases <!-- o-4-3-4 / obj-4-3-4 -->
- **4.3.5** Recommend a solution for migrating unstructured data <!-- o-4-3-5 / obj-4-3-5 -->

### Design network solutions <!-- g-4-4 / sg-4-4 -->

- **4.4.1** Recommend a connectivity solution that connects Azure resources to the internet <!-- o-4-4-1 / obj-4-4-1 -->
- **4.4.2** Recommend a connectivity solution that connects Azure resources to on-premises networks <!-- o-4-4-2 / obj-4-4-2 -->
- **4.4.3** Recommend a solution to optimize network performance <!-- o-4-4-3 / obj-4-4-3 -->
- **4.4.4** Recommend a solution to optimize network security <!-- o-4-4-4 / obj-4-4-4 -->
- **4.4.5** Recommend a load-balancing and routing solution <!-- o-4-4-5 / obj-4-4-5 -->
