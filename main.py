from src.retrievel.retriever import question, retrieved_docs
from src.prompts.main_prompts import prompt_template
from src.llms.groq import llm

context = "\n\n".join(document.page_content for document in retrieved_docs)
formatted_prompt = prompt_template.format(context=context, question=question)
response = llm.invoke(formatted_prompt)
print(response.content)
