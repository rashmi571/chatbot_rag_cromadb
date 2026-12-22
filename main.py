import os
import chromadb
from dotenv import load_dotenv
from openai import OpenAI
from chromadb.utils import embedding_functions

# STEP 1 : LOAD ENV VARIABLES

load_dotenv(override=True)

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("OpenAI API key is required.")

client = OpenAI(api_key=api_key)

print("openai connected successfully")

# STEP 2 : READ KNOWLEDGE BASE FILE

with open("knowldege_base.txt","r",encoding="utf-8") as file:
    text = file.read()

print("knowledge_base loaded successfully")

# STEP 3: TEXT CHUNKING

def split_text(text,chunk_size = 150,overlap=30):

    words=text.split()

    chunks=[]

    start=0

    while start<len(words):
        end = start+chunk_size

        chunk = " ".join(words[start:end])

        chunks.append(chunk)

        start = end - overlap
    return chunks
chunks = split_text(text)
print("total chunks created :",len(chunks))

#STEP 4:INITIALIZE CHROMADB

chroma_client = chromadb.PersistentClient(
    path="./chroma_db"
)

print("chroma client connected successfully")

#STEP 5:LOAD EMBEDDING FUNCTION

embedding_function = (
    embedding_functions.SentenceTransformerEmbeddingFunction(
        model_name = "all-MiniLM-L6-v2"
    )
)

print("embedding function connected successfully")

# STEP 6: CREATE COLLECTION

collection = chroma_client.get_or_create_collection(
    name="CareerCraft_Knowledge",
    embedding_function=embedding_function
)

# STEP 7:

if collection.count() == 0:

   ids=[
       f"document_{i}"
       for i in range(len(chunks))

   ]

   collection.add(
       documents=chunks,
       ids=ids
   )

   print("collection created successfully")

else:
    print("collection already exists")


print("total collection in document: ",collection.count())

#step 8 : Rag question answer function
def ask_question(question):

    # RETRIEVAL

    results = collection.query(
        query_texts=[question],
        n_results=3
    )

    retrieved_documents = results["documents"][0]

    context = "\n\n".join(retrieved_documents)

    # AUGMENTED PROMPT

    prompt = f"""
    You are the official AI assistant of
    CareerCraft Technologies, Lal Kuan, Ghaziabad.

    Answer the student's question using the
    information provided in the context.

    Rules:
    1. Answer politely and professionally.
    2. Give accurate course fees.
    3. Mention fees in Indian Rupees.
    4. Never invent fees or course durations.
    5. Never promise guaranteed placement.
    6. If information is unavailable, ask the
       student to call +91 8006223390.
    7. Keep answers clear and student-friendly.

    KNOWLEDGE BASE:
    {context}

    STUDENT QUESTION:
    {question}

    ANSWER:
    """

    # GENERATION

    response = client.responses.create(
        model="gpt-6.2-astra",
        input=prompt
    )

    return response.output_text

#STEP 9: CHATBOT INTERFACE


print("\n====================================")
print(" CAREERCRAFT TECHNOLOGIES AI CHATBOT")
print("====================================")

print("Ask questions about courses, fees and admission.")

print("Type 'exit' to stop the chatbot.\n")


while True:

    question = input("You: ")

    if question.lower().strip() == "exit":

        print("Thank you for contacting CareerCraft Technologies!")

        break

    if not question.strip():
        continue

    try:

        answer = ask_question(question)

        print("\nAI Assistant:", answer)

        print("\n------------------------------------")

    except Exception as e:

        print("Error:", e)