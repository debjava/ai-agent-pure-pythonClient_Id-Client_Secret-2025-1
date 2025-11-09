
import os
import json
from dotenv import load_dotenv
from core import agent_util
import logging
import logging.config

load_dotenv()
# logging.config.fileConfig('../logging.conf')
logging.config.fileConfig('logging.conf')
app_logger = logging.getLogger('app_logger')

def call_ai_agent(query_var: str):
    clientId = os.getenv("client_id")
    clientSecret = os.getenv("client_secret")
    tokenUri = os.getenv("token_api_url")
    
    app_logger.debug("Executing agent call ....")
    
    app_logger.debug(f"Client Id: {clientId}")
    # app_logger.debug(f"Client Secret: {clientSecret}")
    # app_logger.debug(f"Token URI: {tokenUri}")
    
    # Get Access Token
    api_token = agent_util.get_access_token(clientId, clientSecret, tokenUri)
    # print("API Token: ", api_token)
    bearerToken = "Bearer " + api_token
    app_logger.debug(f"Bearer Token: {bearerToken}")
    
    # Call AI API
    aiApiUrl = os.getenv("ai_api_url")
    llmModel = os.getenv("llm_model")
    maxTokens: int = os.getenv("max_tokens")
    
    role = os.getenv("role")
    promptMsg = os.getenv("prompt_msg")
    
    promptMsg = promptMsg.format(query_var)
    
    # print("AI API URL: ", aiApiUrl)
    # print("LLM Model: ", llmModel)
    # print("Max Tokens: ", maxTokens)
    
    # form the json body structure
    jsondata = {}
    jsondata["model"] = llmModel
    jsondata["max_tokens"] = maxTokens
    message=[{
        "role": role,
        "content": promptMsg
    }]
    jsondata["messages"] = message
    # print("Input JSON Data: ",jsondata)
    # print("Json Data as String: ",json.dumps(jsondata))
    
    responseJson = agent_util.ask_ai(aiApiUrl, bearerToken, json.dumps(jsondata))
    # print("Response: ", responseJson)
    actualResponseValue = responseJson["choices"][0]["message"]["content"]
    print("Actual Response Value: ", actualResponseValue)
    
    
    
if __name__ == '__main__':
    country_name = "India"
    call_ai_agent(country_name)
    
    
    
    