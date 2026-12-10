# Microsoft Learn code-sample search evidence

## Azure Policy Bicep policy definition assignment

- description: Defines a Bicep template that creates an Azure Policy assignment at the resource group scope to audit virtual machines that do not use managed disks, using parameters for assignment name, policy definition ID, and display name.
language: bicep

  Source: https://learn.microsoft.com/azure/governance/policy/assign-policy-bicep#review-the-bicep-file
  Snippet:

```bicep
param policyAssignmentName string = 'audit-vm-managed-disks'
param policyDefinitionID string = '/providers/Microsoft.Authorization/policyDefinitions/06a78e20-9358-41c9-923c-fb736d382a4d'
param policyDisplayName string = 'Audit VM managed disks'

resource assignment 'Microsoft.Authorization/policyAssignments@2023-04-01' = {
  name: policyAssignmentName
  scope: resourceGroup()
  properties: {
    policyDefinitionId: policyDefinitionID
    description: 'Policy assignment to resource group scope created with Bicep file'
    displayName: policyDisplayName
    nonComplianceMessages: [
      {
        message: 'Virtual machines should use managed disks'
      }
    ]
  }
}

output assignmentId string = assignment.id
```

- description: Defines a Bicep template to assign an Azure Policy that restricts AI model deployments to specific approved models in a resource group, specifying allowed model publishers and asset IDs.
language: bicep

  Source: https://learn.microsoft.com/azure/foundry-classic/how-to/built-in-policy-model-deployment#enable-the-policy
  Snippet:

```bicep
targetScope = 'resourceGroup'
    
    param policyAssignmentName string = 'allowed-models-assignment'
    param allowedModelPublishers array = []
    param allowedAssetIds array = [
      'azureml://registries/azure-openai/models/gpt-35-turbo/versions/3'
    ]
    
    // Policy Definition ID for "[Preview]: Azure Machine Learning Deployments should only use approved Registry Models"
    var policyDefinitionId = '/providers/Microsoft.Authorization/policyDefinitions/12e5dd16-d201-47ff-849b-8454061c293d'
    
    resource policyAssignment 'Microsoft.Authorization/policyAssignments@2024-04-01' = {
      name: policyAssignmentName
      properties: {
        policyDefinitionId: policyDefinitionId
        parameters: {
          allowedModelPublishers: {
            value: allowedModelPublishers
          }
          allowedAssetIds: {
            value: allowedAssetIds
          }
        }
        displayName: 'Allow specific AI models'
        description: 'This policy assignment restricts AI model deployments to the specified list.'
      }
    }
```

- description: Defines an Azure Resource Manager template in JSON format that assigns an existing policy definition to a subscription, including parameters for policy definition ID, name, and parameters.
language: json

  Source: https://learn.microsoft.com/azure/azure-resource-manager/templates/deploy-to-subscription#azure-policy
  Snippet:

```json
{
  "$schema": "https://schema.management.azure.com/schemas/2018-05-01/subscriptionDeploymentTemplate.json#",
  "contentVersion": "1.0.0.0",
  "parameters": {
    "policyDefinitionID": {
      "type": "string"
    },
    "policyName": {
      "type": "string"
    },
    "policyParameters": {
      "type": "object",
      "defaultValue": {}
    }
  },
  "variables": {},
  "resources": [
    {
      "type": "Microsoft.Authorization/policyAssignments",
      "apiVersion": "2025-03-01",
      "name": "[parameters('policyName')]",
      "properties": {
        "scope": "[subscription().id]",
        "policyDefinitionId": "[parameters('policyDefinitionID')]",
        "parameters": "[parameters('policyParameters')]"
      }
    }
  ]
}
```

## Azure role assignment Bicep built-in role principal scope

- description: Assigns a built-in role (Owner, Contributor, or Reader) to a principal at the subscription scope using the Microsoft.Authorization/roleAssignments resource type in Bicep.
language: bicep

  Source: https://learn.microsoft.com/azure/azure-resource-manager/bicep/scope-extension-resources#apply-at-deployment-scope
  Snippet:

```bicep
targetScope = 'subscription'

@description('The principal to assign the role to')
param principalId string

@allowed([
  'Owner'
  'Contributor'
  'Reader'
])
@description('Built-in role to assign')
param builtInRoleType string

var role = {
  Owner: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/8e3af657-a8ff-443c-a75c-2fe8c4bcb635'
  Contributor: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/b24988ac-6180-42a0-ab88-20f7382dd24c'
  Reader: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/acdd72a7-3385-48ef-bd42-f606fba81ae7'
}

resource roleAssignSub 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(subscription().id, principalId, role[builtInRoleType])
  properties: {
    roleDefinitionId: role[builtInRoleType]
    principalId: principalId
  }
}
```

- description: Defines a Bicep template that creates a storage account and assigns a built-in role to a principal on that storage account using an extension resource with the scope property.
language: bicep

  Source: https://learn.microsoft.com/azure/azure-resource-manager/bicep/scope-extension-resources#apply-to-resource
  Snippet:

