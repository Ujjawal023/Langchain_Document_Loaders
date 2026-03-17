from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader('Langchain_Document_Loaders\ml.pdf')

docs = loader.load()

print(len(docs))
print(docs[0].page_content)
print(docs[0].metadata)