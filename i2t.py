import ollama # type: ignore

response = ollama.chat(
    model='llava',
    messages=[
        {
            'role': 'user',
            'content': 'Describe this image',
            'images': [r'C:\Users\Nishaant\Downloads\image1.jpg']
        }
    ]
)

print(response['message']['content'])