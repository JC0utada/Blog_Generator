import os
import openai
from dotenv import load_dotenv

load_dotenv()


openai.api_key = os.getenv('API_KEY')

def generate_blog(paragraph_topic):
    response = openai.completions.create(
        model= 'gpt-3.5-turbo-instruct',
        prompt='Write a paragraph about the following topic: ' + paragraph_topic,
        max_tokens= 400,
        temperature= 0.3
    )

    retrieve_blog = response.choices[0].text
    return retrieve_blog


keep_writing = True

while keep_writing:
    answear = input('Write a paragraph? Y for yes, anything else for NO\n')
    if answear == 'y' or answear == 'Y':
        topic = input('What should this paragraph talk about?')
        print(generate_blog(topic))
    else:
        keep_writing = False
