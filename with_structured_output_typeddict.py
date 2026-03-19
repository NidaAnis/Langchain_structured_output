from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
from typing import TypedDict, Annotated, Optional, Literal

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id="meta-llama/Llama-3.1-8B-Instruct",
    task="text-generation"
)
model = ChatHuggingFace(llm=llm)

#schema 

class Review(TypedDict):
    key_themes: Annotated[list[str],"write down all the key themes discussed in the review in a list"]
    summary: Annotated[str, "A brief summary of review"]
    sentiment: Annotated[Literal["pos","neg"], "Return sentiment of the review either negative or neutral"]
    pros: Annotated[Optional[list[str]],"Write down all the pros inside a list"]
    cons: Annotated[Optional[list[str]],"Write down all the cons inside a list"]
    name: Annotated[Optional[str], "Write th ename of the reviewer."]

structured_model = model.with_structured_output(Review)

result = structured_model.invoke("""The hardware is great, but the software feels bloated. There are too many pre-installed apps that I can't remove. Also, the UI looks outdated compared to other brands.
 Hoping for a software update to fix this.
Review by Nida""" )

print(result["name"])
#print(result['summary'])
#print(result['sentiment'])
