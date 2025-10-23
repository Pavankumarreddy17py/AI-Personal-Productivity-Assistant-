from flask import Flask, request, jsonify
from services.calendar_service import CalendarService
from services.email_service import EmailService
from services.reminder_service import ReminderService
from services.note_service import NoteService
from utils.speech_to_text import SpeechToText
from utils.text_to_speech import TextToSpeech
from flask import Flask
from utils.oauth import authenticate_google
from googleapiclient.discovery import build

app = Flask(__name__)

calendar_service = CalendarService()
email_service = EmailService()
reminder_service = ReminderService()
note_service = NoteService()
speech_to_text = SpeechToText()
text_to_speech = TextToSpeech()

@app.route('/command', methods=['POST'])
def handle_command():
    data = request.json
    command = data.get('command')
    
    # Process command (this is where you would integrate LangChain)
    response = process_command(command)
    
    return jsonify({'response': response})

def process_command(command):
    # Here you would parse the command and call the appropriate service
    if "schedule" in command:
        return calendar_service.schedule_meeting(command)
    elif "email" in command:
        return email_service.send_email(command)
    elif "remind" in command:
        return reminder_service.set_reminder(command)
    elif "note" in command:
        return note_service.take_note(command)
    else:
        return "I'm not sure how to help with that."

if __name__ == '__main__':
    app.run(debug=True)
    
    


app = Flask(__name__)

@app.route('/get_calendar_service')
def get_calendar_service():
    creds = authenticate_google()
    service = build('calendar', 'v3', credentials=creds)
    # Now you can use the service to interact with the Google Calendar API
    return "Calendar service is ready to use!"

if __name__ == '__main__':
    app.run(debug=True)