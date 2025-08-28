# FinCoach AI - Personal Financial Coach

## Overview

FinCoach AI is a Streamlit-based personal financial coaching application that helps users analyze their budgets, set savings goals, and receive AI-powered financial advice. The application integrates multiple AI providers (OpenRouter, Hugging Face, Groq, Together) to provide personalized financial guidance based on user's financial profile and goals.

## System Architecture

The application follows a modular architecture with clear separation of concerns:

- **Frontend**: Streamlit web interface for user interaction
- **Backend**: Python-based business logic with multiple specialized classes
- **AI Integration**: Multi-provider AI system for generating personalized financial advice
- **State Management**: Session-based state management through Streamlit

## Key Components

### 1. Core Application (`app.py`)
- **Purpose**: Main entry point and UI orchestration
- **Architecture Decision**: Streamlit for rapid prototyping and ease of deployment
- **Key Features**:
  - Session state management for user data persistence
  - Multi-tab interface for different financial tools
  - Real-time financial calculations and visualizations

### 2. Financial Coach (`financial_coach.py`)
- **Purpose**: Core financial advisory logic and AI prompt engineering
- **Architecture Decision**: Centralized financial knowledge base with contextual prompt generation
- **Key Features**:
  - Comprehensive financial concepts dictionary
  - Dynamic context prompt creation based on user's financial profile
  - Educational content delivery

### 3. Budget Analyzer (`budget_analyzer.py`)
- **Purpose**: Budget analysis and financial health assessment
- **Architecture Decision**: Rule-based analysis with industry-standard benchmarks
- **Key Features**:
  - Expense categorization with recommended spending limits
  - Savings benchmarks (emergency fund, retirement, general savings)
  - Comprehensive budget health scoring

### 4. API Handler (`api_handler.py`)
- **Purpose**: Multi-provider AI integration management
- **Architecture Decision**: Abstracted API layer supporting multiple AI providers
- **Supported Providers**:
  - OpenRouter (primary)
  - Hugging Face
  - Groq
  - Together AI
- **Benefits**: Provider flexibility, fallback options, cost optimization

## Data Flow

1. **User Input**: Financial data entered through Streamlit interface
2. **State Management**: Data stored in Streamlit session state
3. **Analysis**: Budget analyzer processes financial data against benchmarks
4. **Context Generation**: Financial coach creates AI-specific prompts
5. **AI Processing**: API handler sends requests to selected AI provider
6. **Response Delivery**: AI advice integrated with analysis results
7. **Display**: Results presented through Streamlit interface

## External Dependencies

### AI Providers
- **OpenRouter**: Primary AI provider for model diversity
- **Hugging Face**: Open-source model access
- **Groq**: High-performance inference
- **Together AI**: Collaborative AI platform

### Python Libraries
- **Streamlit**: Web application framework
- **Requests**: HTTP client for API calls
- **JSON**: Data serialization
- **Datetime**: Time-based calculations

## Deployment Strategy

The application is designed for easy deployment on Replit or similar platforms:

- **No Database Required**: Uses session state for temporary data storage
- **Environment Variables**: API keys managed through environment variables
- **Minimal Dependencies**: Lightweight Python dependencies for quick startup
- **Cloud-Ready**: Streamlit's built-in server suitable for cloud deployment

### Future Considerations
- **Database Integration**: Potential addition of Postgres for persistent user data
- **User Authentication**: Session-based auth for personalized experiences
- **Data Persistence**: Long-term storage of user financial profiles

## Changelog

- July 07, 2025. Initial setup
- July 07, 2025. Enhanced UI with tabbed interface (Chat, Learn, Analysis)
- July 07, 2025. Integrated OpenRouter API key from environment variables
- July 07, 2025. Added interactive charts and visualizations with Plotly
- July 07, 2025. Added Financial Learning Center with educational content
- July 07, 2025. Added sample questions and API connection testing
- July 07, 2025. Added savings progress tracking and projections

## User Preferences

Preferred communication style: Simple, everyday language.

## Recent Features Added

### Enhanced User Interface
- **Tabbed Navigation**: Organized content into Chat, Learn, and Analysis tabs
- **Sample Questions**: Pre-populated question buttons for quick interaction
- **API Status Indicators**: Visual confirmation of API key configuration
- **Welcome Messages**: Guided onboarding for new users

### Educational Features
- **Learning Center**: Interactive financial concepts with examples
- **Personalized Tips**: Context-aware advice based on user's financial profile
- **Financial Milestones**: Timeline tracking for financial goals

### Data Visualization
- **Expense Pie Charts**: Visual breakdown of monthly spending
- **Savings Progress Charts**: Goal tracking with projections
- **Monthly Projections**: Timeline visualization for savings goals
- **Interactive Charts**: Plotly-powered visualizations for better insights

### API Integration
- **Environment Variables**: Automatic OpenRouter API key detection
- **Connection Testing**: Built-in API validation
- **Multi-Provider Support**: OpenRouter, Hugging Face, Groq, Together AI
- **Error Handling**: Comprehensive error messages and fallback options