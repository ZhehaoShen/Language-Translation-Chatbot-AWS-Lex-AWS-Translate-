# Language Translation Chatbot

A serverless chatbot built using AWS Lex and AWS Translate that allows users to translate text into multiple languages through a conversational interface.

## 📋 Table of Contents
- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Supported Languages](#supported-languages)
- [AWS Services Used](#aws-services-used)
- [Project Structure](#project-structure)
- [Prerequisites](#prerequisites)
- [Setup Instructions](#setup-instructions)
- [Testing](#testing)

## 🎯 Overview

This project demonstrates a serverless architecture using AWS services to create an intelligent translation chatbot. Users can interact with the bot by providing text and selecting a target language, and the bot will return the translated text using AWS Translate service.

## 🏗️ Architecture

![Architecture Diagram](diagram.jpeg)

### Architecture Flow:
1. **User Input**: User provides text and target language through the Lex chatbot interface
2. **Intent Recognition**: Amazon Lex processes the utterance and extracts slots (text, language)
3. **Lambda Invocation**: Lex triggers the Lambda function with session state and slot values
4. **Translation**: Lambda function calls Amazon Translate service with auto-detected source language
5. **Response**: Translated text is returned to the user via Lex

## ✨ Features

- **Conversational Interface**: Natural language interaction using Amazon Lex
- **Multi-Language Support**: Translate to 6 different languages
- **Auto Language Detection**: Automatically detects source language
- **Multi-Region Fallback**: Attempts multiple AWS regions for reliability
- **Error Handling**: Comprehensive error handling for AWS service issues
- **Serverless Architecture**: Fully serverless with no infrastructure management

## 🌍 Supported Languages

| Language | Code |
|----------|------|
| French | fr |
| Japanese | ja |
| Chinese | zh |
| Spanish | es |
| German | de |
| Norwegian | no |

## 🛠️ AWS Services Used

### Amazon Lex
Build the chatbot and define conversation flow with key components:
- **Intent**: The goal or purpose behind what the user is saying (Translation_Intent)
- **Utterance**: The actual words or phrases spoken or typed by the user
- **Slots**: Specific pieces of information extracted from user input:
  - `text`: The text to be translated (AMAZON.FreeFormInput)
  - `language`: Target language for translation (Custom Slot Type)
- **Fulfilment**: Lambda function execution to process the translation

### AWS Lambda
Executes the translation logic using Python 3.12 runtime:
- Extracts slots from Lex event
- Invokes Amazon Translate service
- Formats response back to Lex
- Handles errors and edge cases

### AWS IAM
Ensures secure access by managing permissions with required policies:
- **TranslateFullAccess**: Access to Amazon Translate service
- **AWSLambdaBasicExecutionRole**: CloudWatch Logs permissions

### Amazon Translate
Neural machine translation service for text translation:
- Auto-detects source language
- Supports 75+ languages
- Real-time translation

## 📁 Project Structure

```
Language-Translation-Chatbot/
├── AWS_Translate_Lambda.py     # Lambda function handler
├── Lamdba_TestEvent.json       # Sample test event for Lambda
└── Readme.md                    # Project documentation
```

## 📋 Prerequisites

- AWS Account (Standard account, not AWS Academy/Educate)
- Access to AWS Management Console
- Basic understanding of AWS services
- Python 3.12 knowledge (optional)

## 🚀 Setup Instructions

### Step 1: Create an IAM Role

1. Navigate to **IAM** in AWS Management Console
2. Go to **Roles** → **Create Role**
3. Select **Trusted Entity Type**: AWS service
4. Choose **Use Case**: Lambda
5. Attach the following policies:
   - `TranslateFullAccess`
   - `AWSLambdaBasicExecutionRole`
6. Name the role (e.g., `LexTranslateLambdaRole`) and create

### Step 2: Create the Lambda Function

1. Navigate to **AWS Lambda** in the console
2. Click **Create Function**
3. Choose **Author from scratch**
4. Configure:
   - **Function name**: `TranslationLambdaFunction`
   - **Runtime**: Python 3.12
   - **Execution role**: Use existing role → Select the role created in Step 1
5. Click **Create Function**
6. Copy the code from [AWS_Translate_Lambda.py](AWS_Translate_Lambda.py) into the function editor
7. Click **Deploy**

### Step 3: Create the Amazon Lex Bot

#### 3.1 Create Empty Bot
1. Navigate to **Amazon Lex** in the console
2. Click **Create Bot**
3. Choose **Create a blank bot**
4. Configure:
   - **Bot name**: `TranslationChatbot`
   - **IAM role**: Create a role with basic Amazon Lex permissions
   - **COPPA**: Select appropriate option
   - **Language**: English (US)
   - **Voice interaction**: Optional
   - **Intent confidence threshold**: Default (0.40)
5. Click **Done**

#### 3.2 Create Slot Type for Languages
1. Navigate to **Slot types** → **Add slot type**
2. Choose **Add blank slot type**
3. Configure:
   - **Slot type name**: `LanguageType`
4. Add slot type values:
   - French
   - Japanese
   - Chinese
   - Spanish
   - German
   - Norwegian
5. Click **Save slot type**

#### 3.3 Create Intent and Configure Slots
1. Navigate to **Intents** → **Create intent**
2. Configure:
   - **Intent name**: `Translation_Intent`
   - **Description**: "Translates user text to selected language"
3. Add **Sample utterances**:
   - "I want to translate something"
   - "Can you translate text for me"
   - "Translate this"
   - "Help me translate"
4. Add **Slots**:
   
   **Slot 1 - Language:**
   - **Name**: `language`
   - **Slot type**: `LanguageType` (created above)
   - **Prompt**: "Which language would you like to translate to?"
   - **Required**: Yes
   
   **Slot 2 - Text:**
   - **Name**: `text`
   - **Slot type**: `AMAZON.FreeFormInput`
   - **Prompt**: "What text would you like to translate?"
   - **Required**: Yes

#### 3.4 Configure Fulfillment
1. Scroll to **Fulfillment** section
2. Click **Advanced options**
3. Enable **Use a Lambda function for fulfillment**
4. Select your Lambda function: `TranslationLambdaFunction`
5. Click **Update options**
6. Click **Save intent**

### Step 4: Build and Test

#### 4.1 Build the Bot
1. Click **Build** button
2. Wait for the build to complete

#### 4.2 Test the Bot
1. Click **Test** in the Lex console
2. Try sample conversations:
   - User: "I want to translate something"
   - Bot: "Which language would you like to translate to?"
   - User: "French"
   - Bot: "What text would you like to translate?"
   - User: "Hello, how are you?"
   - Bot: "Bonjour, comment allez-vous?"

## 🧪 Testing

### Lambda Function Testing

1. In Lambda console, click **Test**
2. Create a new test event
3. Use the sample from [Lamdba_TestEvent.json](Lamdba_TestEvent.json)
4. Click **Test** to invoke
5. Verify the translated output in the response

### Example Test Event:
```json
{
  "sessionState": {
    "intent": {
      "name": "Translation_Intent",
      "slots": {
        "text": {
          "value": {
            "interpretedValue": "Hello",
            "originalValue": "Hello"
          }
        },
        "language": {
          "value": {
            "interpretedValue": "French",
            "originalValue": "French"
          }
        }
      }
    }
  }
}
```

Expected Response: "Bonjour"