from langchain_community.document_loaders import WebBaseLoader

loader = WebBaseLoader("https://reference.langchain.com/python/langchain-community/document_loaders")

docs = loader.load()

print(docs[0].page_content[:500])