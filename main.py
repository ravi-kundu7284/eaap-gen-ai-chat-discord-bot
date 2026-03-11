# app id -1481160100419993732
# pub key  -6a5e32f97abc367256a1f89c83e1462be1e1ebabf491c9ddcf91a0595a5b5ed9
# client  id -1481160100419993732
#client secret - EaFJbFV8etiyQA5tmhXr2426MqGpcXCs

from openai import OpenAI
import discord
import os


openai_api_key = os.getenv("OPENAI_API_KEY")
discord_bot_key = os.getenv("DISCORD_BOT_KEY")
# print("Discord Bot Key:", discord_bot_key)
# print("OpenAI API Key:", openai_api_key)

def chat_with_openai(prompt):
    if not openai_api_key:
        raise ValueError("Please set the OPENAI_API_KEY environment variable")
    chat_client = OpenAI( api_key=openai_api_key)
    return chat_client.responses.create(
    model="gpt-5.2",
    temperature=0.7,
    instructions="You are a bot assistant that talks like a human.",
    input=prompt)


class MyClient(discord.Client):
    async def on_ready(self):
        print(f'Logged in as {self.user} (ID: {self.user.id})')
        print('------')

    async def on_message(self, message):
        print(f'Message from {message.author}: {message.content}')  
        channel = message.channel
        
        if message.author == self.user:
            return 
        if message.mentions and self.user in message.mentions:
            response = chat_with_openai(message.content)
            await channel.send(response.output_text)
              
        # if message.content.startswith('!hello'):    
        #     await channel.send('Hello! I am a bot powered by OpenAI. How can I assist you today?')
        # elif message.content.startswith('!help'):
        #     await channel.send('Here are some commands you can use:\n!hello - Greet the bot\n!help - Show this help message\n!ask [your question] - Ask a question to the bot')
        # elif message.content.startswith('!ask'):
        #     question = message.content[5:].strip()  # Extract the question after the command
        #     if question:
        #         # Here you would integrate with OpenAI's API to get a response
        #         # For demonstration, we'll just echo the question back
        #         await channel.send(f'You asked: {question}\n(Here is where the OpenAI response would go.)')
        #     else:
        #         await channel.send('Please provide a question after the !ask command.')
                

                

intents = discord.Intents.default()
intents.message_content = True

client = MyClient(intents=intents)

client.run(discord_bot_key)           
            
            

# def main():
#     print("Hello from eaap-gen-ai-chat-discord-bot!")


# if __name__ == "__main__":
#     main()
