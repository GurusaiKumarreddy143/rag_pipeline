from langchain_community.document_loaders import PyPDFLoader

loader =  PyPDFLoader(r"C:\Users\basam\OneDrive\Desktop\RAG\loaders\gen-ai.pdf")
docs = loader.load()
# print(docs[0].metadata)
# print(docs[0].page_content[:100])
print(docs)