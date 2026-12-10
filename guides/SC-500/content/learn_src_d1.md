# SC-500 research — Domain 1: Manage identity, access, and governance (20–25%)

Research gathered from public Microsoft Learn using `microsoft_docs_search` followed by `microsoft_docs_fetch`. Each objective lists a search result and evidence from its fetched page. Page excerpts are research notes, not guide prose; published explanations are independently paraphrased.

### 1.1 Implement and configure Privileged Identity Management (PIM)

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Implement and configure Privileged Identity Management (PIM) Secure access to resources by using Microsoft Entra ID

**Verified source:** Microsoft Entra ID Governance deployment guide to govern privileged identities and their access — https://learn.microsoft.com/en-us/entra/architecture/governance-deployment-privileged-identities

**Search evidence:**

# Microsoft Entra ID Governance deployment guide to govern privileged identities and their access
## Privileged Identity Management
To manage, control, and monitor access to resources in your organization, use the Privileged Identity Management (PIM) service in Microsoft Entra ID: Microsoft Entra ID, Microsoft Azure, and other services such as [Microsoft 365](https://learn.microsoft.com/en-us/microsoft-365/security/?view=o365-worldwide&preserve-view=true) or [Microsoft Intune](https://learn.microsoft.com/en-us/mem/intune/). Also, you can manage and audit administrator roles.
1. See users assigned to privileged roles
2. Enable on-demand, JIT administrative access
3. Set up approval flows for privilege activation
4. Get alerts and view administrator activation and actions, over time
5. Use PIM for:
5.1. **Microsoft Entra ID directory roles** - Privileged roles manage Microsoft Entra ID and other Microsoft 365 online services
5.2. **Azure resource roles** - The role-based access control (RBAC) role that grants access to management groups, subscriptions, resource groups, and resources.
5
[… page excerpt shortened …]

**Fetched page evidence:**

# Microsoft Entra ID Governance deployment guide to govern privileged identities and their access

Deployment scenarios are guidance on how to combine and test Microsoft Security products and services. You can discover how capabilities work together to improve productivity, strengthen security, and more easily meet compliance and regulatory requirements.

Use this scenario to help determine the need for Microsoft Entra ID Governance to create and grant access for your organization. Learn how to manage privileged identities and the access they request.

The following products and services appear in this guide:

- [Microsoft Entra ID Governance](../id-governance/identity-governance-overview)
- [Microsoft Entra](../fundamentals/what-is-entra)
- [Privileged Identity Management (PIM)](../id-governance/privileged-identity-management/pim-configure)
- [PIM for Groups](../id-governance/privileged-identity-management/concept-pim-for-groups)
- [Discovery and insights](../id-governance/privileged-identity-management/pim-security-wizard)
- [Resource dashboards](../id-governance/privileged-identity-management/pim-resource-roles-overview-dashboards)
- [Microsoft Entra Conditional Access](../identity/conditional-access/overview)
- [Access reviews](../id-governance/access-reviews-overview)
- [Microsoft Azure](/en-us/azure/?product=popular)

## Timelines

Timelines show approximate delivery stage duration and are based on scenario complexity. Times are estimations and vary depending on the environment.

1. Discovery and insights - 1 hour
2. Microsoft Entra ID roles - 1 hour
3. Azure roles - 1 hour
4. PIM for Groups - 1 hour
5. Access reviews - 1 hour
6. PIM and Conditional Access - 1 hour

## Requirements

Ensure the following requirements are met.

- Identities with privileged roles that want services on-demand
- Approval-based just-in-time (JIT) administrative access activation to Azure resources
- Microsoft Entra ID roles and apps with group memberships
- Upon role activation, and privileged roles health check, require compliant devices, or authentication strengths

### User lifecycle discovery

To prepare for the scenario, perform a discovery of current user lifecycle processes.

- Collect available architectural diagrams
- Use a pilot user group
- Identify technical owners for remediation or investigation
- Enable an account o
[… page excerpt shortened …]


### 1.2 Implement conditional access policies

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Implement conditional access policies Secure access to resources by using Microsoft Entra ID

**Verified source:** Conditional Access for agents operating on-behalf-of a user in Microsoft Entra — https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-on-behalf-of-agents

**Search evidence:**

# Conditional Access for agents operating on-behalf-of a user in Microsoft Entra
## Create a Conditional Access policy
Follow these steps to create a Conditional Access policy that requires multifactor authentication strength to access corporate resources:
1. Sign in to the [Microsoft Entra admin center](https://entra.microsoft.com) as at least a [Conditional Access Administrator](https://learn.microsoft.com/entra/identity/role-based-access-control/permissions-reference#conditional-access-administrator).
2. Browse to **Entra ID** > **Conditional Access** > **Policies**.
3. Select **New policy**.
4. Give your policy a name. Create a meaningful standard for the names of your policies.
5. Under **Assignments**, select **Users or workload identities**.
5.1. Under **Include**, select **All users**.
5.2. Under **Exclude**:
5.2.1. Select **Users and groups**
5.2.1.1. Choose your organization's emergency access or break-glass accounts.
5.2.1.2. If you use hybrid identity solutions like Microsoft Entra Connect or Microsoft Entra Connect Cloud Sync, select **Directory roles**, then select **Di
[… page excerpt shortened …]

**Fetched page evidence:**

# Secure autonomous agents with Conditional Access

Use Conditional Access to control access for autonomous agents that authenticate with their own agent identity and no signed-in user. This access pattern includes agents that run in the background, respond to events, run on a schedule, or are published for public use without delegated user context.

In this access pattern, the access token's subject is the agent identity. Conditional Access policies therefore target the agent identity, not a user or an agent's user account.

Before you start, review the licensing, role, and agent setup requirements.

## Prerequisites

- One of the following license plans:
    - Microsoft 365 E7, which includes Agent 365 and Microsoft Entra Suite, to protect access for both users and agents.
    - Microsoft Agent 365, paired with:
        - Microsoft Entra ID P1 or Microsoft 365 E3 for Conditional Access.
        - Microsoft Entra ID P2 or Microsoft 365 E5 when using agent risk-based Conditional Access.
- At least the [Conditional Access Administrator](../role-based-access-control/permissions-reference#conditional-access-administrator) role.
- At least one agent identity registered in your tenant.
- The agent uses the [autonomous app OAuth flow](../../agent-id/agent-autonomous-app-oauth-flow).

Important

Before configuring a Conditional Access policy, read the [Conditional Access for agents](agent-id) article. It covers the authentication, service boundaries, and limitations to ensure you cover all scenarios and your corporate data and services are well protected.

## Allow only specific agents to access resources

Create a block policy that excludes approved agent identities or agent identity blueprints. Start in report-only mode so you can review the policy's effect before you enforce it. You can do this by tagging agents and resources with [custom security attributes](/en-us/entra/fundamentals/custom-security-attributes-overview) targeted in your policy, or by manually selecting them using the enhanced object picker.

# [Use the enhanced object picker](#tab/use-the-enhanced-object-picker)
### Create Conditional Access policy using the enhanced object picker

Organizations can create a Conditional Access policy using the enhanced object picker to block all agents except those reviewed and approved by your organization.

The enhanced object
[… page excerpt shortened …]



**Additional fetched source:** Conditional Access MFA authentication strength — https://learn.microsoft.com/en-us/entra/identity/conditional-access/policy-all-users-mfa-strength

**Fetched page evidence:**

# Require multifactor authentication for all users

## Overview

As Alex Weinert, the Director of Identity Security at Microsoft, mentions in his blog post [Your Pa$$word doesn't matter](https://techcommunity.microsoft.com/t5/Azure-Active-Directory-Identity/Your-Pa-word-doesn-t-matter/ba-p/731984):

> 
> Your password doesn't matter, but MFA does! Based on our studies, your account is more than 99.9% less likely to be compromised if you use MFA.

## Authentication strength

The guidance in this article helps your organization create an MFA policy for your environment using authentication strengths. Microsoft Entra ID provides three [built-in authentication strengths](/en-us/entra/identity/authentication/concept-authentication-strengths):

- **Multifactor authentication strength** (less restrictive) recommended in this article
- Passwordless MFA strength
- Phishing-resistant MFA strength (most restrictive)

You can use one of the built-in strengths or create a [custom authentication strength](/en-us/entra/identity/authentication/concept-authentication-strength-advanced-options) based on the authentication methods you want to require.

For external user scenarios, the MFA authentication methods that a resource tenant can accept vary depending on whether the user is completing MFA in their home tenant or in the resource tenant. For more information, see [Authentication strength for external users](/en-us/entra/identity/authentication/concept-authentication-strength-external-users).

## User exclusions

Conditional Access policies are powerful tools. We recommend excluding the following accounts from your policies:

- **Emergency access** or **break-glass**accounts to prevent lockout due to policy misconfiguration. In the unlikely scenario where all administrators are locked out, your emergency access administrative account can be used to sign in and recover access.
    - More information can be found in the article, [Manage emergency access accounts in Microsoft Entra ID](../role-based-access-control/security-emergency-access).
- **Service accounts** and **Service principals**, such as the Microsoft Entra Connect Sync Account. Service accounts are noninteractive accounts that aren't tied to any specific user. They're typically used by backend services to allow programmatic access to applications, but they're also used to sign in to systems for administrative purposes. Calls made by service principals aren't blocked by Conditional Access policies scoped to users. Use Conditional Access for workload identities to define policies that target service principals.
    - If your organization uses these accounts in scripts or code, replace them with [managed identities](../managed-identities-azure-resources/overview).

## Template deployment

Organizations can deploy this policy by following the steps outlined below or by using the [Conditional Access templates](concept-conditional-access-policy-common).

## Create a Conditional Access policy

The following steps help create a Conditional Access policy to require all users do multifactor authentication, using the authentication strength policy, [without any app exclusions](concept-conditional-access-cloud-apps#conditional-access-for-all-resources).

Warning

[External authentication methods](/en-us/entra/identity/authentication/how-to-authentication-external-method-manage) are currently incompatible with authentication strength. You should use the **[Require

### 1.3 Implement and configure authentication methods, including multifactor authentication (MFA) and passwordless

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Implement and configure authentication methods, including multifactor authentication (MFA) and passwordless Secure access to resources by using Microsoft Entra ID

**Verified source:** Step 2: Configure Microsoft Entra ID - Basic — https://learn.microsoft.com/en-us/microsoft-365/education/guide/2-baseline/identity/baseline-identity-entrabasics

**Search evidence:**

# Step 2: Configure Microsoft Entra ID - Basic
## Multifactor authentication and conditional access
1. [Multifactor authentication (MFA)](https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-enable-azure-mfa) Microsoft Entra ID multifactor authentication (MFA) enhances security by requiring users to provide multiple forms of verification during sign-in.
1.1. **How It Works** - Microsoft Entra MFA requires two or more of the following authentication methods:
1.1.1. Something you know: Typically a password.
1.1.2. Something you have: A trusted device like a phone or hardware key.
1.1.3. Something you are: Biometrics such as a fingerprint or face scan.
1.2. **Available Verification Methods**
1.2.1. Microsoft Authenticator: A mobile app that provides a second layer of security.
1.2.2. Authenticator Lite (in Outlook): A simplified version of the Microsoft Authenticator.
1.2.3. Windows Hello for Business: Uses biometric sign-in options.
1.2.4. Passkey (FIDO2): A hardware-based authentication method.
1.2.5. Certificate-based authentication: Uses digital certificates.
1.2
[… page excerpt shortened …]

**Fetched page evidence:**

# Step 2: Configure Microsoft Entra ID - Basic

![](../../images/pillars/icon-identity.png)

![](../../images/sections/baselinesm.png)

Core to managing authentication and access is using Microsoft Entra ID. This article covers basic Microsoft Entra ID configuration steps and considerations for setting up Microsoft Entra ID following each step.

## Roles and responsibilities

- IT Admin
- Identity Admin

## Initial configuration steps for Microsoft Entra ID - Basic

To configure Microsoft Entra ID, open the [Microsoft Entra ID setup guide](/en-us/entra/fundamentals/).

1. [Microsoft Entra ID license](/en-us/entra/fundamentals/licensing) and [admin accounts](/en-us/entra/fundamentals/users-assign-role-azure-portal)

    Microsoft Entra ID offers several licensing options to suit different organizational needs:

    - **Microsoft Entra ID license**

        - **Microsoft Entra ID Free:** Included with Microsoft cloud subscriptions like Azure and Microsoft 365. It provides basic identity and access management features.
        - **Microsoft Entra ID P1:** Available as a standalone product or included with Microsoft 365 E3 and Business Premium. It offers advanced identity management features, including conditional access and self-service password reset.
        - **Microsoft Entra ID P2:** Available as a standalone product or included with Microsoft 365 E5. It includes all P1 features plus advanced identity protection and privileged identity management.
    - **Admin Accounts** - Admin accounts in Microsoft Entra ID are crucial for managing and securing your organization’s identity infrastructure. Here are the key types of admin roles:

        - **Global Administrator:** Has access to all administrative features in Microsoft Entra ID and other Microsoft services.
        - **User Administrator:** Can manage users and groups, including resetting passwords and monitoring service health.
        - **Security Administrator:** Manages security-related features, including conditional access and identity protection.
        - **Privileged Role Administrator:** Manages role assignments in Microsoft Entra Privileged Identity Management (PIM) and can activate roles.
2. Authentication, single sign-on and application access

    Microsoft Entra ID provides robust authentication, single sign-on (SSO), and application access management featu
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Entra authentication methods policy passwordless MFA configure

**Additional fetched source:** Tutorial: Use risk detections for user sign-ins to trigger Microsoft Entra multifactor authentication or password changes — https://learn.microsoft.com/en-us/entra/identity/authentication/tutorial-risk-based-sspr-mfa

**Search evidence:**

# Tutorial: Use risk detections for user sign-ins to trigger Microsoft Entra multifactor authentication or password changes
## Enable sign-in risk policy for MFA
After confirming your settings using [policy impact or report-only mode](https://learn.microsoft.com/entra/identity/conditional-access/concept-conditional-access-report-only#reviewing-results), move the **Enable policy** toggle from **Report-only** to **On**.
### Passwordless scenarios
For organizations that adopt [passwordless authentication methods](https://learn.microsoft.com/en-us/entra/identity/authentication/howto-authentication-passwordless-deployment) make the following changes:
#### Update your passwordless sign-in risk policy
1. Under **Users**:
1.1. **Include**, select **Users and groups** and target your passwordless users.
1.2. Under **Exclude**, select **Users and groups** and choose your organization's emergency access or break-glass accounts.
1.3. Select **Done**.
2. Under **Cloud apps or actions** > **Include**, select **All resources** (formerly 'All cloud apps').
3. Under **Conditions** > **Sign-in risk**, set **Configure** to **Yes**.
3.1. Under **Select the sign-in risk level this policy will apply to**, select **High** and **Medium**. For more information on risk levels, see [Choosing acceptable risk levels](https://learn.microsoft.com/entra/id-protection/howto-identity-protection-configure-risk-policies#choosing-acceptable-risk-levels).
3.2. Select **Done**.
4. Under **Access controls** > **Grant**, select **Grant access**.
4.1. Select **Require authentication strength**, then select the buil

**Fetched page evidence:**

# Tutorial: Use risk detections for user sign-ins to trigger Microsoft Entra multifactor authentication or password changes

To protect your users, you can configure risk-based Microsoft Entra Conditional Access policies that automatically respond to risky behaviors. These policies can automatically block a sign-in attempt or require extra action, such as require a secure password change or prompting for Microsoft Entra multifactor authentication. These policies work with existing Microsoft Entra Conditional Access policies as an extra layer of protection for your organization. Users might never trigger a risky behavior in one of these policies, but your organization is protected if an attempt to compromise your security is made.

Important

This tutorial shows an administrator how to enable risk-based multifactor authentication (MFA).

If your IT team hasn't enabled the ability to use Microsoft Entra multifactor authentication or you have problems during sign-in, reach out to your helpdesk for additional assistance.

In this tutorial, you learn how to:

- Understand the available policies
- Enable Microsoft Entra multifactor authentication registration
- Enable risk-based password changes
- Enable risk-based multifactor authentication
- Test risk-based policies for user sign-in attempts

## Prerequisites

To complete this tutorial, you need the following resources and privileges:

- A working Microsoft Entra tenant with at least a Microsoft Entra ID P2 or trial license enabled.
    - If needed, [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- An account with Security Administrator privileges.
- Microsoft Entra ID configured for self-service password reset and Microsoft Entra multifactor authentication
    - If needed, [complete the tutorial to enable Microsoft Entra SSPR](tutorial-enable-sspr).
    - If needed, [complete the tutorial to enable Microsoft Entra multifactor authentication](tutorial-enable-azure-mfa).

## Overview of Microsoft Entra ID Protection

Each day, Microsoft collects and analyses trillions of anonymized signals as part of user sign-in attempts. These signals help build patterns of good user sign-in behavior, and identify potential risky sign-in attempts. Microsoft Entra ID Protection can review user sign-in attempts and take extra action if there's suspicious behavior:

Some of the following actions might trigger Microsoft Entra ID Protection 

### 1.4 Implement and configure identity for applications, including enterprise applications and app registrations

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Implement and configure identity for applications, including enterprise applications and app registrations Secure access to resources by using Microsoft Entra ID

**Verified source:** Microsoft Entra ID — https://learn.microsoft.com/en-us/windows/security/cloud-services/microsoft-entra-id

**Search evidence:**

# Microsoft Entra ID
## Microsoft Entra ID at a glance
Microsoft Entra ID is a comprehensive cloud-based identity management solution that helps enable secure access to applications, networks, and other resources and guard against threats. Microsoft Entra ID can also be used with Windows Autopilot for zero-touch provisioning of devices preconfigured with corporate security policies.
Organizations can deploy Microsoft Entra ID joined devices to enable access to both cloud and on-premises apps and resources. Access to resources can be controlled based on the Microsoft Entra ID account and Conditional Access policies applied to the device. For the most seamless and streamlined end-to-end single sign-on (SSO) experience, we recommend users configure Windows Hello for Business during the out-of-box experience for easy passwordless sign-in to Entra ID.
Users wanting to connect to Microsoft Entra on their personal devices, can do so by adding their work or school account to Windows. This action registers the user's personal device with Microsoft Entra ID, allowing IT admins to support users
[… page excerpt shortened …]

**Fetched page evidence:**

# Microsoft Entra ID

## Microsoft Entra ID at a glance

Microsoft Entra ID is a comprehensive cloud-based identity management solution that helps enable secure access to applications, networks, and other resources and guard against threats. Microsoft Entra ID can also be used with Windows Autopilot for zero-touch provisioning of devices preconfigured with corporate security policies.

Organizations can deploy Microsoft Entra ID joined devices to enable access to both cloud and on-premises apps and resources. Access to resources can be controlled based on the Microsoft Entra ID account and Conditional Access policies applied to the device. For the most seamless and streamlined end-to-end single sign-on (SSO) experience, we recommend users configure Windows Hello for Business during the out-of-box experience for easy passwordless sign-in to Entra ID.

Users wanting to connect to Microsoft Entra on their personal devices, can do so by adding their work or school account to Windows. This action registers the user's personal device with Microsoft Entra ID, allowing IT admins to support users in "bring your own device" (BYOD) scenarios. Credentials are authenticated and bound to the joined device, and can't be copied to another device without explicit reverification.

[![Screenshot of the Entra account registration page.](../images/feature-overviews/device-registration.png)](../images/feature-overviews/device-registration.png#lightbox)

To provide more security and control for IT and a seamless experience for users, Microsoft Entra ID works with apps and services, including on-premises software and thousands of software-as-a-service (SaaS) applications. Microsoft Entra ID protections include single sign-on, multifactor authentication, conditional access policies, identity protection, identity governance, and privileged identity management.

Windows 11 works with Microsoft Entra ID to provide secure access, identity management, and single sign-on to apps and services from anywhere. Windows has built-in settings to add work or school accounts by syncing the device configuration to an Active Directory domain or Microsoft Entra ID tenant.

![Screenshot of the add work or school account in Settings.](../images/feature-overviews/access-work-or-school.png)

When a device is Microsoft Entra ID joined and managed with Microsoft Intune^[\[3\]](../overview
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Entra app registration service principal enterprise applications relationship

**Additional fetched source:** Establish applications in the Microsoft Entra ID ecosystem — https://learn.microsoft.com/en-us/entra/architecture/establish-applications

**Search evidence:**

# Establish applications in the Microsoft Entra ID ecosystem
## Register applications
To enable such limitations, tenant admins need control points for apps in their tenant. Microsoft Entra ID automatically creates an Enterprise Application in each tenant in which a user authenticates an app. In the Microsoft Entra admin center, they're called *Enterprise Applications*, but the objects are service principals. Learn more about [Apps and service principals in Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/app-objects-and-service-principals).
After a user authenticates an app, Microsoft Entra ID creates a service principal in the tenant from which the user authenticated. Tenant admins can use the service principal object in Microsoft Graph (or in **Microsoft Entra admin center**, **Enterprise Applications**) to configure how an app can work in the tenant.
Service principals aren't copies of an app registration even though they have many of the same attributes. Instead, a service principal links to its app registration. You can view updates to app registrations in linked Enterprise Applications. For multitenant apps, the customer doesn't have access to app registrations that stay in the ISV's tenant. However, an application can access its service principal using Microsoft Graph even when that service principal is in a different tenant. Thus, an app can access attributes about the Enterprise Application (for example, whether it requires user assignment to an app, or the users assigned to a role in the app).
While we recommend multitenant apps for app reg

**Fetched page evidence:**

# Establish applications in the Microsoft Entra ID ecosystem

When building applications on Microsoft Entra ID, you first establish an identity for an application. An app needs an identity in Microsoft Entra ID to request tokens. An Application Programming Interface (API) needs an identity in Microsoft Entra ID to have tokens issued for apps to access resources.

In this article, learn how to register apps in a Microsoft Entra ID tenant in the [Microsoft Entra admin center](https://entra.microsoft.com/), or with the Microsoft Graph API. It's the second in a series of articles on how independent software developers (ISVs) can build and optimize their applications for Microsoft Entra ID. In this series, you can learn more about these topics:

- [Microsoft Entra ID for Independent Software Developers](guide-for-independent-software-developers) describes how to use this cloud-based identity and access management service to enable employees to access resources with your application.
- [Authenticate applications and users](authenticate-applications-and-users) describes how applications use Microsoft Entra ID to authenticate users and applications.
- [Authorize applications, resources, and workloads](authorize-applications-resources-workloads) illustrates when individual humans interact with and direct an application, when APIs act for a user, and when applications or services work independently.
- [Customize tokens](customize-tokens) helps you to build security into applications with ID tokens and access tokens from Microsoft Entra ID. It describes the information that you can receive in Microsoft Entra ID tokens and how you can customize them.

## Register applications

Developers can register applications as multitenant apps and single-tenant apps. For ISVs, we recommend multitenant apps. A multitenant app has a single app registration that an ISV completely controls and registers in their tenant. Learn how you can [create a Microsoft Entra ID tenant](../identity-platform/quickstart-create-new-tenant) to register your app.

To provide solutions to any customer running Microsoft Entra ID and have a seamless experience for onboarding into the customer's Microsoft Entra ID tenant, go to **Microsoft Entra admin center**, **App registrations**, **Register an application**. On this new app registration, select **Supported account types**, **Accounts in any organizational directory (Any Microsoft Entra ID tenant--Multitenant)** or **Accounts in any org

### 1.5 Manage OAuth permission grants and consent settings

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Manage OAuth permission grants and consent settings Secure access to resources by using Microsoft Entra ID

**Verified source:** Consent experience for applications in Microsoft Entra ID — https://learn.microsoft.com/en-us/entra/identity-platform/application-consent-experience

**Search evidence:**

# Consent experience for applications in Microsoft Entra ID
In this article, learn about the Microsoft Entra application consent user experience. You can intelligently manage applications for your organization and/or develop applications with a more seamless consent experience.
Consent is the process of a user granting authorization to an application to access protected resources on their behalf. An admin or user can be asked for consent to allow access to their organization/individual data.
The actual user experience of granting consent differs depending on policies set on the user's tenant, the user's scope of authority (or role), and the type of [permissions](https://learn.microsoft.com/entra/identity-platform/permissions-consent-overview) requested by the client application. This means that application developers and tenant admins have some control over the consent experience. Admins have the flexibility of setting and disabling policies on a tenant or app to control the consent experience in their tenant. Application developers can dictate what types of permissions are being req
[… page excerpt shortened …]

**Fetched page evidence:**

# Consent experience for applications in Microsoft Entra ID

In this article, learn about the Microsoft Entra application consent user experience. You can intelligently manage applications for your organization and/or develop applications with a more seamless consent experience.

Consent is the process of a user granting authorization to an application to access protected resources on their behalf. An admin or user can be asked for consent to allow access to their organization/individual data.

The actual user experience of granting consent differs depending on policies set on the user's tenant, the user's scope of authority (or role), and the type of [permissions](permissions-consent-overview) requested by the client application. This means that application developers and tenant admins have some control over the consent experience. Admins have the flexibility of setting and disabling policies on a tenant or app to control the consent experience in their tenant. Application developers can dictate what types of permissions are being requested. They can also decide if they want to guide users through the user consent flow or the admin consent flow.

- **User consent flow** is when an application developer directs users to the authorization endpoint with the intent to record consent for only the current user.
- **Admin consent flow** is when an application developer directs users to the admin consent endpoint with the intent to record consent for the entire tenant. To ensure the admin consent flow works properly, application developers must list all permissions in the `RequiredResourceAccess` property in the application manifest. For more info, see [Application manifest](reference-app-manifest).

Note

For applications in external tenants customers can't consent to permissions themselves. An administrator will need to grant consent for the application to access resources on their behalf. For more information, see [Grant admin consent](quickstart-register-app#grant-admin-consent-external-tenants-only).

## Building blocks of the consent prompt

The consent prompt is designed to ensure users have enough information to determine if they trust the client application to access protected resources on their behalf. Understanding the building blocks helps users granting consent make more informed decisions and helps developers build better user experie
[… page excerpt shortened …]


### 1.6 Implement and configure managed identities for Azure resources

**Skill group:** Secure access to resources by using Microsoft Entra ID

**Microsoft Docs Search query:** Microsoft Learn Implement and configure managed identities for Azure resources Secure access to resources by using Microsoft Entra ID

**Verified source:** Identity Management — https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-identity-management

**Search evidence:**

# Identity Management
## IM-3: Manage application identities securely and automatically
Managed identities eliminate credential exposure by providing Azure resources with automatically managed identities for authenticating to services supporting Microsoft Entra ID authentication. These platform-managed credentials are fully rotated and protected without requiring hard-coded secrets in source code or configuration files, reducing attack surface and operational overhead. Organizations adopting managed identities prevent credential theft, simplify secret management, and maintain security compliance while enabling seamless service-to-service authentication across Azure resources.
Implement managed identities using the following steps:
1. **Choose and enable managed identity:** Decide between system-assigned (tied to a single resource, auto-deleted with resource) or user-assigned (standalone, reusable across multiple resources) based on your use case. Enable the managed identity during resource creation (e.g., enable a system-assigned identity for an Azure App Service to access Key Vault)
[… page excerpt shortened …]

**Fetched page evidence:**

# Identity Management

Note

This article contains recommended guidance and is not intended to serve as a certification standard, compliance attestation, or statement of required controls. The content was last reviewed on December 1, 2025, and might not reflect the latest developments in identity, authentication, and access management practices.

Identity management establishes the foundation for cloud security by controlling who (users, applications, services) can access what resources under which conditions. Unlike traditional perimeter-based security relying on network boundaries and static credentials, modern cloud environments demand dynamic identity verification, continuous authentication, and context-aware access decisions across distributed, multi-tenant architectures. Organizations implementing comprehensive identity governance prevent credential-based attacks, unauthorized access, and privilege escalation, while those neglecting identity controls face account compromise, lateral movement, and persistent threats exploiting weak authentication or excessive permissions.

Here are the three core pillars of the Identity Management security domain.

**Protect users' identities:** Establish and maintain security of all user accounts, especially privileged users, through centralized identity management, strong multi-factor authentication, complete lifecycle management, and secure access methods including [privileged access workstations (PAWs)](/en-us/security/privileged-access-workstations/) and [emergency access (break-glass) accounts](/en-us/entra/identity/role-based-access-control/security-emergency-access).

Related controls:

- IM-1: Centralize identity and authentication while ensuring isolation
- IM-2: Protect identity and authentication systems
- IM-5: Use single sign-on (SSO) for application access
- IM-6: Use strong authentication controls
- IM-7: Restrict resource access based on conditions

**Protect applications and secrets:** Manage non-human identities (applications, services) securely through automated identity management, proper server and service authentication, and secure secrets management to prevent credential exposure.

Related controls:

- IM-3: Manage application identities securely and automatically
- IM-4: Authenticate server and services
- IM-8: Restrict the exposure of credentials and secrets

**Secur
[… page excerpt shortened …]


### 1.7 Deploy Key Vault

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Deploy Key Vault Secure secrets and keys by using Azure Key Vault

**Verified source:** Quickstart: Create an Azure key vault and a key by using Bicep — https://learn.microsoft.com/en-us/azure/key-vault/keys/quick-create-bicep

**Search evidence:**

# Quickstart: Create an Azure key vault and a key by using Bicep
[Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/overview) is a cloud service that provides a secure store for secrets, such as keys, passwords, and certificate. This quickstart focuses on the process of deploying a Bicep file to create a key vault and a key.
[Bicep](https://learn.microsoft.com/en-us/azure/azure-resource-manager/bicep/overview) is a domain-specific language (DSL) that uses declarative syntax to deploy Azure resources. It provides concise syntax, reliable type safety, and support for code reuse. Bicep offers the best authoring experience for your infrastructure-as-code solutions in Azure.
## Prerequisites
To complete this article:
1. If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
2. User would need to have an Azure built-in role assigned, recommended role **contributor**. [Learn more here](https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignm
[… page excerpt shortened …]

**Fetched page evidence:**

# Quickstart: Create an Azure key vault and a key by using Bicep

[Azure Key Vault](../general/overview) is a cloud service that provides a secure store for secrets, such as keys, passwords, and certificate. This quickstart focuses on the process of deploying a Bicep file to create a key vault and a key.

[Bicep](/en-us/azure/azure-resource-manager/bicep/overview) is a domain-specific language (DSL) that uses declarative syntax to deploy Azure resources. It provides concise syntax, reliable type safety, and support for code reuse. Bicep offers the best authoring experience for your infrastructure-as-code solutions in Azure.

## Prerequisites

To complete this article:

- If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
- User would need to have an Azure built-in role assigned, recommended role **contributor**. [Learn more here](/en-us/azure/role-based-access-control/role-assignments-portal)

## Review the Bicep file

The template used in this quickstart is from [Azure Quickstart Templates](/en-us/samples/azure/azure-quickstart-templates/key-vault-key-create/).

```bicep
@description('The name of the key vault to be created.')
param vaultName string

@description('The name of the key to be created.')
param keyName string

@description('The location of the resources.')
param location string = resourceGroup().location

@description('The SKU of the vault to be created.')
@allowed([
  'standard'
  'premium'
])
param skuName string = 'standard'

@description('The JsonWebKeyType of the key to be created.')
@allowed([
  'EC'
  'EC-HSM'
  'RSA'
  'RSA-HSM'
])
param keyType string = 'RSA'

@description('The permitted JSON web key operations of the key to be created.')
param keyOps array = []

@description('The size in bits of the key to be created.')
param keySize int = 2048

@description('The JsonWebKeyCurveName of the key to be created.')
@allowed([
  ''
  'P-256'
  'P-256K'
  'P-384'
  'P-521'
])
param curveName string = ''

resource vault 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: vaultName
  location: location
  properties: {
    enableRbacAuthorization: true
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
    enablePurgeProtection: true
    enabledForDeployment
[… page excerpt shortened …]


### 1.8 Configure Key Vault settings

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Configure Key Vault settings Secure secrets and keys by using Azure Key Vault

**Verified source:** Use Azure Key Vault to protect secrets at production time — https://learn.microsoft.com/en-us/dotnet/architecture/microservices/secure-net-microservices-web-applications/azure-key-vault-protects-secrets

**Search evidence:**

# Use Azure Key Vault to protect secrets at production time
Tip
This content is an excerpt from the eBook, .NET Microservices Architecture for Containerized .NET Applications, available on [.NET Docs](https://learn.microsoft.com/en-us/dotnet/architecture/microservices) or as a free downloadable PDF that can be read offline.
![.NET Microservices Architecture for Containerized .NET Applications eBook cover thumbnail.](https://learn.microsoft.com/dotnet/architecture/microservices/media/cover-thumbnail.png)
Secrets stored as environment variables or stored by the Secret Manager tool are still stored locally and unencrypted on the machine. A more secure option for storing secrets is [Azure Key Vault](https://azure.microsoft.com/services/key-vault/), which provides a secure, central location for storing keys and secrets.
The **Azure.Extensions.AspNetCore.Configuration.Secrets** package allows an ASP.NET Core application to read configuration information from Azure Key Vault. To start using secrets from an Azure Key Vault, you follow these steps:
1. Register your application as an Azure AD
[… page excerpt shortened …]

**Fetched page evidence:**

# Use Azure Key Vault to protect secrets at production time

Tip

This content is an excerpt from the eBook, .NET Microservices Architecture for Containerized .NET Applications, available on [.NET Docs](/en-us/dotnet/architecture/microservices) or as a free downloadable PDF that can be read offline.

![.NET Microservices Architecture for Containerized .NET Applications eBook cover thumbnail.](../media/cover-thumbnail.png)

Secrets stored as environment variables or stored by the Secret Manager tool are still stored locally and unencrypted on the machine. A more secure option for storing secrets is [Azure Key Vault](https://azure.microsoft.com/services/key-vault/), which provides a secure, central location for storing keys and secrets.

The **Azure.Extensions.AspNetCore.Configuration.Secrets** package allows an ASP.NET Core application to read configuration information from Azure Key Vault. To start using secrets from an Azure Key Vault, you follow these steps:

1. Register your application as an Azure AD application. (Access to key vaults is managed by Azure AD.) This can be done through the Azure management portal.\

    Alternatively, if you want your application to authenticate using a certificate instead of a password or client secret, you can use the [New-AzADApplication](/en-us/powershell/module/az.resources/new-azadapplication) PowerShell cmdlet. The certificate that you register with Azure Key Vault needs only your public key. Your application will use the private key.
2. Give the registered application access to the key vault by creating a new service principal. You can do this using the following PowerShell commands:

    ```powershell
    $sp = New-AzADServicePrincipal -ApplicationId "<Application ID guid>"
    Set-AzKeyVaultAccessPolicy -VaultName "<VaultName>" -ServicePrincipalName $sp.ServicePrincipalNames[0] -PermissionsToSecrets all -ResourceGroupName "<KeyVault Resource Group>"
    ```
3. Include the key vault as a configuration source in your application by calling the AzureKeyVaultConfigurationExtensions.AddAzureKeyVault extension method when you create an [IConfigurationRoot](/en-us/dotnet/api/microsoft.extensions.configuration.iconfigurationroot) instance.

Note that calling `AddAzureKeyVault` requires the application ID that was registered and given access to the key vault in the previous steps. Or you can firstly
[… page excerpt shortened …]



**Additional MCP search:** Azure Key Vault soft delete purge protection overview

**Additional fetched source:** Azure Key Vault recovery management with soft delete and purge protection — https://learn.microsoft.com/en-us/azure/key-vault/general/key-vault-recovery

**Search evidence:**

# Azure Key Vault recovery management with soft delete and purge protection
## What are soft-delete and purge protection
[Soft delete](https://learn.microsoft.com/azure/key-vault/general/soft-delete-overview) and purge protection are two different key vault recovery features.
**Soft delete** is designed to prevent accidental deletion of your key vault and keys, secrets, and certificates stored inside key vault. Think of soft-delete like a recycle bin. When you delete a key vault or a key vault object, it remains recoverable for a user configurable retention period or a default of 90 days. Key vaults in the soft deleted state can also be **purged** (permanently deleted), allowing you to recreate key vaults and key vault objects with the same name. Both recovering and deleting key vaults and objects require elevated access policy permissions. **Once soft delete has been enabled, it cannot be disabled.**
It is important to note that **key vault names are globally unique**, so you aren't able to create a key vault with the same name as a key vault in the soft deleted state. Similarly, the names of keys, secrets, and certificates are unique within a key vault. You aren't able to create a secret, key, or certificate with the same name as another in the soft deleted state.
**Purge protection** is designed to prevent the deletion of your key vault, keys, secrets, and certificates by a malicious insider. Think of it as a recycle bin with a time based lock. You can recover items at any point during the configurable retention period. **You will not be able to permanently delete or pur

**Fetched page evidence:**

# Azure Key Vault recovery management with soft delete and purge protection

This article covers two recovery features of Azure Key Vault, soft delete and purge protection. This document provides an overview of these features, and shows you how to manage them through the Azure portal, Azure CLI, and Azure PowerShell.

Important

If a key vault does not have soft-delete protection enabled, deleting a key deletes it permanently. Customers are strongly encouraged to turn on soft delete enforcement for their vaults via [Azure Policy](../policy-reference).

## Recovery options overview

Azure Key Vault provides multiple options to ensure the availability and recoverability of your vault data:

- **Automatic redundancy and failover**: Key Vault automatically replicates data across regions and handles failover during outages - see [Azure Key Vault availability and redundancy](/en-us/azure/reliability/reliability-key-vault)
- **Soft delete and purge protection** (covered in this article): Prevents accidental or malicious deletion of your vault or vault objects
- **Manual backup and restore**: For individual secrets, keys, and certificates - see [Azure Key Vault backup](backup)

This article focuses on soft delete and purge protection features that help protect against accidental or malicious deletion.

## Prerequisites

- An Azure subscription - [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)
- [Azure PowerShell](/en-us/powershell/azure/install-azure-powershell).
- [Azure CLI](/en-us/cli/azure/install-azure-cli)
- A Key Vault - you can create one using [Azure portal](quick-create-portal)[Azure CLI](quick-create-cli), or [Azure PowerShell](quick-create-powershell)
- The user needs the following permissions (at subscription level) to perform operations on soft-deleted vaults:

    | Permission | Description |
    | --- | --- |
    | Microsoft.KeyVault/locations/deletedVaults/read | View the properties of a soft deleted key vault |
    | Microsoft.KeyVault/locations/deletedVaults/purge/action | Purge a soft deleted key vault |
    | Microsoft.KeyVault/locations/operationResults/read | To check purging state of vault |
    | [Key Vault Contributor](/en-us/azure/role-based-access-control/built-in-roles#key-vault-contributor) | To recover soft-deleted vault |

## What are soft-delete and purge protection

[Soft delete](soft-delete-overview) and purge protection are two different 

### 1.9 Configure access to Key Vault

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Configure access to Key Vault Secure secrets and keys by using Azure Key Vault

**Verified source:** Use Azure Key Vault to protect secrets at production time — https://learn.microsoft.com/en-us/dotnet/architecture/microservices/secure-net-microservices-web-applications/azure-key-vault-protects-secrets

**Search evidence:**

# Use Azure Key Vault to protect secrets at production time
Tip
This content is an excerpt from the eBook, .NET Microservices Architecture for Containerized .NET Applications, available on [.NET Docs](https://learn.microsoft.com/en-us/dotnet/architecture/microservices) or as a free downloadable PDF that can be read offline.
![.NET Microservices Architecture for Containerized .NET Applications eBook cover thumbnail.](https://learn.microsoft.com/dotnet/architecture/microservices/media/cover-thumbnail.png)
Secrets stored as environment variables or stored by the Secret Manager tool are still stored locally and unencrypted on the machine. A more secure option for storing secrets is [Azure Key Vault](https://azure.microsoft.com/services/key-vault/), which provides a secure, central location for storing keys and secrets.
The **Azure.Extensions.AspNetCore.Configuration.Secrets** package allows an ASP.NET Core application to read configuration information from Azure Key Vault. To start using secrets from an Azure Key Vault, you follow these steps:
1. Register your application as an Azure AD
[… page excerpt shortened …]

**Fetched page evidence:**

# Use Azure Key Vault to protect secrets at production time

Tip

This content is an excerpt from the eBook, .NET Microservices Architecture for Containerized .NET Applications, available on [.NET Docs](/en-us/dotnet/architecture/microservices) or as a free downloadable PDF that can be read offline.

![.NET Microservices Architecture for Containerized .NET Applications eBook cover thumbnail.](../media/cover-thumbnail.png)

Secrets stored as environment variables or stored by the Secret Manager tool are still stored locally and unencrypted on the machine. A more secure option for storing secrets is [Azure Key Vault](https://azure.microsoft.com/services/key-vault/), which provides a secure, central location for storing keys and secrets.

The **Azure.Extensions.AspNetCore.Configuration.Secrets** package allows an ASP.NET Core application to read configuration information from Azure Key Vault. To start using secrets from an Azure Key Vault, you follow these steps:

1. Register your application as an Azure AD application. (Access to key vaults is managed by Azure AD.) This can be done through the Azure management portal.\

    Alternatively, if you want your application to authenticate using a certificate instead of a password or client secret, you can use the [New-AzADApplication](/en-us/powershell/module/az.resources/new-azadapplication) PowerShell cmdlet. The certificate that you register with Azure Key Vault needs only your public key. Your application will use the private key.
2. Give the registered application access to the key vault by creating a new service principal. You can do this using the following PowerShell commands:

    ```powershell
    $sp = New-AzADServicePrincipal -ApplicationId "<Application ID guid>"
    Set-AzKeyVaultAccessPolicy -VaultName "<VaultName>" -ServicePrincipalName $sp.ServicePrincipalNames[0] -PermissionsToSecrets all -ResourceGroupName "<KeyVault Resource Group>"
    ```
3. Include the key vault as a configuration source in your application by calling the AzureKeyVaultConfigurationExtensions.AddAzureKeyVault extension method when you create an [IConfigurationRoot](/en-us/dotnet/api/microsoft.extensions.configuration.iconfigurationroot) instance.

Note that calling `AddAzureKeyVault` requires the application ID that was registered and given access to the key vault in the previous steps. Or you can firstly
[… page excerpt shortened …]



**Additional MCP search:** Azure Key Vault RBAC guide data plane assign role

**Additional fetched source:** Quickstart: Create an Azure key vault using Bicep — https://learn.microsoft.com/en-us/azure/key-vault/general/quick-create-bicep

**Search evidence:**

# Quickstart: Create an Azure key vault using Bicep
## Assign a Key Vault RBAC role
The key vault created by this Bicep file uses Azure RBAC for authorization. To create or read keys, secrets, or certificates through the data plane, you need to assign yourself an appropriate role. For example, to manage secrets, assign yourself the **Key Vault Secrets Officer** role:
### **CLI**
```azurecli
echo "Enter your key vault name:" &&
read keyVaultName &&
az role assignment create --role "Key Vault Secrets Officer" \
    --assignee-object-id $(az ad signed-in-user show --query id -o tsv) \
    --scope $(az keyvault show --name $keyVaultName --query id -o tsv)
```
### **PowerShell**
```azurepowershell
$keyVaultName = Read-Host -Prompt "Enter your key vault name"
$kvId = (Get-AzKeyVault -VaultName $keyVaultName).ResourceId
$userId = (Get-AzADUser -SignedIn).Id
New-AzRoleAssignment -ObjectId $userId -RoleDefinitionName "Key Vault Secrets Officer" -Scope $kvId
```
Note
For other built-in roles, see [Azure built-in roles for Key Vault data plane operations](https://learn.microsoft.com/azure/key-vault/general/rbac-guide#azure-built-in-roles-for-key-vault-data-plane-operations). Role assignments might take a minute or two to propagate.
## Review deployed resources
You can either use the Azure portal to check the key vault, or use the following Azure CLI or Azure PowerShell script:
### **CLI**
```azurecli
echo "Enter your key vault name:" &&
read keyVaultName &&
az keyvault show --name $keyVaultName
```
### **PowerShell**
```azurepowershell
$keyVaultName = Read-Host -Prompt "Enter your key

**Fetched page evidence:**

# Quickstart: Create an Azure key vault using Bicep

[Azure Key Vault](overview) is a cloud service that provides a secure store for secrets, such as keys, passwords, and certificates. This quickstart focuses on the process of deploying a Bicep file to create a key vault.

[Bicep](/en-us/azure/azure-resource-manager/bicep/overview) is a domain-specific language (DSL) that uses declarative syntax to deploy Azure resources. It provides concise syntax, reliable type safety, and support for code reuse. Bicep offers the best authoring experience for your infrastructure-as-code solutions in Azure.

## Prerequisites

- If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

## Review the Bicep file

The template used in this quickstart is from [Azure Quickstart Templates](/en-us/samples/azure/azure-quickstart-templates/key-vault-create/).

```bicep
@description('Specifies the name of the key vault.')
param keyVaultName string

@description('Specifies the Azure location where the key vault should be created.')
param location string = resourceGroup().location

@description('Specifies whether Azure Virtual Machines are permitted to retrieve certificates stored as secrets from the key vault.')
param enabledForDeployment bool = false

@description('Specifies whether Azure Disk Encryption is permitted to retrieve secrets from the vault and unwrap keys.')
param enabledForDiskEncryption bool = false

@description('Specifies whether Azure Resource Manager is permitted to retrieve secrets from the key vault.')
param enabledForTemplateDeployment bool = false

@description('Specifies the Azure Active Directory tenant ID that should be used for authenticating requests to the key vault. Get it by using Get-AzSubscription cmdlet.')
param tenantId string = subscription().tenantId

@description('Specifies whether the key vault is a standard vault or a premium vault.')
@allowed([
  'standard'
  'premium'
])
param skuName string = 'standard'

@description('Specifies the name of the secret that you want to create.')
param secretName string

@description('Specifies the value of the secret that you want to create.')
@secure()
param secretValue string

resource kv 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: keyVaultName
  location: location
  properties: {
    enabledForDeployment: enabledForDeployment
    enabledForDi


**Additional fetched source:** Assign a Key Vault RBAC role — https://learn.microsoft.com/en-us/azure/key-vault/secrets/quick-create-bicep

**Fetched page evidence:**

# Quickstart: Create an Azure key vault and a secret using Bicep

[Azure Key Vault](../general/overview) is a cloud service that provides a secure store for secrets, such as keys, passwords, certificates, and other secrets. This quickstart focuses on the process of deploying a Bicep file to create a key vault and a secret.

[Bicep](/en-us/azure/azure-resource-manager/bicep/overview) is a domain-specific language (DSL) that uses declarative syntax to deploy Azure resources. It provides concise syntax, reliable type safety, and support for code reuse. Bicep offers the best authoring experience for your infrastructure-as-code solutions in Azure.

## Prerequisites

- If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

## Review the Bicep file

The template used in this quickstart is from [Azure Quickstart Templates](/en-us/samples/azure/azure-quickstart-templates/key-vault-secret-create/).

```bicep
@description('Specifies the name of the key vault.')
param keyVaultName string

@description('Specifies the Azure location where the key vault should be created.')
param location string = resourceGroup().location

@description('Specifies whether Azure Virtual Machines are permitted to retrieve certificates stored as secrets from the key vault.')
param enabledForDeployment bool = false

@description('Specifies whether Azure Disk Encryption is permitted to retrieve secrets from the vault and unwrap keys.')
param enabledForDiskEncryption bool = false

@description('Specifies whether Azure Resource Manager is permitted to retrieve secrets from the key vault.')
param enabledForTemplateDeployment bool = false

@description('Specifies the Azure Active Directory tenant ID that should be used for authenticating requests to the key vault. Get it by using Get-AzSubscription cmdlet.')
param tenantId string = subscription().tenantId

@description('Specifies whether the key vault is a standard vault or a premium vault.')
@allowed([
  'standard'
  'premium'
])
param skuName string = 'standard'

@description('Specifies all secrets {"secretName":"","secretValue":""} wrapped in a secure object.')
@secure()
param secretsObject object

resource kv 'Microsoft.KeyVault/vaults@2023-07-01' = {
  name: keyVaultName
  location: location
  properties: {
    enabledForDeployment: enabledForDeployment
    enabledForTemplateDeployment: enabledForTemplateDeployment
    enabledForDiskEncryption: enabledForDiskEncryption
    enableRbacAuthorization: true
    tenantId: tenantId
    enableSoftDelete: true
    softDeleteRetentionInDays: 90
    enablePurgeProtection: true
    sku: {
      name: skuName
      family: 'A'
    }
    networkAcls: {
      defaultAction: 'Allow'
      bypass: 'AzureServices'
    }
  }
}

resource secrets 'Microsoft.KeyVault/vaults/secrets@2023-07-01' = [for secret in secretsObject.secrets: {
  name: secret.secretName
  parent: kv
  properties: {
    value: secret.secretValue
  }
}]

output location string = location
output name string = kv.name
output resourceGroupName string = resourceGroup().name
output resourceId string = kv.id
```

Two Azure resources are defined in the Bicep file:

- [**Microsoft.KeyVault/vaults**](/en-us/azure/templates/microsoft.keyvault/vaults): create an Azure key vault with Azure RBAC authorization enabled (`enableRbacAuthorization: 

### 1.10 Configure firewall settings on Key Vault

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Configure firewall settings on Key Vault Secure secrets and keys by using Azure Key Vault

**Verified source:** Configure network security for Azure Key Vault — https://learn.microsoft.com/en-us/azure/key-vault/general/network-security

**Search evidence:**

# Configure network security for Azure Key Vault
## Firewall settings
### **Portal**
1. Browse to your key vault in the Azure portal.
2. Select **Networking** in the left menu.
3. On the **Firewalls and virtual networks** tab, under **Exception**, select **Allow trusted Microsoft services to bypass this firewall**.
4. Select **Save**.
### **Azure CLI**
Use the Azure CLI [az keyvault update](https://learn.microsoft.com/en-us/cli/azure/keyvault#az-keyvault-update) command to allow trusted services to bypass the firewall.
```azurecli
az keyvault update --resource-group "myresourcegroup" --name "mykeyvault" --bypass AzureServices
```
### **PowerShell**
Use the Azure PowerShell [Update-AzKeyVaultNetworkRuleSet](https://learn.microsoft.com/en-us/powershell/module/az.keyvault/update-azkeyvaultnetworkruleset) cmdlet to allow trusted services to bypass the firewall.
```azurepowershell
Update-AzKeyVaultNetworkRuleSet -VaultName "mykeyvault" -Bypass AzureServices
```
### Key Vault firewall enabled (IPv4 addresses and ranges - static IPs)
If you would like to authorize a particular service to ac
[… page excerpt shortened …]

**Fetched page evidence:**

# Configure network security for Azure Key Vault

This article covers the different network security configurations for Azure Key Vault and provides step-by-step instructions to configure them. For security best practices, see [Secure your Azure Key Vault: Network security](secure-key-vault#network-security).

For more information about virtual network service endpoints, see [Virtual network service endpoints for Azure Key Vault](overview-vnet-service-endpoints).

## Firewall settings

This section covers the different ways that an Azure Key Vault firewall can be configured.

### Key Vault firewall disabled (default)

By default, when you create a new key vault, the Azure Key Vault firewall is disabled. All applications and Azure services can access the key vault and send requests to the key vault. This configuration doesn't mean that any user will be able to perform operations on your key vault. The key vault still restricts access to secrets, keys, and certificates stored in key vault by requiring Microsoft Entra authentication and access policy permissions. To understand key vault authentication in more detail, see [Authentication in Azure Key Vault](authentication). For more information, see [Access Azure Key Vault behind a firewall](access-behind-firewall).

### Key Vault firewall enabled (trusted services only)

When you enable the Key Vault Firewall, you are given an option to 'Allow Trusted Microsoft Services to bypass this firewall.' The trusted services list does not cover every single Azure service. For example, Azure DevOps isn't on the trusted services list. **This does not imply that services that do not appear on the trusted services list are not trusted or are insecure.** The trusted services list encompasses services where Microsoft controls all of the code that runs on the service. Since users can write custom code in Azure services such as Azure DevOps, Microsoft does not provide the option to create a blanket approval for the service. Furthermore, just because a service appears on the trusted service list, doesn't mean it is allowed for all scenarios.

To determine if a service you are trying to use is on the trusted service list, see [Virtual network service endpoints for Azure Key Vault](overview-vnet-service-endpoints#trusted-services). Services that aren't in that table are blocked by the firewall whether or not the
[… page excerpt shortened …]


### 1.11 Manage keys, secrets, and certificates

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Manage keys, secrets, and certificates Secure secrets and keys by using Azure Key Vault

**Verified source:** Quickstart: Set and retrieve a certificate from Azure Key Vault using the Azure portal — https://learn.microsoft.com/en-us/azure/key-vault/certificates/quick-create-portal

**Search evidence:**

# Quickstart: Set and retrieve a certificate from Azure Key Vault using the Azure portal
Azure Key Vault is a cloud service that provides a secure store for secrets. You can securely store keys, passwords, certificates, and other secrets. Azure key vaults may be created and managed through the Azure portal. In this quickstart, you create a key vault, then use it to store a certificate. For more information on Key Vault, review the [Overview](https://learn.microsoft.com/azure/key-vault/general/overview).
## Prerequisites
To access Azure Key Vault, you'll need an Azure subscription. If you don't already have a subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
All access to secrets takes place through Azure Key Vault. For this quickstart, create a key vault using the [Azure portal](https://learn.microsoft.com/azure/key-vault/general/quick-create-portal), [Azure CLI](https://learn.microsoft.com/azure/key-vault/general/quick-create-cli), or [Azure PowerShell](https://learn.microsoft.com/azure/key-vaul
[… page excerpt shortened …]

**Fetched page evidence:**

# Quickstart: Set and retrieve a certificate from Azure Key Vault using the Azure portal

Azure Key Vault is a cloud service that provides a secure store for secrets. You can securely store keys, passwords, certificates, and other secrets. Azure key vaults may be created and managed through the Azure portal. In this quickstart, you create a key vault, then use it to store a certificate. For more information on Key Vault, review the [Overview](../general/overview).

## Prerequisites

To access Azure Key Vault, you'll need an Azure subscription. If you don't already have a subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.

All access to secrets takes place through Azure Key Vault. For this quickstart, create a key vault using the [Azure portal](../general/quick-create-portal), [Azure CLI](../general/quick-create-cli), or [Azure PowerShell](../general/quick-create-powershell).

## Sign in to Azure

Sign in to the [Azure portal](https://portal.azure.com).

## Add a certificate to Key Vault

To add a certificate to the vault, you just need to take a couple of additional steps. In this case, you add a self-signed certificate that could be used by an application. The certificate is called **ExampleCertificate**.

Note

This quickstart creates a self-signed certificate for demonstration purposes. For production workloads, integrate Key Vault with a trusted certificate authority. See [Secure your Azure Key Vault certificates](/en-us/azure/key-vault/certificates/secure-certificates).

1. On the Key Vault properties pages, select **Certificates**.
2. Select **Generate/Import**.
3. On the **Create a certificate**screen choose the following values:
    - **Method of Certificate Creation**: Generate.
    - **Certificate Name**: ExampleCertificate.
    - **Subject**: CN=ExampleDomain
    - Leave the other values to their defaults. (By default, if you don't specify anything special in Advanced policy, it'll be usable as a client auth certificate.)
4. Select **Create**.

Once you receive the message that the certificate has been successfully created, you can select it on the list. You can then see some of the properties. If you select the current version, you can see the value you specified in the previous step.

![Certificate properties](../media/certifi
[… page excerpt shortened …]



**Supplemental fetched source:** Key Vault keys, secrets, and certificates — https://learn.microsoft.com/en-us/azure/key-vault/general/about-keys-secrets-certificates

**Fetched page evidence:**

# Azure Key Vault keys, secrets, and certificates overview

Azure Key Vault enables Microsoft Azure applications and users to store and use several types of secret and key data: keys, secrets, and certificates. Keys, secrets, and certificates are collectively referred to as "objects."

## Object identifiers

Key Vault uniquely identifies objects by using a case-insensitive identifier called the object identifier. No two objects in the system have the same identifier, regardless of geographic location. The identifier consists of a prefix that identifies the key vault, object type, user-provided object name, and an object version. Identifiers that don't include the object version are referred to as "base identifiers." Key Vault object identifiers are also valid URLs, but always compare them as case-insensitive strings.

For more information, see [Authentication, requests, and responses](authentication-requests-and-responses).

An object identifier has the following general format (depending on container type):

- **For Vaults**: `https://<vault-name>.vault.azure.net/<object-type>/<object-name>/<object-version>`
- **For Managed HSM pools**: `https://<hsm-name>.managedhsm.azure.net/<object-type>/<object-name>/<object-version>`

Note

See Object type support for types of objects supported by each container type.

Where:

| Element | Description |
| --- | --- |
| `vault-name` or `hsm-name` | The name for a key vault or a Managed HSM pool in the Microsoft Azure Key Vault service.Users select vault names and Managed HSM pool names, which are globally unique.Vault name and Managed HSM pool name must be a 3-24 character string, containing only 0-9, a-z, A-Z, and not consecutive -. |
| `object-type` | The type of the object, "keys", "secrets", or "certificates". |
| `object-name` | An `object-name` is a user provided name for and must be unique within a key vault. The name must be a 1-127 character string, containing only 0-9, a-z, A-Z, and -. |
| `object-version ` | An `object-version` is a system-generated, 32 character string identifier that is optionally used to address a unique version of an object. |

## DNS suffixes for object identifiers

The Azure Key Vault resource provider supports two resource types: vaults and managed HSMs. This table shows the DNS suffix used by the data-plane endpoint for vaults and managed HSMs in various cloud environments.

| Cloud environment | DNS suffix for vaults | DNS suffix for managed HSMs |
|

### 1.12 Scan for secrets by using Defender Cloud Security Posture Management (Defender CSPM)

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Scan for secrets by using Defender Cloud Security Posture Management (Defender CSPM) Secure secrets and keys by using Azure Key Vault

**Verified source:** Protect Azure Key Vault with Microsoft Defender for Cloud - Training — https://learn.microsoft.com/en-us/training/modules/defend-key-vault-defender-cloud/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Protect Azure Key Vault with Microsoft Defender for Cloud

- Module
- 6 Units

 Intermediate 

 Security Engineer 

 Azure Key Vault 

 Microsoft Defender for Cloud 

 Azure 

Protect Azure Key Vault with Microsoft Defender for Cloud. Use Defender CSPM agentless secret scanning to discover exposed credentials across virtual machines (VMs) and cloud deployments, enable Microsoft Defender for Key Vault to detect malicious access patterns, and respond effectively to Key Vault security alerts.

## Learning objectives

After completing this module, you're able to:

- Use Defender CSPM agentless scanning to discover secrets exposed on virtual machines and cloud deployments
- Enable Microsoft Defender for Key Vault and identify its threat detection capabilities
- Investigate and respond to Microsoft Defender for Key Vault security alerts

## Prerequisites

- Azure Key Vault deployed with access controls and diagnostic logging configured
- Microsoft Defender for Cloud enabled in yo
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Protect Azure Key Vault with Microsoft Defender for Cloud

- Module
- 6 Units

 Intermediate 

 Security Engineer 

 Azure Key Vault 

 Microsoft Defender for Cloud 

 Azure 

Protect Azure Key Vault with Microsoft Defender for Cloud. Use Defender CSPM agentless secret scanning to discover exposed credentials across virtual machines (VMs) and cloud deployments, enable Microsoft Defender for Key Vault to detect malicious access patterns, and respond effectively to Key Vault security alerts.

## Learning objectives

After completing this module, you're able to:

- Use Defender CSPM agentless scanning to discover secrets exposed on virtual machines and cloud deployments
- Enable Microsoft Defender for Key Vault and identify its threat detection capabilities
- Investigate and respond to Microsoft Defender for Key Vault security alerts

## Prerequisites

- Azure Key Vault deployed with access controls and diagnostic logging configured
- Microsoft Defender for Cloud enabled in your Azure subscription
- Understanding of Microsoft Defender for Cloud plans and security recommendations

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Scan for exposed secrets using Defender Cloud Security Posture Management (CSPM)](2-posture-management-secret-scanning)
- [Enable Microsoft Defender for Key Vault](3-enable-defender-key-vault)
- [Investigate and respond to Defender for Key Vault alerts](4-investigate-alerts)
- [Knowledge check](5-knowledge-check)
- [Summary](6-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start



**Additional MCP search:** Defender CSPM secret scanning exposed secrets

**Additional fetched source:** Protect Azure Key Vault with Microsoft Defender for Cloud - Training — https://learn.microsoft.com/en-us/training/modules/defend-key-vault-defender-cloud/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Protect Azure Key Vault with Microsoft Defender for Cloud

- Module
- 6 Units

 Intermediate 

 Security Engineer 

 Azure Key Vault 

 Microsoft Defender for Cloud 

 Azure 

Protect Azure Key Vault with Microsoft Defender for Cloud. Use Defender CSPM agentless secret scanning to discover exposed credentials across virtual machines (VMs) and cloud deployments, enable Microsoft Defender for Key Vault to detect malicious access patterns, and respond effectively to Key Vault security alerts.

## Learning objectives

After completing this module, you're able to:

- Use Defender CSPM agentless scanning to discover secrets exposed on virtual machines and cloud deployments
- Enable Microsoft Defender for Key Vault and identify its threat detection capabilities
- Investigate and respond to Microsoft Defender for Key Vault security alerts

## Prerequisites

- Azure Key Vault deployed with access controls and diagnostic logging configured
- Microsoft Defender for Cloud enabled in your Azure subscription
- Understanding of Microsoft Defender for Cloud plans and security recommendations

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](https://learn.microsoft.com/training/modules/defend-key-vault-defender-cloud/1-introduction)
- [Scan for exposed secrets using Defender Cloud Securit

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Protect Azure Key Vault with Microsoft Defender for Cloud

- Module
- 6 Units

 Intermediate 

 Security Engineer 

 Azure Key Vault 

 Microsoft Defender for Cloud 

 Azure 

Protect Azure Key Vault with Microsoft Defender for Cloud. Use Defender CSPM agentless secret scanning to discover exposed credentials across virtual machines (VMs) and cloud deployments, enable Microsoft Defender for Key Vault to detect malicious access patterns, and respond effectively to Key Vault security alerts.

## Learning objectives

After completing this module, you're able to:

- Use Defender CSPM agentless scanning to discover secrets exposed on virtual machines and cloud deployments
- Enable Microsoft Defender for Key Vault and identify its threat detection capabilities
- Investigate and respond to Microsoft Defender for Key Vault security alerts

## Prerequisites

- Azure Key Vault deployed with access controls and diagnostic logging configured
- Microsoft Defender for Cloud enabled in your Azure subscription
- Understanding of Microsoft Defender for Cloud plans and security recommendations

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Scan for exposed secrets using Defender Cloud Security Posture Management (CSPM)](2-posture-management-secret-scanning)
- [Enable Microsoft Defender for Key Vault](3-enable-defender-key-vault)
- [Investigate and respond to Defender for Key Vault alerts](4-investigate-alerts)
- [Knowledge check](5-knowledge-check)
- [Summary](6-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start


**Additional fetched source:** Protecting secrets in Defender for Cloud — https://learn.microsoft.com/en-us/azure/defender-for-cloud/secrets-scanning

**Fetched page evidence:**

# Protecting secrets in Defender for Cloud

Microsoft Defender for Cloud helps security teams to minimize the risk of attackers exploiting security secrets.

After gaining initial access, attackers try to move laterally across networks, accessing resources to exploit vulnerabilities and damage critical information systems.Lateral movement often involves credentials threats that typically exploit sensitive data such as exposed credentials and secrets such as passwords, keys, tokens, and connection strings to gain access to additional assets.

Secrets are often found across multicloud deployments in files, on VM disks, or on containers. Exposed secrets happen for a number of reasons:

- **Lack of awareness**: Organizations might not be aware of the risk and consequences of secrets exposure.
- **Lack of policy**: There might not be a clear company policy on handling and protecting secrets in code and configuration files.
- **Lack of discovery tools**: Tools might not be in place to detect and remediate secrets leaks.
- **Complexity and speed**: Complex environments that might include multiple cloud platforms, open-source software, and third-party code. Developers might use secrets to access and integrate resources and services, and store secrets in source code repositories for convenience and reuse. This can lead to accidental exposure of secrets in public or private repositories, or during data transfer or processing.
- **Trade-off between security and usability**: Organizations might keep secrets exposed in cloud environments for ease-of-use, to avoid the complexity and latency of encrypting and decrypting data at-rest and in-transit. This can compromise the security and privacy of data and credentials.

## Scanning types and plans

Defender for Cloud provides different types of secrets scanning.

| **Scanning type** | **Details** | **Plan support** |
| --- | --- | --- |
| **Machine scanning** | Agentless secrets scanning on multicloud VMs. | Defender for Cloud Security Posture Management (CSPM) plan, or Defender for Servers Plan 2. |
| **Cloud deployment resource scanning** | Agentless secrets scanning across multicloud infrastructure-as-code deployment resources. | Defender CSPM plan. |
| **Code repository scanning** | [Scanning to discover exposed secrets in Azure DevOps](defender-for-devops-introduction). | Defender CSPM plan. |

## Scanning permissions

To use secrets scanning, the following permissions are needed:

- Security Reader

    - Security Admin

        - Reader

            - Contributor

                - Owner

## Reviewing secrets findings

There are a number of methods available to identify and mitigate secrets issues. Not every method is supported for every secret.

- **Review secrets in the asset inventory**: The inventory shows the security state of resources connected to Defender for Cloud. From the inventory you can view the secrets discovered on a specific machine.
- **Review secrets recommendations**: When secrets are found on assets, a recommendation is triggered under the Remediate vulnerabilities security control on the Defender for Cloud Recommendations page. Recommendations are triggered as follows:
- **Review secrets with cloud security explorer**. Use cloud security explorer to query the cloud security graph for secrets insights. You can build your own queries, or use one of the built-in templates to query for VM secrets across your environment.
- **Review at

### 1.13 Implement Defender for Key Vault

**Skill group:** Secure secrets and keys by using Azure Key Vault

**Microsoft Docs Search query:** Microsoft Learn Implement Defender for Key Vault Secure secrets and keys by using Azure Key Vault

**Verified source:** Secure Azure Key Vault with defense in depth for the Cloud and AI Workloads - Training — https://learn.microsoft.com/en-us/training/paths/configure-key-vault-security/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Secure Azure Key Vault with defense in depth for the cloud and AI workloads

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure Key Vault](https://learn.microsoft.com/en-us/training/browse/?products=azure-key-vault&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)
- Role 

[Security Engineer](https://learn.microsoft.com/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](https://learn.microsoft.com/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](https://learn.microsoft.com/en-us/training/browse
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Secure Azure Key Vault with defense in depth for the cloud and AI workloads

- Learning Path
- 4 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure Key Vault](/en-us/training/browse/?products=azure-key-vault&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)

Implement a defense-in-depth security strategy for Azure Key Vault. In this learning path, you apply security-hardened vault configuration, enforce least-privilege access with just-in-time activation, manage the full lifecycle of keys, secrets, and certificates, and use Microsoft Defender for Cloud to detect exposed credentials and malicious access patterns targeting your vaults.

## Prerequisites

- Working knowledge of Azure Key Vault, including deploying and using a vault
- Understanding of Azure role-based access control (RBAC) and managed identities
- Familiarity with Microsoft Defender for Cloud at a foundational level

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

**Achievement Code**

Would you like to request an achievement code?

## Modules in this learning path

[![](/en-us/training/achievements/generic-badge.svg)](../../modules/configure-secure-key-vault/)

![](/en-us/training/achievements/generic-badge.svg)

[Configure and secure Azure Key Vault](../../modules/configure-secure-key-vault/)

Configure a security-hardened Azure Key Vault for enterprise workloads. Apply soft delete and purge protection, enforce least-privilege RBAC access with just-in-time activation, and secure the network perimeter using firewall rules and
[… page excerpt shortened …]



**Additional MCP search:** Microsoft Defender for Key Vault threat detection enable

**Additional fetched source:** Protect your key vaults with Defender for Key Vault — https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-key-vault-plan

**Search evidence:**

# Protect your key vaults with Defender for Key Vault
Azure Key Vault is a cloud service that safeguards encryption keys and secrets like certificates, connection strings, and passwords.
Enable Microsoft Defender for Key Vault for Azure-native, advanced threat protection for Azure Key Vault, providing an additional layer of security intelligence.
Learn more about [Microsoft Defender for Key Vault](https://learn.microsoft.com/azure/defender-for-cloud/defender-for-key-vault-introduction).
You can learn more about Defender for Key Vault's pricing on [the pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/). You can also [estimate costs with the Defender for Cloud cost calculator](https://learn.microsoft.com/azure/defender-for-cloud/cost-calculator).
## Prerequisites
1. You need a Microsoft Azure subscription. If you don't have an Azure subscription, you can [sign up for a free subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
2. You must [enable Microsoft Defender for Cloud](https://learn.microsoft.com/azure/defender-for-cloud/get-started#enable-defender-for-cloud-on-your-azure-subscription) on your Azure subscription.
## Enable the Key Vault plan
Microsoft Defender for Key Vault detects unusual and potentially harmful attempts to access or exploit Key Vault accounts. This layer of protection helps you address threats even if you're not a security expert, and without the need to manage third-party security monitoring systems.
**To enable Defender for Key Vault plan on your subscription**:
1. Sign in to t

**Fetched page evidence:**

# Protect your key vaults with Defender for Key Vault

Azure Key Vault is a cloud service that safeguards encryption keys and secrets like certificates, connection strings, and passwords.

Enable Microsoft Defender for Key Vault for Azure-native, advanced threat protection for Azure Key Vault, providing an additional layer of security intelligence.

Learn more about [Microsoft Defender for Key Vault](defender-for-key-vault-introduction).

You can learn more about Defender for Key Vault's pricing on [the pricing page](https://azure.microsoft.com/pricing/details/defender-for-cloud/). You can also [estimate costs with the Defender for Cloud cost calculator](cost-calculator).

## Prerequisites

- You need a Microsoft Azure subscription. If you don't have an Azure subscription, you can [sign up for a free subscription](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- You must [enable Microsoft Defender for Cloud](get-started#enable-defender-for-cloud-on-your-azure-subscription) on your Azure subscription.

## Enable the Key Vault plan

Microsoft Defender for Key Vault detects unusual and potentially harmful attempts to access or exploit Key Vault accounts. This layer of protection helps you address threats even if you're not a security expert, and without the need to manage third-party security monitoring systems.

**To enable Defender for Key Vault plan on your subscription**:

1. Sign in to the [Azure portal](https://portal.azure.com).
2. Search for and select **Microsoft Defender for Cloud**.
3. In the Defender for Cloud menu, select **Environment settings**.
4. Select the relevant subscription.
5. On the Defender plans page, toggle the Key Vault plan to **On**.

    [![Screenshot of the Defender for Cloud plans that shows where to enable the key vault plan toggle.](media/tutorial-enable-key-vault-plan/enable-key-vault.png)](media/tutorial-enable-key-vault-plan/enable-key-vault.png#lightbox)
6. Select **Save**.

## View your current coverage

Defender for Cloud provides access to [workbooks](custom-dashboards-azure-workbooks) through [Azure workbooks](/en-us/azure/azure-monitor/visualize/workbooks-overview). Workbooks are customizable reports that provide insights into your security posture.

The [coverage workbook](custom-dashboards-azure-workbooks#coverage-workbook) helps you understand your current coverage by showing which plans are enabled on your subscriptions and resources.

### 1.14 Implement and configure security controls by using Azure Policy, including built-in and custom policy definitions

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Implement and configure security controls by using Azure Policy, including built-in and custom policy definitions Implement governance to enforce security and regulatory compliance

**Verified source:** Secure your Azure App Configuration — https://learn.microsoft.com/en-us/azure/azure-app-configuration/secure-azure-app-configuration

**Search evidence:**

# Secure your Azure App Configuration
## Compliance and governance
Compliance and governance controls ensure App Configuration deployments meet regulatory requirements and organizational policies through proper configuration management and audit capabilities.
1. **Apply Azure Policy definitions**: Use Azure Policy to enforce security configurations and monitor compliance across App Configuration resources. Apply built-in policies for private link usage, access key restrictions, and encryption requirements. For more information, see [Azure Policy Regulatory Compliance controls for Azure App Configuration](https://learn.microsoft.com/en-us/azure/azure-app-configuration/security-controls-policy).
2. **Implement resource tagging**: Apply consistent resource tags to App Configuration stores for cost management, security monitoring, compliance tracking, and governance. Use tags to identify data classification, owner information, and regulatory requirements. For more information, see [Use tags to organize your Azure resources](https://learn.microsoft.com/en-us/azure/azure-resource-manager/m
[… page excerpt shortened …]

**Fetched page evidence:**

# Secure your Azure App Configuration

Azure App Configuration provides capabilities to centrally manage application settings and feature flags with point-in-time configuration snapshots. When deploying this service, it's important to follow security best practices to protect data, configurations, and infrastructure.

This article provides guidance on how to best secure your Azure App Configuration deployment.

The security recommendations in this article implement Zero Trust principles: "Verify explicitly", "Use least privilege access", and "Assume breach". For comprehensive Zero Trust guidance, see the [Zero Trust Guidance Center](/en-us/security/zero-trust/).

## Service-specific security

App Configuration provides unique security capabilities designed specifically for configuration management, feature flag operations, and application settings protection.

- **Implement safe deployment practices**: Use configuration snapshots and progressive deployment models to minimize the impact of configuration changes. Build and test snapshots before production deployment and maintain last-known-good configurations for rapid rollback. For more information, see [Azure App Configuration best practices](/en-us/azure/azure-app-configuration/howto-best-practices#building-applications-with-high-resiliency).
- **Separate secrets from configuration data**: Store secrets like connection strings, API keys, and certificates in Azure Key Vault and reference them from App Configuration rather than storing them directly. Key Vault provides hardware-level encryption, granular access policies, expiration management, and management operations such as certificate rotation. Use App Configuration for application settings, feature flags, and other configuration data that benefits from centralized management and point-in-time snapshots. For more information, see [Tutorial: Use Key Vault references in an ASP.NET Core app](/en-us/azure/azure-app-configuration/use-key-vault-references-dotnet-core).
- **Configure Azure Resource Manager authentication mode**: Set your App Configuration store's Azure Resource Manager authentication mode to **Pass-through** for automated deployments. This mode requires a combination of data plane and Azure Resource Manager management roles for data access, enables proper auditing attribution to deployment callers, and is essential for secure infra
[… page excerpt shortened …]



**Additional MCP search:** Azure Policy definition assignment deny audit effects overview

**Additional fetched source:** Azure Policy definitions effect basics — https://learn.microsoft.com/en-us/azure/governance/policy/concepts/effect-basics

**Search evidence:**

# Azure Policy definitions effect basics
## Order of evaluation
Azure Policy's first evaluation is for requests to create or update a resource. Azure Policy creates a list of all assignments that apply to the resource and then evaluates the resource against each definition. For a [Resource Manager mode](https://learn.microsoft.com/azure/governance/policy/concepts/definition-structure-basics#resource-manager-modes), Azure Policy processes several of the effects before handing the request to the appropriate Resource Provider. This order prevents unnecessary processing by a Resource Provider when a resource doesn't meet the designed governance controls of Azure Policy. With a [Resource Provider mode](https://learn.microsoft.com/azure/governance/policy/concepts/definition-structure-basics#resource-provider-modes), the Resource Provider manages the evaluation and outcome and reports the results back to Azure Policy.
1. `disabled` is checked first to determine whether the policy rule should be evaluated.
2. `append` and `modify` are then evaluated. Since either could alter the request, a change made might prevent an audit or deny effect from triggering. These effects are only available with a Resource Manager mode.
3. `deny` is then evaluated. By evaluating deny before audit, double logging of an undesired resource is prevented.
4. `audit` is evaluated.
5. `manual` is evaluated.
6. `auditIfNotExists` is evaluated.
7. `denyAction` is evaluated last.
After the Resource Provider returns a success code on a Resource Manager mode request, `auditIfNotExists` and `deployIfNotExists` eva

**Fetched page evidence:**

# Azure Policy definitions effect basics

Each policy definition in Azure Policy has a single `effect` in its `policyRule`. That `effect` determines what happens when the policy rule is evaluated to match. The effects behave differently if they are for a new resource, an updated resource, or an existing resource.

The following are the supported Azure Policy definition effects:

- [addToNetworkGroup](effect-add-to-network-group)
- [append](effect-append)
- [audit](effect-audit)
- [auditAction](effect-deny-action#auditaction)
- [auditIfNotExists](effect-audit-if-not-exists)
- [deny](effect-deny)
- [denyAction](effect-deny-action)
- [deployIfNotExists](effect-deploy-if-not-exists)
- [disabled](effect-disabled)
- [manual](effect-manual)
- [modify](effect-modify)
- [mutate](effect-mutate)

## Interchanging effects

Sometimes multiple effects can be valid for a given policy definition. Parameters are often used to specify allowed effect values (`allowedValues`) so that a single definition can be more versatile during assignment. However, it's important to note that not all effects are interchangeable. Resource properties and logic in the policy rule can determine whether a certain effect is considered valid to the policy definition. For example, policy definitions with effect `auditIfNotExists` require other details in the policy rule that aren't required for policies with effect `audit`. The effects also behave differently. `audit` policies assess a resource's compliance based on its own properties, while `auditIfNotExists` policies assess a resource's compliance based on a child or extension resource's properties.

The following list is some general guidance around interchangeable effects:

- `audit`, `deny`, and either `modify` or `append` are often interchangeable.
- `auditIfNotExists` and `deployIfNotExists` are often interchangeable.
- `manual` isn't interchangeable.
- `disabled` is interchangeable with any effect.

## Order of evaluation

Azure Policy's first evaluation is for requests to create or update a resource. Azure Policy creates a list of all assignments that apply to the resource and then evaluates the resource against each definition. For a [Resource Manager mode](definition-structure-basics#resource-manager-modes), Azure Policy processes several of the effects before handing the request to the appropriate Resource Provider. This order prevents unnecessary processing by a Resource Provider when a resource doesn'

### 1.15 Evaluate regulatory compliance by using Microsoft Defender for Cloud

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Evaluate regulatory compliance by using Microsoft Defender for Cloud Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]



**Additional MCP search:** Defender for Cloud regulatory compliance dashboard security standards

**Additional fetched source:** Regulatory compliance standards in Microsoft Defender for Cloud (azure-portal) — https://learn.microsoft.com/en-us/azure/defender-for-cloud/concept-regulatory-compliance-standards

**Search evidence:**

# Regulatory compliance standards in Microsoft Defender for Cloud (azure-portal)
## Azure portal
Microsoft Defender for Cloud streamlines the regulatory compliance process by helping you to identify issues that are preventing you from meeting a particular compliance standard, or achieving compliance certification.
Industry standards, regulatory standards, and benchmarks are represented in Defender for Cloud as [security standards](https://learn.microsoft.com/azure/defender-for-cloud/security-policy-concept), and appear in the **Regulatory compliance** dashboard.
## Compliance controls
Each security standard consists of multiple compliance controls, which are logical groups of related security recommendations. Defender for Cloud continually assesses the environment-in-scope against any compliance controls that can be automatically assessed. Based on assessments, it shows resources as being compliant or non-compliant with controls.
Note
It's important to note that if standards have compliance controls that can't be automatically assessed, Defender for Cloud isn't able to decide whether a resource complies with the control. In this case, the control will show as greyed out. In addition, if a subscription has no relevant resources to a specific standard, the standard won't be shown in the regulatory compliance dashboard at all, even if it assigned.
## View compliance standards
The **Regulatory compliance** dashboard provides an interactive overview of compliance state. [![Screenshot showing the regulatory compliance dashboard.](https://learn.microsoft.com/azure/defender-for-clo

**Fetched page evidence:**

# Regulatory compliance standards in Microsoft Defender for Cloud

::: zone pivot="azure-portal"

## Azure portal

Microsoft Defender for Cloud streamlines the regulatory compliance process by helping you to identify issues that are preventing you from meeting a particular compliance standard, or achieving compliance certification.

Industry standards, regulatory standards, and benchmarks are represented in Defender for Cloud as [security standards](security-policy-concept), and appear in the **Regulatory compliance** dashboard.

## Compliance controls

Each security standard consists of multiple compliance controls, which are logical groups of related security recommendations. Defender for Cloud continually assesses the environment-in-scope against any compliance controls that can be automatically assessed. Based on assessments, it shows resources as being compliant or non-compliant with controls.

Note

It's important to note that if standards have compliance controls that can't be automatically assessed, Defender for Cloud isn't able to decide whether a resource complies with the control. In this case, the control will show as greyed out. In addition, if a subscription has no relevant resources to a specific standard, the standard won't be shown in the regulatory compliance dashboard at all, even if it assigned.

## View compliance standards

The **Regulatory compliance** dashboard provides an interactive overview of compliance state. [![Screenshot showing the regulatory compliance dashboard.](media/concepts-regulatory-compliance-standards/compliance-standards.png)](media/concepts-regulatory-compliance-standards/compliance-standards.png#lightbox) In the dashboard you can:

- Get a summary of standards controls that have been passed.
- Get of summary of standards that have the lowest pass rate for resources.
- Review standards that are applied within the selected scope.
- Review assessments for compliance controls within each applied standard.
- Get a summary report for a specific standard.
- Manage compliance policies to see the standards assigned to a specific scope.
- Run a query to create a custom compliance report
- [Create a "compliance over time workbook"](custom-dashboards-azure-workbooks) to track compliance status over time.
- Download audit reports.
- Review compliance offerings for Microsoft and third-party audits.

## Compliance standard details

For each compliance standard you can view:

- Scope for the

### 1.16 Implement and configure security controls in Defender for Cloud, including security standards and recommendations

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Implement and configure security controls in Defender for Cloud, including security standards and recommendations Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]



**Additional MCP search:** Defender for Cloud security standards recommendations assessments

**Additional fetched source:** Security recommendations — https://learn.microsoft.com/en-us/azure/defender-for-cloud/security-recommendations

**Search evidence:**

# Security recommendations
Security recommendations in Microsoft Defender for Cloud contain actionable guidance that helps you secure your resources and improve your security posture. Each recommendation provides detailed steps to address specific security issues identified in your cloud environments.
Security recommendations are generated based on continuous assessment of your resources against security policies and compliance standards. They provide clear remediation steps, prioritization based on risk, and guidance to help you strengthen your defenses against potential threats.
## What are risk factors?
Defender for Cloud uses the context of an environment, including the resource's configuration, network connections, and security posture, to assess the risk of potential security problems. By using this context, it identifies the most significant security risks and distinguishes them from less risky problems. The recommendations are sorted based on their risk level.
This risk assessment engine considers important risk factors, such as:
1. **Internet exposure**: Whether resources are accessible from the internet
2. **Data sensitivity**: The presence of sensitive or confidential data
3. **Lateral movement**: Potential for bad actors to move between resources
4. **Attack paths**: Whether the security problem is part of potential attack scenarios
## Understanding risk prioritization
Microsoft Defender for Cloud proactively utilizes a dynamic engine that assesses the risks in your environment. It takes into account the potential for exploitation and the potential business impa

**Fetched page evidence:**

# Security recommendations

Security recommendations in Microsoft Defender for Cloud contain actionable guidance that helps you secure your resources and improve your security posture. Each recommendation provides detailed steps to address specific security issues identified in your cloud environments.

Security recommendations are generated based on continuous assessment of your resources against security policies and compliance standards. They provide clear remediation steps, prioritization based on risk, and guidance to help you strengthen your defenses against potential threats.

## What are risk factors?

Defender for Cloud uses the context of an environment, including the resource's configuration, network connections, and security posture, to assess the risk of potential security problems. By using this context, it identifies the most significant security risks and distinguishes them from less risky problems. The recommendations are sorted based on their risk level.

This risk assessment engine considers important risk factors, such as:

- **Internet exposure**: Whether resources are accessible from the internet
- **Data sensitivity**: The presence of sensitive or confidential data
- **Lateral movement**: Potential for bad actors to move between resources
- **Attack paths**: Whether the security problem is part of potential attack scenarios

## Understanding risk prioritization

Microsoft Defender for Cloud proactively utilizes a dynamic engine that assesses the risks in your environment. It takes into account the potential for exploitation and the potential business impact to your organization. The engine prioritizes security recommendations based on the risk factors of each resource. The context of the environment, including the resource's configuration, network connections, and security posture, determines these risk factors.

When Defender for Cloud performs a risk assessment of your security problems, the engine identifies the most significant security risks and distinguishes them from less risky problems. The engine sorts the recommendations based on their risk level. You can address the security problems that pose immediate threats with the greatest potential of being exploited in your environment.

Learn more about [risk prioritization](risk-prioritization).

## Risk levels and calculation

Defender for Cloud uses a context-aware risk-prioritization engine to calculate the risk level of each security recommendation.

### 1.17 Implement resource locks

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Implement resource locks Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]



**Additional MCP search:** Azure resource locks can not delete read only management data plane

**Additional fetched source:** Lock your Azure resources to protect your infrastructure — https://learn.microsoft.com/en-us/azure/azure-resource-manager/management/lock-resources

**Search evidence:**

# Lock your Azure resources to protect your infrastructure
As an administrator, you can lock an Azure subscription, resource group, or resource to protect them from accidental user deletions and modifications. The lock overrides any user permissions.
You can set locks that prevent either deletions or modifications. In the portal, these locks are called **Delete** and **Read-only**. In the command line, these locks are called **CanNotDelete** and **ReadOnly**.
1. **CanNotDelete** means authorized users can read and modify a resource, but they can't delete it.
2. **ReadOnly** means authorized users can read a resource, but they can't delete or update it. Applying this lock is similar to restricting all authorized users to the permissions that the **Reader** role provides.
Unlike with role-based access control (RBAC), you use management locks to apply a restriction across all users and roles. To learn about setting permissions for users and roles, see [Azure RBAC](https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-portal).

**Fetched page evidence:**

# Lock your Azure resources to protect your infrastructure

As an administrator, you can lock an Azure subscription, resource group, or resource to protect them from accidental user deletions and modifications. The lock overrides any user permissions.

You can set locks that prevent either deletions or modifications. In the portal, these locks are called **Delete** and **Read-only**. In the command line, these locks are called **CanNotDelete** and **ReadOnly**.

- **CanNotDelete** means authorized users can read and modify a resource, but they can't delete it.
- **ReadOnly** means authorized users can read a resource, but they can't delete or update it. Applying this lock is similar to restricting all authorized users to the permissions that the **Reader** role provides.

Unlike with role-based access control (RBAC), you use management locks to apply a restriction across all users and roles. To learn about setting permissions for users and roles, see [Azure RBAC](/en-us/azure/role-based-access-control/role-assignments-portal).

## Lock inheritance

When you apply a lock at a parent scope, all resources within that scope inherit the same lock. Even resources you add later inherit the same parent lock. The most restrictive lock in the inheritance chain takes precedence.

[Extension resources](extension-resource-types) inherit locks from the resource to which they're applied. For example, Microsoft.Insights/diagnosticSettings is an extension resource type. If you apply a diagnostic setting to a storage blob and lock the storage account, you can't delete the diagnostic setting. This inheritance makes sense because the full resource ID of the diagnostic setting is:

```json
/subscriptions/{sub-id}/resourceGroups/{rg-name}/providers/Microsoft.Storage/storageAccounts/{storage-name}/blobServices/default/providers/microsoft.insights/diagnosticSettings/{setting-name}"
```

The resource ID of the locked resource must match the following format:

```json
/subscriptions/{sub-id}/resourceGroups/{rg-name}/providers/Microsoft.Storage/storageAccounts/{storage-name}
```

If you have a **Delete** lock on a resource and attempt to delete its resource group, the feature blocks the whole delete operation. Even if the resource group or other resources in the resource group are unlocked, the deletion doesn't happen. A partial deletion isn't possible.

When you [cancel an Azure subscription](../../cost-management-billing/manage/cancel-azure-subscriptio

### 1.18 Manage Azure built-in role assignments

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Manage Azure built-in role assignments Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]



**Additional MCP search:** Azure RBAC role assignment security principal role definition scope

**Additional fetched source:** What is Azure role-based access control (Azure RBAC)? — https://learn.microsoft.com/en-us/azure/role-based-access-control/overview

**Search evidence:**

# What is Azure role-based access control (Azure RBAC)?
## How Azure RBAC works
The way you control access to resources using Azure RBAC is to assign Azure roles. This is a key concept to understand – it's how permissions are enforced. A role assignment consists of three elements: security principal, role definition, and scope.
### Security principal
A *security principal* is an object that represents a user, group, service principal, or managed identity that is requesting access to Azure resources. You can assign a role to any of these security principals.
![Diagram showing the security principal types for a role assignment.](https://learn.microsoft.com/azure/role-based-access-control/media/shared/rbac-security-principal.png)
### Role definition
A *role definition* is a collection of permissions. It's typically just called a *role*. A role definition lists the actions that can be performed, such as read, write, and delete. Roles can be high-level, like owner, or specific, like virtual machine reader.
![Diagram showing role definition example for a role assignment](https://learn.microsoft.com/azure/role-based-access-control/media/shared/rbac-role-definition.png)
Azure includes several [built-in roles](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles) that you can use. For example, the [Virtual Machine Contributor](https://learn.microsoft.com/azure/role-based-access-control/built-in-roles#virtual-machine-contributor) role allows a user to create and manage virtual machines. If the built-in roles don't meet the specific needs of your organization, yo

**Fetched page evidence:**

# What is Azure role-based access control (Azure RBAC)?

Access management for cloud resources is a critical function for any organization that is using the cloud. Azure role-based access control (Azure RBAC) helps you manage who has access to Azure resources, what they can do with those resources, and what areas they have access to.

Azure RBAC is an authorization system built on [Azure Resource Manager](../azure-resource-manager/management/overview) that provides fine-grained access management to Azure resources.

This video provides a quick overview of Azure RBAC.

## What can I do with Azure RBAC?

Here are some examples of what you can do with Azure RBAC:

- Allow one user to manage virtual machines in a subscription and another user to manage virtual networks
- Allow a DBA group to manage SQL databases in a subscription
- Allow a user to manage all resources in a resource group, such as virtual machines, websites, and subnets
- Allow an application to access all resources in a resource group

## How Azure RBAC works

The way you control access to resources using Azure RBAC is to assign Azure roles. This is a key concept to understand – it's how permissions are enforced. A role assignment consists of three elements: security principal, role definition, and scope.

### Security principal

A *security principal* is an object that represents a user, group, service principal, or managed identity that is requesting access to Azure resources. You can assign a role to any of these security principals.

![Diagram showing the security principal types for a role assignment.](media/shared/rbac-security-principal.png)

### Role definition

A *role definition* is a collection of permissions. It's typically just called a *role*. A role definition lists the actions that can be performed, such as read, write, and delete. Roles can be high-level, like owner, or specific, like virtual machine reader.

![Diagram showing role definition example for a role assignment](media/shared/rbac-role-definition.png)

Azure includes several [built-in roles](built-in-roles) that you can use. For example, the [Virtual Machine Contributor](built-in-roles#virtual-machine-contributor) role allows a user to create and manage virtual machines. If the built-in roles don't meet the specific needs of your organization, you can create your own [Azure custom roles](custom-roles).

This video provides a quick overview of built-in roles and custom roles.

Azur

### 1.19 Manage custom roles, including Azure roles and Microsoft Entra roles

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Manage custom roles, including Azure roles and Microsoft Entra roles Implement governance to enforce security and regulatory compliance

**Verified source:** Manage and Right-Size RBAC Role Assignments for Least Privilege - Training — https://learn.microsoft.com/en-us/training/modules/manage-right-size-rbac-role-assignments/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-badge.svg)

# Manage and right-size RBAC role assignments for least privilege

- Module
- 6 Units

 Intermediate 

 Advanced 

 Security Engineer 

 Microsoft Entra ID 

 Microsoft Defender for Cloud 

 Azure 

Implement least-privilege access governance across Azure and Microsoft Entra ID. Assign built-in roles at appropriate scope, create custom roles for Azure resources and Microsoft Entra directory operations. Then identify and remediate overprivileged access using Microsoft Entra access reviews and Defender for Cloud Security Posture Management (CSPM) identity insights.

## Learning objectives

After completing this module, you can:

- Assign built-in Azure roles at the appropriate scope using least-privilege principles
- Create custom Azure roles and Microsoft Entra roles for operations that built-in roles don't cover at the right permission level
- Identify overprivileged role assignments and remediate them using Defender for Cloud CSPM, Cloud Infrastructure Entitlement Management (C
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-badge.svg)

# Manage and right-size RBAC role assignments for least privilege

- Module
- 6 Units

 Intermediate 

 Advanced 

 Security Engineer 

 Microsoft Entra ID 

 Microsoft Defender for Cloud 

 Azure 

Implement least-privilege access governance across Azure and Microsoft Entra ID. Assign built-in roles at appropriate scope, create custom roles for Azure resources and Microsoft Entra directory operations. Then identify and remediate overprivileged access using Microsoft Entra access reviews and Defender for Cloud Security Posture Management (CSPM) identity insights.

## Learning objectives

After completing this module, you can:

- Assign built-in Azure roles at the appropriate scope using least-privilege principles
- Create custom Azure roles and Microsoft Entra roles for operations that built-in roles don't cover at the right permission level
- Identify overprivileged role assignments and remediate them using Defender for Cloud CSPM, Cloud Infrastructure Entitlement Management (CIEM), and Microsoft Entra access reviews

## Prerequisites

- Familiarity with Microsoft Entra ID concepts including users, groups, and directory roles
- Understanding of Azure role-based access control (RBAC), including role assignments and the Azure scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center
- Familiarity with Zero Trust security principles including least privilege

## Get started with Azure

Choose the Azure account that's right for you. Pay as you go or try Azure free for up to 30 days. [Sign up.](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- [Introduction](1-introduction)
- [Assign and manage Azure built-in roles](2-assign-manage-azure-built-in-roles)
- [Create custom Azure roles and Microsoft Entra roles](3-create-custom-azure-entra-roles)
- [Evaluate and remediate overprivileged access](4-evaluate-remediate-overprivileged-access)
- [Knowledge check](5-knowledge-check)
- [Summary](6-summary)

Take the module assessment

 Module Assessment Results

Assess your understanding of this module. Sign in and answer all questions correctly to earn a pass designation on your profile.

Start



**Additional MCP search:** Azure RBAC custom roles Microsoft Entra roles custom role comparison

**Additional fetched source:** Azure roles, Microsoft Entra roles, and classic subscription administrator roles — https://learn.microsoft.com/en-us/azure/role-based-access-control/rbac-and-directory-admin-roles

**Search evidence:**

# Azure roles, Microsoft Entra roles, and classic subscription administrator roles
## Differences between Azure roles and Microsoft Entra roles
At a high level, Azure roles control permissions to manage Azure resources, while Microsoft Entra roles control permissions to manage Microsoft Entra resources. The following table compares some of the differences.
| Azure roles | Microsoft Entra roles| 
|  --- | ---  |
| Manage access to Azure resources | Manage access to Microsoft Entra resources |
| Supports custom roles | Supports custom roles |
| Scope can be specified at multiple levels (management group, subscription, resource group, resource) | [Scope](https://learn.microsoft.com/azure/active-directory/roles/custom-overview#scope) can be specified at the tenant level (organization-wide), administrative unit, or on an individual object (for example, a specific application) |
| Role information can be accessed in Azure portal, Azure CLI, Azure PowerShell, Azure Resource Manager templates, REST API | Role information can be accessed in the Azure portal, Microsoft Entra admin center, Microsoft 365 admin center, Microsoft Graph, Microsoft Graph PowerShell |

### Do Azure roles and Microsoft Entra roles overlap?
By default, Azure roles and Microsoft Entra roles don't span Azure and Microsoft Entra ID. However, if a Global Administrator elevates their access by choosing the **Access management for Azure resources** switch in the Azure portal, the Global Administrator will be granted the [User Access Administrator](https://learn.microsoft.com/azure/role-based-access-control/built-in

**Fetched page evidence:**

# Azure roles, Microsoft Entra roles, and classic subscription administrator roles

If you're new to Azure, you may find it a little challenging to understand all the different roles in Azure. This article helps explain the following roles and when you would use each:

- Azure roles
- Microsoft Entra roles
- Classic subscription administrator roles

## How the roles are related

To better understand roles in Azure, it helps to know some of the history. When Azure was initially released, access to resources was managed with just three administrator roles: Account Administrator, Service Administrator, and Co-Administrator. Later, Azure role-based access control (Azure RBAC) was added. Azure RBAC is a newer authorization system that provides fine-grained access management to Azure resources. Azure RBAC includes many built-in roles, can be assigned at different scopes, and allows you to create your own custom roles. To manage resources in Microsoft Entra ID, such as users, groups, and domains, there are several Microsoft Entra roles.

The following diagram is a high-level view of how the Azure roles, Microsoft Entra roles, and classic subscription administrator roles are related.

[![Diagram of the different roles in Azure.](media/rbac-and-directory-admin-roles/rbac-admin-roles.png)](media/rbac-and-directory-admin-roles/rbac-admin-roles.png#lightbox)

## Azure roles

[Azure RBAC](overview) is an authorization system built on [Azure Resource Manager](../azure-resource-manager/management/overview) that provides fine-grained access management to Azure resources, such as compute and storage. Azure RBAC includes over 100 built-in roles. There are five fundamental Azure roles. The first three apply to all resource types:

| Azure role | Permissions | Notes |
| --- | --- | --- |
| [Owner](built-in-roles#owner) | - Grants full access to manage all resources<br>- Assign roles in Azure RBAC | The Service Administrator and Co-Administrators are assigned the Owner role at the subscription scopeApplies to all resource types. |
| [Contributor](built-in-roles#contributor) | - Grants full access to manage all resources<br>- Can't assign roles in Azure RBAC<br>- Can't manage assignments in Azure Blueprints or share image galleries | Applies to all resource types. |
| [Reader](built-in-roles#reader) | - View Azure resources | Applies to all resource types. |
| [Role Based Access Control Administrator](built-in-roles#role-based-access-control-administrat

### 1.20 Evaluate and remediate overprivileged access assignments by using Azure role-based access control (RBAC)

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Evaluate and remediate overprivileged access assignments by using Azure role-based access control (RBAC) Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]



**Additional MCP search:** Azure RBAC remove role assignments least privilege inherited

**Additional fetched source:** Troubleshoot Azure RBAC limits — https://learn.microsoft.com/en-us/azure/role-based-access-control/troubleshoot-limits

**Search evidence:**

# Troubleshoot Azure RBAC limits
## Symptom - No more role assignments can be created
4. Use **Scopes** to get the list of the scopes for the same role and same principal.
5. Determine which scope is required for the role assignment. The other role assignments can be removed.
 You should follow [best practices of least privilege](https://learn.microsoft.com/azure/role-based-access-control/best-practices#only-grant-the-access-users-need) when determining which role assignments can be removed. The role assignment at the higher scope might be granting more access to the principal than what is needed. In that case, you should remove the role assignment with the higher scope. For example, a user might not need a Virtual Machine Contributor role assignment at subscription scope when a Virtual Machine Contributor role assignment at a lower resource group scope grants the required access.
6. Get the principal name from the principal ID.
6.1. To use Azure portal, see [Add or update a user's profile information and settings](https://learn.microsoft.com/azure/active-directory/fundamentals/how-to-manage-user-profile-info).
6.2. To use PowerShell, see [Get-MgUser](https://learn.microsoft.com/en-us/powershell/module/microsoft.graph.users/get-mguser?branch=main).
6.3. To use Azure CLI, see [az ad user show](https://learn.microsoft.com/en-us/cli/azure/ad/user?branch=main#az-ad-user-show).
7. Open the **Access control (IAM)** page at the scope for a role assignment you want to remove.
8. Select the **Role assignments** tab.
9. To filter the role assignments, select the **Role** filter and t

**Fetched page evidence:**

# Troubleshoot Azure RBAC limits

This article describes some common solutions when you exceed the limits in Azure role-based access control (Azure RBAC).

## Prerequisites

- [Reader](built-in-roles#reader) role to run Azure Resource Graph queries.
- [Role Based Access Control Administrator](built-in-roles#role-based-access-control-administrator) role to add or remove role assignments.
- [User Access Administrator](built-in-roles#user-access-administrator) role to add role assignments, remove role assignments, or delete custom roles.
- [Groups Administrator](../active-directory/roles/permissions-reference#groups-administrator) or [User Administrator](../active-directory/roles/permissions-reference#user-administrator) role to create groups.

Note

The queries used in this article only return role assignments or custom roles that you have permissions to read. For example, if you only have permissions to read role assignments at resource group scope, role assignments at subscription scope aren't returned.

## Symptom - No more role assignments can be created

When you try to assign a role, you get the following error message:

`No more role assignments can be created (code: RoleAssignmentLimitExceeded)`

### Cause

Azure supports up to **5000** role assignments per subscription. This limit includes role assignments at the subscription, resource group, and resource scopes, but not at the management group scope. [Eligible role assignments](/en-us/azure/role-based-access-control/role-assignments-portal#step-6-select-assignment-type) and role assignments scheduled in the future do not count towards this limit. You should try to reduce the number of role assignments in the subscription.

Note

The **5000** role assignments limit per subscription is fixed and cannot be increased.

To get the number of role assignments, you can view the [chart on the Access control (IAM) page](/en-us/azure/role-based-access-control/role-assignments-list-portal#list-number-of-role-assignments) in the Azure portal. You can also use the following Azure PowerShell commands:

```azurepowershell
$scope = "/subscriptions/<subscriptionId>"
$ras = Get-AzRoleAssignment -Scope $scope | Where-Object {$_.scope.StartsWith($scope)}
$ras.Count
```

### Solution 1 - Replace principal-based role assignments with group-based role assignments

To reduce the number of role assignments in the subscription, add principals (users, service principals, and managed iden


**Additional fetched source:** Remove Azure role assignments — https://learn.microsoft.com/en-us/azure/role-based-access-control/role-assignments-remove

**Fetched page evidence:**

# Remove Azure role assignments

[Azure role-based access control (Azure RBAC)](overview) is the authorization system you use to manage access to Azure resources. To remove access from an Azure resource, you remove a role assignment. This article describes how to remove roles assignments using the Azure portal, Azure PowerShell, Azure CLI, and REST API.

## Prerequisites

To remove role assignments, you must have:

- `Microsoft.Authorization/roleAssignments/delete` permissions, such as [Role Based Access Control Administrator](built-in-roles#role-based-access-control-administrator)

For the REST API, you must use the following version:

- `2015-07-01` or later

For more information, see [API versions of Azure RBAC REST APIs](/en-us/rest/api/authorization/versions).

## Azure portal

1. Open **Access control (IAM)** at a scope, such as management group, subscription, resource group, or resource, where you want to remove access.
2. Click the **Role assignments** tab to view all the role assignments at this scope.
3. In the list of role assignments, add a checkmark next to the security principal with the role assignment you want to remove.

    [![Screenshot of role assignment selected to be removed.](media/role-assignments-remove/rg-role-assignments-select.png)](media/role-assignments-remove/rg-role-assignments-select.png#lightbox)

    If you want to remove an [Owner](built-in-roles/privileged#owner) role assignment that was automatically assigned as part of the classic administrator retirement, the role assignment has the following description. For more information, see [Automatic assignment to Owner role](classic-administrators#automatic-assignment-to-owner-role).

    - description: `The Classic Admin role was converted to an Azure Owner role on behalf of the user due to Classic Admin retirement`
4. Click **Remove**.

    [![Screenshot of remove role assignment message.](media/shared/remove-role-assignment.png)](media/shared/remove-role-assignment.png#lightbox)
5. In the remove role assignment message that appears, click **Yes**.

    If you see a message that inherited role assignments cannot be removed, you are trying to remove a role assignment at a child scope. You should open Access control (IAM) at the scope where the role was assigned and try again. A quick way to open Access control (IAM) at the correct scope is to look at the **Scope** column and click the link next to **(Inherited)**.

    [![Screenshot of remove role assignment message for inherited role assignments.](media/role-assignments-remove/remove-role-assignment-inherited.png)](media/role-assignments-remove/remove-role-assignment-inherited.png#lightbox)

## Azure PowerShell

In Azure PowerShell, you remove a role assignment by using [Remove-AzRoleAssignment](/en-us/powershell/module/az.resources/remove-azroleassignment).

The following example removes the [Virtual Machine Contributor](built-in-roles#virtual-machine-contributor) role assignment from the *patlong@contoso.com* user on the *pharma-sales* resource group:

```azurepowershell
PS C:\> Remove-AzRoleAssignment -SignInName patlong@contoso.com `
-RoleDefinitionName "Virtual Machine Contributor" `
-ResourceGroupName pharma-sales
```

Removes the [Reader](built-in-roles#reader) role from the *Ann Mack Team* group with ID 22222222-2222-2222-2222-222222222222 at a subscription scope.

```azurepowershell
PS C:\> Remove-AzRoleAssignment -ObjectId 22222222-2222-2222-2

### 1.21 Configure security controls for backup protection by using Azure Backup security features

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Configure security controls for backup protection by using Azure Backup security features Implement governance to enforce security and regulatory compliance

**Verified source:** Backup and Recovery — https://learn.microsoft.com/en-us/security/benchmark/azure/mcsb-v2-backup-recovery

**Search evidence:**

# Backup and Recovery
## BR-2: Protect backup and recovery data
3. **Configure audit logging:** Enable [Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/) logging for all backup operations tracking backup creation, deletion, restore, and configuration changes for security monitoring and compliance.
4. **Establish alert rules:** Create [Azure Monitor](https://learn.microsoft.com/en-us/azure/azure-monitor/) alerts for critical backup events including backup failures, unauthorized restore operations, retention policy changes, and soft delete disablement.
### BR-2.2: Encrypt backup data
Unencrypted backups expose sensitive organizational data to unauthorized access through compromised storage, lost backup media, or malicious insiders with infrastructure permissions who lack legitimate business access to production data. Encryption transforms backup data from readable information into cryptographically protected ciphertext, ensuring confidentiality even when storage controls fail. Customer-managed encryption keys provide additional protection against cloud provider com
[… page excerpt shortened …]

**Fetched page evidence:**

# Backup and Recovery

Note

This article contains recommended guidance and is not intended to serve as a certification standard, compliance attestation, or statement of required controls. The content was last reviewed on December 1, 2025, and might not reflect the latest developments in backup, recovery, and business continuity practices.

Backup and Recovery ensures data and configuration resilience for resources through systematic backup operations, protection of backup data, continuous monitoring, and regular recovery testing. Effective backup and recovery capabilities enable organizations to recover from data loss incidents, ransomware attacks, accidental deletions, and regional disasters while meeting regulatory requirements and business continuity objectives.

Without comprehensive backup and recovery capabilities:

- **Permanent data loss:** Unprotected resources face irreversible data loss from ransomware, accidental deletion, malicious insiders, or infrastructure failures compromising business operations.
- **Extended downtime:** Inability to recover critical workloads within acceptable timeframes disrupts business operations, revenue generation, and customer service delivery.
- **Ransomware impact:** Lack of protected backups forces organizations to pay ransom demands or accept permanent data loss when ransomware encrypts production data.
- **Compliance violations:** Failure to maintain recoverable backups creates regulatory audit failures, financial penalties, and potential sanctions.
- **Recovery uncertainty:** Untested backups may be incomplete, corrupted, or incompatible with recovery requirements when needed during actual disasters.
- **Regional disaster vulnerability:** Single-region backup storage creates complete data loss risk when primary and backup data reside in the same affected region.

Here are the three core pillars of the Backup and Recovery security domain.

**Backup automation and coverage:** Implement automated backup for all business-critical resources with appropriate frequency and retention ensuring comprehensive protection without manual intervention. Enforce backup policies at scale through governance frameworks preventing coverage gaps.

Related controls:

- BR-1: Ensure regular automated backups
- BR-3: Monitor backups

**Backup data protection:** Secure backup data and operations against unauth
[… page excerpt shortened …]



**Additional MCP search:** Azure Backup soft delete security protect backup data

**Additional fetched source:** Securing your Microsoft Azure Backups — https://learn.microsoft.com/en-us/community/content/securing-backups-with-azure

**Search evidence:**

# Securing your Microsoft Azure Backups
## Soft Delete
While immutability can protect you from losing data indefinitely and making sure your data is protected from any tampering attempts, being able to restore recently deleted snapshots can help make sure that your recent snapshots can be restored, working well as an operational safeguard, with or without immutability.
Azure Backup *(Recovery Services Vaults and Backup Vaults)* contains enhanced soft delete functionality.
1. To enable Soft Delete, navigate to your **[Recovery Services vault](https://portal.azure.com/#view/HubsExtension/BrowseResource/resourceType/Microsoft.RecoveryServices%2Fvaults)**
2. Select **Properties**
3. Select **Security Settings**
4. Click **Update**
5. Select **Enable soft delete for Cloud workloads**.
6. Adjust **retention period***(i.e., when the backup item can be restored, the minimum is 14 days to a maximum of 180 days)*.
7. Click **Update**
![Enable Soft Delete](https://learn.microsoft.com/community/content/media/securing-backups-with-azure/enable-softdelete_rsv.png)

Selecting Enable Always-on soft delete is a permanent setting to ensure that soft delete is always enabled and cannot be turned off for that particular Recovery Services or Backup Vault. To recover an item using soft delete, navigate to the backup item within your Recovery Services vault and select Undelete.


**Fetched page evidence:**

# Securing your Microsoft Azure Backups

**Principal author**: [Luke Murray](/en-us/users/lukemurraynz/?WT.mc_id=AZ-MVP-5004796)

So, you have enabled your Azure Virtual Machine or Azure File Share backups using Azure Backup services and see your first Backup job run… great!

**Protecting your workloads and their backups doesn't stop there.**

Backups are vital to the continuity of your workloads, whether recovering from a malware attack, reverting recent changes as part of a Change Control, or storing your data for legal requirements – having backups of your data can be essential to the continued running of your services, so you want to protect them as much as possible.

Over the last few years, as security concerns have grown across a plethora of platforms and services, Microsoft Backup as a product hasn't stood still, with numerous features such as:

- [The transition of the Backup alerts](/en-us/azure/backup/move-to-azure-monitor-alerts?WT.mc_id=AZ-MVP-5004796#supported-alerting-solutions) from Classic to Azure Monitor allows you to take advantage of action groups, email/SMS notifications, Azure Mobile app notifications and automation on failed backups or if someone deletes a backup job.
- Support for Azure Virtual Machines, running [Premium SSD v2](https://azure.microsoft.com/updates/premium-ssd-v2-backup-support/?WT.mc_id=AZ-MVP-5004796), with v2 Premium SSD offering the next level of storage performance early on.
- Azure Backup support for [Confidential Virtual Machines](/en-us/azure/confidential-computing/overview?WT.mc_id=AZ-MVP-5004796) using Customer Managed Keys
- [SAP HANA system replication](/en-us/azure/backup/sap-hana-database-with-hana-system-replication-backup?WT.mc_id=AZ-MVP-5004796) backup support on Azure Virtual Machines
- Greater visibility with [Azure Backup Reports](/en-us/azure/backup/configure-reports?tabs=backup-vaults&amp;WT.mc_id=AZ-MVP-5004796) lets you see your backup compliance visually.

This is just a list of SOME of the recent changes over the past few months at the time this article was written; as always, you can review the Azure updates page for the latest updates, but hopefully, this gives you a taste that the environment that is securing and storing your backups doesn't stand still.

So let us go on a journey to protect our backups from malicious attacks and ourselves!

Let's take a look at the following:

- Immutable vault
- Soft delete
- Resource Guard
- Enhanced policy
- Intelligent Ti


**Additional fetched source:** Soft delete for Azure Backup — https://learn.microsoft.com/en-us/azure/backup/secure-by-default

**Fetched page evidence:**

# Secure by default with soft delete for Azure Backup

You can use the *secure by default* feature with soft delete for Azure Backup to recover your backup data after it's deleted. This feature is useful when:

- You accidentally deleted backup data and you need it back.
- Ransomware or bad actors maliciously deleted backup data.

Azure Backup enforces soft delete by default for Recovery Services vaults and Backup vaults in all Azure public regions. Soft delete helps you recover from accidental or malicious deletions.

## Supported scenarios

- In Azure public regions, you can't disable soft delete from the Azure portal. This enforcement ensures reliable recovery from any accidental or malicious deletions.
- With secure by default, soft delete is also applied at the vault level. When a vault is deleted, it automatically transitions into a soft-deleted state. You can then recover the vault if necessary.

## Supported regions

Secure by default with soft delete is available in the following regions:

| Vault type | Availability type | Regions |
| --- | --- | --- |
| Recovery Services vault | Generally available | All Azure public regions |
| Backup vault | Generally available | All Azure public regions |

In these regions, you can't disable soft delete for either vault type.

## What's soft delete?

Soft delete delays permanent deletion of backup data and vaults and gives you an opportunity to recover data after deletion. This deleted data is retained for the specified soft-delete retention period. The retention period is 14 days by default. You can extend it up to 180 days.

If you need data after it's deleted (that is, while the data is in soft-deleted state), you can restore it. This action returns the data to a **Stop protection with retain data** state. You can then use the data to perform other restore operations, or you can resume backups for this instance.

The following diagram shows the flow of a backup item (or a backup instance) that's deleted.

[![Diagram that shows the flow of a backup item or a backup instance that's deleted.](media/secure-by-default/backup-item-delete-flow.png)](media/secure-by-default/backup-item-delete-flow.png#lightbox)

The key benefits of soft delete are:

- **Secure by default**: In Azure public regions, Azure Backup enforces soft delete for vaults, backup items, and supported recovery points. This built-in protection against accidental or malicious deletion gives vaults and backup items a **Good** security level by default.

    Note

    For client and API behavior in Azure public regions, see API considerations for soft delete.
- **Data recoverability**: Azure Backup keeps your data recoverable for up to 14 days by default at no extra cost. You don't need to take any action to configure a secure-by-default state for your backup data.
- **Configurable soft-delete retention**: You can specify the retention duration for deleted backup data to remain in a soft-deleted state. The duration can range from 14 to 180 days. By default, the retention duration is set to 14 days for the vault. You can extend it as required.

    You don't incur additional costs for 14 days. However, you're charged for any period beyond 14 days.
- **Soft delete for vaults**: You can move vaults with soft-deleted items into a soft-deleted state. If necessary, you can recover soft-deleted vaults within the configured retention period. Also during the retention period, you can create a

### 1.22 Implement and configure security controls by using infrastructure as code

**Skill group:** Implement governance to enforce security and regulatory compliance

**Microsoft Docs Search query:** Microsoft Learn Implement and configure security controls by using infrastructure as code Implement governance to enforce security and regulatory compliance

**Verified source:** Enforce Security Governance and Regulatory Compliance - Training — https://learn.microsoft.com/en-us/training/paths/security-governance-compliance/

**Search evidence:**

![](https://learn.microsoft.com/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](https://learn.microsoft.com/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](https://learn.microsoft.com/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](https://learn.microsoft.com/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](https://learn.microsoft.com/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](https://learn.microsoft.com/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](https://learn.microsoft.com/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](https://learn.microsoft.com/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role
[… page excerpt shortened …]

**Fetched page evidence:**

![](/en-us/training/achievements/generic-trophy.svg)

# Enforce security governance and regulatory compliance

- Learning Path
- 6 Modules

## At a glance

- Level 

[Intermediate](/en-us/training/browse/?levels=intermediate&amp;resource_type=learning%20path)[Advanced](/en-us/training/browse/?levels=advanced&amp;resource_type=learning%20path)
- Skill 

&nbsp;
- Product 

[Azure](/en-us/training/browse/?products=azure&amp;resource_type=learning%20path)[Microsoft Defender for Cloud](/en-us/training/browse/?products=defender-for-cloud&amp;resource_type=learning%20path)[Azure Policy](/en-us/training/browse/?products=azure-policy&amp;resource_type=learning%20path)[Microsoft Entra ID](/en-us/training/browse/?products=entra-id&amp;resource_type=learning%20path)[Azure Backup](/en-us/training/browse/?products=azure-backup&amp;resource_type=learning%20path)
- Role 

[Security Engineer](/en-us/training/browse/?roles=security-engineer&amp;resource_type=learning%20path)
- Subject 

[Security](/en-us/training/browse/?subjects=security&amp;resource_type=learning%20path)[Cloud security](/en-us/training/browse/?subjects=cloud-security&amp;resource_type=learning%20path)[Compliance](/en-us/training/browse/?subjects=compliance&amp;resource_type=learning%20path)[Identity and access](/en-us/training/browse/?subjects=identity-access&amp;resource_type=learning%20path)[DevOps](/en-us/training/browse/?subjects=devops&amp;resource_type=learning%20path)

Enforce security governance and regulatory compliance across Azure environments. Configure Azure Policy and resource locks to block noncompliant deployments. Then manage security standards and remediate recommendations in Defender for Cloud, evaluate regulatory compliance posture, govern RBAC role assignments at scale, protect backup data against ransomware and deletion, and embed security controls into Bicep pipelines before resources reach production.

## Prerequisites

- Working knowledge of Azure administration at the AZ-104 level, including resource management, role assignments, and virtual network concepts
- Familiarity with Microsoft Defender for Cloud at a foundational level
- Understanding of Azure role-based access control (RBAC) including role assignments and scope hierarchy
- Basic experience navigating the Azure portal and Microsoft Entra admin center

## Get started with Azure

Choose t
[… page excerpt shortened …]

**Additional MCP search:** Azure Policy assignment Bicep template resource group

**Additional fetched source:** Quickstart: Create a policy assignment to identify non-compliant resources by using a Bicep file — https://learn.microsoft.com/en-us/azure/governance/policy/assign-policy-bicep

**Search evidence:**

# Quickstart: Create a policy assignment to identify non-compliant resources by using a Bicep file
## Deploy the Bicep file
### **PowerShell**
```azurepowershell
$rg = Get-AzResourceGroup -Name '<resourceGroupName>'

$deployparms = @{
Name = 'PolicyDeployment'
ResourceGroupName = $rg.ResourceGroupName
TemplateFile = 'policy-assignment.bicep'
}

New-AzResourceGroupDeployment @deployparms
```
The `$rg` variable stores properties for the resource group. The `$deployparms` variable uses [splatting](https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.core/about/about_splatting) to create parameter values and improve readability. The `New-AzResourceGroupDeployment` command uses the parameter values defined in the `$deployparms` variable.
1. `Name` is the deployment name displayed in the output and in Azure for the resource group's deployments.
2. `ResourceGroupName` uses the `$rg.ResourceGroupName` property to get the name of your resource group where the policy is assigned.
3. `TemplateFile` specifies the Bicep file's name and location on your local computer.
### **Azure CLI**
```azurecli
rgname=$(az group show --resource-group <resourceGroupName> --query name --output tsv)

az deployment group create \
  --name PolicyDeployment \
  --resource-group $rgname \
  --template-file policy-assignment.bicep
```
The `rgname` variable uses an expression to get your resource group's name used in the deployment command.
1. `name` is the deployment name displayed in the output and in Azure for the resource group's deployments.
2. `resource-group` is the name of your res

**Fetched page evidence:**

# Quickstart: Create a policy assignment to identify non-compliant resources by using a Bicep file

In this quickstart, you use a Bicep file to create a policy assignment that validates resource's compliance with an Azure policy. The policy is assigned to a resource group and audits virtual machines that don't use managed disks. After you create the policy assignment, you identify non-compliant virtual machines.

[Bicep](/en-us/azure/azure-resource-manager/bicep/overview) is a domain-specific language (DSL) that uses declarative syntax to deploy Azure resources. It provides concise syntax, reliable type safety, and support for code reuse. Bicep offers the best authoring experience for your infrastructure-as-code solutions in Azure.

When assigning a built-in policy or initiative definition, it's optional to reference a version. Policy assignments of built-in definitions default to the latest version and automatically inherit minor version changes unless otherwise specified.

## Prerequisites

- If you don't have an Azure account, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) before you begin.
- [Bicep](../../azure-resource-manager/bicep/install).
- [Azure PowerShell](/en-us/powershell/azure/install-azure-powershell) or [Azure CLI](/en-us/cli/azure/install-azure-cli).
- [Visual Studio Code](https://code.visualstudio.com/) and the [Bicep extension for Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=ms-azuretools.vscode-bicep).
- `Microsoft.PolicyInsights` must be [registered](../../azure-resource-manager/management/resource-providers-and-types) in your Azure subscription. To register a resource provider, you must have permission to register resource providers. That permission is included in the Contributor and Owner roles.
- A resource group with at least one virtual machine that doesn't use managed disks.

## Review the Bicep file

The Bicep file creates a policy assignment for a resource group scope and assigns the built-in policy definition [Audit VMs that do not use managed disks](https://github.com/Azure/azure-policy/blob/master/built-in-policies/policyDefinitions/Compute/VMRequireManagedDisk_Audit.json).

Create the following Bicep file as *policy-assignment.bicep*.

1. Open Visual Studio Code and select **File** &gt; **New Text File**.
2. Copy and paste the Bicep file into Visual Studio Code.
3. Select **File** &gt; **Save** and use the filena

