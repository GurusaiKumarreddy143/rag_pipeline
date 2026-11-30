from langchain_text_splitters import CharacterTextSplitter

text = """
Generative AI is changing the world.
LLMs are becoming powerful.
RAG helps LLMs access private data.
"""

splitter = CharacterTextSplitter(
    chunk_size=20,       # Should be greater than chunk_overlap
    chunk_overlap=5
)

chunks = splitter.split_text(text)

print(chunks)