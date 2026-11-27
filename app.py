
import streamlit as st
import json
import os
from dotenv import load_dotenv
from groq import Groq

# Load environment variables from local .env file
load_dotenv()

# Configure Streamlit page
st.set_page_config(
    page_title="Smart Product Recommendation System",
    page_icon="💻",
    layout="wide"
)

st.title("💻 Smart Product Recommendation System")
st.write("AI-powered laptop recommendations for students")

# Initialize Groq API key
api_key = os.getenv("GROQ_API_KEY")

# Read API key from Streamlit Cloud Secrets
if not api_key:
    try:
        api_key = st.secrets["GROQ_API_KEY"]
    except Exception:
        api_key = None


# Load product database
def load_products():
    with open("products.json", "r", encoding="utf-8") as file:
        return json.load(file)


# Generate AI recommendation
def generate_recommendation(customer_query, products):

    if not api_key:
        return (
            "Groq API key not found. "
            "Please check your local .env file "
            "or Streamlit Cloud Secrets."
        )

    client = Groq(api_key=api_key)

    prompt = f"""
    You are an intelligent e-commerce product recommendation assistant.

    Customer requirement:
    {customer_query}

    Available products:
    {json.dumps(products, indent=2)}

    Your tasks:
    1. Understand the customer's requirements.
    2. Recommend suitable laptop specifications.
    3. Explain minimum RAM requirements.
    4. Suggest a suitable processor.
    5. Recommend storage requirements.
    6. Compare the available laptops.
    7. Select the best laptop within the customer's budget.

    Important:
    - Recommend only products from the provided database.
    - Do not invent product prices or specifications.
    - Use only the specifications available in the database
      when comparing products.
    - Explain recommendations in simple language.
    - If no product matches the budget, clearly explain that.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a helpful laptop recommendation expert."
                )
            },
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# Display product database
st.subheader("Available Laptops")

products = load_products()

for product in products:
    with st.expander(product["name"]):
        st.write("Brand:", product["brand"])
        st.write("Price: ₹", product["price"])
        st.write("Processor:", product["processor"])
        st.write("RAM:", product["ram"])
        st.write("Storage:", product["storage"])
        st.write("GPU:", product["gpu"])

st.divider()

# Customer input
st.subheader("Ask AI for Laptop Recommendations")

customer_query = st.text_area(
    "Enter your requirements",
    placeholder=(
        "I need a laptop for BTech, budget ₹60,000, "
        "Python programming and machine learning basics."
    )
)

if st.button("Generate AI Recommendation"):

    if customer_query.strip():

        with st.spinner("AI is analyzing your requirements..."):

            try:
                result = generate_recommendation(
                    customer_query,
                    products
                )

                st.subheader("AI Recommendation")
                st.markdown(result)

            except Exception as e:
                st.error(f"Error: {e}")

    else:
        st.warning("Please enter your requirements.")
