# Business Automation Platform: Odoo + n8n + Telegram

> **Enterprise Integration Solution** - Streamlining business operations through intelligent automation and real-time messaging

[![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![Code Quality](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![Type Safety](https://img.shields.io/badge/type%20checked-mypy-blue.svg)](http://mypy-lang.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## Executive Summary

This platform demonstrates how modern businesses can leverage enterprise system integration to improve operational efficiency. By connecting Odoo ERP with Telegram messaging through intelligent workflow automation (n8n), employees can access critical business data and trigger complex processes directly from their mobile devices.

**Key Benefits:**
- **Instant Access** - Check inventory, submit requests, and track approvals from anywhere
- **Process Automation** - Reduce manual work through intelligent workflow orchestration
- **Real-time Updates** - Receive notifications and alerts immediately
- **Cost Effective** - Leverage existing systems without expensive custom development

---

## System Overview

The platform consists of three integrated components working together seamlessly:

![System Architecture](assets/system-architecture.svg)

### Core Components

**1. Telegram Interface**
- User-friendly chat interface accessible from any device
- No training required - natural command-based interaction
- Instant notifications and real-time updates

**2. Python Application Layer**
- Secure authentication and access control
- Intelligent request routing
- Structured logging and monitoring

**3. Backend Systems**
- **Odoo ERP** - Central business data repository
- **n8n** - Workflow automation engine for complex processes

---

## How It Works

### Simple Queries: Direct Data Access

For straightforward information requests, the system queries Odoo directly for instant responses.

![Direct Query Flow](assets/direct-query-flow.svg)

**Example:** Employee checks inventory before placing an order
- **Action**: Send `/inventory laptop` via Telegram
- **Response**: Immediate inventory levels without opening any software
- **Time**: < 2 seconds from request to answer

### Complex Operations: Automated Workflows

For multi-step business processes, n8n orchestrates the workflow across systems.

![Workflow Process](assets/workflow-flow.svg)

**Example:** Employee clocks in for work
- **Action**: Send `/attendance` via Telegram
- **Process**:
  1. Record attendance in Odoo
  2. Verify against work schedule
  3. Notify manager if late
  4. Update payroll calculations
  5. Confirm to employee
- **Result**: Complete attendance process automated

### Decision Flow

The system intelligently routes requests based on complexity:

![Interaction Flow](assets/interaction-flow.svg)

---

## Business Use Cases

### 1. Inventory Management

**Business Challenge:** Staff need to check stock levels frequently, requiring them to stop work and access computers.

**Solution:** Instant inventory queries via mobile phone
```
Manager: /inventory laptop
Bot:
     Dell Laptop XPS 15 - Available: 12 units
     HP Laptop Pavilion - Available: 8 units
```

**Impact:**
- ✅ Reduce time spent checking inventory by 80%
- ✅ Make informed decisions on the spot
- ✅ Prevent stockouts and overstocking

### 2. Attendance Tracking

**Business Challenge:** Manual attendance tracking is time-consuming and error-prone.

**Solution:** One-command clock in/out with automated validation
```
Employee: /attendance
Bot: Attendance recorded successfully!
     Time: 2025-11-03 09:00:00
```

**Behind the scenes:**
- Attendance recorded in Odoo
- Automatic schedule compliance check
- Manager notification if anomalies detected
- Payroll system updated

**Impact:**
- ✅ Eliminate manual timesheet entry
- ✅ Reduce attendance fraud
- ✅ Automatic compliance reporting

### 3. Purchase Approvals

**Business Challenge:** Purchase approval process takes days due to email back-and-forth.

**Solution:** Streamlined mobile approval workflow
```
Employee: /purchase laptop 2
Bot: Purchase request created! Awaiting approval...

[Manager receives instant notification]
Manager: [Approve] [Reject]

Employee: Your purchase request has been approved!
```

**Impact:**
- ✅ Reduce approval time from days to minutes
- ✅ Full audit trail automatically maintained
- ✅ Budget compliance enforced

---

## Technical Architecture

Built on enterprise-grade technologies ensuring reliability, security, and scalability:

![Technical Stack](assets/technical-stack.svg)

### Technology Decisions

| Component | Technology | Rationale |
|-----------|-----------|-----------|
| **Language** | Python 3.11+ | Mature ecosystem, excellent async support, type safety |
| **ERP Integration** | Odoo XML-RPC | Universal compatibility, simple setup, proven reliability |
| **Workflow Engine** | n8n | Visual workflow designer, extensive integrations, self-hosted |
| **Messaging** | Telegram Bot API | Widespread adoption, rich features, reliable delivery |
| **Quality Assurance** | Ruff + Mypy | Automated code quality, 100% type coverage |

---

## Implementation Highlights

### Code Quality Metrics
- **Type Coverage**: 100% (mypy strict mode)
- **Code Style**: Automated formatting and linting (ruff)
- **Architecture**: Clean separation of concerns
- **Error Handling**: Comprehensive error recovery
- **Security**: Environment-based secrets management

### Key Features
- **Async Operations**: High-performance concurrent request handling
- **Structured Logging**: Complete audit trail for compliance
- **Configuration Management**: Environment-based deployment
- **Error Recovery**: Graceful degradation and user feedback

---

## Quick Start

### Prerequisites
- Python 3.11 or higher
- Odoo instance (cloud or self-hosted)
- Telegram account

### Installation (5 minutes)

```bash
# 1. Clone repository
git clone https://github.com/gendonholaholo/n8n-telegram-odoo.git
cd n8n-telegram-odoo

# 2. Set up environment
uv venv && source .venv/bin/activate
uv pip install -e ".[dev]"

# 3. Configure credentials
cp .env.example .env
# Edit .env with your Odoo URL, database, and bot token

# 4. Run application
./run.sh
```

### Configuration

Edit `.env` with your business system credentials:

```env
# Odoo Configuration
ODOO_URL=https://your-company.odoo.com
ODOO_DATABASE=production
ODOO_USERNAME=admin@company.com
ODOO_PASSWORD=secure_password

# Telegram Bot Configuration
TELEGRAM_BOT_TOKEN=your_bot_token_from_botfather

# n8n Configuration (optional for advanced workflows)
N8N_WEBHOOK_URL=https://n8n.company.com/webhook
N8N_API_KEY=your_api_key
```

---

## Available Commands

### Core Features (No Additional Setup Required)

| Command | Purpose | Example |
|---------|---------|---------|
| `/start` | Initialize bot and see capabilities | `/start` |
| `/help` | Display all available commands | `/help` |
| `/inventory [product]` | Check stock levels | `/inventory laptop` |

### Advanced Features (Requires n8n Workflows)

| Command | Purpose | Workflow |
|---------|---------|----------|
| `/attendance` | Clock in/out | `attendance-checkin` |
| `/leave` | Request time off | `leave-request` |
| `/purchase` | Create purchase request | `purchase-approval` |

---

## Deployment

### Production Checklist

- [ ] Configure production Odoo credentials
- [ ] Set up HTTPS for all external connections
- [ ] Enable firewall rules
- [ ] Configure backup strategy
- [ ] Set up monitoring alerts
- [ ] Review and restrict user permissions

### Docker Deployment

```dockerfile
FROM python:3.11-slim

WORKDIR /app
COPY . /app

RUN pip install uv && \
    uv venv && \
    . .venv/bin/activate && \
    uv pip install -e .

ENV PYTHONPATH=/app/src
CMD [".venv/bin/python", "-m", "odoo_telegram.main"]
```

### Systemd Service (Linux Servers)

```ini
[Unit]
Description=Business Automation Platform
After=network.target

[Service]
Type=simple
User=app-user
WorkingDirectory=/opt/automation-platform
Environment="PATH=/opt/automation-platform/.venv/bin"
ExecStart=/opt/automation-platform/.venv/bin/python -m odoo_telegram.main
Restart=always
RestartSec=10

[Install]
WantedBy=multi-user.target
```

---

## Security & Compliance

### Security Measures
1. **Credential Protection** - All sensitive data stored in environment variables
2. **Encrypted Communications** - HTTPS/TLS for all external connections
3. **Input Validation** - All user inputs sanitized before processing
4. **Access Control** - User authentication and authorization
5. **Audit Logging** - Complete activity trail for compliance

### Compliance Features
- Structured logging for audit requirements
- Complete request/response tracking
- User action attribution
- Data access logging

---

## Monitoring & Operations

### Structured Logging

All operations logged with contextual information:

```json
{
  "event": "Attendance recorded",
  "level": "info",
  "timestamp": "2025-11-03T09:00:00Z",
  "user_id": 123456,
  "employee_id": 42,
  "attendance_id": 789
}
```

### Operational Queries

```bash
# Monitor errors
grep 'level=error' application.log | tail -20

# Track user activity
grep 'user_id=123456' application.log

# Real-time monitoring
tail -f application.log | grep 'error\|warning'
```

---

## Project Structure

```
src/odoo_telegram/
├── core/                    # Core functionality
│   ├── config.py           # Configuration management
│   └── logging.py          # Structured logging
├── integrations/           # External system clients
│   ├── odoo_client.py      # Odoo ERP integration
│   └── n8n_client.py       # n8n workflow client
├── handlers/               # Request handlers
│   └── telegram_bot.py     # Telegram command handlers
├── workflows/              # Business logic
│   ├── attendance.py       # Attendance management
│   ├── leave.py           # Leave request workflows
│   └── inventory.py       # Inventory monitoring
└── main.py                # Application entry point
```

---

## Support & Documentation

### Additional Resources
- [SETUP_GUIDE.md](SETUP_GUIDE.md) - Detailed installation instructions
- [IMPORTANT_NOTES.md](IMPORTANT_NOTES.md) - Critical operational information
- [PROJECT_SUMMARY.md](PROJECT_SUMMARY.md) - Technical implementation details

### Troubleshooting

**Bot not responding?**
```bash
# Check if process is running
ps aux | grep odoo_telegram

# Review recent logs
tail -50 application.log
```

**Connection issues?**
```bash
# Test Odoo connectivity
PYTHONPATH=src .venv/bin/python test_config.py

# Verify Odoo URL is accessible
curl -I $ODOO_URL
```

---

## Business Value Demonstration

This project showcases:

### Technical Competencies
- **Enterprise Integration** - Seamless connection of multiple business systems
- **API Development** - RESTful services and webhook implementation
- **Asynchronous Programming** - High-performance concurrent operations
- **Type-Safe Development** - 100% type coverage for maintainability
- **Clean Architecture** - SOLID principles and design patterns

### Business Understanding
- **Process Automation** - Identifying automation opportunities
- **User Experience** - Designing intuitive interfaces
- **Operational Efficiency** - Reducing manual work and errors
- **Scalability** - Building systems that grow with business needs

### DevOps Practices
- **Configuration Management** - Environment-based deployment
- **Logging & Monitoring** - Operational visibility
- **Documentation** - Comprehensive technical documentation
- **Quality Assurance** - Automated testing and code quality

---

## License

MIT License - Free for commercial and personal use

---

## About This Project

Developed as a demonstration of modern enterprise system integration capabilities, showcasing professional software engineering practices and business automation expertise.

**Built with modern Python | Type-safe | Production-ready | Enterprise-grade**
