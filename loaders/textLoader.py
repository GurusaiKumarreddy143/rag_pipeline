from langchain_community.document_loaders import TextLoader

loader = TextLoader(r"C:\Users\basam\OneDrive\Desktop\RAG\loaders\todays_news.txt",encoding="utf8")
docs = loader.load()

print(docs)


question = "what happpen to jasprit bumrah ?"