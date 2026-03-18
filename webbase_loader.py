from langchain_community.document_loaders import TextLoader
from langchain_groq import ChatGroq
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from langchain_community.document_loaders import WebBaseLoader

from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(model='llama-3.1-8b-instant')

prompt = PromptTemplate(
    template="Answer the following question \n {question} from the following text - \n {text}",
    input_variables=['text', 'question']
)

parser = StrOutputParser()

url = "https://www.apple.com/in/shop/buy-mac/macbook-air/13-inch"

loader = WebBaseLoader(url)

docs = loader.load()

chain = prompt | model |parser

result = chain.invoke({'question':'what is the product that we are talking about', 'text':docs[0].page_content})

print(result)