```bicep
@description('The principal to assign the role to')
param principalId string

@allowed([
  'Owner'
  'Contributor'
  'Reader'
])
@description('Built-in role to assign')
param builtInRoleType string

param location string = resourceGroup().location

var role = {
  Owner: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/8e3af657-a8ff-443c-a75c-2fe8c4bcb635'
  Contributor: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/b24988ac-6180-42a0-ab88-20f7382dd24c'
  Reader: '/subscriptions/${subscription().subscriptionId}/providers/Microsoft.Authorization/roleDefinitions/acdd72a7-3385-48ef-bd42-f606fba81ae7'
}
var uniqueStorageName = 'storage${uniqueString(resourceGroup().id)}'

resource demoStorageAcct 'Microsoft.Storage/storageAccounts@2025-06-01' = {
  name: uniqueStorageName
  location: location
  sku: {
    name: 'Standard_LRS'
  }
  kind: 'Storage'
  properties: {}
}

resource roleAssignStorage 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: guid(demoStorageAcct.id, principalId, role[builtInRoleType])
  properties: {
    roleDefinitionId: role[builtInRoleType]
    principalId: principalId
  }
  scope: demoStorageAcct
}
```

- description: Defines an existing built-in Contributor role definition resource and creates a role assignment scoped to the resource group, assigning the Contributor role to a service principal using Bicep.
language: bicep

  Source: https://learn.microsoft.com/azure/azure-resource-manager/bicep/scenarios-rbac#role-assignments
  Snippet:

```bicep
param principalId string

@description('This is the built-in Contributor role. See https://learn.microsoft.com/azure/role-based-access-control/built-in-roles#contributor')
resource contributorRoleDefinition 'Microsoft.Authorization/roleDefinitions@2022-04-01' existing = {
  scope: subscription()
  name: 'b24988ac-6180-42a0-ab88-20f7382dd24c'
}

resource roleAssignment 'Microsoft.Authorization/roleAssignments@2022-04-01' = {
  name: getRoleAssignmentName({
    scope: resourceGroup().id
    principalId: principalId
    roleDefinitionId: contributorRoleDefinition.id
  })
  properties: {
    roleDefinitionId: contributorRoleDefinition.id
    principalId: principalId
    principalType: 'ServicePrincipal'
  }
}
```

## Microsoft Sentinel KQL SecurityEvent query

- description: This KQL snippet defines variables for wait time and lookback, filters SecurityEvent logs for two event types within specified time windows, projects relevant fields, joins the two event sets on TargetUserName, filters joined events within the lookback window, and projects detailed correlation results, demonstrating time window correlation.
language: kusto

  Source: https://learn.microsoft.com/azure/sentinel/migration-arcsight-detection-rules#map-and-compare-rule-samples
  Snippet:

```kusto
let event1 =(
SecurityEvent
| where EventID == 4728
);
let event2 =(
SecurityEvent
| where EventID == 4729
);
event1
| join kind=inner event2 
on $left.TargetUserName==$right.TargetUserName
```

- description: This KQL snippet summarizes SecurityEvent logs by counting occurrences grouped by SubjectUserName and SubjectDomainName, then filters groups with counts greater than 3, demonstrating aggregation for detecting multiple matches.
language: kusto

  Source: https://learn.microsoft.com/azure/sentinel/migration-arcsight-detection-rules#map-and-compare-rule-samples
  Snippet:

```kusto
let waittime = 10m;
let lookback = 1d;
let event1 = (
SecurityEvent
| where TimeGenerated > ago(waittime+lookback)
| where EventID == 4728
| project event1_time = TimeGenerated, 
event1_ID = EventID, event1_Activity= Activity, 
event1_Host = Computer, TargetUserName, 
event1_UPN=UserPrincipalName, 
AccountUsedToAdd = SubjectUserName 
);
let event2 = (
SecurityEvent
| where TimeGenerated > ago(waittime)
| where EventID == 4729
| project event2_time = TimeGenerated, 
event2_ID = EventID, event2_Activity= Activity, 
event2_Host= Computer, TargetUserName, 
event2_UPN=UserPrincipalName,
 AccountUsedToRemove = SubjectUserName 
);
 event1
| join kind=inner event2 on TargetUserName
| where event2_time - event1_time < lookback
| where tolong(event2_time - event1_time ) >=0
| project delta_time = event2_time - event1_time,
 event1_time, event2_time,
 event1_ID,event2_ID,event1_Activity,
 event2_Activity, TargetUserName, AccountUsedToAdd,
 AccountUsedToRemove,event1_Host,event2_Host, 
 event1_UPN,event2_UPN
```

- description: KQL query that filters SecurityEvent events where the day of the week of TimeGenerated is between 3 and 5 (Wednesday to Friday).
language: kusto

  Source: https://learn.microsoft.com/azure/sentinel/migration-qradar-detection-rules#map-and-compare-rule-samples
  Snippet:

```kusto
SecurityEvent
 | where dayofweek(TimeGenerated) between (3d .. 5d)
```