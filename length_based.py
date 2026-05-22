from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('1.pdf')

docs = loader.lazy_load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=''
)

result = splitter.split_documents(docs)

for i, doc in enumerate(result):
    print(f'Chunk {i}: {doc.page_content}\n')