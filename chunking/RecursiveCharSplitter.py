from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
Once the documents are cleaned, they are divided into smaller pieces using text splitters. Chunking is necessary because LLMs have context length limitations and cannot process extremely large documents in a single request. Common text splitters include CharacterTextSplitter, RecursiveCharacterTextSplitter, TokenTextSplitter, and MarkdownHeaderTextSplitter. Choosing the correct chunk size and chunk overlap is very important because chunks that are too small may lose context, while chunks that are too large may exceed token limits or reduce retrieval quality. Chunk overlap helps preserve important information across adjacent chunks, ensuring smoother context during retrieval.

Jos Buttler has made T20 history by surpassing Kieron Pollard to become the all-time leading run-scorer in men's T20 cricket, reaching 14,833 runs. Meanwhile, international and domestic cricket is heating up with India preparing for their upcoming Test series against Sri Lanka and England naming a revamped Test setup
   
New movie content arriving in theaters and streaming platforms features recent theatrical releases like Prahaar and streaming additions on services like Netflix and.
   
Introducing new content to students requires active engagement strategies that connect unfamiliar ideas to prior knowledge, transforming passive listening into meaningful participation Introducing new content to students requires active engagement strategies that connect unfamiliar ideas to prior knowledge, transforming passive listening into meaningful participation
   
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=400,       # Should be greater than chunk_overlap
    chunk_overlap=100
)

chunks = splitter.split_text(text)

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}")
    print(chunk)