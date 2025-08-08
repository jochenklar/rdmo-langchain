import marimo

__generated_with = "0.14.16"
app = marimo.App(width="medium")


@app.cell
def _():
    import json
    return (json,)


@app.cell
def _():
    from dotenv import load_dotenv
    success = load_dotenv()
    return


@app.cell
def _():
    from rich import print
    return (print,)


@app.cell
def _():
    from langchain.prompts import ChatPromptTemplate, MessagesPlaceholder
    from langchain_core.messages import HumanMessage, AIMessage
    from langchain_core.runnables import RunnableMap
    from langchain_openai import ChatOpenAI
    return (
        AIMessage,
        ChatOpenAI,
        ChatPromptTemplate,
        HumanMessage,
        MessagesPlaceholder,
        RunnableMap,
    )


@app.cell
def _():
    system_prompt = (
        "You are a helpful bot, you use your deep knowledge of research data management "
        "to help the user to describe their research project and the data management therein."
    )
    return (system_prompt,)


@app.cell
def _(json):
    with open('project.json', "r", encoding="utf-8") as f:
        project_data = json.load(f)
        project_str = json.dumps(project_data)
    return (project_str,)


@app.cell
def _():
    chat_history = []
    return (chat_history,)


@app.cell
def _(ChatOpenAI):
    llm = ChatOpenAI(model="chatgpt-4o-latest")
    return (llm,)


@app.cell
def _(ChatPromptTemplate, MessagesPlaceholder):
    prompt = ChatPromptTemplate.from_messages([
        ("system", "{system_prompt}"),
        MessagesPlaceholder(variable_name="chat_history"),
        ("human", "Project:\n{project}\n\nQuestion: {input}")
    ])
    return (prompt,)


@app.cell
def _(RunnableMap, chat_history, llm, project_str, prompt, system_prompt):
    chain = (
        RunnableMap({
            "system_prompt": lambda _: system_prompt,
            "chat_history": lambda _: chat_history,
            "project": lambda _: project_str,
            "input": lambda x: x["input"]
        })
        | prompt
        | llm
    )
    return (chain,)


@app.cell
def _(AIMessage, HumanMessage, chain, chat_history):
    async def ask(user_input):
        chat_history.append(HumanMessage(content=user_input))
        response = await chain.ainvoke({"input": user_input})
        chat_history.append(AIMessage(content=response.content))
        return response.content
    return (ask,)


@app.cell
async def _(ask, print):
    print(await ask('What are my keywords'))
    return


@app.cell
async def _(ask, print):
    print(await ask('Und jetzt auf Französisch!'))
    return


@app.cell
def _():
    return


if __name__ == "__main__":
    app.run()
