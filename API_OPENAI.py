# -*- coding: utf-8 -*-
"""
Created on Sat Mar 18 12:25:10 2023

@author: boyem
"""

import openai
openai.api_key = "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" # Remplacez VOTRE_CLE_API par votre clé API

prompt = "Bonjour, je m'appelle ChatGPT et je suis un modèle de langage. "

response = openai.Completion.create(
  engine="davinci",
  prompt=prompt,
  max_tokens=100,
  n=1,
  stop=None,
  temperature=0.5,
)

print(response.choices[0].text)



# Définissez la question et le contexte
question = "Quelle est la capitale de la France ?"
context = "La France est un pays d'Europe occidentale."

# Utilisez l'API d'OpenAI pour répondre à la question
response = openai.Completion.create(
    engine="davinci",
    prompt=context + "\nQuestion: " + question + "\nRéponse :",
    max_tokens=50,
    n=1,
    stop=None,
    temperature=0.7
)

# Affichez la réponse générée par l'API
print(response.choices[0].text.strip())
