from cvzone.HandTrackingModule import HandDetector

class HandGestureController:
    def __init__(self):
        self.detector = HandDetector(detectionCon=0.7, maxHands=1)

    def get_fingers_state(self, hand):
        """
        hand: dict من findHands
        ترجع حالة الأصابع: [thumb, index, middle, ring, pinky]
        """
        return self.detector.fingersUp(hand)

    def process_frame(self, frame):
        """
        frame: صورة الكاميرا
        ترجع: frame, action, zoom
        """
        hands, frame = self.detector.findHands(frame, draw=True)  
        action = None
        zoom = 1.0

        if hands: 
            hand = hands[0]  
            fingers = self.get_fingers_state(hand)

            if fingers == [0, 1, 0, 0, 0]:
                action = 'next_page'
            elif fingers == [0, 1, 1, 0, 0]:
                action = 'prev_page'
            elif fingers == [1, 1, 1, 1, 1]:
                zoom = 1.2
            elif fingers == [0, 0, 0, 0, 0]:
                zoom = 0.8

        return frame, action, zoom