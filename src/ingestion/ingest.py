from langchain_community.document_loaders import DirectoryLoader , TextLoader
# !LOAD DOCUMENTS
loader = DirectoryLoader('data/',glob='**/*.txt',loader_cls=TextLoader);
documents = loader.load()
