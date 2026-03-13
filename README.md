# EAAP Gen AI Chat Discord Bot

## Description

This is a Discord bot powered by OpenAI's Generative AI models. The bot listens for messages in Discord channels and responds with AI-generated text when mentioned. It's designed to provide conversational AI assistance within your Discord server.

The bot uses OpenAI's API to generate human-like responses, making interactions feel natural and engaging.

## Features

- **AI-Powered Responses**: Generates responses using OpenAI's GPT models.
- **Mention-Based Interaction**: Responds only when the bot is mentioned in a message.
- **Easy Setup**: Simple configuration using environment variables.
- **Asynchronous**: Built with Discord.py for efficient, non-blocking operations.

## Prerequisites

- Python 3.11 or higher
- A Discord bot token (obtain from [Discord Developer Portal](https://discord.com/developers/applications))
- An OpenAI API key (get from [OpenAI Platform](https://platform.openai.com/))

## Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/yourusername/eaap-gen-ai-chat-discord-bot.git
   cd eaap-gen-ai-chat-discord-bot
   ```

2. **Create a virtual environment** (optional but recommended):
   ```bash
   python -m venv myenv
   source myenv/bin/activate  # On Windows: myenv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   Or, since this uses `pyproject.toml`:
   ```bash
   pip install .
   ```

## Configuration

Set the following environment variables:

- `OPENAI_API_KEY`: Your OpenAI API key.
- `DISCORD_BOT_KEY`: Your Discord bot token.

You can set them in your terminal:
```bash
export OPENAI_API_KEY="your-openai-api-key"
export DISCORD_BOT_KEY="your-discord-bot-token"
```

Or create a `.env` file in the project root and load it using `python-dotenv` (add to dependencies if needed).

## Usage

1. **Run the bot**:
   ```bash
   python main.py
   ```

2. **Invite the bot to your Discord server**:
   - Go to the Discord Developer Portal.
   - Select your application.
   - Under "OAuth2" > "URL Generator", select "bot" scope and appropriate permissions (e.g., Send Messages, Read Messages).
   - Use the generated URL to invite the bot.

3. **Interact with the bot**:
   - Mention the bot in a message (e.g., "@YourBot Hello!").
   - The bot will respond with an AI-generated reply.

## How It Works

- The bot connects to Discord using the provided token.
- It listens for messages in channels it has access to.
- When mentioned, it sends the message content to OpenAI's API.
- The AI generates a response, which the bot sends back to the channel.

## Project Structure

- `main.py`: The main bot script.
- `pyproject.toml`: Project configuration and dependencies.
- `myenv/`: Virtual environment (created during setup).

## Contributing

Feel free to submit issues or pull requests. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License - see the LICENSE file for details.