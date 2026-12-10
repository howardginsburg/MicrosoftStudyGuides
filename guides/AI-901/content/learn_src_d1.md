# AI-901 Learn research pack — Domain 1

Source policy: facts below were gathered from public Microsoft Learn by calling microsoft_docs_search, followed by microsoft_docs_fetch for cited pages. This pack follows the official AI-901 Skills Measured blueprint; objectives are reproduced only as scope labels.

## 1.1.1 — Describe considerations for fairness in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI fairness considerations bias representative data fairness metrics official
### Search results
- [Responsible AI considerations](https://learn.microsoft.com/agents/architecture/responsible-ai)
  - Search excerpt: # Responsible AI considerations [Microsoft's Responsible AI guidelines](https://www.microsoft.com/en-us/ai/principles-and-approach?msockid=23c7019bb4cf617520181059b58c60ac) apply to all Microsoft 365 hosted agents and provide comprehensive frameworks for ethical AI deployment. These guidelines establish requirements for fairness, reliability, safety, privacy, inclusiveness, transparency, and accountability in AI systems. Organizations must ensure their use cases don't intersect with sensitive or blocked scenarios as defined in Microsoft's AI service terms. When use cases require capabilities that conflict with standard responsible AI guidelin
- [Using artificial intelligence in localization](https://learn.microsoft.com/globalization/localization/ai/ai-and-localization#what-is-responsible-ai)
  - Search excerpt: # Using artificial intelligence in localization ## What is responsible AI? As artificial intelligence (AI) plays a larger role in our daily lives, it's more important than ever that AI systems are built to provide a helpful, safe, and trustworthy experience for everyone around the world. Microsoft defines six principles as the foundation for Responsible AI practices. Responsible AI practices are intended to keep people and their goals at the center of the design process and considers the benefits and potential harms that AI systems can have on society. These principles are: 1. Fairness – AI systems should treat all people fairly. 2. Reliabili
- [Responsible AI with .NET](https://learn.microsoft.com/dotnet/ai/evaluation/responsible-ai)
  - Search excerpt: # Responsible AI with .NET *Responsible AI* refers to the practice of designing, developing, and deploying artificial intelligence systems in a way that is ethical, transparent, and aligned with human values. It emphasizes fairness, accountability, privacy, and safety to ensure that AI technologies benefit individuals and society as a whole. As AI becomes increasingly integrated into applications and decision-making processes, prioritizing responsible AI is essential. Microsoft has identified [six principles](https://www.microsoft.com/ai/responsible-ai) for responsible AI: 1. Fairness 2. Reliability and safety 3. Privacy and security 4. Inclu
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/agents/architecture/responsible-ai
# Responsible AI considerations

[Microsoft's Responsible AI guidelines](https://www.microsoft.com/en-us/ai/principles-and-approach?msockid=23c7019bb4cf617520181059b58c60ac) apply to all Microsoft 365 hosted agents and provide comprehensive frameworks for ethical AI deployment. These guidelines establish requirements for fairness, reliability, safety, privacy, inclusiveness, transparency, and accountability in AI systems.

Organizations must ensure their use cases don't intersect with sensitive or blocked scenarios as defined in Microsoft's AI service terms. When use cases require capabilities that conflict with standard responsible AI guidelines, custom engine agents that provide full behavioral control are the only architecture option.

Responsible AI implementation requires ongoing monitoring and evaluation to ensure agents continue to operate within established ethical boundaries as they interact with users and process organizational data.

Learn more: [Responsible AI considerations for intelligent application workloads](/en-us/power-platform/well-architected/intelligent-application/responsible-ai)

---

## 1.1.2 — Describe considerations for reliability and safety in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI reliability safety robustness failure modes AI official
### Search results
- [Artificial Intelligence overview](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#what-does-the-lifecycle-of-a-microsoft-ai-system-look-like)
  - Search excerpt: # Artificial Intelligence overview ## What does the lifecycle of a Microsoft AI system look like? Microsoft engineering teams implement a range of technical safeguards to ensure AI systems are secure, reliable, and aligned with our Responsible AI standards. This approach includes proactively identifying and mitigating risks related to fairness, safety, reliability, privacy, inclusiveness, and transparency. The AI development cycle follows an iterative, risk-focused framework designed to ensure that generative AI applications are built and deployed responsibly. This lifecycle is built around four core functions that align with the NIST AI Risk
- [Artificial Intelligence overview](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#how-does-the-shared-responsibility-model-apply-to-ai)
  - Search excerpt: # Artificial Intelligence overview ## How does the shared responsibility model apply to AI? As with other cloud offerings, mitigation of AI risks is a shared responsibility between Microsoft and customers. Depending on the AI capabilities you implement within your organization, responsibilities shift between Microsoft and you. This model varies depending on the type of AI deployment—whether it's a fully managed SaaS solution like Microsoft Copilot or a custom model deployment using Azure OpenAI. The following diagram illustrates the areas of responsibility between Microsoft and customers according to the type of deployment. ![AI Shared Respon
- [Responsible AI considerations](https://learn.microsoft.com/agents/architecture/responsible-ai)
  - Search excerpt: # Responsible AI considerations [Microsoft's Responsible AI guidelines](https://www.microsoft.com/en-us/ai/principles-and-approach?msockid=23c7019bb4cf617520181059b58c60ac) apply to all Microsoft 365 hosted agents and provide comprehensive frameworks for ethical AI deployment. These guidelines establish requirements for fairness, reliability, safety, privacy, inclusiveness, transparency, and accountability in AI systems. Organizations must ensure their use cases don't intersect with sensitive or blocked scenarios as defined in Microsoft's AI service terms. When use cases require capabilities that conflict with standard responsible AI guidelin
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#what-does-the-lifecycle-of-a-microsoft-ai-system-look-like
# Artificial Intelligence overview

Microsoft is committed to empowering customers to confidently adopt and build Artificial Intelligence (AI) solutions by using its cloud services. As AI continues to evolve in a rapidly developing and largely unregulated landscape, Microsoft takes a thoughtful and proactive approach to ensure its AI technologies are safe, secure, and trustworthy. Microsoft's approach to AI centers on comprehensive offerings, strong governance frameworks, and well-defined Responsible AI (RAI) principles, all supported by a shared responsibility model. Through this foundation, Microsoft enables customers to design and deploy AI systems that align with established security, privacy, and ethical standards, fostering innovation while maintaining trust.

## Which product offerings from Microsoft utilize AI?

Microsoft has a variety of AI service offerings that you can broadly categorize into two groups: ready-to-use generative AI systems such as Copilot, and AI development platforms where you can build your own generative AI systems.

Azure AI serves as the common development platform, providing a foundation for responsible innovation with enterprise-grade privacy, security, and compliance.

![Azure AI &amp; Copilot](../media/assurance-azure-ai-copilot.jpg)

For more information on Microsoft's AI offerings, see the following product documentation:

- [Copilot Learning Hub](/en-us/copilot)
- [Azure AI Services](/en-us/azure/ai-services/what-are-ai-services)

## How does the shared responsibility model apply to AI?

As with other cloud offerings, mitigation of AI risks is a shared responsibility between Microsoft and customers. Depending on the AI capabilities you implement within your organization, responsibilities shift between Microsoft and you. This model varies depending on the type of AI deployment—whether it's a fully managed SaaS solution like Microsoft Copilot or a custom model deployment using Azure OpenAI.

The following diagram illustrates the areas of responsibility between Microsoft and customers according to the type of deployment.

![AI Shared Responsibility](../media/assurance-ai-shared-responsibility.png)

For more information, see [Artificial Intelligence (AI) shared responsibility model](/en-us/azure/security/fundamentals/shared-responsibility-ai)

### Microsoft responsibilities

Microsoft is responsible for delivering secure, compliant, and trustworthy AI infrastructure and services across its cloud platforms, including IaaS, PaaS, and SaaS models. Microsoft embeds Responsible AI principles into its development lifecycle by following the Responsible AI Standard. This standard ensures fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability by design.

In PaaS and SaaS scenarios, Microsoft manages the AI compute infrastructure, model training environments, and application hosting platforms. Microsoft applies consistent security practices under the Security Development Lifecycle (SDL). These practices include threat modeling, secure code analysis, and penetration testing. Microsoft also implements model safety systems that use techniques like retrieval-augmented generation (RAG), metaprompt engineering, and abuse detection to reduce hallucinations and improve factual grounding.

Privacy and data protection are foundational. Microsoft doesn't use customer data to train foundational models without explicit consent. Microsoft governs all data interactions by its Data Protection Addendum and Product Terms. Additionally, Microsoft ensures transparency and explainability by providing comprehensive documentation, responsible use disclaimers, and technical resources to help customers understand the behavior and limitations of AI services.

For SaaS offerings, such as Microsoft Copilot, Microsoft assumes operational responsibility for the full application stack. This responsibility includes model lifecycle management, application infrastructure, plugin governance, and safety systems. For PaaS models like Azure AI, Microsoft shares responsibility with the customer for model design, tuning, and integration. Microsoft continues to operate and secure the underlying platform services. For more information on IaaS, PaaS, and SaaS, see [Use platform as a service (PaaS) options](/en-us/azure/architecture/guide/design-principles/managed-services) and [Saas and Multitenant Solution Architecture](/en-us/azure/architecture/guide/saas-multitenant-solution-architecture/).

### Customer responsibilities

Customers are responsible for managing how AI is used within their organization. This responsibility includes defining policies, configuring environments, and enabling controls to ensure AI systems align with business goals and regulatory requirements.

In all deployment models, customers must establish AI governance and oversight mechanisms, such as usage policies, review processes, and responsible AI training. Customers are also responsible for identity, device, and access management. They ensure that appropriate role-based access controls and authentication methods are in place. They must implement data governance frameworks to classify, protect, and manage the lifecycle of their data assets.

For IaaS and PaaS scenarios, customers own the design and implementation of AI models and applications. This ownership includes model selection, prompt engineering, fine-tuning, and integration with business systems. Customers are also accountable for AI plugin configurations, application safety systems, and infrastructure management if applicable.

Even when using SaaS-based AI solutions, customers remain responsible for user training and education, configuring usage policies, and ensuring outputs are reviewed and used appropriately. Customers must map AI usage to applicable compliance requirements, such as GDPR, HIPAA, or the EU AI Act. They must establish internal policies that reflect their organizational values and risk tolerance.

Customers must take proactive steps to mitigate misuse, validate AI-generated outputs, and foster a culture of responsible AI adoption across teams.

For information on how Microsoft supports customers in carrying out their portion of the shared responsibility model, see [How we support our customers in building AI responsibly (pg. 38)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Responsible-AI-Transparency-Report-2025.pdf).

## How does Microsoft govern the development and management of AI systems?

No one team or organization is solely responsible for driving the adoption of responsible AI practices. We combine a federated, bottom-up approach with strong top-down support and oversight by company leadership to fuel our policies, governance, and processes. Specialists in research, policy, and engineering combine their expertise and collaborate on cutting-edge practices to ensure we

---

## 1.1.3 — Describe considerations for privacy and security in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI privacy security principles data protection AI official
### Search results
- [Meet compliance requirements](https://learn.microsoft.com/power-platform/guidance/adoption/compliance#responsible-ai)
  - Search excerpt: # Meet compliance requirements ## Responsible AI Power Platform workloads that use AI must follow responsible AI principles to ensure fairness, accountability, transparency, and ethical behavior. Design the AI system to treat all users fairly, hold developers and users accountable for its performance, ensure transparency in AI operations, and adhere to ethical standards. At Microsoft, we're committed to advancing AI guided by principles that put people first. Generative models offer significant potential benefits, but without careful design and thoughtful mitigations, they can generate incorrect or even harmful content. To help guard against 
- [What is Responsible AI?](https://learn.microsoft.com/azure/machine-learning/concept-responsible-ai?view=azureml-api-2)
  - Search excerpt: # What is Responsible AI? **APPLIES TO:**![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Azure CLI ml extension v2 (current)](https://learn.microsoft.com/azure/machine-learning/how-to-configure-cli?view=azureml-api-2)![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Python SDK azure-ai-ml v2 (current)](https://aka.ms/sdk-v2-install) Responsible Artificial Intelligence (Responsible AI) is an approach to developing, assessing, and deploying AI systems safely, ethically, and with trust. AI systems result from many decisions made by their creators. Responsible AI help
- [Security and responsible AI for Windows development](https://learn.microsoft.com/windows/apps/develop/ai-assisted/security-and-responsible-ai#if-your-app-uses-ai-features)
  - Search excerpt: # Security and responsible AI for Windows development ## If your app uses AI features If you're building AI capabilities *into* your app — not just using AI to write the app — additional responsibilities apply. **Be transparent with users.** Tell users: 1. What data your app sends to AI services 2. Whether AI is making decisions that affect them 3. How to opt out if appropriate **Keep humans in the loop for consequential actions.** Don't let AI autonomously delete data, make purchases, send messages on behalf of the user, or take other irreversible actions without explicit confirmation. **Test for bias and unexpected outputs.** AI models can 
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/power-platform/guidance/adoption/compliance#responsible-ai
# Meet compliance requirements

Every organization must comply with the legal and regulatory standards of the industry and region they operate in. They might also have additional contractual requirements and corporate policies.

Regional, industry-wide, and organization-specific regulations are top of mind as the race towards AI adoption continues. With Power Platform, you can feel confident that your organization’s business applications and agents meet [all compliance requirements](/en-us/power-platform/admin/wp-compliance-data-privacy) including assured visibility, granular traceability, and comprehensive audits.

Microsoft is responsible for the platform, including the services it offers. We provide a cloud service that can meet or exceed your security, privacy, and compliance needs. Microsoft complies with data protection and privacy laws for cloud services, and we verify our compliance with world-class industry standards. You can find detailed information about compliance for our cloud services and solutions that help you meet regulatory requirements for data security in our [Microsoft Trust Center](https://www.microsoft.com/trust-center).

As with security and privacy, compliance with laws and regulations is a shared responsibility of cloud service providers and their customers. The Trust Center offers tools that help you comply with national, regional, and industry-specific requirements for data collection and use, and audit reports that help you verify technical compliance and control requirements.

- [Compliance Manager](https://servicetrust.microsoft.com/ComplianceManager/V3): A cross-Microsoft cloud services solution that helps you meet complex compliance obligations. It performs real-time risk assessment that shows your compliance posture against data protection regulations when you use Microsoft cloud services. It also gives you recommended actions and step-by-step guidance.
- [Service Trust Portal](https://servicetrust.microsoft.com/): Provides details and documents such as whitepapers, ISO reports, and other resources that explain Microsoft's implementation of controls and processes that protect cloud services and customer data.

Learn more: [Managing compliance in the cloud at Microsoft Trust Center](https://www.microsoft.com/trust-center/compliance/compliance-overview).

## Personal data

The European Union (EU) General Data Protection Regulation (GDPR) gives individuals important rights regarding their data. Refer to the [Microsoft General Data Protection Regulation Summary](/en-us/compliance/regulatory/gdpr) for an overview of GDPR, including terminology, an action plan, and readiness checklists to help you meet your obligations under GDPR when using Microsoft products and services.

Learn more about GDPR and how Microsoft helps support it and our customers:

- The [Microsoft Trust Center](/en-us/dynamics365/guidance/implementation-guide/security) provides general information, compliance best practices, and documentation helpful to GDPR accountability, such as data protection impact assessments, data subject requests, and data breach notification.
- The [Service Trust Portal](https://servicetrust.microsoft.com/ViewPage/GDPRGetStarted) provides information about how Microsoft services help support compliance with GDPR. Use the links in the following table to help you respond to requests for personal data.

Learn more: [Resources to manage GDPR compliance](/en-us/power-platform/admin/wp-compliance-data-privacy#resources-to-manage-gdpr-compliance)

## Responsible AI

Power Platform workloads that use AI must follow responsible AI principles to ensure fairness, accountability, transparency, and ethical behavior.

Design the AI system to treat all users fairly, hold developers and users accountable for its performance, ensure transparency in AI operations, and adhere to ethical standards.

At Microsoft, we're committed to advancing AI guided by principles that put people first. Generative models offer significant potential benefits, but without careful design and thoughtful mitigations, they can generate incorrect or even harmful content. To help guard against abuse and unintended harm, Microsoft has made significant investments, including incorporating [principles for responsible AI use](https://www.microsoft.com/ai/responsible-ai?activetab=pivot1:primaryr6), adopting a [Code of Conduct](/en-us/legal/cognitive-services/openai/code-of-conduct?context=/azure/ai-services/openai/context/context), building content filters to support customers, and providing responsible AI [information and guidance](/en-us/legal/cognitive-services/openai/transparency-note?context=%2Fazure%2Fai-services%2Fopenai%2Fcontext%2Fcontext&amp;tabs=image) that customers should consider when using generative AI.

Power Platform copilots and generative AI features follow a set of core security and privacy practices and the [Microsoft Responsible AI Standard](https://www.microsoft.com/ai/principles-and-approach). Power Platform data is protected by comprehensive, industry-leading compliance, security, and privacy controls.

## Dataverse auditing

Dataverse audit capabilities in the Power Platform admin center provide comprehensive logging, including admin, maker, and user activity logs. These logs play a crucial role in identifying potential security threats. By monitoring unusual activity, such as a sudden surge in sign-in attempts or changes to security settings, you can detect and respond to attacks before they escalate.

[Microsoft Purview](/en-us/purview/register-scan-dataverse?) supports detailed auditing across Power Platform, including Copilot Studio events, to meet compliance requirements. It lets you customize audit logs and provides detailed reports for AI-driven scenarios to enhance security and compliance.

To meet your enterprise’s compliance requirements with greater granularity, Dataverse offers robust data logging capabilities within [managed security](/en-us/power-platform/admin/security/managed-security). This feature is essential for investigating security incidents and is designed to meet the external and internal auditing, compliance, security, and governance policies that are common to many enterprises. You can customize your Dataverse audit for various entities and fields to gain visibility into your data interactions, helping to maintain a secure and compliant environment. Learn more in [Manage Dataverse auditing](/en-us/power-platform/admin/manage-dataverse-auditing?tabs=new#turn-on-auditing).

[![Screenshot of Environment auditing in the Power Platform admin center.](media/sec-envauditing.png)](media/sec-envauditing.png#lightbox)

## Understand security and compliance requirements

As a Microsoft customer, you must identify which controls apply to your business and understand how to implement and configure them to manage security and compliance with the legal and regulatory requirements of your nation, region, and

---

## 1.1.4 — Describe considerations for inclusiveness in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI inclusiveness accessibility inclusion AI solutions official
### Search results
- [Artificial Intelligence overview](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#how-does-microsoft-govern-the-development-and-management-of-ai-systems)
  - Search excerpt: # Artificial Intelligence overview ## How does Microsoft govern the development and management of AI systems? No one team or organization is solely responsible for driving the adoption of responsible AI practices. We combine a federated, bottom-up approach with strong top-down support and oversight by company leadership to fuel our policies, governance, and processes. Specialists in research, policy, and engineering combine their expertise and collaborate on cutting-edge practices to ensure we meet our own commitments while simultaneously supporting our customers and partners. ![RAI governance structure](https://learn.microsoft.com/compliance
- [Responsible AI considerations](https://learn.microsoft.com/agents/architecture/responsible-ai)
  - Search excerpt: # Responsible AI considerations [Microsoft's Responsible AI guidelines](https://www.microsoft.com/en-us/ai/principles-and-approach?msockid=23c7019bb4cf617520181059b58c60ac) apply to all Microsoft 365 hosted agents and provide comprehensive frameworks for ethical AI deployment. These guidelines establish requirements for fairness, reliability, safety, privacy, inclusiveness, transparency, and accountability in AI systems. Organizations must ensure their use cases don't intersect with sensitive or blocked scenarios as defined in Microsoft's AI service terms. When use cases require capabilities that conflict with standard responsible AI guidelin
- [What is Responsible AI?](https://learn.microsoft.com/azure/machine-learning/concept-responsible-ai?view=azureml-api-2)
  - Search excerpt: # What is Responsible AI? **APPLIES TO:**![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Azure CLI ml extension v2 (current)](https://learn.microsoft.com/azure/machine-learning/how-to-configure-cli?view=azureml-api-2)![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Python SDK azure-ai-ml v2 (current)](https://aka.ms/sdk-v2-install) Responsible Artificial Intelligence (Responsible AI) is an approach to developing, assessing, and deploying AI systems safely, ethically, and with trust. AI systems result from many decisions made by their creators. Responsible AI help
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/machine-learning/concept-responsible-ai?view=azureml-api-2
# What is Responsible AI?

**APPLIES TO:**![](media/yes.png?view=azureml-api-2)[Azure CLI ml extension v2 (current)](how-to-configure-cli?view=azureml-api-2)![](media/yes.png?view=azureml-api-2)[Python SDK azure-ai-ml v2 (current)](https://aka.ms/sdk-v2-install)

Responsible Artificial Intelligence (Responsible AI) is an approach to developing, assessing, and deploying AI systems safely, ethically, and with trust. AI systems result from many decisions made by their creators. Responsible AI helps guide these decisions—from defining system purpose to user interaction—toward more beneficial and equitable outcomes. It keeps people and their goals at the center of design and respects values like fairness, reliability, and transparency.

Microsoft created a [Responsible AI Standard](https://blogs.microsoft.com/wp-content/uploads/prod/sites/5/2022/06/Microsoft-Responsible-AI-Standard-v2-General-Requirements-3.pdf), a framework for building AI systems based on six principles: fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability. These principles are the foundation of a responsible and trustworthy approach to AI, especially as intelligent technology becomes more common in everyday products and services.

This article explains how Azure Machine Learning provides tools to help developers and data scientists implement and operationalize these six principles.

![Diagram of the six principles of Microsoft Responsible AI, which encompass fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability.](media/concept-responsible-ai/concept-responsible-ml.png?view=azureml-api-2)

## Fairness and inclusiveness

AI systems should treat everyone fairly and avoid affecting similar groups differently. For example, when AI systems provide guidance on medical treatment, loan applications, or employment, they should make the same recommendations to people with similar symptoms, financial circumstances, or qualifications.

**Fairness and inclusiveness in Azure Machine Learning**: The [fairness assessment](concept-fairness-ml?view=azureml-api-2) component of the [Responsible AI dashboard](concept-responsible-ai-dashboard?view=azureml-api-2) helps assess model fairness across sensitive groups, such as gender, ethnicity, age, and other characteristics.

## Reliability and safety

To build trust, AI systems must operate reliably, safely, and consistently. They should function as designed, respond safely to unexpected conditions, and resist harmful manipulation. Their behavior and ability to handle different conditions reflect the range of situations developers anticipated during design and testing.

**Reliability and safety in Azure Machine Learning**: The [error analysis](concept-error-analysis?view=azureml-api-2) component of the [Responsible AI dashboard](concept-responsible-ai-dashboard?view=azureml-api-2) helps you:

- Get a deep understanding of how failure is distributed for a model.
- Identify cohorts (subsets) of data with a higher error rate than the overall benchmark.

These discrepancies can occur when the system or model underperforms for specific demographic groups or for rarely observed input conditions in the training data.

## Transparency

When AI systems inform decisions that impact people's lives, it's critical that people understand how those decisions are made. For example, a bank might use an AI system to decide if a person is creditworthy, or a company might use one to select job candidates.

A crucial part of transparency is *interpretability*: providing useful explanations of AI system behavior. Improving interpretability helps stakeholders understand how and why AI systems work, so they can identify performance issues, fairness concerns, exclusionary practices, or unintended outcomes.

**Transparency in Azure Machine Learning**: The [model interpretability](how-to-machine-learning-interpretability?view=azureml-api-2) and [counterfactual what-if](concept-counterfactual-analysis?view=azureml-api-2) components of the [Responsible AI dashboard](concept-responsible-ai-dashboard?view=azureml-api-2) help generate human-understandable descriptions of model predictions.

The model interpretability component provides several views into a model's behavior:

- *Global explanations*. For example, what features affect the overall behavior of a loan allocation model?
- *Local explanations*. For example, why was a customer's loan application approved or rejected?
- *Model explanations for a selected cohort of data points*. For example, what features affect the overall behavior of a loan allocation model for low-income applicants?

The counterfactual what-if component helps you understand and debug a machine learning model by showing how it reacts to feature changes and perturbations.

Azure Machine Learning also supports a [Responsible AI scorecard](how-to-responsible-ai-scorecard?view=azureml-api-2). The scorecard is a customizable PDF report that developers can configure, generate, download, and share with technical and non-technical stakeholders. It helps educate stakeholders about dataset and model health, achieve compliance, and build trust. The scorecard can also support audit reviews by revealing machine learning model characteristics.

## Privacy and security

As AI becomes more common, protecting privacy and securing personal and business information is more important and complex. Privacy and data security require close attention because AI systems need data to make accurate predictions and decisions. AI systems must comply with privacy laws that:

- Require transparency about the collection, use, and storage of data.
- Mandate that consumers have appropriate controls to choose how their data is used.

**Privacy and security in Azure Machine Learning**: Azure Machine Learning enables administrators and developers to [create secure configurations](concept-enterprise-security?view=azureml-api-2) that comply with company policies. With Azure Machine Learning and the Azure platform, you can:

- Restrict access to resources and operations by user account or group.
- Restrict incoming and outgoing network communications.
- Encrypt data in transit and at rest.
- Scan for vulnerabilities.
- Apply and audit configuration policies.

Microsoft also created two open-source packages to help implement privacy and security principles:

- [SmartNoise SDK](https://github.com/opendp/smartnoise-sdk): Differential privacy is a set of systems and practices that help keep the data of individuals safe and private. In machine learning solutions, differential privacy might be required for regulatory compliance. SmartNoise is an open-source project (co-developed by Microsoft) that contains components for building differentially private systems that are global.
- [Counterfit](https://github.com/Azure/counterfit/): Counterfit is an open-source project 

---

## 1.1.5 — Describe considerations for transparency in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI transparency explainability disclosure AI solution official
### Search results
- [Responsible AI for agent design](https://learn.microsoft.com/agents/design-guidelines/responsible-ai#ai-transparency-and-safety-filters)
  - Search excerpt: # Responsible AI for agent design ## AI transparency and safety filters [![Image of a shield and checkmark representing AI transparency.](https://learn.microsoft.com/agents/media/design-guidelines/responsible-ai-transparency.png)](../media/design-guidelines/responsible-ai-transparency.png#lightbox) Transparency is a cornerstone of responsible AI. When designing agents, clearly communicate the presence and role of AI within the product experience. Educate users about the agent's purpose, capabilities, limitations, and potential risks. This transparency empowers users to make informed decisions and fosters trust in the system. Practical impleme
- [What is Responsible AI?](https://learn.microsoft.com/azure/machine-learning/concept-responsible-ai?view=azureml-api-2)
  - Search excerpt: # What is Responsible AI? **APPLIES TO:**![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Azure CLI ml extension v2 (current)](https://learn.microsoft.com/azure/machine-learning/how-to-configure-cli?view=azureml-api-2)![](https://learn.microsoft.com/azure/machine-learning/media/yes.png?view=azureml-api-2)[Python SDK azure-ai-ml v2 (current)](https://aka.ms/sdk-v2-install) Responsible Artificial Intelligence (Responsible AI) is an approach to developing, assessing, and deploying AI systems safely, ethically, and with trust. AI systems result from many decisions made by their creators. Responsible AI help
- [Responsible AI considerations](https://learn.microsoft.com/agents/architecture/responsible-ai)
  - Search excerpt: # Responsible AI considerations [Microsoft's Responsible AI guidelines](https://www.microsoft.com/en-us/ai/principles-and-approach?msockid=23c7019bb4cf617520181059b58c60ac) apply to all Microsoft 365 hosted agents and provide comprehensive frameworks for ethical AI deployment. These guidelines establish requirements for fairness, reliability, safety, privacy, inclusiveness, transparency, and accountability in AI systems. Organizations must ensure their use cases don't intersect with sensitive or blocked scenarios as defined in Microsoft's AI service terms. When use cases require capabilities that conflict with standard responsible AI guidelin
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/agents/design-guidelines/responsible-ai#ai-transparency-and-safety-filters
# Responsible AI for agent design

Responsible AI is guided by a set of principles that define how AI systems should operate. These principles focus on fairness, reliability, safety, privacy, security, inclusiveness, transparency, and accountability. They establish the standards that govern how Microsoft evaluates risks, designs AI features, and ensures responsible system behavior.

[![Image showing stylized layers representing the responsible AI principles of fairness, safety, privacy, inclusiveness, transparency, and accountability.](../media/design-guidelines/responsible-ai-banner.png)](../media/design-guidelines/responsible-ai-banner.png#lightbox)

Applying these principles to agent design helps prevent unintended harm such as bias, misinformation, or privacy violations. It also supports user trust and long-term adoption. By following these guidelines, you can create AI agents that perform effectively while upholding the standards of integrity and respect that users and society expect from Microsoft products.

This article provides a high-level introduction to responsible AI as it applies to agent design. For comprehensive guidance, see [Microsoft's Responsible AI principles and approach](https://www.microsoft.com/ai/principles-and-approach).

## Responsible AI principles

Responsible AI principles guide how you design, build, and operate agents in Microsoft Copilot. They establish a shared standard for agent behavior, data handling, and user interaction to ensure AI systems are trustworthy, secure, and aligned with human values.

[![Image showing icons representing Microsoft's six Responsible AI principles: Fairness, Reliability and Safety, Privacy and Security, Inclusiveness, Transparency, and Accountability.](../media/design-guidelines/responsible-ai-principles.png)](../media/design-guidelines/responsible-ai-principles.png#lightbox)

These principles apply across the entire agent lifecycle, from design and development to deployment and ongoing use. They inform decisions about interaction design, model and knowledge selection, autonomy, security, and governance. By following these principles, you ensure agents deliver value responsibly while maintaining user trust and long-term adoption.

| Principle | What it means for agent design |
| --- | --- |
| **Fairness** | AI systems should provide consistent and equitable outcomes for all users. Agent behaviors must avoid creating or reinforcing unfair treatment based on sensitive attributes or user context. |
| **Reliability and safety** | AI systems should perform as intended across a wide range of conditions. Agents must handle variability, edge cases, and unexpected inputs in ways that support safe and predictable behavior. |
| **Privacy and security** | AI systems must protect user data and respect established privacy and security requirements. Agents should only use information they're authorized to access and must handle that information responsibly. |
| **Inclusiveness** | AI systems should empower all users and accommodate diverse needs. Agents should consider accessibility, language variation, and different levels of technical proficiency to ensure an inclusive experience. |
| **Transparency** | AI systems should make their capabilities and limitations clear. Agents must communicate what they can do, how information is used, and how outputs are generated so users can make informed decisions. |
| **Accountability** | AI systems require clear oversight. Teams that develop agents are responsible for ensuring the system adheres to responsible AI principles, meets compliance requirements, and operates under appropriate human governance. |

## Applying responsible AI in agent development

Microsoft uses a structured model to integrate responsible AI principles throughout the development of AI agents. This model helps teams identify risks, find the right mitigations, and keep responsible behavior throughout the agent's lifecycle.

[![Diagram showing the four key functions of Microsoft's Responsible AI model for agent development: Govern, Map, Measure, and Manage.](../media/design-guidelines/responsible-ai-functions.png)](../media/design-guidelines/responsible-ai-functions.png#lightbox)

As a designer, your decisions directly affect how these functions are fulfilled. The following key functions describe how responsible AI is put into practice:

| Function | Description |
| --- | --- |
| **Govern** | Establishes the policies, roles, and processes that teams follow when designing and deploying agents. Governance ensures alignment with responsible AI principles and provides clear accountability. |
| **Map** | Identifies and prioritizes potential risks associated with an AI scenario. Mapping enables informed decisions about mitigation strategies and helps determine whether an AI solution is appropriate for the intended context. |
| **Measure** | Evaluates risks and system performance to guide the design and refinement of mitigations. Measurement is essential as AI capabilities grow in complexity and require ongoing assessment. |
| **Manage** | Applies and maintains risk mitigations throughout deployment and continued operation. Teams monitor system behavior and adjust mitigations as needed to ensure agents remain responsible over time. |

## AI transparency and safety filters

[![Image of a shield and checkmark representing AI transparency.](../media/design-guidelines/responsible-ai-transparency.png)](../media/design-guidelines/responsible-ai-transparency.png#lightbox)

Transparency is a cornerstone of responsible AI. When designing agents, clearly communicate the presence and role of AI within the product experience. Educate users about the agent's purpose, capabilities, limitations, and potential risks. This transparency empowers users to make informed decisions and fosters trust in the system.

Practical implementations of transparency include Transparency Notes and in-product disclosures that explain how the AI functions and what users can expect. For example, in the Business Chat experience, the agent uses clear indicators, like labels such as "AI-generated content may be incorrect," to help set appropriate expectations and support responsible use.

### Safety filters

Safety filters help ensure agents behave in ways that are appropriate, respectful, and aligned with Microsoft's responsible AI principles. These safeguards reduce the risk of harmful, biased, or misleading outputs while protecting user privacy and sensitive information throughout the interaction.

Agents built on Copilot inherit Microsoft's responsible AI commitments, which focus on fairness, reliability, privacy, and transparency. Safety filters play a critical role in enforcing these commitments by guiding how agents respond to user input, handle sensitive topics, and manage access to data.

Important

As a designer, you don't configure safety filters directly. Microsoft enforces them at the 

---

## 1.1.6 — Describe considerations for accountability in an AI solution
Query sent to microsoft_docs_search: Microsoft Responsible AI accountability human oversight governance AI official
### Search results
- [Artificial Intelligence overview](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#how-does-microsoft-govern-the-development-and-management-of-ai-systems)
  - Search excerpt: # Artificial Intelligence overview ## How does Microsoft govern the development and management of AI systems? No one team or organization is solely responsible for driving the adoption of responsible AI practices. We combine a federated, bottom-up approach with strong top-down support and oversight by company leadership to fuel our policies, governance, and processes. Specialists in research, policy, and engineering combine their expertise and collaborate on cutting-edge practices to ensure we meet our own commitments while simultaneously supporting our customers and partners. ![RAI governance structure](https://learn.microsoft.com/compliance
- [Artificial Intelligence overview](https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#what-does-the-lifecycle-of-a-microsoft-ai-system-look-like)
  - Search excerpt: # Artificial Intelligence overview ## What does the lifecycle of a Microsoft AI system look like? Microsoft engineering teams implement a range of technical safeguards to ensure AI systems are secure, reliable, and aligned with our Responsible AI standards. This approach includes proactively identifying and mitigating risks related to fairness, safety, reliability, privacy, inclusiveness, and transparency. The AI development cycle follows an iterative, risk-focused framework designed to ensure that generative AI applications are built and deployed responsibly. This lifecycle is built around four core functions that align with the NIST AI Risk
- [Microsoft Enterprise AI Services Code of Conduct](https://learn.microsoft.com/legal/ai-code-of-conduct#responsible-ai-requirements)
  - Search excerpt: # Microsoft Enterprise AI Services Code of Conduct ## Responsible AI requirements Customers must ensure that all of their applications built with Microsoft AI Services, including applications that make decisions, or take actions, autonomously or with varying levels of human intervention: 1. Implement technical and operational measures to detect fraudulent user behavior in account creation and during use. 2. Implement strong technical controls on inputs and outputs, including decisions made and actions taken by their applications, to reduce the likelihood of misuse beyond the application's intended purpose. 3. Disclose when the output, decisio
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/compliance/assurance/assurance-artificial-intelligence#how-does-microsoft-govern-the-development-and-management-of-ai-systems
# Artificial Intelligence overview

Microsoft is committed to empowering customers to confidently adopt and build Artificial Intelligence (AI) solutions by using its cloud services. As AI continues to evolve in a rapidly developing and largely unregulated landscape, Microsoft takes a thoughtful and proactive approach to ensure its AI technologies are safe, secure, and trustworthy. Microsoft's approach to AI centers on comprehensive offerings, strong governance frameworks, and well-defined Responsible AI (RAI) principles, all supported by a shared responsibility model. Through this foundation, Microsoft enables customers to design and deploy AI systems that align with established security, privacy, and ethical standards, fostering innovation while maintaining trust.

## Which product offerings from Microsoft utilize AI?

Microsoft has a variety of AI service offerings that you can broadly categorize into two groups: ready-to-use generative AI systems such as Copilot, and AI development platforms where you can build your own generative AI systems.

Azure AI serves as the common development platform, providing a foundation for responsible innovation with enterprise-grade privacy, security, and compliance.

![Azure AI &amp; Copilot](../media/assurance-azure-ai-copilot.jpg)

For more information on Microsoft's AI offerings, see the following product documentation:

- [Copilot Learning Hub](/en-us/copilot)
- [Azure AI Services](/en-us/azure/ai-services/what-are-ai-services)

## How does the shared responsibility model apply to AI?

As with other cloud offerings, mitigation of AI risks is a shared responsibility between Microsoft and customers. Depending on the AI capabilities you implement within your organization, responsibilities shift between Microsoft and you. This model varies depending on the type of AI deployment—whether it's a fully managed SaaS solution like Microsoft Copilot or a custom model deployment using Azure OpenAI.

The following diagram illustrates the areas of responsibility between Microsoft and customers according to the type of deployment.

![AI Shared Responsibility](../media/assurance-ai-shared-responsibility.png)

For more information, see [Artificial Intelligence (AI) shared responsibility model](/en-us/azure/security/fundamentals/shared-responsibility-ai)

### Microsoft responsibilities

Microsoft is responsible for delivering secure, compliant, and trustworthy AI infrastructure and services across its cloud platforms, including IaaS, PaaS, and SaaS models. Microsoft embeds Responsible AI principles into its development lifecycle by following the Responsible AI Standard. This standard ensures fairness, reliability and safety, privacy and security, inclusiveness, transparency, and accountability by design.

In PaaS and SaaS scenarios, Microsoft manages the AI compute infrastructure, model training environments, and application hosting platforms. Microsoft applies consistent security practices under the Security Development Lifecycle (SDL). These practices include threat modeling, secure code analysis, and penetration testing. Microsoft also implements model safety systems that use techniques like retrieval-augmented generation (RAG), metaprompt engineering, and abuse detection to reduce hallucinations and improve factual grounding.

Privacy and data protection are foundational. Microsoft doesn't use customer data to train foundational models without explicit consent. Microsoft governs all data interactions by its Data Protection Addendum and Product Terms. Additionally, Microsoft ensures transparency and explainability by providing comprehensive documentation, responsible use disclaimers, and technical resources to help customers understand the behavior and limitations of AI services.

For SaaS offerings, such as Microsoft Copilot, Microsoft assumes operational responsibility for the full application stack. This responsibility includes model lifecycle management, application infrastructure, plugin governance, and safety systems. For PaaS models like Azure AI, Microsoft shares responsibility with the customer for model design, tuning, and integration. Microsoft continues to operate and secure the underlying platform services. For more information on IaaS, PaaS, and SaaS, see [Use platform as a service (PaaS) options](/en-us/azure/architecture/guide/design-principles/managed-services) and [Saas and Multitenant Solution Architecture](/en-us/azure/architecture/guide/saas-multitenant-solution-architecture/).

### Customer responsibilities

Customers are responsible for managing how AI is used within their organization. This responsibility includes defining policies, configuring environments, and enabling controls to ensure AI systems align with business goals and regulatory requirements.

In all deployment models, customers must establish AI governance and oversight mechanisms, such as usage policies, review processes, and responsible AI training. Customers are also responsible for identity, device, and access management. They ensure that appropriate role-based access controls and authentication methods are in place. They must implement data governance frameworks to classify, protect, and manage the lifecycle of their data assets.

For IaaS and PaaS scenarios, customers own the design and implementation of AI models and applications. This ownership includes model selection, prompt engineering, fine-tuning, and integration with business systems. Customers are also accountable for AI plugin configurations, application safety systems, and infrastructure management if applicable.

Even when using SaaS-based AI solutions, customers remain responsible for user training and education, configuring usage policies, and ensuring outputs are reviewed and used appropriately. Customers must map AI usage to applicable compliance requirements, such as GDPR, HIPAA, or the EU AI Act. They must establish internal policies that reflect their organizational values and risk tolerance.

Customers must take proactive steps to mitigate misuse, validate AI-generated outputs, and foster a culture of responsible AI adoption across teams.

For information on how Microsoft supports customers in carrying out their portion of the shared responsibility model, see [How we support our customers in building AI responsibly (pg. 38)](https://cdn-dynmedia-1.microsoft.com/is/content/microsoftcorp/microsoft/msc/documents/presentations/CSR/Responsible-AI-Transparency-Report-2025.pdf).

## How does Microsoft govern the development and management of AI systems?

No one team or organization is solely responsible for driving the adoption of responsible AI practices. We combine a federated, bottom-up approach with strong top-down support and oversight by company leadership to fuel our policies, governance, and processes. Specialists in research, policy, and engineering combine their expertise and collaborate on cutting-edge practices to ensure we

---

## 1.2.1 — Describe how generative AI models work
Query sent to microsoft_docs_search: Microsoft Learn how generative AI large language models work tokens predict next token transformer
### Search results
- [LLM Fundamentals](https://learn.microsoft.com/agent-framework/journey/llm-fundamentals#what-is-an-llm)
  - Search excerpt: # LLM Fundamentals ## What is an LLM? A large language model is a [neural network](https://en.wikipedia.org/wiki/Neural_network#In_machine_learning) trained on massive amounts of text data to predict the next token in a sequence. Through this simple training objective — *given all the previous tokens, what comes next?* — the model learns language structure and world knowledge. At its core, an LLM is just two things: 1. **Model weights** — billions of numerical parameters learned during training that encode the model's knowledge. 2. **Architecture code** — the neural network structure (typically a [Transformer](https://en.wikipedia.org/wiki/Tr
- [How generative AI and LLMs work](https://learn.microsoft.com/dotnet/ai/conceptual/how-genai-and-llms-work#how-llms-work)
  - Search excerpt: # How generative AI and LLMs work ## How LLMs work When training an LLM, the training text is first broken down into [tokens](https://learn.microsoft.com/dotnet/ai/conceptual/understanding-tokens). Each token identifies a unique text value. A token can be a distinct word, a partial word, or a combination of words and punctuation. Each token is assigned an ID, which enables the text to be represented as a sequence of token IDs. After the text has been broken down into tokens, a contextual vector, known as an [embedding](https://learn.microsoft.com/dotnet/ai/conceptual/embeddings), is assigned to each token. These embedding vectors are multi-va
- [Understand tokens](https://learn.microsoft.com/dotnet/ai/conceptual/understanding-tokens#how-llms-use-tokens)
  - Search excerpt: # Understand tokens ## How LLMs use tokens After the LLM completes tokenization, it assigns an ID to each unique token. Consider this example sentence:  `I heard a dog bark loudly at a cat`  After the model uses a word tokenization method, it could assign token IDs as follows: 1. `I` (1) 2. `heard` (2) 3. `a` (3) 4. `dog` (4) 5. `bark` (5) 6. `loudly` (6) 7. `at` (7) 8. `a` (the "a" token is already assigned an ID of 3) 9. `cat` (8) By assigning IDs, text can be represented as a sequence of token IDs. The example sentence would be represented as [1, 2, 3, 4, 5, 6, 7, 3, 8]. The sentence "`I heard a cat`" would be represented as [1, 2, 3, 8]. 
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/agent-framework/journey/llm-fundamentals#what-is-an-llm
# LLM Fundamentals

Before building AI agents, it helps to understand the technology that powers them: **large language models (LLMs)**. This page gives you a developer-oriented overview of what LLMs are, how they work, what they're good at, and where they fall short — so you can make informed decisions as you build agents on top of them.

Tip

If you're already comfortable with LLMs and want to jump straight into building, skip ahead to [From LLMs to Agents](from-llms-to-agents).

## What is an LLM?

A large language model is a [neural network](https://en.wikipedia.org/wiki/Neural_network#In_machine_learning) trained on massive amounts of text data to predict the next token in a sequence. Through this simple training objective — *given all the previous tokens, what comes next?* — the model learns language structure and world knowledge.

At its core, an LLM is just two things:

1. **Model weights** — billions of numerical parameters learned during training that encode the model's knowledge.
2. **Architecture code** — the neural network structure (typically a [Transformer](https://en.wikipedia.org/wiki/Transformer_%28deep_learning%29)) that runs the weights to produce output.

Tip

We highly recommend watching Andrej Karpathy's [Deep Dive into LLMs like ChatGPT](https://www.youtube.com/watch?v=7xTGNNLPyMI), which covers how LLMs are trained, how they work internally, and what should be expected from them.

### Tokens: the building blocks

LLMs don't process raw text character by character — they work with **tokens**. A tokenizer splits input text into tokens, which are sub-word units from a fixed vocabulary. A token might be a full word (`"hello"`), part of a word (`"un"` + `"believ"` + `"able"`), a single character, or punctuation.

For example, the sentence "Tokenization is fascinating!" might break down into tokens like:

```
["Token", "ization", " is", " fascinating", "!"]
```

Tip

Notice the spaces before some tokens — tokenization is not always word-aligned.

Each token maps to a number (an ID in the model's vocabulary), and the model operates entirely on these numbers — not on text. When the model produces output, it generates token IDs that are then decoded back into text.

The tokens above might map to the following IDs in the model's vocabulary:

```
[4421, 2860, 382, 33733, 0]
```

Understanding tokens matters because they are the unit of everything in LLMs:

- **Pricing** is typically per-token (input tokens + output tokens)
- **Context windows** are measured in tokens (not words or characters)
- **Longer prompts** use more tokens, cost more, and leave less room for the model's response

A rough rule of thumb: 1 token ≈ ¾ of a word in English.

Tip

To see how text is tokenized, this is a useful [online tokenizer](https://platform.openai.com/tokenizer) provided by OpenAI.

### How LLMs are trained

Modern LLMs go through multiple stages of training, each building on the last to produce increasingly capable and useful models.

#### Stage 1: Pretraining

Pretraining is where the model learns the bulk of its knowledge. The model is fed massive amounts of text from the internet — books, articles, code, websites — and learns to predict the next token given all previous tokens. This stage requires enormous compute (thousands of GPUs for weeks or months) and produces a **base model**.

A base model is essentially a text-completion engine. Given a prompt, it generates plausible continuations based on patterns in the training data. However, a base model isn't particularly useful as an assistant — it may continue your text in unexpected ways, generate harmful content, or simply ramble. It doesn't follow instructions reliably.

#### Stage 2: Post-training

Post-training transforms a base model into a useful assistant. This stage happens in multiple phases:

**Supervised Fine-Tuning (SFT)** — The model is trained on curated datasets of high-quality conversations: human-written examples of ideal assistant behavior. These examples show the model *how* to follow instructions, answer questions helpfully, decline harmful requests, and format responses clearly. SFT teaches the model the role of a helpful assistant.

**Reinforcement Learning from Human Feedback (RLHF)** — After SFT, human raters compare pairs of model responses and indicate which is better. This preference data trains a reward model, which is then used with **reinforcement learning** to further tune the LLM toward responses that humans prefer. RLHF helps the model learn subtle quality distinctions that are hard to capture in static examples — like being concise vs. thorough, or knowing when to ask for clarification. This usually works in **unverifiable domains**, where there is no single correct answer, unlike problems with a clear objective or ground truth, such as arithmetic.

Tip

For intrigued readers, please refer to OpenAI's blog post on [instruction tuning](https://openai.com/research/instruction-following) or the [paper](https://arxiv.org/abs/2203.02155).

#### Stage 3: Reasoning through reinforcement learning

More recently, reinforcement learning techniques have been applied to teach models to **reason step by step** before producing a final answer. Rather than immediately responding, these models learn to generate a chain of thought — breaking problems into sub-steps, exploring alternatives, and verifying their work.

This is the training approach behind reasoning models (such as OpenAI's o-series). The result is models that are significantly better at math, logic, coding, and complex multi-step problems, at the cost of higher latency and token usage (the reasoning steps are generated as tokens too).

Note

There are many ways to achieve reasoning in LLMs. Please refer to this post for a detailed overview: [Reasoning in Large Language Models](https://magazine.sebastianraschka.com/p/understanding-reasoning-llms). Reinforcement learning is the most powerful approach as it allows the model to learn from **its own reasoning process**. This approach usually works in **verifiable domains**, such as mathematics, logic, and coding. This is why the resulting models are significantly better at these tasks.

Tip

You don't need to understand every training detail to build agents, but knowing these stages helps explain why models behave differently. A base model completes text. An SFT + RLHF model follows instructions. A reasoning model thinks step by step. When choosing a model for your agent, these differences directly affect capability, cost, and latency.

### How inference works

When you send a request to an LLM, the model generates its response **one token at a time** through a process called **autoregressive generation**:

1. Your full prompt (system message, conversation history, user input) is converted into tokens and fed into the model.
2. The model processes all input tokens and produces a probability d

---

## 1.2.2 — Identify an appropriate AI model, based on capabilities
Query sent to microsoft_docs_search: Microsoft Learn select AI model capabilities tasks text images speech embeddings language model
### Search results
- [Windows ML samples](https://learn.microsoft.com/windows/ai/new-windows-ml/samples)
  - Search excerpt: # Windows ML samples Windows ML supports a wide variety of ONNX models for different AI scenarios. This page provides samples for using Windows ML from different frameworks and languages, as well as ready-to-use model samples for common AI tasks. ## Runtime and Task API samples The experimental [Windows ML samples repository](https://github.com/microsoft/WindowsML) includes native C++, C#, and Python examples for the lower-level Runtime API and the higher-level [Task APIs](https://learn.microsoft.com/windows/ai/new-windows-ml/tasks/overview). The C# samples use a wrapper that you copy into your own project for now; see [Set up a project for t
- [Choose an Azure AI targeted language processing technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/targeted-language-processing#models)
  - Search excerpt: # Choose an Azure AI targeted language processing technology ## Models | Model family | Description|  |  --- | ---  | | GPT-4o and GPT-4o mini | OpenAI multimodal models that can process both text and images, with enhanced accuracy and responsiveness for English text and coding tasks. | | GPT-4.1 series | OpenAI text and image processing models with large context windows (up to one million tokens) for handling extensive documents. | | GPT-5 family | OpenAI's latest generation flagship models with advanced reasoning, multimodal capabilities, and improved instruction following. These models suit complex, multiple-step language tasks that requir
- [Use local AI with Microsoft Foundry on Windows](https://learn.microsoft.com/windows/ai/overview#ready-to-use-ai-models-and-apis)
  - Search excerpt: # Use local AI with Microsoft Foundry on Windows ## Ready-to-use AI models and APIs Your app can effortlessly use the following local AI models and APIs in less than an hour. Distribution and runtime of the model files is handled by Microsoft, and the models are shared across apps. Using these models and APIs only takes a handful of lines of code, zero ML-expertise needed. | Model type or API | What is it | Options and supported devices|  |  --- | --- | ---  | | **Large Language Models (LLMs)** | Generative text models | Phi Silica via AI APIs (supports fine-tuning) or 20+ OSS LLM models via Foundry LocalSee [Local LLMs](https://learn.microso
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/architecture/data-guide/ai-services/targeted-language-processing#models
# Choose an Azure AI targeted language processing technology

[Foundry Tools](/en-us/azure/ai-services/what-are-ai-services) helps developers and organizations create AI-based, advanced, production-ready applications that align with responsible AI practices by using out-of-the-box, prebuilt, and customizable APIs and models.

This article describes targeted language processing capabilities that Tools provides, including natural language processing, text analytics, language understanding, translation, and document data extraction. It includes the following services:

- Azure Language in Foundry Tools is a cloud-based service that provides natural language processing features for understanding and analyzing text, including named entity recognition (NER), sentiment analysis, language detection, summarization, and question answering.
- Azure Translator in Foundry Tools is a machine translation service. It provides [real-time text translation](/en-us/azure/ai-services/translator/text-translation/overview), batch and single-file [document translation](/en-us/azure/ai-services/translator/document-translation/overview), and [custom translations](/en-us/azure/ai-services/translator/custom-translator/overview) that you can use to incorporate specialized terminology or industry-specific language for your use case. Azure Translator [supports multiple languages](/en-us/azure/ai-services/translator/language-support).
- Azure Document Intelligence in Foundry Tools is a service that converts images directly into electronic forms. You can specify expected fields and search images that you provide to capture those fields without human intervention. Azure Document Intelligence hosts many prebuilt models. You can also use it to build your own custom models.
- Azure Content Understanding in Foundry Tools is a service that uses generative AI to extract schema-defined fields from documents by using natural language descriptions. Use Azure Content Understanding when your document type has no prebuilt Azure Document Intelligence model, when you need confidence scores and grounding for automated workflows, or when you need retrieval-augmented generation (RAG)-ready Markdown output.
- Foundry Models is a service that provides AI models that you can use directly through APIs for language tasks like content generation, summarization, and translation.

## Azure Language

[Azure Language](/en-us/azure/ai-services/language-service/overview) provides specialized tools that connect agents to language processing services through standardized protocols.

| Use Azure Language for these tasks | Don't use Azure Language for these tasks |
| --- | --- |
| Build intelligent applications by using the web-based Microsoft Foundry, REST APIs, and client libraries. | Search documents by using chat. Use [Foundry IQ](/en-us/azure/search/search-what-is-azure-search) instead. |
| Work with structured or unstructured documents for the wide range of language-related tasks that this article describes. | Check documents for content safety. Use [Content Safety in Foundry Control Plane](/en-us/azure/ai-services/content-safety/overview) instead. |
|  | Translate documents. For translation, use Azure Translator. |

### Available Azure Language tools

The [Azure Language model context protocol (MCP) server](/en-us/azure/ai-services/language-service/concepts/foundry-tools-agents#azure-language-mcp-server-preview) connects agents directly to Azure Language services through the MCP. This integration allows developers to build conversational applications that have reliable natural language processing capabilities while ensuring enterprise-grade compliance, data protection, and processing accuracy throughout AI workflows. Azure Language provides both remote and local MCP server options:

- **Remote server:** Available through the Tools catalog for cloud-hosted deployments.
- **Local server:** Available for developers who prefer to host the server in their own environment.

### Available Azure Language agents

The following table provides a list of agents available in Azure Language for conversational AI scenarios.

| Agent | Description |
| --- | --- |
| [Intent Routing agent](/en-us/azure/ai-services/language-service/concepts/foundry-tools-agents#azure-language-intent-routing-agent-preview) | Manages conversation flows by understanding user intentions and delivering accurate responses in conversational AI applications. Uses predictable decision-making processes combined with controlled response generation to ensure consistent, reliable interactions. |
| [Exact Question Answering agent](/en-us/azure/ai-services/language-service/concepts/foundry-tools-agents#azure-language-exact-question-answering-agent-preview) | Provides reliable, word-for-word responses to important business questions. Automates frequently asked questions while maintaining human oversight and quality control to ensure accuracy and compliance. |

### Available Azure Language features

The following table provides a list of features available in Azure Language.

| Feature | Description |
| --- | --- |
| [NER](/en-us/azure/ai-services/language-service/named-entity-recognition/overview) | Identifies different entries in text and categorizes them into predefined types, like people, events, places, and dates. |
| [Personal data and health data detection](/en-us/azure/ai-services/language-service/personally-identifiable-information/overview) | Identifies entities in text and conversations, including chat or transcripts, associated with individuals. Detects and redacts sensitive information like phone numbers, email addresses, and forms of identification. |
| [Language detection](/en-us/azure/ai-services/language-service/language-detection/overview) | Evaluates text and detects a wide range of languages and dialects. |
| [Sentiment analysis and opinion mining](/en-us/azure/ai-services/language-service/sentiment-opinion-mining/overview) | Helps you understand public perception of your brand or topic by analyzing text for signs of positive or negative sentiment and linking them to specific aspects of the content. |
| [Summarization](/en-us/azure/ai-services/language-service/summarization/overview) | Condenses information for text and conversations. Supports extractive summarization that selects key sentences, abstractive summarization that generates concise new sentences, conversation summarization that recaps meetings with timestamps, and call center summarization. |
| [Key phrase extraction](/en-us/azure/ai-services/language-service/key-phrase-extraction/overview) | Evaluates and returns the main concepts in unstructured text as a list. |
| [Entity linking](/en-us/azure/ai-services/language-service/entity-linking/overview) | Disambiguates entity identities, like words or phrases, found in unstructured text and returns links to Wikipedia. Entity linking retires September 1, 2028. We recommend that you migrate existing work

---

## 1.2.3 — Identify appropriate model deployment options and configuration parameters
Query sent to microsoft_docs_search: Microsoft Foundry model deployment types standard global data zone provisioned parameters temperature max tokens official
### Search results
- [Deployment types for Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types)
  - Search excerpt: # Deployment types for Microsoft Foundry Models When you deploy a model in Microsoft Foundry, you choose a deployment type that determines: 1. **Where your data is processed** (global, data zone, or Azure geography) 2. **How you pay** (pay-per-token or reserved capacity) 3. **Performance characteristics** (latency variance, throughput limits) These deployment types apply to the **Serverless API** deployment option. Open-source and custom models that use **managed compute** don't use these types. For how the options differ, see [Deployment overview for Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/concepts/deployments-ove
- [Deployment types for Microsoft Foundry Models](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types#choose-the-right-deployment-type)
  - Search excerpt: # Deployment types for Microsoft Foundry Models ## Choose the right deployment type Use the following table for a quick recommendation, then refine it with the criteria that follow. | Requirement | Recommended tier|  |  --- | ---  | | Default: newest models, lowest price, broadest regions | Global Standard | | Reserved, predictable throughput | Global Provisioned | | Keep processing within a data zone | Data Zone Standard or Data Zone Provisioned | | Data residency plus reserved throughput | Data Zone Provisioned | | Keep processing within an Azure geography | Standard or Regional Provisioned (where supported) | | Large asynchronous jobs at l
- [Region availability for Foundry Models sold by Azure (provisioned)](https://learn.microsoft.com/azure/foundry/foundry-models/concepts/models-sold-directly-by-azure-region-availability)
  - Search excerpt: # Region availability for Foundry Models sold by Azure (provisioned) Microsoft Foundry provides customers with choices on the hosting structure that fits their business and usage patterns. In Foundry Models sold by Azure, model offerings include both Azure OpenAI models and models from other providers. This article introduces regional availability across both collections. Serverless API deployment in Microsoft Foundry includes three deployment categories: *standard* (pay-per-token), *provisioned* (reserved capacity), and *batch* (for asynchronous requests). Within these categories, you can choose global, data zone, or regional deployment type
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/foundry-models/concepts/deployment-types
# Deployment types for Microsoft Foundry Models

When you deploy a model in Microsoft Foundry, you choose a deployment type that determines:

- **Where your data is processed** (global, data zone, or Azure geography)
- **How you pay** (pay-per-token or reserved capacity)
- **Performance characteristics** (latency variance, throughput limits)

These deployment types apply to the **Serverless API** deployment option. Open-source and custom models that use **managed compute** don't use these types. For how the options differ, see [Deployment overview for Microsoft Foundry Models](../../concepts/deployments-overview).

The service offers three main categories: *standard* (pay-per-token), *provisioned* (reserved capacity), and *batch* (discounted asynchronous processing). A *Developer* type is also available for fine-tuned model evaluation. Within the standard and provisioned categories, you can choose global, data zone, or geography-based processing based on your compliance requirements.

Tip

You don't always need to create a deployment. With [instant access (preview)](../../concepts/instant-models), you call supported models by name and start running inference immediately — no deployment required.

[![Screenshot of the Foundry portal deployment dialog showing the deployment type selection box with Global Standard selected.](../media/add-model-deployments/models-deploy-deployment-type.png)](../media/add-model-deployments/models-deploy-deployment-type.png#lightbox)

Important

**Data residency for all deployment types**: Data stored at rest remains in the designated Azure geography. However, inferencing data is processed as follows:

- **Global** types: May be processed in any Azure region
- **Data Zone** types: The service processes data only within the Microsoft-specified data zone (US, EU, or Asia Pacific (APAC)).
- **Standard and Regional Provisioned** types: Prompts and responses are processed within the customer-specified Azure geography and might be processed between regions within that geography for operational purposes.

[Learn more about data residency](https://azure.microsoft.com/explore/global-infrastructure/data-residency/).

## Start with Global Standard

For most workloads, start with **Global Standard**. It launches first when a new model releases, has the lowest price, and offers the broadest region coverage. Move to another deployment type only when you have a specific reason, such as data residency, reserved throughput, or asynchronous batch processing.

New deployment types become available in a set order: Global, then Data Zone, then geography-based. Geography-based deployment types arrive last, have no guaranteed availability date, and depend on capacity that frees up as older models retire. For the authoritative launch order, see [Model launch and availability](../../openai/concepts/model-retirements#model-launch-and-availability).

## Deployment type comparison

Instant models let you run inference without creating a deployment, so they aren't deployment types. To try a model instantly, see [Instant access to models](../../concepts/instant-models).

| Deployment type | SKU code | Data processing | Billing | Best for |
| --- | --- | --- | --- | --- |
| Global Standard | `GlobalStandard` | Any Azure region | Pay-per-token | General workloads, highest quota |
| Global Provisioned | `GlobalProvisionedManaged` | Any Azure region | Reserved PTU | Predictable high-throughput |
| Global Batch | `GlobalBatch` | Any Azure region | 50% discount, 24-hr | Large async jobs |
| Data Zone Standard | `DataZoneStandard` | Within data zone | Pay-per-token | EU/US/APAC data zone compliance |
| Data Zone Provisioned | `DataZoneProvisionedManaged` | Within data zone | Reserved PTU | Data zone + predictable throughput |
| Data Zone Batch | `DataZoneBatch` | Within data zone | 50% discount | Large async jobs with data zone |
| Standard | `Standard` | Within Azure geography | Pay-per-token | Geography compliance, low volume |
| Regional Provisioned | `ProvisionedManaged` | Within Azure geography | Reserved PTU | Geography compliance + throughput |
| Developer | `DeveloperTier` | Any Azure region | Pay-per-token | Fine-tuned model evaluation only (24-hour lifetime, no SLA or data-residency guarantee) |

Note

Not all models support all deployment types. Check [Foundry Models sold by Azure](models-sold-directly-by-azure) for model availability by deployment type and region.

SLA guarantees vary by deployment type. Provisioned types provide guaranteed throughput and lower latency variance. Standard types offer best-effort service. Developer deployments don't include an SLA. For details, see the [Azure SLA for Azure OpenAI Service](https://www.microsoft.com/licensing/docs/view/Service-Level-Agreements-SLA-for-Online-Services).

Tip

For detailed pricing, see [Azure OpenAI Service pricing](https://azure.microsoft.com/pricing/details/cognitive-services/openai-service/).

## Choose the right deployment type

Use the following table for a quick recommendation, then refine it with the criteria that follow.

| Requirement | Recommended tier |
| --- | --- |
| Default: newest models, lowest price, broadest regions | Global Standard |
| Reserved, predictable throughput | Global Provisioned |
| Keep processing within a data zone | Data Zone Standard or Data Zone Provisioned |
| Data residency plus reserved throughput | Data Zone Provisioned |
| Keep processing within an Azure geography | Standard or Regional Provisioned (where supported) |
| Large asynchronous jobs at lower cost | Global Batch or Data Zone Batch (where supported) |
| Evaluate a fine-tuned model (temporary, no SLA) | Developer |

### By data residency requirement

- **No restrictions**: Use Global Standard or Global Provisioned
- **EU, US, or APAC data zone**: Use Data Zone Standard or Data Zone Provisioned in a region within that data zone
- **Azure geography**: Use Standard or Regional Provisioned

For the exact regions in each data zone, see Data Zone deployments.

### By workload pattern

- **Quick start, prototyping, or trying a new model**: Use [instant access (preview)](../../concepts/instant-models) (no deployment needed)
- **Variable, bursty traffic**: Use Standard or Global Standard (pay-per-token)
- **Consistent high volume**: Use Provisioned types (reserved capacity)
- **Large batch jobs (not time-sensitive)**: Use Global Batch or Data Zone Batch (50% cost savings)
- **Fine-tuned model evaluation**: Use Developer (no SLA, lowest cost)

### By latency requirement

- **Low latency variance required**: Use Provisioned types
- **Latency variance acceptable**: Use Standard types
- **Evaluating a fine-tuned model**: Use developer (no SLA; not intended for latency-sensitive workloads).

## Data processing locations

Standard and provisioned deployments both offer three data-processing options: global, data zone, and Azu

---

## 1.3.1 — Identify scenarios for common AI workloads, including generative and agentic AI, text analysis, speech, computer vision, and information extraction
Query sent to microsoft_docs_search: Microsoft Learn AI workloads generative AI agents NLP speech computer vision information extraction overview
### Search results
- [AI concepts for developers and technology professionals - Training](https://learn.microsoft.com/training/paths/ai-concepts/)
  - Search excerpt: ![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)  # AI concepts for developers and technology professionals  - Learning Path - 7 Modules  ## At a glance  - Level   [Beginner](https://learn.microsoft.com/en-us/training/browse/?levels=beginner&amp;resource_type=learning%20path) - Skill   &nbsp; - Product   [Microsoft Foundry](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-foundry&amp;resource_type=learning%20path) - Role   [AI Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=ai-engineer&amp;resource_type=learning%20path)[Developer](https://learn.microsoft
- [Get started with AI applications and agents on Azure - Training](https://learn.microsoft.com/training/paths/get-started-ai-apps-agents/)
  - Search excerpt: ![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)  # Get started with AI applications and agents on Azure  - Learning Path - 8 Modules  ## At a glance  - Level   [Beginner](https://learn.microsoft.com/en-us/training/browse/?levels=beginner&amp;resource_type=learning%20path) - Skill   &nbsp; - Product   [Microsoft Foundry](https://learn.microsoft.com/en-us/training/browse/?products=microsoft-foundry&amp;resource_type=learning%20path) - Role   [AI Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=ai-engineer&amp;resource_type=learning%20path)[Developer](https://learn.microsoft.co
- [Study guide for Exam AI-901: Microsoft Azure AI Fundamentals](https://learn.microsoft.com/credentials/certifications/resources/study-guides/ai-901#skills-measured-as-of-april-15,-2026)
  - Search excerpt: # Study guide for Exam AI-901: Microsoft Azure AI Fundamentals ## Skills measured as of April 15, 2026 ### Audience profile As a candidate for this Microsoft Certification, you’re at the beginning of your career in AI solution development. For this exam, you should have conceptual knowledge of AI solutions in Azure and the foundational technical skills to work with them. You also need knowledge of Python coding syntax and programming techniques, and you should be familiar with Azure resources. ### Skills at a glance 1. Identify AI concepts and capabilities (40–45%) 2. Implement AI solutions by using Microsoft Foundry (55–60%) ### Identify AI 
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/training/paths/ai-concepts/
![](/en-us/training/achievements/generic-badge.svg)

# AI concepts for developers and technology professionals

- Learning Path
- 7 Modules

## At a glance

- Level 

[Beginner](/en-us/training/browse/?levels=beginner&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Microsoft Foundry](/en-us/training/browse/?products=microsoft-foundry&amp;resource_type=learning%20path)
- Role 

[AI Engineer](/en-us/training/browse/?roles=ai-engineer&amp;resource_type=learning%20path)[Developer](/en-us/training/browse/?roles=developer&amp;resource_type=learning%20path)
- Subject 

[Artificial intelligence](/en-us/training/browse/?subjects=artificial-intelligence&amp;resource_type=learning%20path)

Learn core AI concepts and terminology, starting with a basic introduction and then diving into common AI workloads like:

- Generative AI and agents
- Computer vision
- Speech
- Natural language processing and text analysis
- Information extraction
- Retrieval-augmented generation (RAG)

## Prerequisites

Before starting this learning path, you should already have a basic understanding of computing concepts and math.

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/get-started-ai-fundamentals.svg)](../../modules/get-started-ai-fundamentals/)

![](/en-us/training/achievements/get-started-ai-fundamentals.svg)

[Introduction to AI concepts](../../modules/get-started-ai-fundamentals/)

Curious about artificial intelligence? Want to understand what the buzz is about? This module introduces you to the world of AI.

[![](/en-us/training/achievements/fundamentals-generative-ai.svg)](../../modules/fundamentals-generative-ai/)

![](/en-us/training/achievements/fundamentals-generative-ai.svg)

[Introduction to generative AI and agents](../../modules/fundamentals-generative-ai/)

Generative AI powers applications that can create content, answer questions, and assist with tasks. In this module, you'll explore the fundamentals of generative AI, including large language models (LLMs), prompts, and AI agents.

[![](/en-us/learn/achievements/analyze-text-with-text-analytics-service.svg)](../../modules/introduction-language/)

![](/en-us/learn/achievements/analyze-text-with-text-analytics-service.svg)

[Introduction to natural language processing concepts](../../modules/introduction-language/)

Natural language processing (NLP) supports applications that can analyze text to infer semantic meaning.

[![](/en-us/learn/achievements/generic-badge.svg)](../../modules/introduction-ai-speech/)

![](/en-us/learn/achievements/generic-badge.svg)

[Introduction to AI speech concepts](../../modules/introduction-ai-speech/)

Imagine AI apps and agents that you can talk to. Explore the concepts behind AI speech, including speech recognition and synthesis.

[![](/en-us/training/achievements/analyze-images-computer-vision.svg)](../../modules/introduction-computer-vision/)

![](/en-us/training/achievements/analyze-images-computer-vision.svg)

[Introduction to computer vision concepts](../../modules/introduction-computer-vision/)

Introduction to computer vision concepts

[![](/en-us/learn/achievements/form-recognizer-extract-data.svg)](../../modules/introduction-information-extraction/)

![](/en-us/learn/achievements/form-recognizer-extract-data.svg)

[Introduction to AI-powered information extraction concepts](../../modules/introduction-information-extraction/)

AI information extraction enables you to extract data values from documents, images, and other unstructured data sources.

[![](/en-us/training/achievements/generic-badge.svg)](../../modules/rag-fundamentals/)

![](/en-us/training/achievements/generic-badge.svg)

[Introduction to retrieval-augmented generation concepts](../../modules/rag-fundamentals/)

Retrieval-augmented generation (RAG) helps generative AI applications produce responses that are grounded in relevant information. In this module, you'll explore how a RAG solution prepares, retrieves, and uses data to generate answers.

Start

---

## 1.3.2 — Describe common text analysis techniques, including keyword extraction, entity detection, sentiment analysis, and summarization
Query sent to microsoft_docs_search: Microsoft Learn text analytics key phrase extraction named entity recognition sentiment analysis summarization
### Search results
- [Azure Cognitive Services Text Analytics client library for .NET - version 5.3.0](https://learn.microsoft.com/dotnet/api/overview/azure/ai.textanalytics-readme?view=azure-dotnet)
  - Search excerpt: # Azure Cognitive Services Text Analytics client library for .NET - version 5.3.0 Text Analytics is part of the Azure Cognitive Service for Language, a cloud-based service that provides Natural Language Processing (NLP) features for understanding and analyzing text. This client library offers the following features: 1. Language detection 2. Sentiment analysis 3. Key phrase extraction 4. Named entity recognition (NER) 5. Personally identifiable information (PII) entity recognition 6. Entity linking 7. Text analytics for health 8. Custom named entity recognition (Custom NER) 9. Custom text classification 10. Extractive text summarization 11. Ab
- [Azure Text Analytics client library for JavaScript - version 5.1.0](https://learn.microsoft.com/javascript/api/overview/azure/ai-text-analytics-readme?view=azure-node-latest)
  - Search excerpt: # Azure Text Analytics client library for JavaScript - version 5.1.0 [Azure TextAnalytics](https://azure.microsoft.com/services/cognitive-services/text-analytics/) is a cloud-based service that provides advanced natural language processing over raw text, and includes six main functions: **Note:** This SDK targets Azure Text Analytics service API version 3.1.0. 1. Language Detection 2. Sentiment Analysis 3. Key Phrase Extraction 4. Named Entity Recognition 5. Recognition of Personally Identifiable Information 6. Linked Entity Recognition 7. Healthcare Analysis 8. Support Multiple Actions Per Document Use the client library to: 1. Detect what l
- [Azure Cognitive Services Text Analytics client library for .NET - version 5.3.0](https://learn.microsoft.com/dotnet/api/overview/azure/ai.textanalytics-readme?view=azure-dotnet#examples)
  - Search excerpt: # Azure Cognitive Services Text Analytics client library for .NET - version 5.3.0 ## Examples The following section provides several code snippets using the `client`created above, and covers the main features present in this client library. Although most of the snippets below make use of synchronous service calls, keep in mind that the `Azure.AI.TextAnalytics` package supports both synchronous and asynchronous APIs. ### Sync examples 1. Detect Language 2. Analyze Sentiment 3. Extract Key Phrases 4. Recognize Named Entities 5. Recognize PII Entities 6. Recognize Linked Entities ### Async examples 1. Detect Language Asynchronously 2. Recognize 
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/javascript/api/overview/azure/ai-text-analytics-readme?view=azure-node-latest
# Azure Text Analytics client library for JavaScript - version 5.1.0

[Azure TextAnalytics](https://azure.microsoft.com/services/cognitive-services/text-analytics/) is a cloud-based service that provides advanced natural language processing over raw text, and includes six main functions:

**Note:** This SDK targets Azure Text Analytics service API version 3.1.0.

- Language Detection
- Sentiment Analysis
- Key Phrase Extraction
- Named Entity Recognition
- Recognition of Personally Identifiable Information
- Linked Entity Recognition
- Healthcare Analysis
- Support Multiple Actions Per Document

Use the client library to:

- Detect what language input text is written in.
- Determine what customers think of your brand or topic by analyzing raw text for clues about positive or negative sentiment.
- Automatically extract key phrases to quickly identify the main points.
- Identify and categorize entities in your text as people, places, organizations, date/time, quantities, percentages, currencies, healthcare specific, and more.
- Perform multiple of the above tasks at once.

Key links:

- [Source code](https://github.com/Azure/azure-sdk-for-js/blob/@azure/ai-text-analytics_5.1.0/sdk/textanalytics/ai-text-analytics/)
- [Package (NPM)](https://www.npmjs.com/package/@azure/ai-text-analytics)
- [API reference documentation](/en-us/javascript/api/@azure/ai-text-analytics)
- [Product documentation](/en-us/azure/cognitive-services/text-analytics/)
- [Samples](https://github.com/Azure/azure-sdk-for-js/tree/@azure/ai-text-analytics_5.1.0/sdk/textanalytics/ai-text-analytics/samples)

## Getting started

### Currently supported environments

- [LTS versions of Node.js](https://nodejs.org/about/releases/)
- Latest versions of Safari, Chrome, Edge, and Firefox.

See our [support policy](https://github.com/Azure/azure-sdk-for-js/blob/@azure/ai-text-analytics_5.1.0/SUPPORT.md) for more details.

### Prerequisites

- An [Azure subscription](https://azure.microsoft.com/free/).
- An existing [Cognitive Services](/en-us/azure/cognitive-services/cognitive-services-apis-create-account) or Text Analytics resource. If you need to create the resource, you can use the [Azure Portal](https://portal.azure.com) or [Azure CLI](/en-us/cli/azure).

If you use the Azure CLI, replace `<your-resource-group-name>` and `<your-resource-name>` with your own unique names:

```PowerShell
az cognitiveservices account create --kind TextAnalytics --resource-group <your-resource-group-name> --name <your-resource-name> --sku <your-sku-name> --location <your-location>
```

### Install the `@azure/ai-text-analytics` package

Install the Azure Text Analytics client library for JavaScript with `npm`:

```bash
npm install @azure/ai-text-analytics
```

### Create and authenticate a `TextAnalyticsClient`

To create a client object to access the Text Analytics API, you will need the `endpoint` of your Text Analytics resource and a `credential`. The Text Analytics client can use either Azure Active Directory credentials or an API key credential to authenticate.

You can find the endpoint for your text analytics resource either in the [Azure Portal](https://portal.azure.com) or by using the [Azure CLI](/en-us/cli/azure) snippet below:

```bash
az cognitiveservices account show --name <your-resource-name> --resource-group <your-resource-group-name> --query "endpoint"
```

#### Using an API Key

Use the [Azure Portal](https://portal.azure.com) to browse to your Text Analytics resource and retrieve an API key, or use the [Azure CLI](/en-us/cli/azure) snippet below:

**Note:** Sometimes the API key is referred to as a "subscription key" or "subscription API key."

```PowerShell
az cognitiveservices account keys list --resource-group <your-resource-group-name> --name <your-resource-name>
```

Once you have an API key and endpoint, you can use the `AzureKeyCredential` class to authenticate the client as follows:

```javascript
const { TextAnalyticsClient, AzureKeyCredential } = require("@azure/ai-text-analytics");

const client = new TextAnalyticsClient("<endpoint>", new AzureKeyCredential("<API key>"));
```

#### Using an Azure Active Directory Credential

Client API key authentication is used in most of the examples, but you can also authenticate with Azure Active Directory using the [Azure Identity library](https://github.com/Azure/azure-sdk-for-js/tree/@azure/ai-text-analytics_5.1.0/sdk/identity/identity). To use the [DefaultAzureCredential](https://github.com/Azure/azure-sdk-for-js/tree/@azure/ai-text-analytics_5.1.0/sdk/identity/identity#defaultazurecredential) provider shown below, or other credential providers provided with the Azure SDK, please install the `@azure/identity` package:

```bash
npm install @azure/identity
```

You will also need to [register a new AAD application](/en-us/azure/cognitive-services/authentication#assign-a-role-to-a-service-principal) and grant access to Text Analytics by assigning the `"Cognitive Services User"` role to your service principal (note: other roles such as `"Owner"` will not grant the necessary permissions, only `"Cognitive Services User"` will suffice to run the examples and the sample code).

Set the values of the client ID, tenant ID, and client secret of the AAD application as environment variables: `AZURE_CLIENT_ID`, `AZURE_TENANT_ID`, `AZURE_CLIENT_SECRET`.

```javascript
const { TextAnalyticsClient } = require("@azure/ai-text-analytics");
const { DefaultAzureCredential } = require("@azure/identity");

const client = new TextAnalyticsClient("<endpoint>", new DefaultAzureCredential());
```

## Key concepts

### TextAnalyticsClient

`TextAnalyticsClient` is the primary interface for developers using the Text Analytics client library. Explore the methods on this client object to understand the different features of the Text Analytics service that you can access.

### Input

A **document** represents a single unit of input to be analyzed by the predictive models in the Text Analytics service. Operations on `TextAnalyticsClient` take a collection of inputs to be analyzed as a batch. The operation methods have overloads that allow the inputs to be represented as strings, or as objects with attached metadata.

For example, each document can be passed as a string in an array, e.g.

```typescript
const documents = [
  "I hated the movie. It was so slow!",
  "The movie made it into my top ten favorites.",
  "What a great movie!"
];
```

or, if you wish to pass in a per-item document `id` or `language`/`countryHint`, they can be given as a list of `TextDocumentInput` or `DetectLanguageInput` depending on the operation;

```javascript
const textDocumentInputs = [
  { id: "1", language: "en", text: "I hated the movie. It was so slow!" },
  { id: "2", language: "en", text: "The movie made it into my top ten favorites." },
  { id: "3", language: "en", text: "Wha

---

## 1.3.3 — Identify features and capabilities of speech recognition and speech synthesis
Query sent to microsoft_docs_search: Microsoft Learn Azure Speech speech recognition speech synthesis capabilities pronunciation translation
### Search results
- [Choose an Azure speech recognition and generation technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/speech-recognition-generation#azure-speech)
  - Search excerpt: # Choose an Azure speech recognition and generation technology ## Azure Speech | Feature | Description|  |  --- | ---  | | [STT](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/speech-to-text) | Converts audio into text. Choose from [real-time transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/get-started-speech-to-text) for streaming audio, [fast transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/fast-transcription-create) for prerecorded audio files, or [batch transcription](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/batch-transcription)
- [What is Azure Speech?](https://learn.microsoft.com/azure/ai-services/speech-service/overview#capabilities)
  - Search excerpt: # What is Azure Speech? ## Capabilities 2. **[MAI-Voice](https://learn.microsoft.com/azure/ai-services/speech-service/mai-voices)**: Generate natural, expressive speech with MAI-Voice models. 3. **Custom voice**: You can create a [custom voice](https://learn.microsoft.com/azure/ai-services/speech-service/custom-neural-voice) that's recognizable and unique to your brand or product. Custom voices are private and can offer a competitive advantage. Check the [custom voice samples](https://aka.ms/customvoice). ### Text-to-speech avatar [Text-to-speech avatar](https://learn.microsoft.com/en-us/azure/ai-services/speech-service/text-to-speech-avatar/
- [Choose an Azure speech recognition and generation technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/speech-recognition-generation)
  - Search excerpt: # Choose an Azure speech recognition and generation technology [Foundry Tools](https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services) helps developers and organizations create AI-based, advanced, production-ready applications that align with responsible AI practices by using out-of-the-box, prebuilt, and customizable APIs and models. This article describes speech-to-text (STT) and text-to-speech (TTS) capabilities in Tools. You can transcribe speech to text with high accuracy, produce natural-sounding TTS voices, translate spoken audio, and conduct live AI voice conversations. Create custom voices, add specific words to you
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/speech-service/overview#capabilities
# What is Azure Speech?

[Azure Speech in Foundry Tools](speech-features-foundry) provides speech to text, text to speech, and other capabilities through a [Microsoft Foundry resource](../multi-service-resource?pivots=azportal). You can transcribe speech to text with high accuracy, produce natural-sounding text-to-speech voices, translate spoken audio, and conduct live AI voice conversations.

![Screenshot of tiles that highlight some Azure Speech features.](media/overview/speech-features-highlight.png)

You can create custom voices, add specific words to your base vocabulary, or build your own models. Run Azure Speech anywhere, in the cloud or at the edge in containers. Enable your applications, tools, and devices for speech by using the [Speech CLI](spx-overview), [Speech SDK](speech-sdk), and [REST APIs](rest-speech-to-text).

Azure Speech is available for many [languages](language-support), [regions](regions), and [price points](https://azure.microsoft.com/pricing/details/cognitive-services/speech-services/).

## Scenarios

Common scenarios for speech include:

- [Captioning](captioning-concepts): Learn how to synchronize captions with your input audio, apply profanity filters, get partial results, apply customizations, and identify spoken languages for multilingual scenarios.
- [Audio content creation](text-to-speech#neural-text-to-speech-features): Use neural voices to make interactions with chatbots and voice agents more natural and engaging, convert digital texts such as e-books into audiobooks, and enhance in-car navigation systems.
- [Call center](call-center-overview): Transcribe calls in real time or process a batch of calls, redact personal information, and extract insights such as sentiment to help with your call-center use case.
- [Language learning](language-learning-overview): Provide pronunciation assessment feedback to language learners, support real-time transcription for remote learning conversations, and read aloud teaching materials with neural voices.
- [Voice Live](voice-live): Create natural, humanlike conversational interfaces for applications and experiences. The Voice Live feature provides fast, reliable interaction between a human and an agent implementation.
- [Speech translation](speech-translation): Generate high-quality speech-to-speech translation in real time, or automatically generate translated videos in a broad range of languages.
- [Video avatar creation](/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar): Create lifelike and high-quality synthetic talking avatar videos for various real-time and batch applications while adhering to responsible AI practices.

Microsoft uses Azure Speech for many scenarios, such as captioning in Microsoft Teams, dictation in Microsoft Office 365, and Read Aloud in the Microsoft Edge browser.

![Screenshot that shows logos of Microsoft products that use Azure Speech.](media/overview/microsoft-uses-speech.png)

## Capabilities

The following sections summarize Azure Speech features and provide links for more information.

### Speech to text

Use [speech to text](speech-to-text) to convert audio into text. Choose from:

- [Real-time transcription](get-started-speech-to-text)for streaming audio.
    - [MAI-Transcribe Streaming API](mai-transcribe-2-streaming) for low-latency transcription of continuous audio streams with intermediate and final results.
- [Fast transcription](fast-transcription-create)for pre-recorded audio files.
    - [Azure LLM Speech](llm-speech), the flagship large language model (LLM)-powered speech model available through enhanced mode on the fast transcription endpoint. It supports `transcribe` to convert pre-recorded audio into text and `translate` to convert pre-recorded audio into text in a specified target language.

        Azure LLM Speech delivers improved quality, deep contextual understanding, multilingual support, and prompt-tuning capabilities. It shares the same ultra-fast inference performance as fast transcription. Use it to generate captions and subtitles or transcribe meetings and voicemails. Downstream applications can summarize or otherwise process the resulting transcripts.
    - [MAI-Transcribe API](mai-transcribe) for fast transcription of audio files.
- [Batch transcription](batch-transcription) for processing large volumes of audio asynchronously.

The base model might not be sufficient if the audio contains ambient noise or includes industry and domain-specific jargon. In these cases, you can create and train [custom speech models](custom-speech-overview) with acoustic, language, and pronunciation data. Custom speech models are private and can offer a competitive advantage.

### Text to speech

With [text to speech](text-to-speech), you can convert input text into humanlike synthesized speech. Use neural voices, which are humanlike voices powered by deep neural networks. Use [Speech Synthesis Markup Language (SSML)](speech-synthesis-markup) to fine-tune the pitch, pronunciation, speaking rate, volume, and more.

Voice options include:

- **Standard voice**: You can choose among highly natural out-of-the-box voices. Check the standard voice samples in the [Voice Gallery](https://speech.microsoft.com/portal/voicegallery) and determine the right voice for your business needs.
- **[MAI-Voice](mai-voices)**: Generate natural, expressive speech with MAI-Voice models.
- **Custom voice**: You can create a [custom voice](custom-neural-voice) that's recognizable and unique to your brand or product. Custom voices are private and can offer a competitive advantage. Check the [custom voice samples](https://aka.ms/customvoice).

### Text-to-speech avatar

[Text-to-speech avatar](/en-us/azure/ai-services/speech-service/text-to-speech-avatar/what-is-text-to-speech-avatar) converts text into a digital video of a photorealistic human speaking with a natural-sounding voice. The video can be synthesized asynchronously or in real time. You can build applications integrated with text-to-speech avatar through an API, or use text-to-speech avatar in Foundry to create video content without coding. The feature empowers you to deliver lifelike and high-quality synthetic talking avatar videos for various applications while adhering to responsible AI practices.

You can choose from a range of standard voices for the avatar. The language support for text-to-speech avatar is the same as the language support for text to speech.

### Speech translation

[Speech translation](speech-translation) enables real-time, multilingual translation of speech to your applications, tools, and devices. Use this feature for speech-to-speech and speech-to-text translation.

### Language identification

[Language identification](language-identification) helps you identify languages spoken in audio by comparing them against a list of [supported languages](language-support). Use language identificati

---

## 1.3.4 — Identify features and capabilities of computer vision and image-generation models
Query sent to microsoft_docs_search: Microsoft Learn computer vision image analysis image generation capabilities Azure AI
### Search results
- [Choose an Azure AI image and video processing and generation technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/image-video-processing)
  - Search excerpt: # Choose an Azure AI image and video processing and generation technology [Azure Machine Learning AutoML](https://learn.microsoft.com/en-us/azure/machine-learning/concept-automated-ml) for Computer Vision provides image recognition capabilities that you can use to automatically build, deploy, and improve your image models. An image identifier applies labels to images based on their visual characteristics. Each label represents a classification or object. Use Azure Machine Learning AutoML to specify your own labels and train custom models to detect them. | Use Azure Machine Learning AutoML for these tasks | Don't use Azure Machine Learning Aut
- [Choose an Azure AI image and video processing and generation technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/image-video-processing)
  - Search excerpt: # Choose an Azure AI image and video processing and generation technology [Foundry Tools](https://learn.microsoft.com/en-us/azure/ai-services/what-are-ai-services) helps developers and organizations create AI-based, advanced, production-ready applications that align with responsible AI practices by using out-of-the-box, prebuilt, and customizable APIs and models. This article describes video and image processing capabilities in Foundry, such as visual analysis and generation of images, object detection, image classification, and facial recognition. The suite includes the following services: 1. Azure OpenAI in Foundry Models provides access to
- [Transparency note for Azure OpenAI](https://learn.microsoft.com/azure/foundry/responsible-ai/openai/transparency-note#capabilities)
  - Search excerpt: # Transparency note for Azure OpenAI ## Capabilities ### **Vision models** ### Image generation APIs in Azure OpenAI Service The Image generation APIs use natural language prompts to generate new content. These models were trained on pairs of images and corresponding captions that were drawn from publicly available sources and other sources that OpenAI has licensed. These generative AI models present myriad opportunities for developers, artists, designers, educators, and others. The models can bridge the gap between what you can imagine and what you can create. They allow for cross-domain, general understanding, and zero-shot translation betw
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/openai/how-to/dall-e#models-and-capabilities
# Azure OpenAI image generation models

Important

The DALL-E image generation model `dall-e-3` was retired on March 4, 2026, and is no longer available for new deployments. Existing deployments are non-functional. Use a `gpt-image-` series model for image generation instead. See the [image generation how-to guide](/en-us/azure/ai-foundry/openai/how-to/dall-e) for updated instructions.

OpenAI's image generation models create images from user-provided text prompts and optional images. This article explains how to use these models, configure options, and benefit from advanced image generation capabilities in Azure.

You can do image generation via [image generation API](/en-us/azure/ai-foundry/openai/dall-e-quickstart) or [responses API](/en-us/azure/ai-foundry/openai/how-to/responses?tabs=python-key). Or you can experiment with image generation in the [Foundry portal](https://ai.azure.com)

To select your preferred API approach and model, use the tabs at the start of this page.

## Models and capabilities

Use this table to learn the differences between the different image generation models, and to help you choose the best model for your image generation needs.

| Aspect | GPT-Image-2.5-Sunburst | GPT-Image-2.5-Flare | GPT-Image-2 | GPT-Image-1.5 | GPT-Image-1 | GPT-Image-1-Mini |
| --- | --- | --- | --- | --- | --- | --- |
| **Availability** | Generally Available | Generally Available | Generally Available | Limited access preview ([Apply for GPT-image-1.5 access](https://aka.ms/oai/gptimage1.5access)) | Limited access preview ([Apply for GPT-image-1 access](https://aka.ms/oai/gptimage1access)) | Limited access preview ([Apply for GPT-image-1 access](https://aka.ms/oai/gptimage1access)) |
| **Strengths** | Most capable model for image generation and editing; best when editing precision matters most | Fastest model for high-quality, everyday image generation | Best for high-resolution and 4K generation, improved image editing, and broad aspect-ratio support | Best for realism, instruction-following, multimodal context, and improved speed/cost | Best for realism, instruction-following, and multimodal context | Best for fast prototyping, bulk generation, or cost-sensitive use cases |
| **Input / Output Modalities & Format** | Accepts **text + image** inputs; outputs images. | Accepts **text + image** inputs; outputs images. | Accepts **text + image** inputs; outputs images only in **base64** (no URL option). | Accepts **text + image** inputs; outputs images only in **base64** (no URL option). | Accepts **text + image** inputs; outputs images only in **base64** (no URL option). | Accepts **text + image** inputs; outputs images only in **base64** (no URL option). |
| **Image Sizes / Resolutions** | Custom `WIDTHxHEIGHT` dimensions (for example, `1536x864`). Both edges must be multiples of 16 px; aspect ratio between 1:3 and 3:1; neither edge exceeds 3,840 px; total pixels 655,360–8,294,400 (4K). Resolutions above `2560x1440` are experimental. | Custom `WIDTHxHEIGHT` dimensions (for example, `1536x864`). Both edges must be multiples of 16 px; aspect ratio between 1:3 and 3:1; neither edge exceeds 3,840 px; total pixels 655,360–8,294,400 (4K). Resolutions above `2560x1440` are experimental. | Arbitrary resolutions: both edges must be multiples of 16 px; long edge up to 3,840 px (4K); aspect ratio up to 3:1; pixel count 655,360–8,294,400 | 1024×1024, 1024×1536, 1536×1024 | 1024×1024, 1024×1536, 1536×1024 | 1024×1024, 1024×1536, 1536×1024 |
| **Quality Options** | `low`, `medium`, `high`, `xhigh`, `max`, `auto` | `low`, `medium`, `high`, `xhigh`, `max`, `auto` | Reworked quality controls: `low`, `medium`, `high`; `low` is optimized for latency-sensitive use cases | `low`, `medium`, `high` (default = high) | `low`, `medium`, `high` (default = high) | `low`, `medium`, `high` (default = medium) |
| **Number of Images per Request** | 1–10 images per request | 1–10 images per request | 1–10 images per request (`n` parameter) | 1–10 images per request (`n` parameter) | 1–10 images per request (`n` parameter) | 1–10 images per request (`n` parameter) |
| **Editing (inpainting / variations)** | ✅ Supports inpainting | ✅ Supports inpainting | ✅ Improved editing performance with inpainting and variations | ✅ Supports inpainting and variations with mask + prompt | ✅ Supports inpainting and variations with mask + prompt | ✅ Supports inpainting and variations with mask + prompt |
| **Face Preservation** |  |  | ✅ Advanced **face preservation** for realistic, consistent results | ✅ Advanced **face preservation** for realistic, consistent results | ✅ Advanced **face preservation** for realistic, consistent results | ❌ No dedicated face preservation; better for **non-portrait/general creative** imagery |
| **Performance & Cost** | Highest-fidelity model; optimized for editing precision | Optimized for speed and cost for high-quality, everyday generation | High-fidelity, **realism-optimized** model; higher latency and cost | High-fidelity, **realism-optimized** model; improved efficiency and latency over GPT-Image-1 | High-fidelity, **realism-optimized** model; higher latency and cost | **Cost-efficient** and **faster** for large-scale or iterative generation |

## Quickstart

::: zone pivot="rest-api"

Use this guide to get started calling the Azure OpenAI in Microsoft Foundry Models image generation REST APIs by using Python.

### Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- [Python 3.8 or later version](https://www.python.org/).
- The following Python libraries installed: `os`, `requests`, `json`.
- An Azure OpenAI resource created in a supported region. See [Region availability](/en-us/azure/ai-foundry/openai/concepts/models#model-summary-table-and-region-availability).
- Then, you need to deploy a gpt-image series model with your Azure resource. For more information, see [Create a resource and deploy a model with Azure OpenAI](../../../foundry-classic/openai/how-to/create-resource).

### Setup

#### Retrieve key and endpoint

To successfully call the Azure OpenAI APIs, you need the following information about your Azure OpenAI resource:

| Variable | Name | Value |
| --- | --- | --- |
| **Endpoint** | `api_base` | The endpoint value is located under **Keys and Endpoint** for your resource in the Azure portal. You can also find the endpoint via the **Deployments** page in Foundry portal. An example endpoint is: `https://docs-test-001.openai.azure.com/`. |
| **Key** | `api_key` | The key value is also located under **Keys and Endpoint** for your resource in the Azure portal. Azure generates two keys for your resource. You can use either value. |

Go to your resource in the Azure portal. On the navigation pane, select **Keys and Endpoint** under **Resource Management**. Copy the **Endpoint** value and an access key value. You can use eit

---

## 1.3.5 — Identify techniques to extract information from text, images, audio, and videos
Query sent to microsoft_docs_search: Microsoft Azure Content Understanding extract information text images audio video capabilities
### Search results
- [Azure Content Understanding client library for .NET - version 1.1.0](https://learn.microsoft.com/dotnet/api/overview/azure/ai.contentunderstanding-readme?view=azure-dotnet)
  - Search excerpt: # Azure Content Understanding client library for .NET - version 1.1.0 Azure AI Content Understanding is a multimodal AI service that extracts semantic content from documents, video, audio, and image files. It transforms unstructured content into structured, machine-readable data optimized for retrieval-augmented generation (RAG) and automated workflows. Use the client library for Azure AI Content Understanding to: 1. **Extract document content** - Extract text, tables, figures, layout information, and structured markdown from documents (PDF, images with text or hand-written text, Office documents and more) 2. **Transcribe and analyze audio** 
- [Azure AI Content Understanding client library for JavaScript - version 1.1.0](https://learn.microsoft.com/javascript/api/overview/azure/ai-content-understanding-readme?view=azure-node-latest)
  - Search excerpt: # Azure AI Content Understanding client library for JavaScript - version 1.1.0 Azure AI Content Understanding is a multimodal AI service that extracts semantic content from documents, video, audio, and image files. It transforms unstructured content into structured, machine-readable data optimized for retrieval-augmented generation (RAG) and automated workflows. Use the client library for Azure AI Content Understanding to: 1. **Extract document content** - Extract text, tables, figures, layout information, and structured markdown from documents (PDF, images with text or hand-written text, Office documents and more) 2. **Transcribe and analyze
- [AudioVisual analysis: extracting structured content](https://learn.microsoft.com/azure/ai-services/content-understanding/video/elements)
  - Search excerpt: # AudioVisual analysis: extracting structured content Azure Content Understanding's multimodal analysis capabilities help you transform unstructured audio and video data into structured, machine-readable information. By precisely identifying and extracting audiovisual elements while preserving their temporal relationships, you can build powerful media processing workflows for a wide range of applications. The `contents` object with `kind: "audioVisual"` supports both audio-only and video inputs, with different capabilities available depending on the input type. **Supported content types** include: 1. **Audio files**: Common audio formats 2. *
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/content-understanding/video/elements
# AudioVisual analysis: extracting structured content

Azure Content Understanding's multimodal analysis capabilities help you transform unstructured audio and video data into structured, machine-readable information. By precisely identifying and extracting audiovisual elements while preserving their temporal relationships, you can build powerful media processing workflows for a wide range of applications.

The `contents` object with `kind: "audioVisual"` supports both audio-only and video inputs, with different capabilities available depending on the input type.

**Supported content types** include:

- **Audio files**: Common audio formats
- **Video files**: Common video formats

For complete details about supported file types, file size limits, and other constraints, see [service quotas and limits](../service-limits).

## JSON response structure

The Content Understanding API returns analysis results in a structured JSON format. This document focuses on the element in the `contents` array with `kind` set to `audioVisual`. Here's the overall container structure of the response:

```json
{
  "id": "73719670-2326-40c3-88ca-197c52deab2c",
  "status": "Succeeded",
  "result": {
    "analyzerId": "my-analyzer",
    "contents": [
      {
        "markdown": "# Video: 00:00.000 => 23:16.997\nWidth: 854\nHeight: 480\n...",
        "fields": {
          "Summary": {
            "type": "string",
            "valueString": "..."
          }
        },
        "kind": "audioVisual",
        "startTimeMs": 0,
        "endTimeMs": 1000000,
        "transcriptPhrases": [/* ... */],
        "width": 854,
        "height": 480,
        "keyFrameTimesMs": [/* ... */],
        "cameraShotTimesMs": [/* ... */]
      }
    ]
  }
}
```

## AudioVisual elements

The following audiovisual elements can be extracted:

| Element | Audio Support | Video Support | Requires returnDetails |
| --- | --- | --- | --- |
| **Markdown content** | ✓ | ✓ | No |
| **Contents collection** | ✓ | ✓ | No |
| **Transcript phrases** | ✓ | ✓ | Yes |
| **Timing information** | ✓ | ✓ | No |
| **Key frames** | ✗ | ✓ | No |
| **Camera shots** | ✗ | ✓ | Yes |
| **Field extraction** | ✓ | ✓ | No |

### Markdown content elements

For details on the markdown format for audiovisual content see [AudioVisual Markdown](markdown).

### Contents collection

The contents collection contains one or more content objects that contain the data extracted from the file. When segmentation is enabled (`enableSegment = true`) then a content object is returned for each segment found in the content.

#### Transcript phrases

A `transcriptPhrases` element contains the complete audio transcription, broken down into individual phrases with speaker identification and precise timing information. This element is available for both audio and video inputs. Content Understanding supports multilingual transcription and speaker diarization. This output is included when the user sets `"returnDetails": true` in the analyzer definition. For details, see [Audio language handling](../audio/overview#language-handling).

**JSON example:**

```json
{
  "transcriptPhrases": [
    {
      "speaker": "Speaker 1",
      "startTimeMs": 280,
      "endTimeMs": 3560,
      "text": "Welcome to this first session",
      "words": []
    },
    {
      "speaker": "Speaker 2",
      "startTimeMs": 4640,
      "endTimeMs": 5440,
      "text": "Thanks for having me. Excited to be here.",
      "words": []
    }
  ]
}
```

#### Timing information

Timing information provides the overall temporal bounds of the audiovisual content:

- `startTimeMs`: The start time of the content in milliseconds (typically 0)
- `endTimeMs`: The end time of the content in milliseconds
- `width`: The video width in pixels (video only)
- `height`: The video height in pixels (video only)

**JSON example:**

```json
{
  "kind": "audioVisual",
  "startTimeMs": 0,
  "endTimeMs": 1396997,
  "width": 854,
  "height": 480
}
```

#### Key frames

A `keyFrameTimesMs` element represents the timestamps for the visual frames extracted from the video at key moments. Timestamps are represented in milliseconds from the beginning of the video. These frames are intelligently selected based on signals like shot detection. These frames are used as input to generate custom fields.

**Keyframe sampling behavior:**

- Keyframes are uniformly selected from each camera shot
- Each shot includes at least one sampled keyframe, even for short shots (less than one second)
- The number of keyframes is consistent across multiple runs
- Timestamp values can have minor numerical differences between runs, but these differences are minimal and shouldn't significantly affect the content of the selected frames

**JSON example:**

```json
{
  "keyFrameTimesMs": [
    660,
    1320,
    2970,
    3927,
    4884,
    5841,
    6798,
    7755,
    8712,
    9669
  ]
}
```

#### Camera shots

A `cameraShotTimesMs` element identifies points in the video where camera shots change, indicating cuts, transitions, or significant changes in camera angle or perspective. This helps you understand the video's editing structure. The values are timestamps in milliseconds from the beginning of the video. This output is included when the user sets `"returnDetails": true` in the analyzer definition.

**Camera shot detection behavior:**

- `cameraShotTimesMs` stores the timestamps of cuts between camera shots
- The array values indicate the starting time of all camera shots, excluding the first shot (which always starts at 0 ms)
- The output is deterministic and consistent across multiple runs
- This model may miss transitions that are visually gradual

**JSON example:**

```json
{
  "cameraShotTimesMs": [
    2002,
    22356,
    26960,
    53353,
    71071,
    76210,
    78111,
    113487,
    148882,
    152953
  ]
}
```

### Custom elements

#### Field extraction

Custom field extraction allows you to define and extract specific information from audiovisual content based on your business requirements. Fields are defined in the analyzer configuration. Fields can be populated for the entire content by default or for each segment, for video when segmentation is enabled.

**Field extraction JSON example:**

```json
{
  "fields": {
    "Summary": {
      "type": "string",
      "valueString": "The conversation revolves around an introduction to Microsoft Foundry's latest features."
    },
    "Sentiment": {
      "type": "string",
      "valueString": "Positive"
    }
  }
}
```

## Complete JSON example

The following example shows the complete JSON response structure from analyzing an Xbox instructional video. The JSON included here represents the full output from Content Understanding when processing a video with multiple element types:

```json

