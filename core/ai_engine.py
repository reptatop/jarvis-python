from openai import OpenAI
from config.settings import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)

def perguntar_ia(pergunta):
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "Você é um assistente chamado Jarvis."},
                {"role": "user", "content": pergunta}
            ]
        )
        return response.choices[0].message.content

    except Exception as e:
        erro = str(e)

        if "insufficient_quota" in erro:
            return "Minha inteligência avançada está temporariamente indisponível. Verifique os créditos da API."

        return "Tive um problema ao acessar a inteligência artificial."