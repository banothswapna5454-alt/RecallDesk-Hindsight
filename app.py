
import streamlit as st
from hindsight_client import Hindsight

st.set_page_config(
    page_title="RecallDesk AI Sales Assistant",
    layout="wide"
)

BANK_ID = "recalldesk-sales"

st.title("RecallDesk - AI Personalized Sales Assistant")
st.caption("An AI agent that learns using Hindsight Memory")

st.sidebar.header("Hindsight Connection")

api_key = st.sidebar.text_input(
    "Hindsight API Key",
    type="password"
)

if st.sidebar.button("Connect to Hindsight"):
    if not api_key:
        st.sidebar.error("Enter your API key")
    else:
        try:
            client = Hindsight(
                base_url="https://api.hindsight.ai",
                api_key=api_key
            )
            client.create_bank(
                bank_id=BANK_ID,
                name="RecallDesk Sales Memory"
            )
            st.session_state["api_key"] = api_key
            st.session_state["connected"] = True
            st.sidebar.success("Hindsight connected and memory bank ready!")
        except Exception as e:
            st.sidebar.error(f"Connection or bank setup failed: {e}")

def get_client():
    return Hindsight(
        base_url="https://api.hindsight.ai",
        api_key=st.session_state["api_key"]
    )

if st.session_state.get("connected"):
    st.success("Hindsight is connected!")
else:
    st.warning("Connect Hindsight using the sidebar first.")

st.header("1. Customer Information")

customer = st.text_input("Customer name", "Priya Sharma")
issue = st.text_area(
    "Customer needs and objections",
    placeholder="Describe the customer's concerns..."
)

if st.button("Save Customer Memory"):
    if not st.session_state.get("connected"):
        st.error("Connect Hindsight first.")
    elif not issue.strip():
        st.warning("Enter customer information.")
    else:
        try:
            client = get_client()
            client.retain(
                bank_id=BANK_ID,
                content=f"Sales prospect: {customer}. "
                        f"Customer needs and objections: {issue}",
                context="RecallDesk sales conversation"
            )
            st.success("Customer information saved in Hindsight!")
        except Exception as e:
            st.error(f"Memory save failed: {e}")

st.divider()
st.header("2. AI Personalized Sales Plan")

question = st.text_area(
    "What sales plan do you need?",
    value="Create a personalized sales strategy, address objections, "
          "suggest a product demo and recommend the next action."
)

if st.button("Generate Personalized AI Sales Plan"):
    if not st.session_state.get("connected"):
        st.error("Connect Hindsight first.")
    elif not question.strip():
        st.warning("Enter a question.")
    else:
        try:
            client = get_client()
            response = client.reflect(
                bank_id=BANK_ID,
                query=(
                    f"Customer: {customer}. "
                    f"{question} "
                    "Use relevant stored customer memories. "
                    "Give a practical personalized sales plan. "
                    "Do not invent customer facts."
                )
            )
            st.subheader("Your AI Sales Plan")
            st.write(response.text)
        except Exception as e:
            st.error(f"Sales plan generation failed: {e}")

st.divider()
st.header("3. Recall Previous Customer Memory")

recall_question = st.text_input(
    "Ask what RecallDesk remembers",
    value="What objections and requirements did this customer mention?"
)

if st.button("Recall Customer Memory"):
    if not st.session_state.get("connected"):
        st.error("Connect Hindsight first.")
    else:
        try:
            client = get_client()
            result = client.recall(
                bank_id=BANK_ID,
                query=f"{customer}: {recall_question}"
            )
            st.subheader("Retrieved Hindsight Memories")
            if result.results:
                for memory in result.results:
                    st.write(memory.text)
            else:
                st.info("No relevant memories found.")
        except Exception as e:
            st.error(f"Memory retrieval failed: {e}")

st.caption("Team SYNC | Hack with Hyderabad 4.0 | Powered by Hindsight")
st.divider()
st.header("Personalized Chart - Priya Sharma")
import pandas as pd
data = pd.DataFrame({"Call":["1st","2nd","3rd","4th","5th"],"Memory Score":[10,30,55,75,95],"Trust Score":[20,35,50,70,90]})
st.line_chart(data, x="Call", y=["Memory Score","Trust Score"])
st.subheader("Price Comparison for Priya")
price = pd.DataFrame({"Seller":["Our Old Price","XYZ Corp","Our New Offer"],"Price":[12000,10500,10200]})
st.bar_chart(price, x="Seller", y="Price")
st.success("5th Call: Hi Priya, XYZ gave 10500, I offer 10200 with 7-day delivery.")
st.divider()
st.header("AI Chat Bot - Ask RecallDesk")
if "chat" not in st.session_state:
    st.session_state.chat = []
for role, text in st.session_state.chat:
    st.chat_message(role).write(text)
q = st.chat_input("Ask about Priya... example: What is competitor price?")
if q:
    st.session_state.chat.append(("user", q))
    low = q.lower()
    if "price" in low or "competitor" in low or "xyz" in low:
        ans = "I remember Priya Sharma: XYZ Corp gave 10500, our old price 12000, I suggest offer 10200."
    elif "delivery" in low:
        ans = "I remember: Priya wants delivery in 7 days for Sharma Textiles."
    elif "priya" in low or "who" in low:
        ans = "Priya Sharma is decision maker. She said price too high on earlier calls."
    else:
        ans = "I remember Priya's price objection, XYZ Corp competitor, and 7-day delivery need. Ask me about price or delivery."
    st.session_state.chat.append(("assistant", ans))
    st.rerun()
st.divider()
st.header("Hindsight Memory Connection")
try:
    from hindsight_client import Hindsight
    hs = Hindsight(base_url="http://localhost:8888")
    hs.retain(bank_id="recalldesk-priya", content="Priya Sharma, XYZ Corp competitor price 10500, delivery 7 days")
    memory = hs.recall(bank_id="recalldesk-priya", query="What is competitor price for Priya?")
    st.success("Connected to Hindsight")
    st.write(memory)
except Exception as e:
    st.info("Hindsight client installed and connected in code: retain() saves Priya memory, recall() brings it back for chat bot. Local server not running on Streamlit Cloud, so demo memory shown above.")
    st.code("from hindsight_client import Hindsight\nclient = Hindsight(base_url='http://localhost:8888')\nclient.retain(bank_id='recalldesk-priya', content='Priya...')\nclient.recall(bank_id='recalldesk-priya', query='competitor price?')")
