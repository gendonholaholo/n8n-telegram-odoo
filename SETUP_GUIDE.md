# Setup Guide

This guide will help you set up and run the Intelligent Business Automation Platform.

## Prerequisites

Before you begin, ensure you have:

1. **Python 3.11 or higher** installed
2. **uv package manager** installed
3. **Access credentials** for:
   - Odoo ERP instance
   - n8n workflow automation server
   - Telegram Bot (from BotFather)

## Step-by-Step Setup

### 1. Install uv (if not already installed)

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

### 2. Clone/Navigate to Project Directory

```bash
cd /path/to/odoo-lembur/n8n
```

### 3. Create Virtual Environment

```bash
uv venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

### 4. Install Dependencies

```bash
uv pip install -e ".[dev]"
```

### 5. Configure Environment Variables

The project includes a `.env` file with demo credentials. You need to update it with your actual credentials:

```bash
# Edit the .env file
nano .env  # or use your preferred editor
```

Update the following values:

```env
# Odoo Configuration
ODOO_URL=https://your-actual-odoo-instance.com
ODOO_DATABASE=your_actual_database
ODOO_USERNAME=your_username
ODOO_PASSWORD=your_password

# Telegram Bot Configuration (from BotFather)
TELEGRAM_BOT_TOKEN=your_actual_bot_token

# n8n Configuration
N8N_WEBHOOK_URL=https://your-n8n-instance.com/webhook
N8N_API_KEY=your_actual_api_key
```

### 6. Set Up Telegram Bot

1. Open Telegram and search for `@BotFather`
2. Send `/newbot` command
3. Follow the instructions to create your bot
4. Copy the bot token provided by BotFather
5. Paste it into your `.env` file as `TELEGRAM_BOT_TOKEN`

### 7. Verify Configuration

Run the configuration test to ensure everything is set up correctly:

```bash
PYTHONPATH=src .venv/bin/python test_config.py
```

You should see:
```
✓ Configuration loaded successfully
  - Odoo URL: https://your-odoo-instance.com
  - Odoo Database: your_database
  ...
✓ All required environment variables are present
```

### 8. Test Module Imports

Verify all modules can be imported:

```bash
PYTHONPATH=src .venv/bin/python test_imports.py
```

You should see all import tests passing:
```
✓ All module imports and basic initialization successful!
```

### 9. Run the Application

Start the bot:

```bash
python -m odoo_telegram.main
```

Expected output:
```
[info] Starting Odoo Telegram Automation Platform
[info] Connecting to Odoo
[info] Successfully connected to Odoo
[info] Starting Telegram bot
```


### 10. Test the Bot

1. Open Telegram
2. Search for your bot by username
3. Send `/start` command
4. You should receive a welcome message with available commands

## Troubleshooting

### Error: Module not found

Make sure you're running from the project root directory and have activated the virtual environment:

```bash
source .venv/bin/activate
```

### Error: Validation errors for Settings

This means your `.env` file is missing or has incorrect values. Check:

1. `.env` file exists in the project root
2. All required variables are set
3. No typos in variable names

### Error: Failed to connect to Odoo

Check:

1. Odoo URL is correct and accessible
2. Database name is correct
3. Username and password are valid
4. Firewall allows connection to Odoo instance

### Error: Telegram bot not responding

Check:

1. Bot token is correct (no extra spaces)
2. Internet connection is working
3. No other instance of the bot is running

## Development Mode

For development, you can modify the log level in `.env`:

```env
LOG_LEVEL=DEBUG
ENVIRONMENT=development
```

This will provide more detailed logging output.

## Running Tests

Run code quality checks:

```bash
# Linting
.venv/bin/ruff check src/

# Type checking
.venv/bin/mypy src/

# Format code
.venv/bin/ruff format src/
```


## Production Deployment

For production deployment:

1. Update `.env`:
```env
ENVIRONMENT=production
LOG_LEVEL=INFO
```

2. Use a process manager like systemd (Linux) or supervisord

3. Set up proper logging and monitoring

4. Ensure secure storage of credentials

5. Configure firewall rules

6. Set up automatic restarts on failure

## Next Steps

After successful setup:

1. Configure n8n workflows for your business processes
2. Customize bot commands in `src/odoo_telegram/handlers/telegram_bot.py`
3. Add new workflows in `src/odoo_telegram/workflows/`
4. Extend Odoo integrations as needed

## Support

For issues or questions about this implementation, refer to:

- README.md for project overview
- Source code documentation
- Inline code comments

## Important Notes

- **Demo Credentials**: The default `.env` file contains demo credentials that won't work with real services
- **Security**: Never commit `.env` file to version control
- **API Limits**: Be aware of rate limits on Telegram Bot API and Odoo
- **Testing**: Always test changes in development environment first

---

**Ready to Start?** Go back to step 1 and follow each step carefully!
