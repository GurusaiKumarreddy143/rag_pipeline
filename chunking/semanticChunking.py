from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.document_loaders import TextLoader

loader = TextLoader(r"C:\Users\basam\OneDrive\Desktop\RAG\loaders\todays_news.txt",encoding="utf8")
docs = loader.load()

# initilize package 
embeddings = HuggingFaceEmbeddings(
    model_name = "sentence-transformers/all-miniLM-L6-v2"
)
# initilize package 
# splitter = SemanticChunker(
#     embeddings
# )

splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile",
    breakpoint_threshold_amount=50
)

chunks = splitter.split_documents(docs)
print(chunks)