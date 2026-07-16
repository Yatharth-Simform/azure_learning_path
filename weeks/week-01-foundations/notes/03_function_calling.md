# Function Calling - Azure AI Foundry

## Objective

Learn how to use Function Calling with Azure AI Foundry and the OpenAI SDK to invoke Python functions from an LLM.

## Use Case

Student Result Assistant that can:

- Fetch student results
- Calculate percentage
- Get topper information

## Tools Used

- `get_student_result()`
- `calculate_percentage()`
- `get_topper()`

## Flow

```text
User Question
      ↓
LLM decides tool
      ↓
Python function executes
      ↓
Tool response returned
      ↓
LLM generates final answer
```

## Key Concepts Learned

- Function Calling
- Tool Definitions
- Tool Selection (`tool_choice="auto"`)
- Structured Inputs
- Structured Outputs
- Basic Tool Chaining

Example tool chain:

```text
get_student_result()
        ↓
calculate_percentage()
```

## Example Questions

```text
Show result for Yatharth

What is Yatharth's percentage?

Get marks for Rahul

Who is the topper?

Show result for Amit

Calculate percentage for Rahul
```


## Azure AI Foundry Topics Covered

✅ Azure OpenAI Model Deployment  
✅ OpenAI SDK Integration  
✅ Function Calling  
✅ Tool Execution  
✅ Structured JSON Input/Output  
✅ Agentic Workflow Fundamentals

## Takeaway

Function Calling enables an LLM to interact with external systems and business logic instead of generating answers from model knowledge alone. This is a foundational concept for Azure AI Foundry Agents, Agent Framework, and enterprise AI applications.

## Next Topic

➡️ Embeddings and Semantic Search