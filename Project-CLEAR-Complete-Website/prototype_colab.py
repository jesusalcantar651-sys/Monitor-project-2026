import cv2
import numpy as np
from base64 import b64decode
from IPython.display import display, Javascript, Image
from google.colab.output import eval_js

# ---------- Browser-side webcam capture ----------
display(Javascript('''
var video, stream, canvas;
async function startCam() {
  video = document.createElement('video');
  video.muted = true;
  video.playsInline = true;
  video.style.display = 'none';
  document.body.appendChild(video);
  stream = await navigator.mediaDevices.getUserMedia({video: {width: 640, height: 480}});
  video.srcObject = stream;
  await video.play();
  canvas = document.createElement('canvas');
  canvas.width = video.videoWidth;
  canvas.height = video.videoHeight;
  return true;
}
function grabFrame() {
  canvas.getContext('2d').drawImage(video, 0, 0, canvas.width, canvas.height);
  return canvas.toDataURL('image/jpeg', 0.8);
}
function stopCam() {
  if (stream) stream.getTracks().forEach(t => t.stop());
  if (video) video.remove();
}
'''))

eval_js('startCam()')  # your browser will ask for camera permission — click Allow

def read_frame():
    data_url = eval_js('grabFrame()')
    jpg = b64decode(data_url.split(',')[1])
    return cv2.imdecode(np.frombuffer(jpg, np.uint8), cv2.IMREAD_COLOR)

# ---------- Detection settings ----------
BRIDGE_FRAC = 0.35
MIN_AREA = 3000
WARMUP_FRAMES = 15   # fewer frames needed since Colab frame rate is lower

bg_sub = cv2.createBackgroundSubtractorMOG2(history=150, varThreshold=25, detectShadows=True)
kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
font = cv2.FONT_HERSHEY_SIMPLEX
handle = display(None, display_id=True)
frame_idx = 0

try:
    while True:
        frame = read_frame()
        if frame is None:
            print("Failed to decode frame.")
            break

        frame = cv2.flip(frame, 1)
        h_frame, w_frame = frame.shape[:2]
        bridge_y = int(h_frame * BRIDGE_FRAC)

        mask = bg_sub.apply(cv2.GaussianBlur(frame, (11, 11), 0))
        _, mask = cv2.threshold(mask, 200, 255, cv2.THRESH_BINARY)
        mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
        mask = cv2.dilate(mask, kernel, iterations=2)

        overheight_detected = False
        frame_idx += 1

        if frame_idx > WARMUP_FRAMES:
            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            valid = [c for c in contours if cv2.contourArea(c) > MIN_AREA]
            if valid:
                largest = max(valid, key=cv2.contourArea)
                x, y, w, h = cv2.boundingRect(largest)
                top_x, top_y = largest[largest[:, :, 1].argmin()][0]

                overheight_detected = top_y < bridge_y
                box_color = (0, 0, 255) if overheight_detected else (255, 0, 0)
                cv2.rectangle(frame, (x, y), (x + w, y + h), box_color, 3 if overheight_detected else 2)
                cv2.circle(frame, (int(top_x), int(top_y)), 6, (0, 255, 0), -1)

        cv2.line(frame, (0, bridge_y), (w_frame, bridge_y), (0, 0, 255), 3)
        cv2.putText(frame, "LOW CLEARANCE BRIDGE LINE", (10, bridge_y - 10), font, 0.6, (0, 0, 255), 2)

        if frame_idx <= WARMUP_FRAMES:
            cv2.putText(frame, "Calibrating... stay out of frame", (20, 45), font, 0.7, (0, 255, 255), 2)
        elif overheight_detected:
            cv2.rectangle(frame, (0, 0), (w_frame, 70), (0, 0, 255), -1)
            cv2.putText(frame, "WARNING: OVERHEIGHT VEHICLE!", (20, 45), font, 0.9, (255, 255, 255), 2)
        else:
            cv2.putText(frame, "CLEARANCE OK", (20, 45), font, 0.8, (0, 255, 0), 2)

        ok, jpg = cv2.imencode(".jpg", frame)
        if ok:
            handle.update(Image(data=jpg.tobytes()))

except KeyboardInterrupt:
    print("Stream stopped by user.")
finally:
    eval_js('stopCam()')
