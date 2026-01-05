import boto3
from botocore.exceptions import ClientError


def lambda_handler(event, context):
    try:
        input_text = event['sessionState']['intent']['slots']['text']['value']['interpretedValue'].strip()
        language_slot = event['sessionState']['intent']['slots']['language']['value']['interpretedValue']

        if not input_text:
            raise ValueError("Input text is empty.")

        language_codes = {
            'French': 'fr',
            'Japanese': 'ja',
            'Chinese': 'zh',
            'Spanish': 'es',
            'German': 'de',
            'Norwegian': 'no'
        }

        if language_slot not in language_codes:
            raise ValueError(f"Unsupported language: {language_slot}")

        target_language_code = language_codes[language_slot]

        # Try us-east-1 first, fallback to ca-central-1
        regions_to_try = ['us-east-1', 'ca-central-1']

        for region in regions_to_try:
            try:
                translate_client = boto3.client('translate', region_name=region)
                response = translate_client.translate_text(
                    Text=input_text,
                    SourceLanguageCode='auto',
                    TargetLanguageCode=target_language_code
                )
                translated_text = response['TranslatedText']
                break
            except ClientError as region_error:
                if region == regions_to_try[-1]:
                    raise region_error
                continue

        current_intent_name = event['sessionState']['intent']['name']

        lex_response = {
            "sessionState": {
                "dialogAction": {
                    "type": "Close"
                },
                "intent": {
                    "name": current_intent_name,
                    "state": "Fulfilled"
                }
            },
            "messages": [
                {
                    "contentType": "PlainText",
                    "content": translated_text
                }
            ]
        }
        return lex_response

    except ClientError as e:
        error_code = e.response['Error']['Code']
        if error_code == 'SubscriptionRequiredException':
            error_message = "Amazon Translate requires a standard AWS account. AWS Academy/Educate accounts may not support this service."
        elif error_code == 'AccessDeniedException':
            error_message = "Lambda role lacks permission for Amazon Translate. Please add translate:TranslateText permission."
        else:
            error_message = f"AWS service error: {error_code} - {str(e)}"
        print(error_message)

        current_intent_name = event['sessionState']['intent']['name']
        return create_error_response(current_intent_name, error_message)

    except Exception as error:
        error_message = f"Lambda execution error: {str(error)}"
        print(error_message)

        current_intent_name = event['sessionState']['intent']['name']
        return create_error_response(current_intent_name, error_message)


def create_error_response(intent_name, error_message):
    return {
        "sessionState": {
            "dialogAction": {
                "type": "Close"
            },
            "intent": {
                "name": intent_name,
                "state": "Failed"
            }
        },
        "messages": [
            {
                "contentType": "PlainText",
                "content": error_message
            }
        ]
    }
