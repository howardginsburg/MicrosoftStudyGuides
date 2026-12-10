# Domain 6 research — INCOMPLETE

Only the objectives below have been researched; all other blueprint objectives remain outstanding.

## 6.1.7 Implement Windows Local Administrator Password Solution

Windows LAPS rotates and backs up local administrator passwords, reducing the risk of a shared password enabling lateral movement.

- A device joined only to AD DS can back up to AD DS; a device joined only to Microsoft Entra ID can back up to Entra ID.
- A hybrid-joined device can use either destination, but not both simultaneously.
- Windows LAPS can also manage the Directory Services Restore Mode password on AD DS domain controllers.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/laps/laps-overview


## 6.1.1 Configure and manage exploit protection

Exploit protection applies system-wide and application-specific mitigations against exploit techniques.

- Some mitigations offer audit mode to assess compatibility without enforcing the mitigation.
- Mitigation settings can be exported to XML and deployed with Group Policy.

Sources:
- https://learn.microsoft.com/en-us/defender-endpoint/enable-exploit-protection

## 6.1.2 Configure and manage Application Control for Windows

App Control for Business restricts the code that can run according to policy.

- Audit mode records untrusted code while allowing it to run; enforcement mode blocks it.
- OSConfig can deploy Windows Server 2025 App Control policies and maintain them against drift.

Sources:
- https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-how-to-configure-app-control-for-business

## 6.1.3 Configure and manage Credential Guard

Credential Guard uses virtualization-based security to isolate selected authentication secrets from the operating system.

- It protects secrets including NTLM hashes and Kerberos ticket-granting tickets.
- Windows Server 2025 can enable it by default on qualifying domain-joined non-domain-controller systems.

Sources:
- https://learn.microsoft.com/en-us/windows/security/identity-protection/credential-guard/

## 6.1.4 Configure Microsoft Defender SmartScreen

Microsoft Defender SmartScreen evaluates reputation and helps warn about phishing sites and potentially malicious downloaded files.

- SmartScreen can check site and application reputation and present warnings.
- It does not protect against malicious files on internal locations such as SMB network shares.

Sources:
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/virus-and-threat-protection/microsoft-defender-smartscreen/

## 6.1.5 Implement operating system security by using Group Policies

Domain Group Policy centrally applies security and other settings to users and computers within the applicable scope.

- A GPO has an Active Directory container and a template in SYSVOL.
- Links to sites, domains, and organizational units determine where GPOs can apply.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/group-policy/group-policy-overview

## 6.1.6 Manage Windows Server security baseline by using OSConfig

OSConfig uses predefined scenarios to apply and maintain security configuration on Windows Server.

- Windows Server 2025 scenarios include role-aware security baselines and App Control for Business.
- Drift control can detect and correct deviations from the desired state.

Sources:
- https://learn.microsoft.com/en-us/windows-server/security/osconfig/osconfig-overview

## 6.1.8 Configure and manage Defender for Servers

Microsoft Defender for Servers offers threat protection and security recommendations for supported servers in hybrid and cloud environments.

- On-premises machines can be onboarded as Arc-enabled servers for full Defender for Servers functionality.
- Plans and deployment scopes differ; review support, permissions, and costs before enabling coverage.

Sources:
- https://learn.microsoft.com/en-us/azure/defender-for-cloud/tutorial-enable-servers-plan

## 6.1.9 Manage Windows Firewall, including connection security rules

Windows Firewall controls network traffic by profile and rules; connection security rules can use IPsec to secure communications.

- Windows Firewall supports domain, private, and public profiles.
- IPsec and firewall rules have different roles: IPsec establishes connection security, while firewall rules control permitted traffic.

Sources:
- https://learn.microsoft.com/en-us/windows/security/operating-system-security/network-security/windows-firewall/configure-with-command-line

## 6.2.1 Configure password policies

Fine-grained password policies enable different password and lockout settings for users within one AD DS domain.

- Fine-grained policies apply to users and global security groups.
- Administrators can inspect the resultant password settings for a user to determine the effective fine-grained policy.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/get-started/adac/fine-grained-password-policies

## 6.2.2 Implement Microsoft Entra Password Protection for AD DS

Microsoft Entra Password Protection checks proposed AD DS passwords against global and tenant-specific banned-password lists.

- A domain controller agent validates password changes on the DC where it is installed; a proxy obtains policy from Microsoft Entra ID.
- For consistent enforcement, deploy the DC agent to all domain controllers in the domain.

Sources:
- https://learn.microsoft.com/en-us/entra/identity/authentication/concept-password-ban-bad-on-premises

## 6.2.3 Manage protected users

The Protected Users security group applies additional credential protections to eligible user accounts.

- Domain-side protections include restrictions on NTLM, DES or RC4 Kerberos preauthentication, and delegation.
- Kerberos AES support and the required domain functional level are prerequisites for full protections.
- Test privileged accounts before adding them; service and computer accounts should not be added.

Sources:
- https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group

## 6.2.4 Harden domain controllers

Domain controller hardening reduces the attack surface of systems that hold and authenticate directory identities.

- Limit installed software and server roles to those required for the domain controller.
- Keep operating systems updated and apply tested security baselines and audit policies.
- Protect administrative credentials, backups, and physical or virtualization-host access.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface

## 6.2.5 Restrict access to domain controllers

Domain controller access should be limited to necessary users, management paths, services, and network flows.

- Use separate privileged accounts and controlled administrative workstations for sensitive administration.
- Apply least-privilege rights and restrict interactive and remote logon according to operational needs.
- Restrict network access while retaining required AD, DNS, authentication, and replication paths.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface

## 6.2.6 Configure security options for user accounts

Account options and policy can reduce credential exposure while preserving the access each user needs.

- Separate routine and privileged identities and grant only necessary group memberships.
- The sensitive-and-cannot-be-delegated account option prevents delegation of that account's credentials through Kerberos delegation.
- Disable or remove unused accounts using an approved lifecycle and protect emergency accounts.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface

## 6.2.7 Configure security options for built-in administrative groups

Built-in privileged groups grant powerful rights and should be tightly controlled and monitored.

- Review membership of Domain Admins, Enterprise Admins, and built-in Administrators against actual duties.
- AdminSDHolder protects permissions on designated privileged accounts and groups; inherited OU delegation may not apply to protected objects.
- Use narrowly delegated groups for routine tasks rather than broad privileged membership.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface

## 6.2.8 Manage AD delegation

AD delegation assigns selected directory permissions to principals over a defined scope.

- Delegation can target an OU and a specific task such as resetting passwords or managing group membership.
- Use groups rather than individual assignments where practical and review effective permissions.
- Protected accounts and groups can have permissions governed separately by AdminSDHolder.

Sources:
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/plan/security-best-practices/reducing-the-active-directory-attack-surface
- https://learn.microsoft.com/en-us/windows-server/identity/ad-ds/manage/delegation-control-wizard

## 6.2.9 Manage authentication protocols and methods for AD DS

AD DS authentication commonly uses Kerberos, with NTLM still relevant to some legacy scenarios.

- Kerberos uses a Key Distribution Center and tickets; service principal names identify service instances.
- NTLM compatibility needs should be assessed and audited before restrictions are enforced.
- Protected Users impose stronger restrictions, including requiring Kerberos AES rather than NTLM.

Sources:
- https://learn.microsoft.com/en-us/windows-server/security/kerberos/kerberos-authentication-overview
- https://learn.microsoft.com/en-us/windows-server/security/credentials-protection-and-management/protected-users-security-group
