from langchain_text_splitters import TokenTextSplitter

text = """
Generative AI is changing the world.
LLMs are becoming powerful.
RAG helps LLMs access private data.
"""

splitter = TokenTextSplitter(
    chunk_size=50,       # Should be greater than chunk_overlap
    chunk_overlap=10
)

chunks = splitter.split_text(text)

for chunk in chunks:
    print(chunk)