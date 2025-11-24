import sys
import os
import tempfile
from autogen import GroupChat, GroupChatManager, AssistantAgent, UserProxyAgent

# Add the parent directory to sys.path
sys.path.append(os.path.abspath(".."))

from llm_config import llm_config
llm_config = { "config_list": [{ "model": "gpt-4", "api_key": os.environ.get("OPENAI_API_KEY") }] }

chef = AssistantAgent(
    name="ChefBot",
    system_message="Suggest recipes based on ingredients.",
    llm_config=llm_config  
)

nutrition = AssistantAgent(
    name="NutritionBot",
    system_message="Check if the recipe is healthy.",
    llm_config=llm_config  
)

budget = AssistantAgent(
    name="BudgetBot",
    system_message="Estimate cost and affordability of the meal",
    llm_config=llm_config  
)

user = UserProxyAgent(name="User", human_input_mode="NEVER")
group_chat = GroupChat(
    agents=[user, chef, nutrition, budget],
    messages=[],
    max_round=6
)

# ✅ Set selection method after object is created
group_chat.agent_selection_method = "round_robin"


chat_manager = GroupChatManager(
    groupchat=group_chat,
    llm_config=llm_config,
    human_input_mode="NEVER",
)