# AI-901 Learn research pack — Domain 2

Source policy: facts below were gathered from public Microsoft Learn by calling microsoft_docs_search, followed by microsoft_docs_fetch for cited pages. This pack follows the official AI-901 Skills Measured blueprint; objectives are reproduced only as scope labels.

## 2.1.1 — Create effective system and user prompts for generative AI models
Query sent to microsoft_docs_search: Microsoft Foundry prompt engineering system user messages role clarity context examples output format
### Search results
- [Prompt engineering techniques](https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering#prime-the-output)
  - Search excerpt: # Prompt engineering techniques ## Prime the output This refers to including a few words or phrases at the end of the prompt to obtain a model response that follows the desired form. For example, using a cue such as `“Here’s a bulleted list of key points:\n- ”` can help make sure the output is formatted as a list of bullet points. | System message | User | Assistant|  |  --- | --- | ---  | | You're an AI assistant that helps people find information. Answer in as few words as possible. | John Smith is married to Lucy Smith. They have five kids, and he works as a software engineer at Microsoft. What search queries should I do to fact-check this
- [System message design](https://learn.microsoft.com/azure/foundry/openai/concepts/advanced-prompt-engineering#key-concepts)
  - Search excerpt: # System message design ## Key concepts ### Role and scope Define what the assistant is (role) and what it is and isn’t allowed to do (scope). Scope statements are especially important for domain-specific assistants. ### Output contract If your app needs structured output, specify an output contract (for example, JSON with fixed keys). Keep the contract small and stable. ### Safety constraints Add constraints that reduce risky behavior for your scenario, such as refusing disallowed requests or avoiding disclosure of sensitive information. For guidance and templates designed for safety, see [Safety system messages](https://learn.microsoft.com/
- [System message design](https://learn.microsoft.com/azure/foundry/openai/concepts/advanced-prompt-engineering#design-checklist)
  - Search excerpt: # System message design ## Design checklist Use this checklist to design a system message that’s easier to maintain and evaluate. ### 1. Start with the assistant’s job State the role and the expected outcome for a typical request. ### 2. Define boundaries List the topics, actions, and content types the assistant must avoid for your scenario. ### 3. Specify the output format If you need a specific format, specify it plainly and keep it consistent. ### 4. Add a “when unsure” policy Tell the model what to do when: 1. The user’s request is ambiguous. 2. The request is out of scope. 3. The model lacks information. ### 5. Test, measure, and iterate
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/openai/concepts/prompt-engineering#prime-the-output
# Prompt engineering techniques

These techniques aren't recommended for reasoning models like gpt-5 and o-series models.

Prompt construction can be difficult. In practice, the prompt acts to help the model complete the desired task, but it's more of an art than a science, often requiring experience and intuition to craft a successful prompt. The goal of this article is to help get you started with this learning process. This article attempts to capture general concepts and patterns that apply to all GPT models. However, it's important to understand that each model behaves differently, so the learnings might not apply equally to all models.

Note

For current API guidance and examples, see [Responses API](../how-to/responses) and [Azure OpenAI in Microsoft Foundry Models API reference](/en-us/rest/api/microsoft-foundry/azureopenai/chat?view=rest-microsoft-foundry-v1&amp;preserve-view=true).

## Basics

This section covers the basic concepts and elements of GPT prompts.

Text prompts are how users interact with GPT models. As with all generative language models, GPT models attempt to produce the next series of words that are most likely to follow from the previous text. It's as if we're saying *What is the first thing that comes to your mind when I say `<prompt>`?* The examples below demonstrate this behavior. Given the first words of famous content, the model is able to accurately continue the text.

| Prompt | Completion |
| --- | --- |
| Four score and seven years ago our | fathers brought forth on this continent, a new nation, conceived in Liberty, and dedicated to the proposition that all men are created equal. […] |
| "Call me Ishmael." | "Some years ago—never mind how long precisely—having little or no money in my purse, and nothing particular to interest me on shore, I thought I would sail about a little and see the watery part of the world." […] |

As you develop more complex prompts, it's helpful to keep this fundamental behavior in mind. Regardless of the prompt that is provided, the model is simply responding with what it determines is most likely (given its training data and training targets). If you ask a question in your prompt, the model isn't following a separate “Q&A” code path, but rather it appears to answer the question because an answer is the most likely sort of response for the given question as input.

### Prompt components

When you use the Completion API and there's no differentiation between different parts of the prompt, it can still be useful for learning and discussion to identify the underlying prompt components. With the [Chat Completion API](../how-to/chatgpt), distinct sections of the prompt are sent to the API as an array of dictionaries with associated roles: system, user, and assistant. This guidance focuses more generally on how to think about prompt construction rather than providing prescriptive guidance that is specific to one API over another.

It's also important to understand that while there could be other valid ways to dissect prompts, the goal of this breakdown is to provide a relatively simple way to think about prompt construction. With the Completion API, all the components are optional, but at least one must be present and most prompts include more than one component. There can be some grey area between components as well. The order presented in the following section roughly corresponds to how commonly each component is used, from most to least.

#### Instructions

Instructions are likely the most commonly used prompt component. Instructions are simply that: instructions to the model on what to do. While simple in concept, they can be complex in practice. The following table illustrates this complexity by showing both simple and more complex instructions, in two different forms.

| Instruction Type | Prompt | Completion |
| --- | --- | --- |
| Simple instructions | Write an introduction for a weekly newsletter. | Welcome to our weekly newsletter. This week we have a special focus on productivity. We'll share tips and tricks on how to be productive in all areas of your life. We hope you enjoy and please share with your friends! |
| Complex instructions | Write an introduction for a weekly newsletter to my company named Contoso. It should mention the great all hands meeting we had last week and thank the team for all their hard work over the tough past few months. | Welcome to Contoso's weekly newsletter! We had a great all hands meeting last week and I want to thank the team for all their hard work over the tough past few months. We're looking forward to a bright future and I'm confident that with our team's dedication and commitment, we'll achieve great things. Thank you for being a part of our team and I look forward to working with you all in the coming weeks and months. Sincerely, [Your name]. |
| Complex instructions | Write an introduction for a weekly newsletter, including the following: - My company is named contoso - An exuberant greeting - Thanking the team for their hard work over a couple tough months - Positive outlook for the coming quarter- Signed by the SLT | Hello Contoso team! I wanted to take a moment to thank you for all your hard work over the past few months. It's been a tough couple of months, but you all pulled together and did an amazing job. I'm really proud of you all. Looking ahead to the next quarter, I'm feeling really positive. I think we're going to achieve some great things. Thanks again, The Senior Leadership Team. |

### Primary content

Primary content refers to text that the model processes or transforms. Typically, you use primary content with instructions. A simple example is language translation. In the following example, the English text is the primary content, and "Translate to French:" is an instruction.

| Prompt | Completion |
| --- | --- |
| Can you please tell me how to get to the museum?Translate to French: | `Pouvez-vous s'il vous plaît me dire comment aller au musée?` |

Primary content can also be much longer. In the following example, the primary content is the introduction section from the [Wikipedia entry on time complexity](https://en.wikipedia.org/wiki/Time_complexity), which is almost 300 words long. This content is abbreviated in the table for ease of display.

| Prompt | Completion |
| --- | --- |
| In computer science, the time complexity is the computational complexity that describes the amount of computer time it takes to run an algorithm. Time complexity is commonly estimated by [...]Summarize the previous text in a few sentences: | Time complexity is a measure of how long an algorithm takes to run. It's typically expressed as a function of the size of the input. The most common measure is worst-case time complexity, which is the maximum amount of time required for inputs of a given size. |
| In computer science, the time complexity is the computational complexity that describes the amount of computer tim

---

## 2.1.2 — Deploy a model and interact with it in the Foundry portal
Query sent to microsoft_docs_search: Microsoft Foundry portal deploy model chat playground interact with model quickstart
### Search results
- [Quickstart: Get answers in the chat playground (classic)](https://learn.microsoft.com/azure/foundry-classic/quickstarts/get-started-playground#deploy-a-model)
  - Search excerpt: # Quickstart: Get answers in the chat playground (classic) ## Deploy a model In the portal, you can explore a rich catalog of cutting-edge models from many different providers. For this tutorial, search and then select the **gpt-4o** model. 1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is off. These steps refer to **Foundry (classic)**.  ![](https://learn.microsoft.com/azure/foundry/media/version-banner/classic-foundry.png) 2. If you're in a project, select **Microsoft Foundry** in the upper-left breadcrumb to leave the project. You'll create a new one in a moment. 3. From the lan
- [Quickstart: Get answers in the chat playground (classic)](https://learn.microsoft.com/azure/foundry-classic/quickstarts/get-started-playground#use-the-chat-playground)
  - Search excerpt: # Quickstart: Get answers in the chat playground (classic) ## Use the chat playground Use the [Foundry](https://ai.azure.com/?cid=learnDocs) playground to interact with deployed chat models and test prompts in real time. To get answers from your deployed model in the chat playground: 1. In the **System message** text box, provide a prompt to guide the assistant. For example, for a customer support scenario, use: "You're a helpful customer support agent. Answer questions about product features, pricing, and troubleshooting. If you don't know the answer, offer to escalate to a specialist." You can tailor the prompt for your specific use case. 2
- [Deploy Microsoft Foundry Models in the Foundry portal](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models#manage-models)
  - Search excerpt: # Deploy Microsoft Foundry Models in the Foundry portal ## Manage models You can manage the existing model deployments in the resource by using the Foundry portal. 1. Select **Build** in the upper-right navigation. 2. Select **Models** in the left pane to see the list of deployments in the resource. From a deployment's detail page, you can view endpoint details and keys, adjust deployment settings, or delete a deployment that you no longer need. ## Test the deployment in the playground You can interact with the new model in the Foundry portal by using the playground. The playground is a web-based interface that lets you interact with the mode
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/foundry-models/how-to/deploy-foundry-models#manage-models
# Deploy Microsoft Foundry Models in the Foundry portal

In this article, you learn how to use the Foundry portal to deploy a Foundry Model in a Foundry resource for inference. Foundry Models include models such as Azure OpenAI models, Meta Llama models, and more. After you deploy a Foundry Model, you can interact with it in the Foundry Playground and use it from code.

This article uses a Foundry Model from partners and community `Llama-4-Scout-17B-16E-Instruct` for illustration. Models from partners and community require that you subscribe to Azure Marketplace before deployment. On the other hand, Foundry Models sold by Azure, such as Azure OpenAI in Foundry Models, don't have this requirement. For more information about Foundry Models, including the regions where they're available for deployment, see [Foundry Models sold by Azure](../concepts/models-sold-directly-by-azure) and [Foundry Models from partners and community](../concepts/models-from-partners).

## Prerequisites

To complete this article, you need:

- An Azure subscription with a valid payment method. If you don't have an Azure subscription, create a [paid Azure account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn) to begin.
- The **Cognitive Services Contributor** role or equivalent permissions on the Foundry resource to create and manage deployments. For more information, see [Azure RBAC roles](/en-us/azure/role-based-access-control/built-in-roles).
- A [Microsoft Foundry project](../../how-to/create-projects). This kind of project is managed under a Foundry resource.
- [Foundry Models from partners and community](../concepts/models-from-partners) require access to **Azure Marketplace** to create subscriptions. Ensure you have the [permissions required to subscribe to model offerings](../concepts/models-from-partners#permissions-required-to-subscribe-to-models-from-partners-and-community). [Foundry Models sold by Azure](../concepts/models-sold-directly-by-azure) don't have this requirement.

## Deploy a model

Deploy a model by following these steps in the Foundry portal:

1. Sign in to [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs). Make sure the **New Foundry** toggle is on. These steps refer to **Foundry (new)**.

    ![](../../media/version-banner/new-foundry.png)
2. In the Foundry portal, go to **Build** &gt; **Catalog** &gt; **Model Catalog**.
3. Select a model and review its details in the model card. This article uses `Llama-4-Scout-17B-16E-Instruct` for illustration.
4. Select **Deploy** &gt; **Custom settings** to customize your deployment. Alternatively, you can use the default deployment settings by selecting **Deploy** &gt; **Default settings**.
5. For [Foundry Models from partners and community](../concepts/models-from-partners), you need to subscribe to Azure Marketplace. This requirement applies to `Llama-4-Scout-17B-16E-Instruct`, for example. Read the terms of use and select **Agree and Proceed** to accept the terms.

    Note

    For [Foundry Models sold by Azure](../concepts/models-sold-directly-by-azure), such as the Azure OpenAI model `gpt-4o-mini`, you don't subscribe to Azure Marketplace.
6. Configure the deployment settings:

    - By default, the deployment uses the model name. You can modify this name before deploying.
    - During inference, the deployment name is used in the `model` parameter to route requests to this particular deployment.

    Select **Deploy** to create your deployment.

    Tip

    Each model supports different deployment types, providing different data residency or throughput guarantees. See [deployment types](../concepts/deployment-types) for more details. In this example, the model supports the Global Standard deployment type.
7. When the deployment completes, you land on the [Foundry Playgrounds](../../concepts/concept-playgrounds) where you can interactively test the model. Your project and resource must be in one of the supported regions of deployment for the model. Verify that the deployment status shows **Succeeded** in your deployment list.

## Manage models

You can manage the existing model deployments in the resource by using the Foundry portal.

1. Select **Build** in the upper-right navigation.
2. Select **Models** in the left pane to see the list of deployments in the resource.

From a deployment's detail page, you can view endpoint details and keys, adjust deployment settings, or delete a deployment that you no longer need.

## Test the deployment in the playground

You can interact with the new model in the Foundry portal by using the playground. The playground is a web-based interface that lets you interact with the model in real-time. Use the playground to test the model with different prompts and see the model's responses.

1. From the list of deployments, select the **Llama-4-Scout-17B-16E-Instruct** deployment to open the playground page.
2. Type your prompt and see the outputs.
3. Select the **Code** tab to see details about how to access the model deployment programmatically.

## Use the model with code

To run inference on the deployed model, see the following examples:

- To use the **Responses API with Foundry Models sold by Azure**, such as Microsoft AI, DeepSeek, and Grok models, see [How to generate text responses with Microsoft Foundry Models](generate-responses).
- To use the **Responses API with OpenAI models**, see [Getting started with the responses API](../../openai/how-to/responses).
- To use the **Chat completions API with models sold by partners**, such as the Llama model deployed in this article, see [Model support for chat completions](../../openai/api-version-lifecycle#model-support).

## Regional availability and quota limits of a model

For Foundry Models, the default quota varies by model and region. Certain models might only be available in some regions. For more information on availability and quota limits, see [Azure OpenAI in Microsoft Foundry Models quotas and limits](../../openai/quotas-limits) and [Microsoft Foundry Models quotas and limits](../quotas-limits).

## Quota for deploying and running inference on a model

For Foundry Models, deploying and running inference consume quota that Azure assigns to your subscription on a per-region, per-model basis in units of Tokens-per-Minute (TPM). When you sign up for Foundry, you receive default quota for most of the available models. Then, you assign TPM to each deployment as you create it, which reduces the available quota for that model. You can continue to create deployments and assign them TPMs until you reach your quota limit.

When you reach your quota limit, you can only create new deployments of that model if you:

- Request more quota by submitting a [quota increase form](https://aka.ms/oai/stuquotarequest).
- Adjust the allocated quota on other model deployments in the Foundry portal, to free up tokens for new deployments.

---

## 2.1.3 — Create a lightweight chat client application by using the Foundry SDK
Query sent to microsoft_docs_search: Microsoft Foundry SDK Python lightweight chat client responses API quickstart
### Search results
- [Quickstart: Get started with Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/quickstarts/get-started-code#chat-with-a-model)
  - Search excerpt: # Quickstart: Get started with Microsoft Foundry SDK ## Chat with a model Interacting with a model is the basic building block of AI applications. Send an input and receive a response from the model: ### **Python** ### **C#** ### **TypeScript** ### **Java** ### **REST API** Replace `YOUR-FOUNDRY-RESOURCE-NAME` with your values: ```console curl -X POST https://YOUR-FOUNDRY-RESOURCE-NAME.services.ai.azure.com/api/projects/YOUR-PROJECT-NAME/openai/v1/responses \   -H "Content-Type: application/json" \   -H "Authorization: Bearer $AZURE_AI_AUTH_TOKEN" \ -d '{         "model": "gpt-5-mini",         "input": "What is the size of France in square mi
- [Quickstart: Get started with Microsoft Foundry (Hub projects) (classic)](https://learn.microsoft.com/azure/foundry-classic/quickstarts/hub-get-started-code)
  - Search excerpt: # Quickstart: Get started with Microsoft Foundry (Hub projects) (classic) Note This document refers to the [Microsoft Foundry (classic)](https://learn.microsoft.com/azure/foundry-classic/what-is-foundry#microsoft-foundry-portals) portal. 🔍 [View the Microsoft Foundry (new) documentation](https://learn.microsoft.com/azure/foundry/what-is-foundry) to learn about the new portal. Tip An alternate Foundry project quickstart is available: [Quickstart: Get started with Microsoft Foundry (Foundry projects)](https://learn.microsoft.com/azure/foundry-classic/quickstarts/get-started-code). This quickstart sets up your local environment for hub-based pro
- [Quickstart: Get started with Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/quickstarts/get-started-code#create-an-agent)
  - Search excerpt: # Quickstart: Get started with Microsoft Foundry SDK ## Create an agent Create an agent using your deployed model. An agent defines core behavior. Once created, it ensures consistent responses in user interactions without repeating instructions each time. You can update or delete agents anytime. ### **Python** ### **C#** ### **TypeScript** ### **Java** ### **REST API** Replace `YOUR-FOUNDRY-RESOURCE-NAME` with your values: ### **Foundry portal** Now create an agent and interact with it. 1. Still in the **Build** section, select **Agents** in the left pane. 2. Select **Create agent** and give it a name, such as "MyAgent". The output confirms t
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/quickstarts/get-started-code#chat-with-a-model
# Quickstart: Get started with Microsoft Foundry SDK

In this quickstart you'll get started using models and agents in Foundry.

**You will:**

- Generate a response from a model
- Create an agent with a defined prompt
- Have a multi-turn conversation with the agent

## Prerequisites

- A model deployed in Microsoft Foundry. If you don't have a model, first complete [Quickstart: Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources).

    Tip

    Or, skip the deployment step and try an [instant model (preview)](../concepts/instant-models) instead. Create a project in **West US 3** to use instant access models. Instant models have no deployment, so use the model name `gpt-5-mini` wherever the samples ask for a deployment name.
- The required language runtimes, global tools, and Visual Studio Code extensions as described in [Prepare your development environment](../how-to/develop/install-cli-sdk).

## Set your values

# [Python](#tab/python)
The Python samples don't read environment variables. In each file, replace these placeholder values:

- `your_project_endpoint`: [Your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), in the format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- `your_agent_name`: A name for your agent, such as `MyAgent`.

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [C#](#tab/csharp)
The C# samples don't read environment variables. In each file, replace these placeholder values:

- `your_project_endpoint`: [Your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), in the format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- `your_agent_name`: A name for your agent, such as `MyAgent`.

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [TypeScript](#tab/typescript)
The TypeScript samples don't read environment variables. In each file, replace these values with [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details) and an agent name such as `MyAgent`:

```typescript
const FOUNDRY_PROJECT_ENDPOINT = "https://<resource-name>.services.ai.azure.com/api/projects/<project-name>";
const FOUNDRY_AGENT_NAME = "MyAgent";
```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [Java](#tab/java)
The Java samples don't read environment variables. In each file, replace these values with [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details) and an agent name such as `MyAgent`:

```java
String foundryProjectEndpoint = "https://<resource-name>.services.ai.azure.com/api/projects/<project-name>";
String foundryAgentName = "MyAgent";
```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [REST API](#tab/rest)
1. In each request URL, replace `YOUR-FOUNDRY-RESOURCE-NAME` and `YOUR-PROJECT-NAME` with the values from [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), which has the form `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
2. The chat-with-agent request reads the agent name from an environment variable:

    ```
    FOUNDRY_AGENT_NAME=MyAgent
    ```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the `model` value in the request body.

# [Foundry portal](#tab/portal)
No code is necessary when using the Foundry portal.

---

## Install and authenticate

Make sure you install the correct version of the packages as shown here.

# [Python](#tab/python)
1. Install the current version of `azure-ai-projects`. This version uses the **Foundry projects (new) API**. The samples authenticate by using `DefaultAzureCredential`, which comes from `azure-identity`.

    ```
    pip install "azure-ai-projects>=2.3.0"
    ```
2. Sign in using the CLI `az login` command to authenticate before running your Python scripts.

# [C#](#tab/csharp)
1. Install packages:

    Add NuGet packages using the .NET CLI in the integrated terminal: These packages use the **Foundry projects (new) API**.

    ```bash
    dotnet add package Azure.AI.Projects
    dotnet add package Azure.AI.Projects.Agents
    dotnet add package Azure.AI.Extensions.OpenAI
    dotnet add package Azure.Identity
    ```
2. Sign in using the CLI `az login` command to authenticate before running your C# scripts.

# [TypeScript](#tab/typescript)
1. Install the current version of `@azure/ai-projects`. This version uses the **Foundry projects (new) API**.:

    ```bash
    npm install @azure/ai-projects @azure/identity
    ```
2. Sign in using the CLI `az login` command to authenticate before running your TypeScript scripts.

# [Java](#tab/java)
```xml
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-ai-agents</artifactId>
    <version>2.2.0</version>
</dependency>
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-core</artifactId>
    <version>1.57.0</version>
</dependency>
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-identity</artifactId>
    <version>1.18.1</version>
</dependency>
```

1. Sign in using the CLI `az login` command to authenticate before running your Java scripts.

# [REST API](#tab/rest)
1. Sign in using the CLI `az login` command to authenticate before running the next command.
2. Get a temporary access token. It will expire in 60-90 minutes, you'll need to refresh after that.

    ```azurecli
    az account get-access-token --scope https://ai.azure.com/.default
    ```
3. Save the results as the environment variable `AZURE_AI_AUTH_TOKEN`.

# [Foundry portal](#tab/portal)
No installation is necessary to use the Foundry portal.

---

Tip

Code uses **Azure AI Projects 2.x** and is incompatible with Azure AI Projects 1.x. [See the Foundry (classic) documentation](../../foundry-classic/) for the Azure AI Projects 1.x v
### Code-sample search (microsoft_code_sample_search)
- description: Uses the Python OpenAI SDK with Microsoft Entra ID authentication to create a client and invoke a chat completion request to a Hugging Face model deployed in Microsoft Foundry, printing the response content.
package: azure.identity, openai
language: python
 | https://learn.microsoft.com/azure/foundry/foundry-models/how-to/hugging-face-models#invoke-the-endpoint-from-your-application | language=python
from azure.identity import DefaultAzureCredential, get_bearer_token_provider
from openai import OpenAI

ACCOUNT_NAME = "<your-foundry-account>"
DEPLOYMENT_NAME = "<your-deployment-name>"

token_provider = get_bearer_token_provider(
   DefaultAzureCredential(),
   "https://cognitiveservices.azure.com/.default",
)

client = OpenAI(
   base_url=f"https://{ACCOUNT_NAME}.services.ai.azure.com/openai/v1",
   api_key=token_provider,
)

response = client.chat.completions.create(
   model=DEPLOYMENT_NAME,
   messages=[{"role": "user", "content": "What is the capital of Nigeria?"}],
)

print(response.choices[0].message.content)
- description: Runs the Python application file named app.py that uses the Foundry Local SDK to demonstrate tool calling with chat completions.
language: bash
 | https://learn.microsoft.com/azure/foundry-local/how-to/how-to-use-tool-calling-with-foundry-local?pivots=programming-language-python#use-chat-completions-with-tool-calling | language=bash
python app.py
- description: Shows how to integrate the FoundryLocalManager with the OpenAI Python SDK to interact with a local model, including configuring the client, setting the model, and streaming chat completion responses.
package: openai, foundry_local
language: python
 | https://learn.microsoft.com/azure/foundry-local/reference/reference-sdk-legacy?pivots=programming-language-python#example-usage | language=python
import openai
from foundry_local import FoundryLocalManager

# By using an alias, the most suitable model will be downloaded
# to your end-user's device.
alias = "qwen2.5-0.5b"

# Create a FoundryLocalManager instance. This will start the Foundry
# Local service if it is not already running and load the specified model.
manager = FoundryLocalManager(alias)

# The remaining code uses the OpenAI Python SDK to interact with the local model.

# Configure the client to use the local Foundry service
client = openai.OpenAI(
    base_url=manager.endpoint,
    api_key=manager.api_key  # API key is not required for local usage
)

# Set the model to use and generate a streaming response
stream = client.chat.completions.create(
    model=manager.get_model_info(alias).id,
    messages=[{"role": "user", "content": "Why is the sky blue?"}],
    stream=True
)

# Print the streaming response
for chunk in stream:
    if chunk.choices[0].delta.content is not None:
        print(chunk.choices[0].delta.content, end="", flush=True)

---

## 2.1.4 — Create and test a single-agent solution in the Foundry portal
Query sent to microsoft_docs_search: Microsoft Foundry portal create agent configure instructions model tools test playground
### Search results
- [Agents in Microsoft Foundry](https://learn.microsoft.com/azure/foundry/agents/overview#agent-types)
  - Search excerpt: # Agents in Microsoft Foundry ## Agent types Agent Service offers three agent types. Your choice sets how much you build versus how much Foundry manages: 1. **[Prompt agents](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)**: the fastest path. Define instructions, a model, and tools, and Foundry runs the agent for you with no code or infrastructure to manage. 2. **[Voice-based prompt agents](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-voice-agent)**: real-time voice agents whose orchestration Foundry manages. Configure the model, instructions, audio, and tools, then connect to the agent through
- [Use model router with agents, agent frameworks, and coding tools](https://learn.microsoft.com/azure/foundry/openai/how-to/model-router-agents#foundry-agent-service)
  - Search excerpt: # Use model router with agents, agent frameworks, and coding tools ## Foundry Agent Service Foundry Agent Service calls your agent's model through the Responses API on your project endpoint. Set your model router deployment as the agent's model in the Foundry portal or in code. ### **Foundry portal** 1. In the [Foundry portal](https://ai.azure.com/?cid=learnDocs), open your project, and then create or open an agent in the agent playground. 2. Select your model router deployment from the **model** dropdown. 3. Add instructions and tools as usual, and then send a test message in the playground. ### **Python** Install the packages. You need `azu
- [Microsoft Foundry Playgrounds](https://learn.microsoft.com/azure/foundry/concepts/concept-playgrounds#agents-playground)
  - Search excerpt: # Microsoft Foundry Playgrounds ## Agents playground The agents playground lets you explore, prototype, and test agents without running any code. From this page, you can quickly iterate and experiment with new ideas. Note When you use the Agents playground to experiment with a model, Foundry presents you with the relevant playground for that model. For example, when you use an image generation model like gpt-image-1, you're presented with the images playground. For a video model like Sora-2, Foundry opens up a video playground. In the agents playground, you can: 1. Configure agent instructions and persona. 2. Attach tools such as code interpr
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-voice-agent#create-the-agent
# Quickstart: Create a voice-based prompt agent

In this quickstart, you create a voice-based prompt agent, open a live session, complete a spoken turn, and read the conversation back. Foundry Agent Service manages the voice orchestration, so you don't host a speech pipeline of your own.

Choose your development tool. The **Foundry portal** path creates and tests the agent in the browser with no code. The **Foundry portal with templates** path starts from a ready-made agent for a common scenario, such as customer support or appointment scheduling, that you can try before you create it. The **Python SDK** and **JavaScript/TypeScript SDK** paths install the Microsoft Foundry SDK, create the agent in code, and connect to a live session over a WebSocket. The **Azure Developer CLI** path uses `azd` to scaffold, provision, deploy, and test the agent without writing runtime code. The examples start with a managed realtime model. The SDK paths also include an example that uses your own model deployment.

Voice agents are generally available, with some features still in preview. See [General availability and preview features](../overview#general-availability-and-preview-features).

If you already use Voice Live with a Foundry text agent, see [Compare and migrate to Microsoft Foundry voice agents](../how-to/migrate-from-voice-live).

To reuse your own model deployment or choose another model provider, see [Choose a managed or self-deployed model](../how-to/configure-voice-agent#choose-a-managed-or-self-deployed-model).

If you don't have an Azure subscription, create a [free account](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).

## Prerequisites

- A [Foundry project](../../how-to/create-projects). The Azure Developer CLI path can create one for you.
- [Foundry User role](../../concepts/rbac-foundry) on the project, to create and invoke agents.

    Important

    The Foundry RBAC roles were recently renamed. **Foundry User**, **Foundry Owner**, **Foundry Account Owner**, and **Foundry Project Manager** were previously named Azure AI User, Azure AI Owner, Azure AI Account Owner, and Azure AI Project Manager. You might still see the previous names in some places while the rename rolls out. The role IDs and core permissions are unchanged by the rename.
- A voice model available to your project, such as `gpt-realtime`. Confirm model availability on the **Models** page of your Foundry project.
- Voice-agent availability in your project's region and Azure subscription. See [Supported regions](../concepts/limits-quotas-regions#supported-regions).

::: zone pivot="portal,portal-templates"

- A supported browser with microphone and speaker access.
- A microphone and speaker or headset for testing.

::: zone-end

::: zone pivot="portal-templates"

- Optional: To connect a template to your own systems, an [MCP server connection](../how-to/tools/model-context-protocol) or a [toolbox](../how-to/tools/toolbox) in the same project.

::: zone-end

::: zone pivot="python"

- Python 3.10 or later.
- The Azure CLI, signed in with `az login`.

::: zone-end

::: zone pivot="javascript"

- Node.js 22 or later.
- The Azure CLI, signed in with `az login`.

::: zone-end

::: zone pivot="azd"

- Azure Developer CLI version 1.37.0 or later and the `azure.ai.agents` extension version 1.0.0 or later. For installation and update steps, see [Enable voice agent commands](../how-to/install-cli-foundry-extensions#enable-voice-agent-commands). To install the complete developer toolset, see [Prepare your development environment](../../how-to/develop/install-cli-sdk).
- An authenticated `azd` session. Run `azd auth login` after you install the extensions.
- The Azure permissions listed in [Install the Azure Developer CLI Foundry extensions](../how-to/install-cli-foundry-extensions#azure-permissions).

With extension 1.0.0 or 1.1.0, first set the [voice feature switch](../how-to/install-cli-foundry-extensions#enable-voice-agent-commands) in your shell. Then check the installed version and initialization options:

```powershell
azd ai agent version
azd ai agent init --help
```

Reference: [Enable voice agent commands](../how-to/install-cli-foundry-extensions#enable-voice-agent-commands).

The version must be 1.0.0 or later. Initialization help must list `prompt-voice` under `--kind` and expose `--voice`.

::: zone-end

::: zone pivot="portal"

## Create the agent

1. Sign in to the [Microsoft Foundry portal](https://ai.azure.com/).
2. Open the project where you want to create the agent.
3. Go to the **Agents** page.
4. Select **Build an agent**. The **Create an agent** dialog opens.
5. In **Agent name**, enter a unique name for the agent.
6. Under **Interaction mode**, select **Voice**:

    - **Text**: Users type messages and receive text responses.
    - **Voice**: Users speak naturally and receive spoken responses in real time.

    Important

    You can't change the interaction mode after you create the agent. If you create a text agent and later need a voice agent, create another agent and select **Voice**.
7. Then select a use case to optimize for. This affects the default instructions for the agent.

Use a stable, recognizable name. The name appears in agent versions, traces and monitoring queries, evaluation target selection, phone-number bindings, and application and SDK references. The name must meet the validation rules shown in the dialog.

### Create and open the agent

Select **Create agent and open playground**. Foundry creates the voice agent and opens it in the agent playground.

Enter the agent instructions directly in the playground, and then review and customize them before testing.

The initial managed voice configuration is designed to start a session immediately and can include a managed realtime model, 24-kHz PCM audio input and output, automatic turn detection, transcription with Azure Speech in Foundry Tools, and a compatible Azure standard voice. The exact defaults can change. Treat the values shown in the portal as authoritative.

## Review the build page

Before testing, identify these areas:

- **Instructions**: Defines the agent's behavior.
- **AI model**: Selects a native speech or text model.
- **Speech recognition** and **Language**: Appear when required by the selected model.
- **Voice**: Selects the spoken output.
- **Avatar**: Adds visual output for supported browser experiences.
- **Tools**: Adds actions and external capabilities.
- **Knowledge bases**: Grounds answers in approved content.
- **Advanced settings**: Configures input audio, transcription, turn detection, and conversational behavior.
- **Playground**: Starts a live browser session.

## Add initial instructions

Replace generic instructions with a small, testable first version. Include:

1. Who the agent is.
2. What tasks it can complete.
3. Who the intended 

---

## 2.1.5 — Create a lightweight client application for an agent
Query sent to microsoft_docs_search: Microsoft Foundry SDK create agent thread run lightweight client application quickstart
### Search results
- [Quickstart: Create a new agent (classic) (rest-api)](https://learn.microsoft.com/azure/foundry-classic/agents/quickstart#configure-and-run-an-agent)
  - Search excerpt: # Quickstart: Create a new agent (classic) (rest-api) ## Configure and run an agent ```console curl --request GET \   --url $AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/thread_abc123/runs/run_abc123?api-version=2025-05-01 \   -H "Authorization: Bearer $AGENT_TOKEN" ``` ### Retrieve the agent response ```console curl --request GET \   --url $AZURE_AI_FOUNDRY_PROJECT_ENDPOINT/threads/thread_abc123/messages?api-version=2025-05-01 \   -H "Authorization: Bearer $AGENT_TOKEN" ```
- [Quickstart: Create a new agent (classic) (rest-api)](https://learn.microsoft.com/azure/foundry-classic/agents/quickstart#configure-and-run-an-agent)
  - Search excerpt: # Quickstart: Create a new agent (classic) (rest-api) ## Configure and run an agent To authenticate your API requests, use the [az login](https://learn.microsoft.com/en-us/cli/azure/authenticate-azure-cli-interactively) command to sign into your Azure subscription. ```azurecli az login ``` Next, you'll need to fetch the Entra ID token to provide as authorization to the API calls. Fetch the token using the CLI command: ```azurecli az account get-access-token --resource 'https://ai.azure.com' | jq -r .accessToken | tr -d '"' ``` Set the access token as an environment variable named `AGENT_TOKEN`. To successfully make REST API calls to Foundry A
- [Quickstart: Get started with Microsoft Foundry SDK](https://learn.microsoft.com/azure/foundry/quickstarts/get-started-code#create-an-agent)
  - Search excerpt: # Quickstart: Get started with Microsoft Foundry SDK ## Create an agent Create an agent using your deployed model. An agent defines core behavior. Once created, it ensures consistent responses in user interactions without repeating instructions each time. You can update or delete agents anytime. ### **Python** ### **C#** ### **TypeScript** ### **Java** ### **REST API** Replace `YOUR-FOUNDRY-RESOURCE-NAME` with your values: ### **Foundry portal** Now create an agent and interact with it. 1. Still in the **Build** section, select **Agents** in the left pane. 2. Select **Create agent** and give it a name, such as "MyAgent". The output confirms t
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/quickstarts/get-started-code#create-an-agent
# Quickstart: Get started with Microsoft Foundry SDK

In this quickstart you'll get started using models and agents in Foundry.

**You will:**

- Generate a response from a model
- Create an agent with a defined prompt
- Have a multi-turn conversation with the agent

## Prerequisites

- A model deployed in Microsoft Foundry. If you don't have a model, first complete [Quickstart: Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources).

    Tip

    Or, skip the deployment step and try an [instant model (preview)](../concepts/instant-models) instead. Create a project in **West US 3** to use instant access models. Instant models have no deployment, so use the model name `gpt-5-mini` wherever the samples ask for a deployment name.
- The required language runtimes, global tools, and Visual Studio Code extensions as described in [Prepare your development environment](../how-to/develop/install-cli-sdk).

## Set your values

# [Python](#tab/python)
The Python samples don't read environment variables. In each file, replace these placeholder values:

- `your_project_endpoint`: [Your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), in the format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- `your_agent_name`: A name for your agent, such as `MyAgent`.

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [C#](#tab/csharp)
The C# samples don't read environment variables. In each file, replace these placeholder values:

- `your_project_endpoint`: [Your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), in the format `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
- `your_agent_name`: A name for your agent, such as `MyAgent`.

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [TypeScript](#tab/typescript)
The TypeScript samples don't read environment variables. In each file, replace these values with [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details) and an agent name such as `MyAgent`:

```typescript
const FOUNDRY_PROJECT_ENDPOINT = "https://<resource-name>.services.ai.azure.com/api/projects/<project-name>";
const FOUNDRY_AGENT_NAME = "MyAgent";
```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [Java](#tab/java)
The Java samples don't read environment variables. In each file, replace these values with [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details) and an agent name such as `MyAgent`:

```java
String foundryProjectEndpoint = "https://<resource-name>.services.ai.azure.com/api/projects/<project-name>";
String foundryAgentName = "MyAgent";
```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the model name in the sample code.

# [REST API](#tab/rest)
1. In each request URL, replace `YOUR-FOUNDRY-RESOURCE-NAME` and `YOUR-PROJECT-NAME` with the values from [your project endpoint](../tutorials/quickstart-create-foundry-resources#get-your-project-connection-details), which has the form `https://<resource-name>.services.ai.azure.com/api/projects/<project-name>`.
2. The chat-with-agent request reads the agent name from an environment variable:

    ```
    FOUNDRY_AGENT_NAME=MyAgent
    ```

The samples use the `gpt-5-mini` deployment you created in [Set up Microsoft Foundry resources](../tutorials/quickstart-create-foundry-resources). If you deployed a model under a different name, update the `model` value in the request body.

# [Foundry portal](#tab/portal)
No code is necessary when using the Foundry portal.

---

## Install and authenticate

Make sure you install the correct version of the packages as shown here.

# [Python](#tab/python)
1. Install the current version of `azure-ai-projects`. This version uses the **Foundry projects (new) API**. The samples authenticate by using `DefaultAzureCredential`, which comes from `azure-identity`.

    ```
    pip install "azure-ai-projects>=2.3.0"
    ```
2. Sign in using the CLI `az login` command to authenticate before running your Python scripts.

# [C#](#tab/csharp)
1. Install packages:

    Add NuGet packages using the .NET CLI in the integrated terminal: These packages use the **Foundry projects (new) API**.

    ```bash
    dotnet add package Azure.AI.Projects
    dotnet add package Azure.AI.Projects.Agents
    dotnet add package Azure.AI.Extensions.OpenAI
    dotnet add package Azure.Identity
    ```
2. Sign in using the CLI `az login` command to authenticate before running your C# scripts.

# [TypeScript](#tab/typescript)
1. Install the current version of `@azure/ai-projects`. This version uses the **Foundry projects (new) API**.:

    ```bash
    npm install @azure/ai-projects @azure/identity
    ```
2. Sign in using the CLI `az login` command to authenticate before running your TypeScript scripts.

# [Java](#tab/java)
```xml
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-ai-agents</artifactId>
    <version>2.2.0</version>
</dependency>
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-core</artifactId>
    <version>1.57.0</version>
</dependency>
<dependency>
    <groupId>com.azure</groupId>
    <artifactId>azure-identity</artifactId>
    <version>1.18.1</version>
</dependency>
```

1. Sign in using the CLI `az login` command to authenticate before running your Java scripts.

# [REST API](#tab/rest)
1. Sign in using the CLI `az login` command to authenticate before running the next command.
2. Get a temporary access token. It will expire in 60-90 minutes, you'll need to refresh after that.

    ```azurecli
    az account get-access-token --scope https://ai.azure.com/.default
    ```
3. Save the results as the environment variable `AZURE_AI_AUTH_TOKEN`.

# [Foundry portal](#tab/portal)
No installation is necessary to use the Foundry portal.

---

Tip

Code uses **Azure AI Projects 2.x** and is incompatible with Azure AI Projects 1.x. [See the Foundry (classic) documentation](../../foundry-classic/) for the Azure AI Projects 1.x v
### Code-sample search (microsoft_code_sample_search)
- description: Creates and processes an agent run in a thread, checks the run status, optionally deletes the agent, and fetches and logs all messages in ascending order.
language: python
 | https://learn.microsoft.com/azure/foundry-classic/agents/how-to/tools-classic/fabric?pivots=python#create-a-run-and-check-the-output | language=python
# Create and process an Agent run in thread with tools
run = agents_client.runs.create_and_process(thread_id=thread.id, agent_id=agent.id)
print(f"Run finished with status: {run.status}")

if run.status == "failed":
    print(f"Run failed: {run.last_error}")

# Uncomment the following lines to delete the agent when done
#agents_client.delete_agent(agent.id)
#print("Deleted agent")

# Fetch and log all messages
messages = agents_client.messages.list(thread_id=thread.id, order=ListSortOrder.ASCENDING)
for msg in messages:
    if msg.text_messages:
        last_text = msg.text_messages[-1]
        print(f"{msg.role}: {last_text.text.value}")
- description: Creates and processes an agent run in a thread, checks the run status, optionally deletes the agent, and fetches and logs all messages from the thread.
language: python
 | https://learn.microsoft.com/azure/foundry-classic/agents/how-to/tools-classic/sharepoint-samples?pivots=python#create-a-run-and-check-the-output | language=python
# Create and process agent run in thread with tools
run = agents_client.runs.create_and_process(thread_id=thread.id, agent_id=agent.id)
print(f"Run finished with status: {run.status}")

if run.status == "failed":
    print(f"Run failed: {run.last_error}")

# Uncomment the following lines to delete the agent when done
#agents_client.delete_agent(agent.id)
#print("Deleted agent")

# Fetch and log all messages
messages = agents_client.messages.list(thread_id=thread.id)
for msg in messages:
    if msg.text_messages:
        last_text = msg.text_messages[-1]
        print(f"{msg.role}: {last_text.text.value}")
- description: Creates and processes an agent run in a thread using the Foundry Agents client, prints the run status, handles failure cases, fetches and logs all messages including agent responses and URL citations, then deletes the thread and agent and closes the project client.
language: python
 | https://learn.microsoft.com/azure/foundry-classic/agents/how-to/tools-classic/bing-custom-search-samples?pivots=python#create-a-run-and-check-the-output | language=python
# Create and process Agent run in thread with tools
run = agents_client.runs.create_and_process(thread_id=thread.id, agent_id=agent.id)
print(f"Run finished with status: {run.status}")

if run.status == "failed":
    print(f"Run failed: {run.last_error}")

# Fetch and log all messages
messages = agents_client.messages.list(thread_id=thread.id)
for msg in messages:
    if msg.text_messages:
        for text_message in msg.text_messages:
            print(f"Agent response: {text_message.text.value}")
        for annotation in msg.url_citation_annotations:
            print(f"URL Citation: [{annotation.url_citation.title}](https://learn.microsoft.com/azure/foundry-classic/agents/how-to/tools-classic/%7Bannotation.url_citation.url%7D)")

agents_client.threads.delete(thread.id)
agents_client.delete_agent(agent.id)
project_client.close()
print("Deleted thread and agent, and closed the project client")

---

## 2.2.1 — Build a lightweight application that includes text analysis
Query sent to microsoft_docs_search: Azure AI Language text analytics SDK sentiment key phrases entities quickstart
### Search results
- [Quickstart: using the Key Phrase Extraction client library and REST API (ai-foundry-portal)](https://learn.microsoft.com/azure/ai-services/language-service/key-phrase-extraction/quickstart#use-key-phrase-extraction-in-the-foundry-playground)
  - Search excerpt: # Quickstart: using the Key Phrase Extraction client library and REST API (ai-foundry-portal) ## Use Key Phrase Extraction in the Foundry Playground The **Language Playground** consists of four sections: 1. Top banner: You can select any of the currently available Languages here. 2. Right pane: This pane is where you can find the **Configuration** options for the service, such as the API and model version, along with features specific to the service. 3. Center pane: This pane is where you enter your text for processing. After the operation is run, some results are shown here. 4. Right pane: This pane is where **Details** of the run operation 
- [Tutorial: Text Analytics with Foundry Tools](https://learn.microsoft.com/azure/synapse-analytics/machine-learning/tutorial-text-analytics-use-mmlspark)
  - Search excerpt: # Tutorial: Text Analytics with Foundry Tools In this tutorial, you learn how to use [Text Analytics](https://learn.microsoft.com/en-us/azure/ai-services/language-service/) to analyze unstructured text on Azure Synapse Analytics. [Text Analytics](https://learn.microsoft.com/en-us/azure/ai-services/language-service/) is a [Microsoft Foundry tool](https://learn.microsoft.com/en-us/azure/ai-services/) that enables you to perform text mining and text analysis with Natural Language Processing (NLP) features. This tutorial demonstrates using text analytics with [SynapseML](https://github.com/microsoft/SynapseML) to: 1. Detect sentiment labels at th
- [Quickstart: using the Key Phrase Extraction client library and REST API (programming-language-csharp)](https://learn.microsoft.com/azure/ai-services/language-service/key-phrase-extraction/quickstart)
  - Search excerpt: # Quickstart: using the Key Phrase Extraction client library and REST API (programming-language-csharp) [Reference documentation](https://learn.microsoft.com/en-us/dotnet/api/azure.ai.textanalytics?preserve-view=true&view=azure-dotnet) | [More samples](https://github.com/Azure/azure-sdk-for-net/tree/master/sdk/textanalytics/Azure.AI.TextAnalytics/samples) | [Package (NuGet)](https://www.nuget.org/packages/Azure.AI.TextAnalytics/5.2.0) | [Library source code](https://github.com/Azure/azure-sdk-for-net/tree/master/sdk/textanalytics/Azure.AI.TextAnalytics) Use this quickstart to create a key phrase extraction application with the client library 
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/language-service/key-phrase-extraction/quickstart#use-key-phrase-extraction-in-the-foundry-playground
# Quickstart: using the Key Phrase Extraction client library and REST API

::: zone pivot="programming-language-csharp"

[Reference documentation](/en-us/dotnet/api/azure.ai.textanalytics?preserve-view=true&amp;view=azure-dotnet) | [More samples](https://github.com/Azure/azure-sdk-for-net/tree/master/sdk/textanalytics/Azure.AI.TextAnalytics/samples) | [Package (NuGet)](https://www.nuget.org/packages/Azure.AI.TextAnalytics/5.2.0) | [Library source code](https://github.com/Azure/azure-sdk-for-net/tree/master/sdk/textanalytics/Azure.AI.TextAnalytics)

Use this quickstart to create a key phrase extraction application with the client library for .NET. In the following example, you create a C# application that can identify key words and phrases found in text.

## Prerequisites

- Azure subscription - [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)
- The [Visual Studio IDE](https://visualstudio.microsoft.com/vs/)

## Setting up

### Create an Azure resource

To use the code sample below, you need to deploy an Azure resource. This resource will contain a key and endpoint you use to authenticate the API calls you send to Azure Language.

1. Use the following link to [create a language resource](https://portal.azure.com/#create/Microsoft.CognitiveServicesTextAnalytics) using the Azure portal. You need to sign in using your Azure subscription.
2. On the **Select additional features** screen that appears, select **Continue to create your resource**.

    [![A screenshot showing additional feature options in the Azure portal.](../media/portal-resource-additional-features.png)](../media/portal-resource-additional-features.png#lightbox)
3. In the **Create language** screen, provide the following information:

    | Detail | Description |
    | --- | --- |
    | Subscription | The subscription account that your resource will be associated with. Select your Azure subscription from the drop-down menu. |
    | Resource group | A resource group is a container that stores the resources you create. Select **Create new** to create a new resource group. |
    | Region | The location of your Language resource. Different regions may introduce latency depending on your physical location, but have no impact on the runtime availability of your resource. For this quickstart, either select an available region near you, or choose **East US**. |
    | Name | The name for your Language resource. This name will also be used to create an endpoint URL that your applications will use to send API requests. |
    | Pricing tier | The [pricing tier](https://azure.microsoft.com/pricing/details/cognitive-services/language-service/) for your Language resource. You can use the **Free F0** tier to try the service and upgrade later to a paid tier for production. |

    [![A screenshot showing resource creation details in the Azure portal.](../media/portal-resource-creation-details.png)](../media/portal-resource-creation-details.png#lightbox)
4. Make sure the **Responsible AI Notice** checkbox is checked.
5. Select **Review + Create** at the bottom of the page.
6. In the screen that appears, make sure the validation has passed, and that you entered your information correctly. Then select **Create**.

### Get your key and endpoint

Next you will need the key and endpoint from the resource to connect your application to the API. You'll paste your key and endpoint into the code later in the quickstart.

1. After Azure Language resource deploys successfully, click the **Go to Resource** button under **Next Steps**.

    [![A screenshot showing the next steps after a resource has deployed.](../media/portal-resource-next-steps.png)](../media/portal-resource-next-steps.png#lightbox)
2. On the screen for your resource, select **Keys and endpoint** on the left pane. You will use one of your keys and your endpoint in the steps below.

    [![A screenshot showing the keys and endpoint section for a resource.](../media/azure-portal-resource-credentials.png)](../media/azure-portal-resource-credentials.png#lightbox)

### Create environment variables

Your application must be authenticated to send API requests. For production, use a secure way of storing and accessing your credentials. In this example, you will write your credentials to environment variables on the local machine running the application.

To set the environment variable for your Language resource key, open a console window, and follow the instructions for your operating system and development environment.

- To set the `LANGUAGE_KEY` environment variable, replace `your-key` with one of the keys for your resource.
- To set the `LANGUAGE_ENDPOINT` environment variable, replace `your-endpoint` with the endpoint for your resource.

Important

We recommend Microsoft Entra ID authentication with [managed identities for Azure resources](/en-us/azure/active-directory/managed-identities-azure-resources/overview) to avoid storing credentials with your applications that run in the cloud.

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If using API keys, store them securely in Azure Key Vault, rotate the keys regularly, and restrict access to Azure Key Vault using role based access control and network access restrictions. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](/en-us/azure/ai-services/authentication).

# [Windows](#tab/windows)
```console
setx LANGUAGE_KEY your-key
```

```console
setx LANGUAGE_ENDPOINT your-endpoint
```

Note

If you only need to access the environment variables in the current running console, you can set the environment variable with `set` instead of `setx`.

After you add the environment variables, you might need to restart any running programs that will need to read the environment variables, including the console window. For example, if you're using Visual Studio as your editor, restart Visual Studio before running the example.

# [Linux](#tab/linux)
```bash
export LANGUAGE_KEY=your-key
```

```bash
export LANGUAGE_ENDPOINT=your-endpoint
```

After you add the environment variables, run `source ~/.bashrc` from your console window to make the changes effective.

# [macOS](#tab/macos)
##### Bash

```bash
export LANGUAGE_KEY=your-key
```

```bash
export LANGUAGE_ENDPOINT=your-endpoint
```

After you add the environment variables, run `source ~/.bash_profile` from your console window to make the changes effective.

##### Xcode

For iOS and macOS development, you set the environment variables in Xcode. For example, follow these steps to set the environment variable in Xcode 13.4.1.

1. Select **Product** &gt; **Scheme** &gt; **E
### Code-sample search (microsoft_code_sample_search)
- description: This Python code snippet demonstrates how to authenticate and use the Azure Text Analytics client library to perform sentiment analysis with opinion mining on a sample text. It shows how to extract overall document sentiment, sentence-level sentiment, and detailed opinion mining results including targets and assessments with their confidence scores.
package: azure-ai-textanalytics, azure-core
language: python
 | https://learn.microsoft.com/azure/ai-services/language-service/sentiment-opinion-mining/quickstart?pivots=programming-language-python#code-example | language=python
# This example requires environment variables named "LANGUAGE_KEY" and "LANGUAGE_ENDPOINT"
language_key = os.environ.get('LANGUAGE_KEY')
language_endpoint = os.environ.get('LANGUAGE_ENDPOINT')

from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

# Authenticate the client using your key and endpoint 
def authenticate_client():
    ta_credential = AzureKeyCredential(language_key)
    text_analytics_client = TextAnalyticsClient(
            endpoint=language_endpoint, 
            credential=ta_credential)
    return text_analytics_client

client = authenticate_client()

# Example method for detecting sentiment and opinions in text 
def sentiment_analysis_with_opinion_mining_example(client):

    documents = [
        "The food and service were unacceptable. The concierge was nice, however."
    ]

    result = client.analyze_sentiment(documents, show_opinion_mining=True)
    doc_result = [doc for doc in result if not doc.is_error]

    positive_reviews = [doc for doc in doc_result if doc.sentiment == "positive"]
    negative_reviews = [doc for doc in doc_result if doc.sentiment == "negative"]

   
- description: Creates a Spark DataFrame with text and language columns, then uses the AI Language service to perform sentiment analysis on the text data, displaying the sentiment results.
package: synapse.ml.services
language: python
 | https://learn.microsoft.com/azure/synapse-analytics/machine-learning/overview-cognitive-services#perform-sentiment-analysis-on-text | language=python
# Create a dataframe that's tied to it's column names
df = spark.createDataFrame(
    [
        ("I am so happy today, its sunny!", "en-US"),
        ("I am frustrated by this rush hour traffic", "en-US"),
        ("The Foundry Tools on spark aint bad", "en-US"),
    ],
    ["text", "language"],
)

# Run the Text Analytics service with options
sentiment = (
    AnalyzeText()
    .setKind("SentimentAnalysis")
    .setTextCol("text")
    .setLocation(service_loc)
    .setSubscriptionKey(service_key)
    .setOutputCol("sentiment")
    .setErrorCol("error")
    .setLanguageCol("language")
)

# Show the results of your text query in a table format
display(
    sentiment.transform(df).select(
        "text", col("sentiment.documents.sentiment").alias("sentiment")
    )
)
- description: Creates a Spark DataFrame with sample sentences and their languages, then uses the TextSentiment class from SynapseML to analyze the sentiment of each sentence by calling an Azure Text Analytics service, and finally displays the results with the sentiment labels.
package: SynapseML
language: python
 | https://learn.microsoft.com/azure/synapse-analytics/machine-learning/tutorial-build-applications-use-mmlspark#text-analytics-sample | language=python
from pyspark.sql.functions import col

# Create a dataframe that's tied to it's column names
df_sentences = spark.createDataFrame([
  ("I am so happy today, its sunny!", "en-US"), 
  ("this is a dog", "en-US"), 
  ("I am frustrated by this rush hour traffic!", "en-US") 
], ["text", "language"])

# Run the Text Analytics service with options
sentiment = (TextSentiment()
    .setTextCol("text")
    .setLocation("eastasia") # Set the location of your Azure AI services resource
    .setSubscriptionKey(ai_service_key)
    .setOutputCol("sentiment")
    .setErrorCol("error")
    .setLanguageCol("language"))

# Show the results of your text query in a table format

display(sentiment.transform(df_sentences).select("text", col("sentiment")[0].getItem("sentiment").alias("sentiment")))

---

## 2.2.2 — Respond to spoken prompts by using a deployed multimodal model
Query sent to microsoft_docs_search: Microsoft Foundry multimodal model audio input spoken prompt speech response quickstart
### Search results
- [Quickstart: Create a voice-based prompt agent (portal-templates)](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-voice-agent)
  - Search excerpt: # Quickstart: Create a voice-based prompt agent (portal-templates) In this quickstart, you create a voice-based prompt agent, open a live session, complete a spoken turn, and read the conversation back. Foundry Agent Service manages the voice orchestration, so you don't host a speech pipeline of your own. Choose your development tool. The **Foundry portal** path creates and tests the agent in the browser with no code. The **Foundry portal with templates** path starts from a ready-made agent for a common scenario, such as customer support or appointment scheduling, that you can try before you create it. The **Python SDK** and **JavaScript/Type
- [Quickstart: Create a voice-based prompt agent (javascript)](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-voice-agent)
  - Search excerpt: # Quickstart: Create a voice-based prompt agent (javascript) In this quickstart, you create a voice-based prompt agent, open a live session, complete a spoken turn, and read the conversation back. Foundry Agent Service manages the voice orchestration, so you don't host a speech pipeline of your own. Choose your development tool. The **Foundry portal** path creates and tests the agent in the browser with no code. The **Foundry portal with templates** path starts from a ready-made agent for a common scenario, such as customer support or appointment scheduling, that you can try before you create it. The **Python SDK** and **JavaScript/TypeScript
- [Quickstart: Create a voice-based prompt agent (python)](https://learn.microsoft.com/azure/foundry/agents/quickstarts/prompt-voice-agent)
  - Search excerpt: # Quickstart: Create a voice-based prompt agent (python) In this quickstart, you create a voice-based prompt agent, open a live session, complete a spoken turn, and read the conversation back. Foundry Agent Service manages the voice orchestration, so you don't host a speech pipeline of your own. Choose your development tool. The **Foundry portal** path creates and tests the agent in the browser with no code. The **Foundry portal with templates** path starts from a ready-made agent for a common scenario, such as customer support or appointment scheduling, that you can try before you create it. The **Python SDK** and **JavaScript/TypeScript SDK
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/openai/audio-completions-quickstart
# Quickstart: Get started with Azure OpenAI audio generation

::: zone pivot="ai-foundry-portal"

Audio-enabled models introduce the audio modality into the existing `/chat/completions` API. The audio model expands the potential for AI applications in text and voice-based interactions and audio analysis. Modalities supported in `gpt-audio` and `gpt-audio-mini` models include: text, audio, and text + audio.

Here's a table of the supported modalities with example use cases:

| Modality input | Modality output | Example use case |
| --- | --- | --- |
| Text | Text + audio | Text to speech, audio book generation |
| Audio | Text + audio | Audio transcription, audio book generation |
| Audio | Text | Audio transcription |
| Text + audio | Text + audio | Audio book generation |
| Text + audio | Text | Audio transcription |

By using audio generation capabilities, you can achieve more dynamic and interactive AI applications. Models that support audio inputs and outputs allow you to generate spoken audio responses to prompts and use audio inputs to prompt the model.

## Supported models

The following OpenAI models support audio generation:

| Model | Audio generation? | Primary Use |
| --- | --- | --- |
| `gpt-audio` | ✔️ | Chat completions with spoken output |
| `gpt-4o-mini-tts` | ✔️ | Fast, scalable text-to-speech |
| `gpt-audio-mini` | ✔️ | Chat completions with spoken output |
| `gpt-realtime` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-1.5` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-2.1` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-2.1-mini` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-mini` | ✔️ | Low‑latency audio streaming |
| `gpt-live-1` | ✔️ | Natural, full-duplex voice conversations with delegation of reasoning and tasks to a backend |
| `tts-1` / `tts-1-hd` | ✔️ | General‑purpose speech synthesis |

For information about region availability, see the [models and versions documentation](../foundry-models/concepts/models-sold-directly-by-azure).

Note

The [Realtime API](how-to/realtime-audio) uses the same underlying GPT-4o audio model as the completions API, but is optimized for low-latency, real-time audio interactions.

## Input requirements

The following voices are supported for audio out: Alloy, Ash, Ballad, Coral, Echo, Sage, Shimmer, Verse, Marin, and Cedar.

The following audio output formats are supported: wav, mp3, flac, opus, pcm16, and aac.

The maximum audio file size is 20 MB.

## API support

Support for audio completions was first added in API version `2025-01-01-preview`.

## Deploy a model for audio generation

To deploy the `gpt-audio-mini` model in the Microsoft Foundry portal:

1. Go to the [Foundry portal](https://ai.azure.com/?cid=learnDocs) and create or select your project.
2. Select **Models + endpoints** from under **My assets** in the left pane.
3. Select **+ Deploy model** &gt; **Deploy base model** to open the deployment window.
4. Search for and select the `gpt-audio-mini` model and then select **Confirm**.
5. Review the deployment details and select **Deploy**.
6. Follow the wizard to finish deploying the model.

Now that you have a deployment of the `gpt-audio-mini` model, you can interact with it in the Foundry portal **Chat** playground or chat completions API.

## Use GPT-4o audio generation

To chat with your deployed `gpt-audio-mini` model in the **Chat** playground of [Microsoft Foundry portal](https://ai.azure.com/?cid=learnDocs), follow these steps:

1. Go to the [Foundry portal](https://ai.azure.com/?cid=learnDocs) and select your project that has your deployed `gpt-audio-mini` model.
2. Go to your project in [Foundry](https://ai.azure.com/?cid=learnDocs).
3. Select **Playgrounds** from the left pane.
4. Select **Audio playground** &gt; **Try the Chat playground**.

    Note

    The **Audio playground** doesn't support the `gpt-audio-mini` model. Use the **Chat playground** as described in this section.
5. Select your deployed `gpt-audio-mini` model from the **Deployment** dropdown.
6. Start chatting with the model and listen to the audio responses.

    [![Screenshot of the Chat playground page.](media/quickstarts/audio-completions-chat-playground.png)](media/quickstarts/audio-completions-chat-playground.png#lightbox)

    You can:

    - Record audio prompts.
    - Attach audio files to the chat.
    - Enter text prompts.

::: zone-end

::: zone pivot="programming-language-javascript"

[Reference documentation](https://developers.openai.com/api/reference/resources/responses) | [Library source code](https://github.com/openai/openai-node?azure-portal=true) | [Package (npm)](https://www.npmjs.com/package/openai) | [Samples](https://github.com/Azure/azure-sdk-for-js/tree/main/sdk/openai/openai/samples)

Audio-enabled models introduce the audio modality into the existing `/chat/completions` API. The audio model expands the potential for AI applications in text and voice-based interactions and audio analysis. Modalities supported in `gpt-audio` and `gpt-audio-mini` models include: text, audio, and text + audio.

Here's a table of the supported modalities with example use cases:

| Modality input | Modality output | Example use case |
| --- | --- | --- |
| Text | Text + audio | Text to speech, audio book generation |
| Audio | Text + audio | Audio transcription, audio book generation |
| Audio | Text | Audio transcription |
| Text + audio | Text + audio | Audio book generation |
| Text + audio | Text | Audio transcription |

By using audio generation capabilities, you can achieve more dynamic and interactive AI applications. Models that support audio inputs and outputs allow you to generate spoken audio responses to prompts and use audio inputs to prompt the model.

## Supported models

The following OpenAI models support audio generation:

| Model | Audio generation? | Primary Use |
| --- | --- | --- |
| `gpt-audio` | ✔️ | Chat completions with spoken output |
| `gpt-4o-mini-tts` | ✔️ | Fast, scalable text-to-speech |
| `gpt-audio-mini` | ✔️ | Chat completions with spoken output |
| `gpt-realtime` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-1.5` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-2.1` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-2.1-mini` | ✔️ | Real‑time interactive voice |
| `gpt-realtime-mini` | ✔️ | Low‑latency audio streaming |
| `gpt-live-1` | ✔️ | Natural, full-duplex voice conversations with delegation of reasoning and tasks to a backend |
| `tts-1` / `tts-1-hd` | ✔️ | General‑purpose speech synthesis |

For information about region availability, see the [models and versions documentation](../foundry-models/concepts/models-sold-directly-by-azure).

Note

The [Realtime API](how-to/realtime-audio) uses the same underlying GPT-4o audio model as the completions API, but is optimized for low-latency, real-time audio interac

---

## 2.2.3 — Build a lightweight application by using Azure Speech in Foundry Tools
Query sent to microsoft_docs_search: Azure Speech SDK quickstart speech to text text to speech Foundry Tools Python
### Search results
- [Quickstart: Recognize and translate speech to text (programming-language-python)](https://learn.microsoft.com/azure/ai-services/speech-service/get-started-speech-translation#set-up-the-environment)
  - Search excerpt: # Quickstart: Recognize and translate speech to text (programming-language-python) ## Set up the environment The Speech SDK for Python is available as a [Python Package Index (PyPI) module](https://pypi.org/project/azure-cognitiveservices-speech/). The Speech SDK for Python is compatible with Windows, Linux, and macOS. 1. Install the [Microsoft Visual C++ Redistributable for Visual Studio 2015, 2017, 2019, and 2022](https://learn.microsoft.com/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170&preserve-view=true) for your platform. Restart your machine if this is your first installation of the package. 2. Use the x64 target architectu
- [Quickstart: Convert text to speech (programming-language-python)](https://learn.microsoft.com/azure/ai-services/speech-service/get-started-text-to-speech)
  - Search excerpt: # Quickstart: Convert text to speech (programming-language-python) [Reference documentation](https://learn.microsoft.com/en-us/python/api/azure-cognitiveservices-speech/) | [Package (PyPi)](https://pypi.org/project/azure-cognitiveservices-speech/) | [Additional samples on GitHub](https://aka.ms/speech/github-python) With Azure Speech in Foundry Tools, you can run an application that synthesizes a human-like voice to read text. You can change the voice, enter text to be spoken, and listen to the output on your computer's speaker. Tip You can try text to speech in the [Speech Studio Voice Gallery](https://aka.ms/speechstudio/voicegallery) witho
- [Quickstart: Recognize and convert speech to text (programming-language-python)](https://learn.microsoft.com/azure/ai-services/speech-service/get-started-speech-to-text#recognize-speech-from-a-microphone)
  - Search excerpt: # Quickstart: Recognize and convert speech to text (programming-language-python) ## Recognize speech from a microphone Tip Try out the [Azure Speech in Foundry Tools Toolkit](https://marketplace.visualstudio.com/items?itemName=ms-azureaispeech.azure-ai-speech-toolkit) to easily build and run samples on Visual Studio Code. Follow these steps to create a console application. 1. Open a command prompt window in the folder where you want the new project. Create a new file named *speech\_recognition.py*. 2. Run this command to install the Speech SDK: ```console  pip install azure-cognitiveservices-speech ``` 3. Copy the following code into *speech\
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/speech-service/get-started-speech-translation#set-up-the-environment
# Quickstart: Recognize and translate speech to text

::: zone pivot="programming-language-rest"

[Speech to text REST API reference](rest-speech-to-text) | [Speech to text REST API for short audio reference](rest-speech-to-text-short) | [Additional samples on GitHub](https://github.com/Azure-Samples/cognitive-services-speech-sdk)

The REST API doesn't support speech translation. Please select another programming language or tool from the top of this page.

::: zone-end

::: zone pivot="programming-language-python"

[Reference documentation](/en-us/python/api/azure-cognitiveservices-speech/) | [Package (PyPi)](https://pypi.org/project/azure-cognitiveservices-speech/) | [Additional samples on GitHub](https://aka.ms/speech/github-python)

In this quickstart, you run an application to translate speech from one language to text in another language.

Tip

Try out the [Azure Speech in Foundry Tools Toolkit](https://marketplace.visualstudio.com/items?itemName=ms-azureaispeech.azure-ai-speech-toolkit) to easily build and run samples on Visual Studio Code.

## Prerequisites

- An Azure subscription. You can [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- [Create an AI Services resource for Speech](https://portal.azure.com/#create/Microsoft.CognitiveServicesAIFoundry) in the Azure portal.
- Get the Speech resource key and endpoint. After your Speech resource is deployed, select **Go to resource** to view and manage keys.

## Set up the environment

The Speech SDK for Python is available as a [Python Package Index (PyPI) module](https://pypi.org/project/azure-cognitiveservices-speech/). The Speech SDK for Python is compatible with Windows, Linux, and macOS.

- Install the [Microsoft Visual C++ Redistributable for Visual Studio 2015, 2017, 2019, and 2022](/en-us/cpp/windows/latest-supported-vc-redist?view=msvc-170&amp;preserve-view=true) for your platform. Restart your machine if this is your first installation of the package.
- Use the x64 target architecture on Linux.

Install a version of [Python from 3.7 or later](https://www.python.org/downloads/). First check the [SDK installation guide](quickstarts/setup-platform?pivots=programming-language-python) for any more requirements

### Set environment variables

You need to authenticate your application to access Foundry Tools. This article shows you how to use environment variables to store your credentials. You can then access the environment variables from your code to authenticate your application. For production, use a more secure way to store and access your credentials.

Important

We recommend Microsoft Entra ID authentication with [managed identities for Azure resources](/en-us/azure/active-directory/managed-identities-azure-resources/overview) to avoid storing credentials with your applications that run in the cloud.

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If using API keys, store them securely in Azure Key Vault, rotate the keys regularly, and restrict access to Azure Key Vault using role based access control and network access restrictions. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](/en-us/azure/ai-services/authentication).

To set the environment variables for your Speech resource key and endpoint, open a console window, and follow the instructions for your operating system and development environment.

- To set the `SPEECH_KEY` environment variable, replace *your-key* with one of the keys for your resource.
- To set the `ENDPOINT` environment variable, replace *your-endpoint* with one of the endpoints for your resource.

# [Windows](#tab/windows)
```console
setx SPEECH_KEY your-key
setx ENDPOINT your-endpoint
```

Note

If you only need to access the environment variables in the current console, you can set the environment variable with `set` instead of `setx`.

After you add the environment variables, you might need to restart any programs that need to read the environment variables, including the console window. For example, if you're using Visual Studio as your editor, restart Visual Studio before you run the example.

# [Linux](#tab/linux)
##### Bash

Edit your *.bashrc* file, and add the environment variables:

```bash
export SPEECH_KEY=your-key
export ENDPOINT=your-endpoint
```

After you add the environment variables, run `source ~/.bashrc` from your console window to make the changes effective.

# [macOS](#tab/macos)
##### Bash

Edit your *.bash\_profile* file, and add the environment variables:

```bash
export SPEECH_KEY=your-key
export ENDPOINT=your-endpoint
```

After you add the environment variables, run `source ~/.bash_profile` from your console window to make the changes effective.

##### Xcode

For iOS and macOS development, you set the environment variables in Xcode. For example, follow these steps to set the environment variable in Xcode 13.4.1.

1. Select **Product** &gt; **Scheme** &gt; **Edit scheme**.
2. Select **Arguments** on the **Run** (Debug Run) page.
3. Under **Environment Variables** select the plus (+) sign to add a new environment variable.
4. Enter `SPEECH_KEY` for the **Name** and enter your Speech resource key for the **Value**.

To set the environment variable for your Speech resource endpoint, follow the same steps. Set `ENDPOINT` to the endpoint of your resource. For example, `https://YourResourceName.cognitiveservices.azure.com`.

For more configuration options, see [the Xcode documentation](https://help.apple.com/xcode/#/dev745c5c974).

---

## Translate speech from a microphone

Follow these steps to create a new console application.

1. Open a command prompt where you want the new project, and create a new file named `speech_translation.py`.
2. Run this command to install the Speech SDK:

    ```console
    pip install azure-cognitiveservices-speech
    ```
3. Copy the following code into `speech_translation.py`:

    ```Python
    import os
    import azure.cognitiveservices.speech as speechsdk
    
    def recognize_from_microphone():
        # This example requires environment variables named "SPEECH_KEY" and "ENDPOINT"
        # Replace with your own subscription key and endpoint, the endpoint is like : "https://YourResourceName.cognitiveservices.azure.com"
        speech_translation_config = speechsdk.translation.SpeechTranslationConfig(subscription=os.environ.get('SPEECH_KEY'), endpoint=os.environ.get('ENDPOINT'))
        speech_translation_config.speech_recognition_language="en-US"
    
        to_language ="it"
        speech_translation_config.add_target_language(to_language)
    
        audio_config = speech
### Code-sample search (microsoft_code_sample_search)
- description: Instantiates a SpeechSynthesizer with the given speech configuration and audio output configuration, then synthesizes speech asynchronously from the provided text and writes the output to the specified file.
package: azure-cognitiveservices-speech
language: python
 | https://learn.microsoft.com/azure/ai-services/speech-service/how-to-speech-synthesis?pivots=programming-language-python#synthesize-speech-to-a-file | language=python
speech_synthesizer = speechsdk.SpeechSynthesizer(speech_config=speech_config, audio_config=audio_config)
    speech_synthesis_result = speech_synthesizer.speak_text_async("I'm excited to try text to speech").get()
- description: Shows how to translate speech from English to multiple target languages using Azure Cognitive Services Speech SDK, then manually synthesize each translated text into separate audio files with corresponding neural voices.
package: azure-cognitiveservices-speech
language: python
 | https://learn.microsoft.com/azure/ai-services/speech-service/how-to-translate-speech?pivots=programming-language-python#synthesize-translations | language=python
import os
import azure.cognitiveservices.speech as speechsdk

speech_key, service_region = os.environ['SPEECH__SERVICE__KEY'], os.environ['SPEECH__SERVICE__REGION']
from_language, to_languages = 'en-US', [ 'de', 'en', 'it', 'pt', 'zh-Hans' ]

def translate_speech_to_text():
    translation_config = speechsdk.translation.SpeechTranslationConfig(
            subscription=speech_key, region=service_region)

    translation_config.speech_recognition_language = from_language
    for lang in to_languages:
        translation_config.add_target_language(lang)

    recognizer = speechsdk.translation.TranslationRecognizer(
            translation_config=translation_config)
    
    print('Say something...')
    translation_recognition_result = translation_recognizer.recognize_once()
    synthesize_translations(result=translation_recognition_result)

def synthesize_translations(translation_recognition_result):
    language_to_voice_map = {
        "de": "de-DE-KatjaNeural",
        "en": "en-US-AriaNeural",
        "it": "it-IT-ElsaNeural",
        "pt": "pt-BR-FranciscaNeural",
        "zh-Hans": "zh-CN-XiaoxiaoNeural"
    }
    print(f'Recognized: "{translation_
- description: Demonstrates how to perform a single-shot speech translation with automatic language identification using the Azure Cognitive Services Speech SDK in Python. It sets up translation parameters, specifies possible source languages for auto-detection, and processes the recognition result to print translations or detected language.
package: azure.cognitiveservices.speech
language: python
 | https://learn.microsoft.com/azure/ai-services/speech-service/language-identification?pivots=programming-language-python#run-speech-translation | language=python
import azure.cognitiveservices.speech as speechsdk
import time
import json

speech_key, service_endpoint = "YourSpeechResoureKey","YourServiceEndpoint"
weatherfilename="en-us_zh-cn.wav"

# set up translation parameters: source language and target languages
translation_config = speechsdk.translation.SpeechTranslationConfig(
    subscription=speech_key,
    endpoint=service_endpoint,
    speech_recognition_language='en-US',
    target_languages=('de', 'fr'))
audio_config = speechsdk.audio.AudioConfig(filename=weatherfilename)

# Specify the AutoDetectSourceLanguageConfig, which defines the number of possible languages
auto_detect_source_language_config = speechsdk.languageconfig.AutoDetectSourceLanguageConfig(languages=["en-US", "de-DE", "zh-CN"])

# Creates a translation recognizer using and audio file as input.
recognizer = speechsdk.translation.TranslationRecognizer(
    translation_config=translation_config, 
    audio_config=audio_config,
    auto_detect_source_language_config=auto_detect_source_language_config)

# Starts translation, and returns after a single utterance is recognized. The end of a
# single utterance is determined by listening for silenc

---

## 2.3.1 — Interpret visual input in prompts by using a deployed multimodal model
Query sent to microsoft_docs_search: Microsoft Foundry vision enabled chat model image input prompt quickstart
### Search results
- [Use vision-enabled chat models (ai-foundry-portal)](https://learn.microsoft.com/azure/foundry/openai/how-to/gpt-with-vision#start-a-chat-session-to-analyze-images)
  - Search excerpt: # Use vision-enabled chat models (ai-foundry-portal) ## Start a chat session to analyze images In this chat session, you're instructing the assistant to aid in understanding images that you input. 1. To start, make sure your image-capable deployment is selected in the **Deployment** dropdown. 2. In the context text box on the **Setup** panel, provide this prompt to guide the assistant: `"You're an AI assistant that helps people find information."` Or, you can tailor the prompt to your image or scenario.  Note  We recommend you update the System Message to be specific to the task in order to avoid unhelpful responses from the model. 3. Select 
- [Use vision-enabled chat models (ai-foundry-portal)](https://learn.microsoft.com/azure/foundry/openai/how-to/gpt-with-vision)
  - Search excerpt: # Use vision-enabled chat models (ai-foundry-portal) Vision-enabled chat models are large multimodal models (LMM) developed by OpenAI that can analyze images and provide textual responses to questions about them. They incorporate both natural language processing and visual understanding. The current vision-enabled models are the [o-series reasoning models](https://learn.microsoft.com/azure/foundry/openai/how-to/reasoning), GPT-5 series, GPT-4.1 series, GPT-4.5, GPT-4o series. The vision-enabled models can answer general questions about what's present in the images you upload. Tip To use vision-enabled models, you call the Chat Completion API 
- [Use vision-enabled chat models (ai-foundry-portal)](https://learn.microsoft.com/azure/foundry/openai/how-to/gpt-with-vision#go-to-foundry)
  - Search excerpt: # Use vision-enabled chat models (ai-foundry-portal) ## Go to Foundry Tip If you already have a vision-capable model deployed, skip to Start a chat session to analyze images. 1. Browse to [Foundry](https://ai.azure.com/?cid=learnDocs) and sign in with the credentials associated with your Azure OpenAI resource. During or after the sign-in workflow, select the appropriate directory, Azure subscription, and Azure OpenAI resource. 2. Select the project you'd like to work in. 3. On the left nav menu, select **Models + endpoints** and select **+ Deploy model**. 4. Choose an image-capable deployment by selecting model name: **gpt-4o** or **gpt-4o-mi
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/openai/how-to/gpt-with-vision#start-a-chat-session-to-analyze-images
# Use vision-enabled chat models

Vision-enabled chat models are large multimodal models (LMM) developed by OpenAI that can analyze images and provide textual responses to questions about them. They incorporate both natural language processing and visual understanding. The current vision-enabled models are the [o-series reasoning models](reasoning), GPT-5 series, GPT-4.1 series, GPT-4.5, GPT-4o series.

The vision-enabled models can answer general questions about what's present in the images you upload.

Tip

To use vision-enabled models, you call the Chat Completion API on a supported model that you have deployed. If you're not familiar with the Chat Completion API, see the [Vision-enabled chat how-to guide](/en-us/azure/ai-foundry/openai/how-to/chatgpt?tabs=python&amp;pivots=programming-language-chat-completions).

## Quickstart

Get started using images in your chats with Azure OpenAI in Microsoft Foundry Models.

::: zone pivot="ai-foundry-portal"

Use this article to get started using [Microsoft Foundry](https://ai.azure.com/?cid=learnDocs) to deploy and test a chat completion model with image understanding.

## Prerequisites

- An Azure subscription. [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- Once you have your Azure subscription, [create an Azure OpenAI resource](/en-us/azure/ai-foundry/openai/how-to/create-resource?pivots=web-portal). For more information about resource creation, see the [resource deployment guide](/en-us/azure/ai-foundry/openai/how-to/create-resource).
- A [Foundry project](/en-us/azure/ai-foundry/how-to/create-projects) with your Azure OpenAI resource added as a connection.

## Prepare your media

You need an image to complete this quickstart. You can use this sample image or any other image you have available.

[![Photo of a car accident that can be used to complete the quickstart.](/en-us/azure/foundry/media/quickstarts/multimodal-vision/car-accident.png)](/en-us/azure/foundry/media/quickstarts/multimodal-vision/car-accident.png#lightbox)

## Go to Foundry

Tip

If you already have a vision-capable model deployed, skip to Start a chat session to analyze images.

1. Browse to [Foundry](https://ai.azure.com/?cid=learnDocs) and sign in with the credentials associated with your Azure OpenAI resource. During or after the sign-in workflow, select the appropriate directory, Azure subscription, and Azure OpenAI resource.
2. Select the project you'd like to work in.
3. On the left nav menu, select **Models + endpoints** and select **+ Deploy model**.
4. Choose an image-capable deployment by selecting model name: **gpt-4o** or **gpt-4o-mini**. In the window that appears, select a name and deployment type. Make sure your Azure OpenAI resource is connected. For more information about model deployment, see the [resource deployment guide](/en-us/azure/ai-foundry/openai/how-to/create-resource).
5. Select **Deploy**.
6. Next, select your new model and select **Open in playground**. In the chat playground, the deployment you created should be selected in the **Deployment** dropdown.

## Playground

In this chat session, you instruct the assistant to aid you in understanding images that you input.

For general help with assistant setup, chat sessions, settings, and panels, refer to the [Chat quickstart](/en-us/azure/ai-foundry/openai/chatgpt-quickstart?tabs=command-line&amp;pivots=programming-language-studio).

## Start a chat session to analyze images

In this chat session, you're instructing the assistant to aid in understanding images that you input.

1. To start, make sure your image-capable deployment is selected in the **Deployment** dropdown.
2. In the context text box on the **Setup** panel, provide this prompt to guide the assistant: `"You're an AI assistant that helps people find information."` Or, you can tailor the prompt to your image or scenario.

    Note

    We recommend you update the System Message to be specific to the task in order to avoid unhelpful responses from the model.
3. Select **Apply changes** to save your changes.
4. In the chat session pane, select the attachment button and then **Upload image**. Choose your image.
5. Add the following prompt in the chat field: `Describe this image`, and then select the send icon to submit it.
6. The send icon is replaced by a stop button. If you select it, the assistant stops processing your request. For this quickstart, let the assistant finish its reply.
7. The assistant replies with a description of the image.
8. Ask a follow-up question related to the analysis of your image. You could enter, `"What should I highlight about this image to my insurance company?"`.
9. You should receive a relevant response similar to what's shown here:

    ```
    When reporting the incident to your insurance company, you should highlight the following key points from the image:  
    
    1. **Location of Damage**: Clearly state that the front end of the car, particularly the driver's side, is damaged. Mention the crumpled hood, broken front bumper, and the damaged left headlight.  
    
    2. **Point of Impact**: Indicate that the car has collided with a guardrail, which may suggest that no other vehicles were involved in the accident.  
    
    3. **Condition of the Car**: Note that the damage seems to be concentrated on the front end, and there is no visible damage to the windshield or rear of the car from this perspective.  
    
    4. **License Plate Visibility**: Mention that the license plate is intact and can be used for identification purposes.  
    
    5. **Environment**: Report that the accident occurred near a roadside with a guardrail, possibly in a rural or semi-rural area, which might help in establishing the accident location and context.  
    
    6. **Other Observations**: If there were any other circumstances or details not visible in the image that may have contributed to the accident, such as weather conditions, road conditions, or any other relevant information, be sure to include those as well.  
    
    Remember to be factual and descriptive, avoiding speculation about the cause of the accident, as the insurance company will conduct its own investigation.
    ```

## View and export code

At any point in the chat session, you can enable the **Show raw JSON** switch at the top of the chat window to see the conversation formatted as JSON. Heres' what it looks like at the beginning of the quickstart chat session:

```json
[{	"role": "system",	"content": [		"You are an AI assistant that helps people find information."	]},
]
```

## Clean up resources

If you want to clean up and remove an Azure OpenAI resource, you can delete the resource or resource group. Deleting the resource group also deletes any other resources associated with it.

- [Azure portal](../../../ai-services/multi-service-resource?pivots=azportal#clean

---

## 2.3.2 — Create new visual outputs by using generative models
Query sent to microsoft_docs_search: Azure OpenAI image generation models DALL-E prompt generated image Microsoft Foundry
### Search results
- [Quickstart: Generate images with Azure OpenAI in Azure AI Foundry Models (programming-language-studio)](https://learn.microsoft.com/azure/ai-foundry/openai/dall-e-quickstart)
  - Search excerpt: # Quickstart: Generate images with Azure OpenAI in Azure AI Foundry Models (programming-language-studio) Note The image generation API creates an image from a text prompt. It doesn't edit or create variations from existing images. Use this guide to get started generating images with Azure OpenAI in your browser with Azure AI Foundry. ## Prerequisites 1. An Azure subscription. [Create one for free](https://azure.microsoft.com/free/ai-services). 2. An Azure OpenAI resource created in a supported region. See [Region availability](https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/models#model-summary-table-and-region-availabilit
- [Azure OpenAI image generation models (programming-language-studio)](https://learn.microsoft.com/azure/foundry/openai/how-to/dall-e)
  - Search excerpt: # Azure OpenAI image generation models (programming-language-studio) Important The DALL-E image generation model `dall-e-3` was retired on March 4, 2026, and is no longer available for new deployments. Existing deployments are non-functional. Use a `gpt-image-` series model for image generation instead. See the [image generation how-to guide](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/dall-e) for updated instructions. OpenAI's image generation models create images from user-provided text prompts and optional images. This article explains how to use these models, configure options, and benefit from advanced image generati
- [Azure OpenAI image generation models (programming-language-python)](https://learn.microsoft.com/azure/foundry/openai/how-to/dall-e)
  - Search excerpt: # Azure OpenAI image generation models (programming-language-python) Important The DALL-E image generation model `dall-e-3` was retired on March 4, 2026, and is no longer available for new deployments. Existing deployments are non-functional. Use a `gpt-image-` series model for image generation instead. See the [image generation how-to guide](https://learn.microsoft.com/en-us/azure/ai-foundry/openai/how-to/dall-e) for updated instructions. OpenAI's image generation models create images from user-provided text prompts and optional images. This article explains how to use these models, configure options, and benefit from advanced image generati
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/foundry/openai/how-to/dall-e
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

## 2.3.3 — Build a lightweight application that includes vision capabilities
Query sent to microsoft_docs_search: Azure AI Vision image analysis SDK quickstart analyze image features Python
### Search results
- [Call the Image Analysis 4.0 Analyze API (programming-language-python)](https://learn.microsoft.com/azure/ai-services/computer-vision/how-to/call-analyze-image-40#select-the-image-to-analyze)
  - Search excerpt: # Call the Image Analysis 4.0 Analyze API (programming-language-python) ## Select the image to analyze You can select an image by providing a publicly accessible image URL, or by reading image data into the SDK's input buffer. See [Image requirements](https://learn.microsoft.com/azure/ai-services/computer-vision/overview-image-analysis?tabs=4-0#input-requirements) for supported image formats. ### Image URL You can use the following sample image URL. ```python # Define image URL image_url = "https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png" ``` ### Image buffer Alternatively, you can pass in the 
- [Quickstart: Image Analysis 4.0 (programming-language-python)](https://learn.microsoft.com/azure/ai-services/computer-vision/quickstarts-sdk/image-analysis-client-library-40#analyze-image)
  - Search excerpt: # Quickstart: Image Analysis 4.0 (programming-language-python) ## Analyze image 1. Open a command prompt where you want the new project, and create a new file named *quickstart.py*. 2. Run this command to install the Image Analysis SDK: ```console  pip install azure-ai-vision-imageanalysis ``` 3. Copy the following code into *quickstart.py*:  Tip  The code shows analyzing an image URL. You can also analyze an image from the program memory buffer. For more information, see the [Analyze Image how-to guide](https://learn.microsoft.com/azure/ai-services/computer-vision/how-to/call-analyze-image-40). 4. Then run the application with the `python` c
- [Quickstart: Image Analysis (programming-language-python)](https://learn.microsoft.com/azure/ai-services/computer-vision/quickstarts-sdk/image-analysis-client-library)
  - Search excerpt: # Quickstart: Image Analysis (programming-language-python) Caution The Image Analysis 4.0 service in Azure Vision in Foundry Tools is deprecated and will be retired on September 25, 2028, after which calls made to the service will fail. We recommend you switch to one of the available alternatives outlined in the [Migration guide](https://learn.microsoft.com/azure/ai-services/computer-vision/migration-options). This article explains how to set up a basic image tagging script by using the Image Analysis REST API or client libraries. The Analyze Image service provides you with AI algorithms for processing images and returning information about t
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/computer-vision/quickstarts-sdk/image-analysis-client-library-40#analyze-image
# Quickstart: Image Analysis 4.0

Caution

The Image Analysis 4.0 service in Azure Vision in Foundry Tools is deprecated and will be retired on September 25, 2028, after which calls made to the service will fail. We recommend you switch to one of the available alternatives outlined in the [Migration guide](../migration-options).

Get started with the Image Analysis 4.0 REST API or client SDK to set up a basic image analysis application. The Image Analysis service provides you with AI algorithms for processing images and returning information on their visual features. Follow these steps to install a package to your application and try out the sample code.

::: zone pivot="programming-language-csharp"

Use the Image Analysis client SDK for .NET to read text in an image and generate an image caption. This quickstart analyzes a remote image and prints the results to the console.

[Reference documentation](https://aka.ms/azsdk/image-analysis/ref-docs/csharp) | [Package (NuGet)](https://aka.ms/azsdk/image-analysis/package/nuget) | [Samples](https://aka.ms/azsdk/image-analysis/samples/csharp)

Tip

The Analysis 4.0 API can do many different operations. See the [Analyze Image how-to guide](../how-to/call-analyze-image-40) for examples that showcase all of the available features.

## Prerequisites

- An Azure subscription - [Create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn)

- The [Visual Studio IDE](https://visualstudio.microsoft.com/vs/) with workload **.NET desktop development** enabled. Or, if you don't plan on using Visual Studio IDE, you need the [.NET SDK](https://dotnet.microsoft.com/download/dotnet) installed.
- Once you have your Azure subscription, [create a Computer Vision resource](https://portal.azure.com/#create/Microsoft.CognitiveServicesComputerVision) in the Azure portal. In order to use the captioning feature in this quickstart, you must create your resource in one of the supported Azure regions (see [Image captions](/en-us/azure/ai-services/computer-vision/concept-describe-images-40)). After it deploys, select **Go to resource**.
    - You need the key and endpoint from the resource you create to connect your application to Azure Vision in Foundry Tools.
    - You can use the free pricing tier (`F0`) to try the service, and upgrade later to a paid tier for production.

## Set up application

Create a new C# application.

# [Visual Studio IDE](#tab/visual-studio)
Open Visual Studio, and under **Get started** select **Create a new project**. Set the template filters to *C#/All Platforms/Console*. Select **Console App** (command-line application that can run on .NET on Windows, Linux and macOS) and choose **Next**. Update the project name to *ImageAnalysisQuickstart* and choose **Next**. Select **.NET 6.0** or above, and choose **Create** to create the project.

### Install the client SDK

Once you've created a new project, install the client SDK by right-clicking on the project solution in the **Solution Explorer** and selecting **Manage NuGet Packages**. In the package manager that opens select **Browse**, check **Include prerelease**, and search for `Azure.AI.Vision.ImageAnalysis`. Select **Install**.

# [CLI](#tab/cli)
In a console window (such as cmd, PowerShell, or Bash), use the `dotnet new` command to create a new console app with the name `image-analysis-quickstart`. This command creates a simple "Hello World" C# project with a single source file: *Program.cs*.

```dotnet
dotnet new console -n image-analysis-quickstart
```

Change your directory to the newly created app folder. You can build the application with:

```dotnet
dotnet build
```

The build output should contain no warnings or errors.

```console
...
Build succeeded.
  0 Warning(s)
  0 Error(s)
...
```

### Install the client SDK

Within the application directory, install the Image Analysis SDK for .NET with the following command:

```dotnet
dotnet add package Azure.AI.Vision.ImageAnalysis --prerelease
```

---

## Create environment variables

In this example, write your credentials to environment variables on the local machine that runs the application.

Go to the Azure portal. If the resource you created in the **Prerequisites** section deployed successfully, select **Go to resource** under **Next steps**. You can find your key and endpoint under **Resource Management** on the **Keys and Endpoint** page of the Face resource. Your resource key isn't the same as your Azure subscription ID.

To set the environment variable for your key and endpoint, open a console window and follow the instructions for your operating system and development environment.

- To set the `VISION_KEY` environment variable, replace `<your_key>` with one of the keys for your resource.
- To set the `VISION_ENDPOINT` environment variable, replace `<your_endpoint>` with the endpoint for your resource.

Important

We recommend Microsoft Entra ID authentication with [managed identities for Azure resources](/en-us/azure/active-directory/managed-identities-azure-resources/overview) to avoid storing credentials with your applications that run in the cloud.

Use API keys with caution. Don't include the API key directly in your code, and never post it publicly. If using API keys, store them securely in Azure Key Vault, rotate the keys regularly, and restrict access to Azure Key Vault using role based access control and network access restrictions. For more information about using API keys securely in your apps, see [API keys with Azure Key Vault](/en-us/azure/key-vault/general/apps-api-keys-secrets).

For more information about AI services security, see [Authenticate requests to Azure AI services](/en-us/azure/ai-services/authentication).

# [Windows](#tab/windows)
```console
setx VISION_KEY <your_key>
```

```console
setx VISION_ENDPOINT <your_endpoint>
```

After you add the environment variables, you might need to restart any running programs that will read the environment variables, including the console window.

# [Linux](#tab/linux)
```bash
export VISION_KEY=<your_key>
```

```bash
export VISION_ENDPOINT=<your_endpoint>
```

After you add the environment variables, run `source ~/.bashrc` from your console window to make the changes effective.

---

## Analyze Image

From the project directory, open the *Program.cs* file that was created previously with your new project. Paste in the following code:

Tip

The code shows analyzing an image URL. You can also analyze a local image file, or an image from a memory buffer. For more information, see the [Analyze Image how-to guide](../how-to/call-analyze-image-40).

```csharp
using Azure;
using Azure.AI.Vision.ImageAnalysis;
using System;

public class Program
{
    static void AnalyzeImage()
    {
        string endpoint = Environment.GetEnvironmentVariable("VISION_ENDPOINT");
        string k
### Code-sample search (microsoft_code_sample_search)
- description: Installs the Azure AI Vision Image Analysis SDK for Python using pip.
package: azure-ai-vision-imageanalysis
language: python
 | https://learn.microsoft.com/azure/ai-services/computer-vision/quickstarts-sdk/image-analysis-client-library-40?pivots=programming-language-python#analyze-image | language=python
import os
    from azure.ai.vision.imageanalysis import ImageAnalysisClient
    from azure.ai.vision.imageanalysis.models import VisualFeatures
    from azure.core.credentials import AzureKeyCredential
    
    # Set the values of your computer vision endpoint and computer vision key
    # as environment variables:
    try:
        endpoint = os.environ["VISION_ENDPOINT"]
        key = os.environ["VISION_KEY"]
    except KeyError:
        print("Missing environment variable 'VISION_ENDPOINT' or 'VISION_KEY'")
        print("Set them before running this sample.")
        exit()
    
    # Create an Image Analysis client
    client = ImageAnalysisClient(
        endpoint=endpoint,
        credential=AzureKeyCredential(key)
    )
    
    # Get a caption for the image. This will be a synchronously (blocking) call.
    result = client.analyze_from_url(
        image_url="https://learn.microsoft.com/azure/ai-services/computer-vision/media/quickstarts/presentation.png",
        visual_features=[VisualFeatures.CAPTION, VisualFeatures.READ],
        gender_neutral_caption=True,  # Optional (default is False)
    )
    
    print("Image analysis results:")
    #
- description: Creates a Spark DataFrame containing an image URL, then uses the AnalyzeImage class to call the Azure Computer Vision service to analyze the image for various visual features such as categories, color, description, faces, objects, and tags, and finally displays the tags extracted from the image analysis.
language: python
 | https://learn.microsoft.com/azure/synapse-analytics/machine-learning/tutorial-build-applications-use-mmlspark#computer-vision-sample | language=python
# Create a dataframe with the image URL
df_images = spark.createDataFrame([
        ("https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/objects.jpg", )
    ], ["image", ])

# Run the Computer Vision service. Analyze Image extracts information from/about the images.
analysis = (AnalyzeImage()
    .setLocation("eastasia") # Set the location of your Azure AI services resource
    .setSubscriptionKey(ai_service_key)
    .setVisualFeatures(["Categories","Color","Description","Faces","Objects","Tags"])
    .setOutputCol("analysis_results")
    .setImageUrlCol("image")
    .setErrorCol("error"))

# Show the results of what you wanted to pull out of the images.
display(analysis.transform(df_images).select("image", "analysis_results.description.tags"))
- description: Creates a Spark DataFrame containing URLs of images to be analyzed by the Computer Vision service.
language: python
 | https://learn.microsoft.com/azure/synapse-analytics/machine-learning/overview-cognitive-services#computer-vision-sample | language=python
# Create a dataframe with the image URLs
base_url = "https://raw.githubusercontent.com/Azure-Samples/cognitive-services-sample-data-files/master/ComputerVision/Images/"
df = spark.createDataFrame(
    [
        (base_url + "objects.jpg",),
        (base_url + "dog.jpg",),
        (base_url + "house.jpg",),
    ],
    [
        "image",
    ],
)

# Run the Computer Vision service. Analyze Image extracts information from/about the images.
analysis = (
    AnalyzeImage()
    .setLocation(service_loc)
    .setSubscriptionKey(service_key)
    .setVisualFeatures(
        ["Categories", "Color", "Description", "Faces", "Objects", "Tags"]
    )
    .setOutputCol("analysis_results")
    .setImageUrlCol("image")
    .setErrorCol("error")
)

# Show the results of what you wanted to pull out of the images.
display(analysis.transform(df).select("image", "analysis_results.description.tags"))

---

## 2.4.1 — Extract information from documents and forms by using Azure Content Understanding in Foundry Tools
Query sent to microsoft_docs_search: Azure Content Understanding document analyzer forms extract fields schema official
### Search results
- [Choose an Azure AI targeted language processing technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/targeted-language-processing#azure-content-understanding)
  - Search excerpt: # Choose an Azure AI targeted language processing technology ## Azure Content Understanding | Feature | Description|  |  --- | ---  | | [Content extraction](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/document/overview#content-extraction) | Transforms unstructured documents into structured, machine-readable data. Captures printed and handwritten text, selection marks, barcodes, mathematical formulas, image elements, hyperlinks, and annotations. Preserves document structure, including paragraphs, tables, hierarchical sections, and figure elements. | | [Field extraction](https://learn.microsoft.com/en-us/azure/ai-s
- [What is a Content Understanding analyzer?](https://learn.microsoft.com/azure/ai-services/content-understanding/concepts/analyzer-reference#field-configuration)
  - Search excerpt: # What is a Content Understanding analyzer? ## Field configuration The `fieldSchema` property defines what structured data your analyzer extracts from content. It specifies the fields, their types, and how they should be extracted. ### Design intent: Structured extraction Field schemas transform unstructured content into structured, queryable data. The schema acts as both: 1. A **contract** defining what data is extracted 2. A **guide** for the AI model on what to look for and how to interpret it ### Field schema structure ### Field schema properties #### `name` 1. **Description:** Name of the schema, typically describing the content type or 
- [Choose an Azure AI targeted language processing technology](https://learn.microsoft.com/azure/architecture/data-guide/ai-services/targeted-language-processing#azure-content-understanding)
  - Search excerpt: # Choose an Azure AI targeted language processing technology ## Azure Content Understanding [Azure Content Understanding](https://learn.microsoft.com/en-us/azure/ai-services/content-understanding/overview) uses generative AI to extract structured fields from documents based on a schema that you define in natural language. Unlike Azure Document Intelligence, which relies on pretrained or custom-trained machine learning models tied to specific document layouts, Azure Content Understanding uses generative models to reason over document content and produce schema-aligned JSON or RAG-ready Markdown output. It also provides per-field confidence sco
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/content-understanding/document/overview#document-analyzer-capabilities
# Azure Content Understanding in Foundry Tools document solutions

Content Understanding offers sophisticated document analysis capabilities. Organizations can use these capabilities to convert unstructured content into actionable and organized data. Content Understanding can use [customizable analyzers](../concepts/prebuilt-analyzers) to expertly extract essential information, fields, and relationships from a diverse range of documents and forms.

Note

- As part of Azure Content Understanding capabilities, Azure Document Intelligence provides high-accuracy and reliable deterministic extraction from structured documents.
- Content Understanding also offers LLM-powered analyzers for complex, unstructured, and multimodal content.
- Together, they make it easier to prepare data for intelligent agents and applications that can read, analyze, and respond to real-world content with precision and speed.
- To compare both services and determine which best fits your scenario, see [Choose the right Azure AI tool for document processing](../choosing-right-ai-tool).

## Business use cases

Document analyzers can process complex documents in various formats and templates:

- **Contract lifecycle management:** Extract key fields, clauses, and obligations from various contract types.
- **Loan and mortgage applications:** Automate processing to enable quicker handling by banks, lenders, and government entities.
- **Financial services:** Analyze complex documents like financial reports and asset management reports.
- **Expense management:** Parse receipts and invoices from various retailers to validate expenses across different formats and templates.
- **Insurance policy analysis:** Parse the details of the insurance policy and build a complete understanding of the policy coverage and gaps using multistep reasoning, calculations, and validations.

## Key benefits

Content Understanding delivers powerful document analysis capabilities that are designed to address critical enterprise and business scenarios, such as retrieval-augmented generation (RAG) and robotic process automation. Key benefits include:

- **Intelligent search enablement:** Transform unstructured documents into structured, searchable data assets to improve information discoverability and accessibility across your organization.
- **Grounded data extraction:** Maintain clear traceability and localization of extracted data to facilitate efficient human-in-the-loop review processes and ensure transparency and compliance.
- **Confidence-driven automation:** Use built-in confidence scoring to intelligently automate document processing tasks to help you optimize resource allocation, reduce operational costs, and enhance decision-making accuracy.
- **Flexible customization:** Easily adapt and tailor document analyzers to align with specific business processes and workflows. Customization enables precise extraction and classification tailored to your organization's specific requirements.
- **Enhanced accuracy and reliability:** Achieve precise extraction and classification of critical business data to reduce errors and improve operational efficiency across automated workflows.
- **Agents ready:** Process your diverse input and deliver output in a standard format that's ready for an agent's workflow. Outputs can give your application an understanding of user intent, with data supported by a `strongly-typed` schema that makes it easier to quickly get data in a format ready for your code.

## Document analyzer capabilities

![Screenshot that shows document extraction flow.](../media/document/document-capabilities.png)

### Content extraction

Content extraction forms the foundation of Content Understanding document analysis capabilities. This process transforms unstructured documents into structured, machine-readable data. Content extraction precisely captures printed and handwritten text while it preserves the document's structure through advanced layout analysis:

- Content analysis
    - **Text**: Processes multilingual content, including both machine-printed and handwritten text from hundreds of languages.
    - **Selection marks**: Identifies and extracts selection indicators such as checkboxes, buttons, and similar markers.
    - **Barcode detection**: Scans and decodes information from over a dozen types of linear and two-dimensional barcodes.
    - **Mathematical formulas**: Captures and preserves complex mathematical expressions in LaTeX format.
    - **Image elements**: Locates and extracts images, figures, diagrams, and charts along with their related captions and annotations.
    - **Hyperlink elements**: Detects hyperlinks embedded within the document.
    - **Annotation elements**: Associates contents with its annotations such as strikethrough, underline, and highlight.
    - **Figure elements**: Detects and extracts figure elements into structured output.
    - **Signature detection**: Detects signatures and returns their location, along with any text recognized inside the signature region.
    - **Document metadata**: Extracts embedded metadata, such as author, creation date, and title, from supported file types.
- Structure analysis
    - **Paragraphs**: Detects and categorizes text segments based on their document context and role.
    - **Tabular data**: Recognizes and extracts table structures, including complex formats with spanning cells and multipage layouts.
    - **Hierarchical sections**: Maps content organization through section headers and nested content relationships.
- Retrieval-augmented generation (RAG)
    - **RAG solutions**: Content extraction forms the foundation of effective RAG systems by transforming raw multimodal data into structured, searchable formats that are optimized for retrieval. To learn more about building RAG solutions, see [Retrieval-augmented generation](../concepts/retrieval-augmented-generation).

#### Extraction mode

Use `extractionMode` to choose how to analyze document content. Use layout-aware extraction for structured documents, where tables, sections, and reading order matter. Use faster text-only extraction to produce clean Markdown for RAG and document ingestion scenarios.

### Field extraction

With field extraction, you can extract, classify, and generate structured data from various documents and forms that are customized to meet your requirements. The process of transforming unstructured content into organized, actionable information simplifies data management, improves searchability, and supports automated workflows.

For example, you can extract customer details, billing addresses, and itemized charges from invoices. You can also identify contractual parties, renewal dates, and payment terms in legal agreements.

To maximize efficiency, use prebuilt analyzer templates, such as templates tailored for invoices. You can also design custom analyzers from scratch to enhance precision through labelin

---

## 2.4.2 — Extract information from images by using Content Understanding
Query sent to microsoft_docs_search: Azure Content Understanding image analyzer extract data image official
### Search results
- [Image Analysis cognitive skill](https://learn.microsoft.com/azure/search/cognitive-search-skill-image-analysis)
  - Search excerpt: # Image Analysis cognitive skill Note [Foundry IQ (Azure AI Search)](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/what-is-foundry-iq) provides direct indexing and query APIs alongside higher-level knowledge source and knowledge base APIs for managed retrieval. Use the [Azure portal](https://portal.azure.com), [REST APIs](https://learn.microsoft.com/en-us/azure/search/search-api-versions#rest-apis), or [Azure SDKs](https://learn.microsoft.com/en-us/azure/search/search-api-versions#all-azure-sdks) to configure these capabilities, or connect agents to knowledge bases in the [Microsoft Foundry portal](https://ai.azure.com/?cid=
- [Quickstart: Use synchronous Content Understanding operations](https://learn.microsoft.com/azure/ai-services/content-understanding/quickstart/use-synchronous-rest-api#extract-text-from-an-image-with-read)
  - Search excerpt: # Quickstart: Use synchronous Content Understanding operations ## Extract text from an image with Read The following request sends an image as binary data to the synchronous Read operation (`prebuilt-read:analyzeBinaryInline`). Replace `{your-resource-endpoint}`, `{your-subscription-key}`, and the local file path with your values. ```bash curl --request POST \   --url 'https://{your-resource-endpoint}/contentunderstanding/analyzers/prebuilt-read:analyzeBinaryInline?api-version=2026-06-01-preview' \   --header 'Content-Type: application/octet-stream' \   --header 'Ocp-Apim-Subscription-Key: {your-subscription-key}' \   --data-binary '@D:\\Demo
- [Azure Content Understanding in Foundry Tools image solutions](https://learn.microsoft.com/azure/ai-services/content-understanding/image/overview)
  - Search excerpt: # Azure Content Understanding in Foundry Tools image solutions Azure Content Understanding standardizes the extraction of data from images, making it easier to analyze large volumes of unstructured image data. Standardized extraction speeds up time-to-value and simplifies integration into downstream analytical workflows. With the Content Understanding APIs, you can define schemas to specify the fields, descriptions, and output types for extraction. The service then analyzes your images and provides structured data that can be applied in various use cases, such as: 1. **Retrieval-augmented generation (RAG) applications:** Extract key details f
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/content-understanding/image/overview
# Azure Content Understanding in Foundry Tools image solutions

Azure Content Understanding standardizes the extraction of data from images, making it easier to analyze large volumes of unstructured image data. Standardized extraction speeds up time-to-value and simplifies integration into downstream analytical workflows. With the Content Understanding APIs, you can define schemas to specify the fields, descriptions, and output types for extraction. The service then analyzes your images and provides structured data that can be applied in various use cases, such as:

- **Retrieval-augmented generation (RAG) applications:** Extract key details from your images to build a robust index that powers user-facing chat experiences. This index enables users to ask questions and receive accurate answers based on the content of your images.
- **Financial analysis and business intelligence:** Analyze business performance charts and trends to generate real-time reports that help analysts, managers, and executives make faster, more informed decisions.
- **Manufacturing quality control:** Automate the detection of defects and anomalies, such as scratches, cracks, or misalignments, in production lines and manufacturing environments.
- **Shelf analysis and inventory management:** Detect, count, and extract specific details about retail products, optimizing operations, and improving customer satisfaction by ensuring products are well-stocked and properly organized.

## Key benefits

Content Understanding offers several key benefits for extracting information from images, including,

- **Enhanced data usability and structure:** By providing structured data, Content Understanding simplifies integration with databases, spreadsheets, and systems like Customer Relationship Management (CRM) or Enterprise Resource Planning (ERP) tools.
- **Improved accuracy for specific use cases:** Content Understanding enables targeted data extraction that aligns directly with your unique requirements, helping to improve model accuracy by focusing on the most important data points.
- **Faster and more cost-effective automation:** The extracting of only the necessary fields enables Content Understanding to streamlines automation. Thus allowing organizations to scale their data processing workflows efficiently and reduce the storage and processing of irrelevant data.

![Screenshot of a data flow diagram for image processing in content understanding.](../media/image/image-flow-diagram.jpg)

## Get started

Get started with processing images with Content Understanding by following our [REST API quickstart](../quickstart/use-rest-api?tabs=image) or visiting [Microsoft Foundry](https://aka.ms/cu-landing) for a no-code experience.

Note

Image analyzers are not optimized for scenarios where analysis is based primarily on extracted text. If your main goal is to extract and analyze text from images, consider using a document field extraction schema instead.

---

## 2.4.3 — Extract information from audio and video by using Content Understanding
Query sent to microsoft_docs_search: Azure Content Understanding audio video analyze transcript summary elements official
### Search results
- [Azure Content Understanding client library for .NET - version 1.1.0](https://learn.microsoft.com/dotnet/api/overview/azure/ai.contentunderstanding-readme?view=azure-dotnet)
  - Search excerpt: # Azure Content Understanding client library for .NET - version 1.1.0 Azure AI Content Understanding is a multimodal AI service that extracts semantic content from documents, video, audio, and image files. It transforms unstructured content into structured, machine-readable data optimized for retrieval-augmented generation (RAG) and automated workflows. Use the client library for Azure AI Content Understanding to: 1. **Extract document content** - Extract text, tables, figures, layout information, and structured markdown from documents (PDF, images with text or hand-written text, Office documents and more) 2. **Transcribe and analyze audio** 
- [AudioVisual analysis: extracting structured content](https://learn.microsoft.com/azure/ai-services/content-understanding/video/elements#audiovisual-elements)
  - Search excerpt: # AudioVisual analysis: extracting structured content ## AudioVisual elements The following audiovisual elements can be extracted: | Element | Audio Support | Video Support | Requires returnDetails|  |  --- | --- | --- | ---  | | **Markdown content** | ✓ | ✓ | No | | **Contents collection** | ✓ | ✓ | No | | **Transcript phrases** | ✓ | ✓ | Yes | | **Timing information** | ✓ | ✓ | No | | **Key frames** | ✗ | ✓ | No | | **Camera shots** | ✗ | ✓ | Yes | | **Field extraction** | ✓ | ✓ | No |  ### Markdown content elements For details on the markdown format for audiovisual content see [AudioVisual Markdown](https://learn.microsoft.com/azure/ai-ser
- [Azure AI Content Understanding client library for JavaScript - version 1.1.0](https://learn.microsoft.com/javascript/api/overview/azure/ai-content-understanding-readme?view=azure-node-latest)
  - Search excerpt: # Azure AI Content Understanding client library for JavaScript - version 1.1.0 Azure AI Content Understanding is a multimodal AI service that extracts semantic content from documents, video, audio, and image files. It transforms unstructured content into structured, machine-readable data optimized for retrieval-augmented generation (RAG) and automated workflows. Use the client library for Azure AI Content Understanding to: 1. **Extract document content** - Extract text, tables, figures, layout information, and structured markdown from documents (PDF, images with text or hand-written text, Office documents and more) 2. **Transcribe and analyze
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/content-understanding/video/elements#audiovisual-elements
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


---

## 2.4.4 — Build a lightweight application with information extraction capabilities by using Content Understanding
Query sent to microsoft_docs_search: Azure Content Understanding quickstart REST SDK analyze document application official
### Search results
- [Quickstart: Analyze a document with agentic mode](https://learn.microsoft.com/azure/ai-services/content-understanding/quickstart/agentic-mode)
  - Search excerpt: # Quickstart: Analyze a document with agentic mode In this quickstart, you create an agentic mode document analyzer in Azure Content Understanding, analyze one document, and review structured results. Choose Content Understanding Studio for a browser-based walkthrough or the REST API for a code-based workflow. Agentic mode connects information across a document, performs calculations, and returns fields that match your schema. Use it when an answer requires reasoning over evidence instead of extraction from a single location. Agentic mode requires API version `2026-06-01-preview`. For more information, see the [Agentic mode overview](https://
- [Quickstart: Analyze a document with agentic mode](https://learn.microsoft.com/azure/ai-services/content-understanding/quickstart/agentic-mode#analyze-a-document)
  - Search excerpt: # Quickstart: Analyze a document with agentic mode ## Analyze a document ### **Content Understanding Studio** Run the schema against your contract and check the generated answers against the document. 1. Select the uploaded contract, select the **Test** tab, and then select **Run analysis**. Agentic analysis can take a few minutes. 2. When analysis finishes, open **Test** > **Fields**. Check the parties and effective date against the contract. Compare the renewal and obligation summaries with the relevant clauses.  [![Screenshot of the Test tab showing generated contract fields, including the effective date and a termination notice period mar
- [Get started with Document Intelligence (programming-language-rest-api)](https://learn.microsoft.com/azure/ai-services/document-intelligence/quickstarts/get-started-sdks-rest-api?view=doc-intel-4.0.0)
  - Search excerpt: # Get started with Document Intelligence (programming-language-rest-api) Important 1. Azure Cognitive Services Form Recognizer is now Azure Document Intelligence in Foundry Tools. 2. Some platforms are still awaiting the renaming update. 3. All mention of Form Recognizer or Document Intelligence in our documentation refers to the same Azure service. **This content applies to:** 🟩 **v4.0 (GA)** **Earlier versions:** 🟦 [v3.1 (GA)](https://learn.microsoft.com/azure/ai-services/document-intelligence/quickstarts/get-started-sdks-rest-api?view=doc-intel-3.1.0&preserve-view=true) 🟦 [v3.0 (GA)](https://learn.microsoft.com/azure/ai-services/document-i
### Fetched with microsoft_docs_fetch: https://learn.microsoft.com/azure/ai-services/content-understanding/quickstart/use-rest-api
# Quickstart: Use Azure Content Understanding in Foundry Tools

::: zone pivot="programming-language-rest"

This quickstart shows you how to use the [Content Understanding REST API](/en-us/rest/api/contentunderstanding/content-analyzers?view=rest-contentunderstanding-2025-11-01&amp;preserve-view=true) to get structured data from multimodal content in document, image, audio, and video files.

Tip

For interactive scenarios that need an immediate response from Read or Layout, see [Quickstart: Use synchronous Content Understanding operations](use-synchronous-rest-api).

## Prerequisites

- An active Azure subscription. If you don't have an Azure account, [create one for free](https://azure.microsoft.com/pricing/purchase-options/azure-account?cid=msft_learn).
- A [Microsoft Foundry resource](https://portal.azure.com/#create/Microsoft.CognitiveServicesAIFoundry) created in a [supported region](/en-us/azure/ai-services/content-understanding/language-region-support). To create the resource, you need the **Contributor** role or higher on the target subscription or resource group.
- Set up default model deployments for your Content Understanding resource. By setting defaults, you create a connection to the Microsoft Foundry models you use for Content Understanding requests. Choose one of the following methods:
# [Content Understanding Studio](#tab/cu-studio)
1. Go to the [Content Understanding settings page](https://contentunderstanding.ai.azure.com/settings).
    2. Select the **+ Add resource** button in the upper left.
    3. Select the Foundry resource that you want to use and select **Next** &gt; **Save**.

        Ensure that the **Enable autodeployment for required models if no defaults are available** checkbox is selected. This selection allows Content Understanding Studio to deploy a standard model, a mini model, and an embeddings model for your resource. Different analyzers require different models. For the current list, see [Supported generative models](../service-limits#supported-generative-models).

 By taking these steps, you set up a connection between Content Understanding and Foundry models in your Foundry resource.

# [REST API](#tab/rest-api)
Important

API version `2026-06-01-preview` is in public preview. Previews are provided without a service-level agreement and aren't recommended for production workloads. For more information, see [Supplemental Terms of Use for Microsoft Azure Previews](https://azure.microsoft.com/support/legal/preview-supplemental-terms/) and the [Microsoft Products and Services Data Protection Addendum](https://www.microsoft.com/licensing/docs/view/Microsoft-Products-and-Services-Data-Protection-Addendum-DPA) ("DPA").
 By default, use GA API version `2025-11-01`. Use `2026-06-01-preview`only when you need preview features.
    1. In your Foundry resource, deploy the models required by your analyzers. For the current list, see [Supported generative models](../service-limits#supported-generative-models). For deployment instructions, see [Create model deployments in Microsoft Foundry portal](/en-us/azure/ai-foundry/foundry-models/how-to/create-model-deployments?pivots=ai-foundry-portal).
    2. Define default model deployments at the resource level. Before you run the following `cURL` command, make the following changes to the HTTP request:

        1. Replace `{endpoint}` and `{key}` with the corresponding values from your Foundry instance in the Azure portal.
        2. Replace `api-version=2025-11-01` with `api-version=2026-06-01-preview` to use preview features. For the full preview feature list, see [What's new in Azure AI Content Understanding](../whats-new).
        3. Replace `{completionModelName}` and `{embeddingModelName}` with supported model names.
        4. Replace `{completionDeploymentName}` and `{embeddingDeploymentName}` with your model deployment names.

        ```bash
        curl -i -X PATCH "{endpoint}/contentunderstanding/defaults?api-version=2026-06-01-preview" \
          -H "Ocp-Apim-Subscription-Key: {key}" \
          -H "Content-Type: application/json" \
          -d '{
                "modelDeployments": {
                  "{completionModelName}": "{completionDeploymentName}",
                  "{embeddingModelName}": "{embeddingDeploymentName}"
                }
              }'
        ```

---
- [cURL](https://everything.curl.dev/install/index.html) installed for your dev environment.

## Get started with a prebuilt analyzer

This quickstart uses prebuilt analyzers — no configuration required. To learn how to customize analyzers for your needs, see [Prebuilt analyzers](../concepts/prebuilt-analyzers).

### Send a file for analysis

Before running the following cURL command, make the following changes to the HTTP request:

- Replace `{endpoint}` and `{key}` with the corresponding values from your Foundry instance in the Azure portal.

#### POST request

# [Document](#tab/document)
This example uses the `prebuilt-invoice` analyzer to extract structured data from an invoice document.

```bash
curl -i -X POST "{endpoint}/contentunderstanding/analyzers/prebuilt-invoice:analyze?api-version=2025-11-01" \
  -H "Ocp-Apim-Subscription-Key: {key}" \
  -H "Content-Type: application/json" \
  -d '{
        "inputs":[{"url": "https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/refs/heads/main/data/invoice.pdf"}]
      }'  
```

# [Image](#tab/image)
This example uses the `prebuilt-imageSearch` analyzer to generate a description of the image.

```bash
curl -i -X POST "{endpoint}/contentunderstanding/analyzers/prebuilt-imageSearch:analyze?api-version=2025-11-01" \
  -H "Ocp-Apim-Subscription-Key: {key}" \
  -H "Content-Type: application/json" \
  -d '{
        "inputs":[
          {
            "url": "https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/refs/heads/main/data/pieChart.jpg"
          }          
        ]
      }'  
```

# [Audio](#tab/audio)
This example uses the `prebuilt-audioSearch` analyzer to extract the audio transcript, generate a summary, and perform speaker labeling.

```bash
curl -i -X POST "{endpoint}/contentunderstanding/analyzers/prebuilt-audioSearch:analyze?api-version=2025-11-01" \
  -H "Ocp-Apim-Subscription-Key: {key}" \
  -H "Content-Type: application/json" \
  -d '{
        "inputs":[
          {
            "url": "https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/refs/heads/main/data/audio.wav"
          }          
        ]
      }'  
```

# [Video](#tab/video)
This example uses the `prebuilt-videoSearch` analyzer to extract keyframes, transcript, and chapter segments from video.

```bash
curl -i -X POST "{endpoint}/contentunderstanding/analyzers/prebuilt-videoSearch:analyze?api-version=2025-11-01" \
  -H "Ocp-Apim-Subscription-Key: {key}" \
  -H "Content-Type: application/json" \
  -d '{
        
### Code-sample search (microsoft_code_sample_search)
- description: Uses the Azure Content Understanding Python SDK to analyze an image from a URL using the prebuilt-imageSearch analyzer, generating and printing a description summary of the image content.
package: azure-ai-contentunderstanding
language: python
 | https://learn.microsoft.com/azure/ai-services/content-understanding/quickstart/use-rest-api?pivots=programming-language-python#get-started-with-a-prebuilt-analyzer | language=python
from azure.ai.contentunderstanding.models import AnalysisInput

image_url = "https://raw.githubusercontent.com/Azure-Samples/azure-ai-content-understanding-assets/main/image/pieChart.jpg"

poller = client.begin_analyze(
    analyzer_id="prebuilt-imageSearch",
    inputs=[AnalysisInput(url=image_url)],
)
result = poller.result()

content = result.contents[0]
print(content.markdown)

summary = content.fields.get("Summary")
if summary and hasattr(summary, "value"):
    print(f"Summary: {summary.value}")
- description: Creates multiple analyzers for different content modalities (document, image, audio, video) using Azure Content Understanding client with authentication via DefaultAzureCredential and bearer token provider, iterating through configurations to create each analyzer and handle exceptions.
package: azure.identity, python.content_understanding_client
language: python
 | https://learn.microsoft.com/azure/ai-services/content-understanding/tutorial/build-rag-solution#create-analyzers | language=python
from pathlib import Path
from python.content_understanding_client import AzureContentUnderstandingClient
credential = DefaultAzureCredential()
token_provider = get_bearer_token_provider(credential, "https://cognitiveservices.azure.com/.default")

#set analyzer configs
analyzer_configs = [
    {
        "id": "doc-analyzer" + str(uuid.uuid4()),
        "template_path": "../analyzer_templates/content_document.json",
        "location": Path("../data/sample_layout.pdf"),
    },
    {
        "id": "image-analyzer" + str(uuid.uuid4()),
        "template_path": "../analyzer_templates/image_chart_diagram_understanding.json",
        "location": Path("../data/sample_report.pdf"),
    },
    {
        "id": "audio-analyzer" + str(uuid.uuid4()),
        "template_path": "../analyzer_templates/call_recording_analytics.json",
        "location": Path("../data/callCenterRecording.mp3"),
    },
    {
        "id": "video-analyzer" + str(uuid.uuid4()),
        "template_path": "../analyzer_templates/video_content_understanding.json",
        "location": Path("../data/FlightSimulator.mp4"),
    },
]

# Create Content Understanding client
content_understanding_client 
- description: Asynchronously analyzes a document from a URL using the prebuilt-documentSearch analyzer to extract markdown content and document-specific properties, authenticating with Azure credentials.
package: azure-ai-contentunderstanding, azure-core, azure-identity
language: python
 | https://learn.microsoft.com/python/api/overview/azure/ai-contentunderstanding-readme?view=azure-python#examples | language=python
import asyncio
import os
from dotenv import load_dotenv
from azure.ai.contentunderstanding.aio import ContentUnderstandingClient
from azure.ai.contentunderstanding.models import AnalysisInput, AnalysisResult, AnalysisContent, DocumentContent, AnalysisContentKind
from azure.core.credentials import AzureKeyCredential
from azure.identity.aio import DefaultAzureCredential

load_dotenv()

async def analyze_document():
    endpoint = os.environ["CONTENTUNDERSTANDING_ENDPOINT"]
    key = os.getenv("CONTENTUNDERSTANDING_KEY")
    credential = AzureKeyCredential(key) if key else DefaultAzureCredential()

    async with ContentUnderstandingClient(endpoint=endpoint, credential=credential) as client:
        file_url = "https://github.com/Azure-Samples/azure-ai-content-understanding-python/raw/refs/heads/main/data/invoice.pdf"
        
        # Analyze document using prebuilt-documentSearch
        poller = await client.begin_analyze(
            analyzer_id="prebuilt-documentSearch", 
            inputs=[AnalysisInput(url=file_url)]
        )
        result: AnalysisResult = await poller.result()
        
        # Extract markdown content
        content: AnalysisC
