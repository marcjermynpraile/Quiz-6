from rest_framework import status, permissions
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from django.conf import settings
import google.generativeai as genai

# Configure Google Generative AI
genai.configure(api_key=settings.GOOGLE_API_KEY)


@api_view(['POST'])
@permission_classes([permissions.AllowAny])
def ai_chatbot_view(request):
    """
    AI Chatbot endpoint that uses Google Generative AI
    Expected data: {"message": "user message"}
    """
    try:
        message = request.data.get('message', '').strip()
        
        if not message:
            return Response(
                {"error": "Message cannot be empty"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Initialize the generative model
        model = genai.GenerativeModel('gemini-pros')
        
        # Generate response from AI
        response = model.generate_content(message)
        
        ai_response = response.text if response.text else "I couldn't generate a response. Please try again."
        
        return Response({
            "message": message,
            "response": ai_response
        }, status=status.HTTP_200_OK)
        
    except Exception as e:
        return Response(
            {"error": f"An error occurred: {str(e)}"},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
