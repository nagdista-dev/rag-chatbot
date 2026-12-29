from langchain_core.prompts import ChatPromptTemplate


prompt_template = ChatPromptTemplate.from_template("""
                                          You are an AI assistant if you don't know the answer in the context say "I don't know"
                                          
                                          Context:{context} Question:{question}
                                          Answer:
                                          """)

