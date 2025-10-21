from langchain.llms import OpenAI
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain, SequentialChain
from keys import openapi_key

import os

# Set the API key
os.environ["OPENAI_API_KEY"] = openapi_key

# Initialize the OpenAI LLM with correct spelling
llm = OpenAI(temperature=0.7)


def generate_restaurant_name_and_items(cuisine):
    # Chain 1: Restaurant Name
    prompt_template_name = PromptTemplate(
        input_variables=["cuisine"],
        template="I want to open a restaurant for {cuisine} food. Suggest a fancy name for this.",
    )

    name_chain = LLMChain(
        llm=llm, prompt=prompt_template_name, output_key="restaurant_name"
    )

    # Chain 2: Menu Items
    prompt_template_items = PromptTemplate(
        input_variables=["restaurant_name"],
        template="Suggest some menu items for {restaurant_name}. Return it as a comma-separated list.",
    )

    food_items_chain = LLMChain(
        llm=llm, prompt=prompt_template_items, output_key="menu_items"
    )

    # Combine chains
    chain = SequentialChain(
        chains=[name_chain, food_items_chain],
        input_variables=["cuisine"],
        output_variables=["restaurant_name", "menu_items"],
    )

    # Call the chain and store the result in response
    response = chain({"cuisine": cuisine})

    # Return the response
    return response


if __name__ == "__main__":
    # Print the output of the function
    print(generate_restaurant_name_and_items("Italian"))
