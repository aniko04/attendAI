
from django.shortcuts import render
from django.http import StreamingHttpResponse
import cv2
import threading

class VideoCamera:
    def __init__(self, rtsp_url):
        self.rtsp_url = rtsp_url
        self.video = cv2.VideoCapture(rtsp_url)
        self.lock = threading.Lock()
    
    def __del__(self):
        self.video.release()
    
    def get_frame(self):
        with self.lock:
            success, image = self.video.read()
            if not success:
                # Agar kamera bilan ulanish uzilsa, qayta ulanishga harakat qilish
                self.video.release()
                self.video = cv2.VideoCapture(self.rtsp_url)
                success, image = self.video.read()
            
            if success:
                ret, jpeg = cv2.imencode('.jpg', image)
                return jpeg.tobytes()
        return None

def gen(camera):
    while True:
        frame = camera.get_frame()
        if frame is not None:
            yield (b'--frame\r\n'
                   b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n\r\n')

def home(request):
    return render(request, 'index.html')

def video_feed(request):
    rtsp_url = "rtsp://admin:Qwerty++@192.168.10.254:554/Streaming/Channels/101"
    return StreamingHttpResponse(gen(VideoCamera(rtsp_url)),
                                 content_type='multipart/x-mixed-replace; boundary=frame')

def camera_view(request):
    return render(request, 'camera.html')
