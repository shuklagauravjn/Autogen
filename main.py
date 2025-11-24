import os
from autogen import AssistantAgent, UserProxyAgent
from dotenv import load_dotenv

load_dotenv(override=True)

llm_config = { "config_list": [{ "model": "gpt-4o-mini", "api_key": os.environ.get("OPENAI_API_KEY") }] }
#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
# llm_config = {
#     "config_list": [
#         {
#             "model": "gpt-4",  # This is your Azure deployment name
#             "api_key": os.getenv("AZURE_OPENAI_API_KEY"),
#             "base_url": os.getenv("AZURE_OPENAI_BASE_URL"),  # ✅ Note: ends with slash, no /deployments
#             "api_type": "azure",
#             "api_version": "2025-01-01-preview"
#         }
#     ]
# }

assistant = AssistantAgent("assistant", llm_config=llm_config)
user_proxy = UserProxyAgent("user_proxy", code_execution_config=False)

user_proxy.initiate_chat(
    assistant,
    message= "write a python script that prints 'Hello, World!'",
    chat_id="chat-hello-world",
)