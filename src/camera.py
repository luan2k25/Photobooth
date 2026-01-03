import cv2


class CameraError(Exception):
    pass


class Camera:
    def __init__(self, cam_index=0, width=640, height=480):
        self.cam_index = cam_index
        self.width = width
        self.height = height
        self.cap = None

    def open(self):
        self.cap = cv2.VideoCapture(self.cam_index)
        if not self.cap.isOpened():
            raise CameraError("Không thể mở webcam")

        self.cap.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        self.cap.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)

    def read(self):
        if self.cap is None:
            raise CameraError("Camera chưa được mở")

        ret, frame = self.cap.read()
        if not ret:
            raise CameraError("Không thể đọc frame từ camera")
        return frame

    def release(self):
        if self.cap:
            self.cap.release()
            self.cap = None
