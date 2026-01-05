import cv2
from flask import Flask, render_template, Response
import time
app=Flask(__name__)
cap=cv2.VideoCapture(0)
@app.route('/setup')
def index():
    while True:
        ret,frame=cap.read()
        cv2.imshow('Webcam',frame)
        ret,frame=cv2.imencode('.jpg',frame)
        
        if cv2.waitKey(1) & 0xFF==ord('q'):
            cv2.destroyAllWindows()
            cap.release()    
        yield    (b'--frame\r\n'



        
                   b'Content-Type: image/jpeg\r\n\r\n' + frame.tobytes() + b'\r\n')
@app.route('/')
def home():
       return Response(index(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')
    

app.run('0.0.0.0')
