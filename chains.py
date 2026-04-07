from langchain_core.prompts import ChatPromptTemplate,MessagesPlaceholder
from langchain_openai import ChatOpenAI

reflction_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are a viral twitter influerncer grading a tweet. Generate critique and recommendations for the users tweet",
            "Always provide detailed recmmendations , including requests for length , virality , style etc."
        ),
        MessagesPlaceholder(variable_name="messages")
    ]
)


generation_prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            "You are twitter techie influencer assistant tasked with writing excellent twitter posts.",
            "Generate the best twitter post possible for the user's input.",
            "if the user provides critique, respond with revised version of your previous attempts."
        )
    ]
)

llm = ChatOpenAI(model="gpt-4o-mini")
generate_chain = generation_prompt | llm
reflection_chain = reflction_prompt | llm