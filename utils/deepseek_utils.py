import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()


def deepseek_api(prompt, system_role_content='', temperature=0):
    client = OpenAI(
        api_key=os.environ.get("api_key"),   # 从 platform.deepseek.com 获取
        base_url="https://api.deepseek.com"
    )

    response = client.chat.completions.create(
        model="deepseek-v4-flash",             # 或 deepseek-reasoner
        messages=[
            {"role": "system", "content": system_role_content},
            {"role": "user", "content": prompt}
        ],
        temperature=temperature,
        stream=False
    )

    return response.choices[0].message.content