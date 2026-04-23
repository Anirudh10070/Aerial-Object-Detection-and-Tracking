import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import supervision as sv

import cv2
from ultralytics import YOLO

class DetectorNode(Node):
    def __init__(self):
        super().__init__('detector_node')

        self.bridge = CvBridge()
        self.model = YOLO("yolov8n.pt")

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw',
            self.image_callback,
            10
        )

        self.publisher = self.create_publisher(
            Image,
            '/detections/image',
            10
        )
        self.tracker = sv.ByteTrack()

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, desired_encoding='bgr8')

        results = self.model(frame)[0]

        detections = sv.Detections.from_ultralytics(results)
        tracked = self.tracker.update_with_detections(detections)

        # draw boxes
        annotator = sv.BoxAnnotator()
        annotated = annotator.annotate(
            scene=frame,
            detections=tracked
        )

        # draw labels separately
        label_annotator = sv.LabelAnnotator()
        labels = []

        for i, track_id in enumerate(tracked.tracker_id):
            class_id = int(tracked.class_id[i])
            confidence = tracked.confidence[i]

            class_name = self.model.names[class_id]

            labels.append(f"ID {track_id} | {class_name} | {confidence:.2f}")

        annotated = label_annotator.annotate(
            scene=annotated,
            detections=tracked,
            labels=labels
        )
        out_msg = self.bridge.cv2_to_imgmsg(annotated, encoding='bgr8')
        self.publisher.publish(out_msg)


def main(args=None):
    rclpy.init(args=args)
    node = DetectorNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()