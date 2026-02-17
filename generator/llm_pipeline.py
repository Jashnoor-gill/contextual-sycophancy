from openai import OpenAI

client = OpenAI()

def generate_answer(query, context):
    prompt = f'''
    Answer the question using the context.
    
    Question: {query}
    Context: {context}
    '''
    
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )
    
    return response.choices[0].message.content
